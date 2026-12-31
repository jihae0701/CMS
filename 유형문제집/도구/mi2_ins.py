# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 본책에 새 문항을 넣고 정한 문항을 빼는 도구 (2026-12-31).
사용: python3 mi2_ins.py <문항 목록 .py 폴더> <나갈 폴더> [단원 …]   (KATEX_DIR, CHROME 필요 — 수식 크기를 잰다)
문항 목록: q1.py·q2.py의 Q = [dict(u 단원, i 이름, step, ty 개념/유형 번호, stem, ans, sol[…], fig?, bogi?, cond?)]
- 새 문항은 그 개념·유형(또는 STEP 3)의 마지막에 넣고, 바뀐 단부터만 단을 다시 짠다(그 앞 단은 손대지 않음).
- 2026-12-31에 한 번 돌려 책에 넣었음(문항 목록 도구/mi2c72). 같은 책 파일에 다시 돌리면 두 번 들어가므로 WANT 검사에서 멈춘다.
- 단원별 서식 번호는 ST, 뺄 문항은 DEL. 상자는 같은 파일의 견본이나 1단원 #50 상자를 서식까지 옮겨 쓴다.
"""
import sys, os, re, json, zipfile, glob, html as H
from xml.sax.saxutils import escape
import xml.dom.minidom as MD
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
B = os.path.join(HERE, "..", "CLIMATH_c", "미적분2")
QD, OUT = sys.argv[1:3]; US = [int(v) for v in sys.argv[3:]] or list(range(1, 11))
sys.path.insert(0, QD); from q1 import Q as QA; from q2 import Q as QB; QS = QA + QB
FIG = os.path.join(HERE, "그림"); FW = json.load(open(os.path.join(FIG, "mi2t_widths.json")))
src = open(os.path.join(HERE, "mi2_fill.py"), encoding="utf-8").read()
CACHE = os.path.join(OUT, "eqcache.json"); EQ = json.load(open(CACHE)) if os.path.exists(CACHE) else {}; BAD_MEASURE = set(); LOG = []
from eqlive import measure  # noqa
TAB = '<hp:tab width="4000" leader="0" type="1"/>'; COLW = 29620; COLH = 85000; BLH = 1600; NEWBIN = {}
_n = [1500000000]
def nid(): _n[0] += 1; return _n[0]
for nm in ("renum", "eq_sizes", "eq_xml", "P", "_cw", "line_heights"):   # mi2_fill의 함수만 옮겨 씀(불러오면 실행까지 되므로)
    exec(re.search(r"^def %s\(.*?(?=^\S)" % nm, src, re.S | re.M).group(0))
exec(re.search(r"^def pic_xml\(.*?(?=^\S)", src, re.S | re.M).group(0))
# 단원: 문제 글자, 풀이 문단·글자, 정답 글자, 미주 글자
ST = {1: (44, 36, 59, 61, 46), 2: (44, 36, 59, 60, 46), 3: (43, 34, 58, 59, 45), 4: (43, 36, 58, 60, 45), 5: (43, 36, 58, 60, 45),
      6: (43, 35, 58, 59, 45), 7: (44, 35, 59, 61, 46), 8: (43, 35, 58, 59, 45), 9: (44, 35, 59, 61, 46), 10: (43, 34, 58, 60, 45)}
DEL = {1: [14, 49], 4: [8, 11, 12, 22, 55, 64, 66, 75], 10: [50, 54, 68]}
WANT = {1: 76, 2: 73, 3: 70, 4: 76, 5: 74, 6: 71, 7: 70, 8: 76, 9: 76, 10: 76}


def top(x):
    r = []; d = 0
    for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", x):
        if m[0][1] != "/":
            if d == 0: st = m.start()
            d += 1
        else:
            d -= 1
            if d == 0: r.append((st, m.end()))
    return r


def parts(s, label=None):
    """'글 $수식$ @ \\n' → 조각"""
    out = []
    for k, g in enumerate(s.split("$")):
        if k % 2: out.append(("EQ", g.strip())); continue
        for j, h in enumerate(re.split(r"(\n|@)", g)):
            if h == "\n": out.append("<hp:t><hp:lineBreak/></hp:t>")
            elif h == "@": out.append(("LABEL", label))
            elif h: out.append("<hp:t>%s</hp:t>" % escape(h))
    return out


def rend(ps): return "".join((eq_xml(p[1]) if p[0] == "EQ" else renum(p[1])) if isinstance(p, tuple) else p for p in ps) + "<hp:t/>"
def nolines(p): return re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", p, flags=re.S)
def noen(p): return re.sub(r"<hp:endNote .*?</hp:endNote>", "", p, flags=re.S)
def text(p): return re.sub(r"<[^>]+>", "", noen(p)).strip()
def blank(p): return not text(p) and not re.search(r"<hp:(pic|tbl|rect|container|equation|secPr)\b", p) and "<hp:endNote" not in p
def brk(p, kind=""):
    h = re.match(r"<hp:p [^>]*>", p)[0]; g = re.sub(r'pageBreak="\d"', 'pageBreak="%d"' % (kind == "P"), re.sub(r'columnBreak="\d"', 'columnBreak="%d"' % (kind == "C"), h))
    return g + p[len(h):]


def own_lines(p):
    """그 문단의 줄 (vertpos, 높이+간격)"""
    q = noen(p); a = [m for m in re.finditer(r"<hp:linesegarray>(.*?)</hp:linesegarray>", q, re.S)]
    if not a or q[a[-1].end():] != "</hp:p>": return None
    return [(int(v), int(h) + int(s)) for v, h, s in re.findall(r'vertpos="(-?\d+)" vertsize="(\d+)" textheight="\d+" baseline="\d+" spacing="(-?\d+)"', a[-1][1])]


def est(p, first=False):
    """줄 정보가 없는 문단의 높이 어림"""
    q = nolines(noen(p)); m = re.search(r'<hp:(?:tbl|pic)\b.*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="(\d+)"', q, re.S)
    if m: return int(m[1]) + 600
    it = [("H", int(g[1]), int(g[2])) if g[1] else g[0] for g in re.finditer(r'<hp:equation\b.*?<hp:sz width="(\d+)" widthRelTo="ABSOLUTE" height="(\d+)".*?</hp:equation>|<hp:t>.*?</hp:t>', q, re.S)]
    ps = []
    for k, g in enumerate(it):
        if isinstance(g, tuple): EQ["#%d" % k] = (g[1], g[2], 80); ps.append(("EQ", "#%d" % k))
        else: ps.append(g)
    return sum(h + 600 for h in line_heights(ps, COLW, 1400 if first else 1000))


def height(ps):
    L = [own_lines(p) for p in ps]
    if all(L):
        s = sum(h for l in L for _, h in l)
        return s
    return sum(sum(h for _, h in l) if l else est(p, k == 0) for k, (p, l) in enumerate(zip(ps, L)))


# ---- 상자
def set_box(t, items, hdr, eqw=29211 - 850):
    """마지막 rect(글상자) 안의 문단을 바꾸고 높이를 맞춤"""
    i = t.rfind("<hp:rect "); dt = re.search(r"(<hp:drawText[^>]*><hp:subList[^>]*>)(.*?)(</hp:subList>)", t[i:], re.S)
    a, b = i + dt.start(2), i + dt.end(2); first = re.match(r"<hp:p [^>]*>", dt[2])[0]; run = re.search(r'<hp:run charPrIDRef="\d+">', dt[2])[0]
    pp = re.search(r'paraPrIDRef="(\d+)"', first)[1]; pr = re.search(r'<hh:paraPr id="%s".*?</hh:paraPr>' % pp, hdr, re.S)[0]
    ty, v = re.findall(r'lineSpacing type="(\w+)" value="(\d+)"', pr)[-1]; f = (lambda h: h * int(v) / 100) if ty == "PERCENT" else (lambda h: h + int(v))
    hs = [h for ps in items for h in line_heights(ps, eqw - 600)]; bh = int(sum(f(max(h, 1125)) for h in hs) + 567 + 100)
    t = t[:a] + "".join(first + run + rend(ps) + "</hp:run></hp:p>" for ps in items) + t[b:]; s = t[i:]
    old = int(re.search(r'<hp:curSz width="\d+" height="(\d+)"/>', s)[1])
    s = re.sub(r'(<hp:curSz width="\d+" height=")\d+', lambda m: m[1] + str(bh), s, count=1)
    s = re.sub(r'(<hp:rotationInfo angle="0" centerX="\d+" centerY=")\d+', lambda m: m[1] + str(bh // 2), s, count=1)
    s = re.sub(r'(<hc:scaMatrix e1="[\d.]+" e2="0" e3="0" e4="0" e5=")[\d.]+', lambda m: m[1] + "%.6f" % (bh / 8504), s, count=1)
    s = re.sub(r'(<hp:sz width="\d+" widthRelTo="\w+" height=")\d+', lambda m: m[1] + str(bh), s, count=1); t = t[:i] + s
    m = re.search(r'(<hp:tbl .*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height=")(\d+)', t, re.S); nh = int(m[2]) - old + bh
    return renum(t[:m.start(2)] + str(nh) + t[m.end(2):]), nh + 600


def port(t, h1, h2):
    """1단원 상자 문단 t의 서식 번호를 다른 단원 header에 맞춤. 같은 서식이 없으면 header에 더함 → (t, h2)"""
    ids = {}
    face = lambda h: {l: dict(re.findall(r'<hh:font id="(\d+)" face="([^"]*)"', b)) for l, b in re.findall(r'<hh:fontface lang="(\w+)"[^>]*>(.*?)</hh:fontface>', h, re.S)}
    F1, F2 = face(h1), face(h2)
    def same(tag, i):
        nonlocal h2
        if (tag, i) in ids: return ids[tag, i]
        e = re.search(r'<hh:%s id="%s".*?</hh:%s>' % (tag, i, tag), h1, re.S)[0]
        if tag != "borderFill": e = re.sub(r'borderFillIDRef="(\d+)"', lambda m: 'borderFillIDRef="%s"' % same("borderFill", m[1]), e)
        if tag == "charPr":                      # 글꼴 번호는 글꼴 이름으로 맞춤
            def fr(m):
                L = m[1].upper(); inv = {v: a for a, v in F2[L].items()}; n = F1[L][m[2]]
                if n not in inv: print("   글꼴 없음", L, n)
                return '%s="%s"' % (m[1], inv.get(n, m[2]))
            e = re.sub(r"<hh:fontRef [^>]*/>", lambda q: re.sub(r'(\w+)="(\d+)"', fr, q[0]), e)
        k = re.sub(r'^<hh:\w+ id="\d+"', "", e)
        for m in re.finditer(r'<hh:%s id="(\d+)".*?</hh:%s>' % (tag, tag), h2, re.S):
            if re.sub(r'^<hh:\w+ id="\d+"', "", m[0]) == k: ids[tag, i] = m[1]; return m[1]
        grp = {"borderFill": "borderFills", "charPr": "charProperties", "paraPr": "paraProperties"}[tag]
        g = re.search(r'<hh:%s itemCnt="(\d+)">(.*?)</hh:%s>' % (grp, grp), h2, re.S); new = str(max(int(v) for v in re.findall(r'<hh:%s id="(\d+)"' % tag, g[2])) + 1)
        h2 = h2[:g.start()] + '<hh:%s itemCnt="%d">%s%s</hh:%s>' % (grp, int(g[1]) + 1, g[2], re.sub(r'id="\d+"', 'id="%s"' % new, e, count=1), grp) + h2[g.end():]
        print("   서식 더함", tag, i, "→", new); ids[tag, i] = new; return new
    for a, tag in (("borderFillIDRef", "borderFill"), ("charPrIDRef", "charPr"), ("paraPrIDRef", "paraPr")):
        t = re.sub(r'%s="(\d+)"' % a, lambda m: '%s="%s"' % (a, same(tag, m[1])), t)
    return t, h2


# ---- 새 문항 → 문단들
def build(q, bins, lab, bogi, cond, hdr):
    c, sp, sc, ac, ec = ST[q["u"]]; stem = [parts(s, lab) for s in re.split(r"(?<!LEFT )(?<!RIGHT )\|", q["stem"])]; ans = parts(q["ans"]); sol = [parts(s) for s in q["sol"]]
    bx = [parts(s) for s in q.get("bogi", [])]; cx = [parts(s) for s in q.get("cond", [])]
    eq_sizes({p[1] for ps in stem + [ans] + sol + bx + cx for p in ps if isinstance(p, tuple) and p[0] == "EQ"})
    en = ('<hp:run charPrIDRef="%d"><hp:ctrl><hp:endNote number="0" suffixChar="46" instId="%d"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" '
          'linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0"><hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
          '<hp:run charPrIDRef="%d"><hp:ctrl><hp:autoNum num="0" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl>'
          '<hp:t> 정답 </hp:t>%s</hp:run></hp:p>%s</hp:subList></hp:endNote></hp:ctrl></hp:run>') % (ec, nid(), ac, rend(ans), "".join(P(sp, 22, sc, rend(s)) for s in sol))
    out = ['<hp:p id="2147483648" paraPrIDRef="22" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">%s<hp:run charPrIDRef="%d">%s</hp:run></hp:p>' % (en, c, rend(stem[0]))]
    out += [P(1, 0, c, rend(s)) for s in stem[1:]]; h = sum(sum(v + 600 for v in line_heights([p if not (isinstance(p, tuple) and p[0] == "LABEL") else ("L",) for p in ps], COLW, 1400 if k == 0 else 1000)) for k, ps in enumerate(stem))
    for items, tpl in ((cx, cond), (bx, bogi)):
        if items: t, k = set_box(tpl, items, hdr); out.append(t); h += k
    if q.get("fig"):
        from PIL import Image
        fn = "mi2t_%s.png" % q["fig"]; w = min(16500, FW[q["fig"]]); pw, ph = Image.open(os.path.join(FIG, fn)).size; k = "image9%02d" % (len(bins) + 1)
        bins[k] = fn; NEWBIN[k] = (open(os.path.join(FIG, fn), "rb").read(), "png"); ih = int(w * ph / pw); out.append(P(12, 0, c, pic_xml(k, w, ih) + "<hp:t/>")); h += ih + 600
    return out, h


def layout(hs, off, step):
    """문항 높이들을 단으로 나눔 → [(문항 수, 빈 줄)]"""
    ideal, mn, over = {1: (10, 6, 6.0), 2: (14, 9, 3.0), 3: (18, 12, 3.0)}[step]; n = len(hs); best = [(1e9, None)] * n + [(0, [])]
    for i in range(n - 1, -1, -1):
        o = off if i == 0 else 0
        for j in range(i + 1, min(n, i + 6) + 1):
            free = COLH * 0.97 - o - sum(hs[i:j]); b = int(free / (j - i) / BLH)
            if free < 0 or (b < mn and j - i > 1): break
            r = b / ideal; c = (3 * (1 - r) ** 2 if r < 1 else 0.25 * (r - 1) ** 2 + 0.05 * (r - 1)) + 0.45 + best[j][0]
            if c < best[i][0]: best[i] = (c, [(j - i, b)] + best[j][1])
    assert best[0][1] is not None, (hs, off); return best[0][1]


Z1 = zipfile.ZipFile(glob.glob(os.path.join(B, "1. *.hwpx"))[0]); X1 = Z1.read("Contents/section0.xml").decode(); HD1 = Z1.read("Contents/header.xml").decode()
P1 = [X1[a:b] for a, b in top(X1)]; COND1 = nolines(next(p for p in P1 if 'paraPrIDRef="16" styleIDRef="2"' in p[:100] and "(가) " in p and p.count("<hp:tbl ") == 1))
PIC_T = nolines(next(m[0] for p in P1 if "<hp:endNote" not in p and 'paraPrIDRef="12"' in p[:80] for m in re.finditer(r'<hp:pic\b.*?</hp:pic>', p, re.S) if 'treatAsChar="1"' in m[0]))
PIC_T = re.sub(r'binaryItemIDRef="\w+"', 'binaryItemIDRef="image8"', PIC_T)
REP = {}
for u in US:
    f = glob.glob(os.path.join(B, "%d. *.hwpx" % u))[0]; z = zipfile.ZipFile(f); x = z.read("Contents/section0.xml").decode(); hdr = z.read("Contents/header.xml").decode(); T = top(x)
    pre, post = x[:T[0][0]], x[T[-1][1]:]; ps = [x[a:b] for a, b in T]; assert pre + "".join(ps) + post == x; c = ST[u][0]
    BLK = P(1, 0, c, ""); print("==", u, os.path.basename(f))
    # 묶음: 개념·유형·STEP 3 시작 자리
    G = []; step = 1
    for k, p in enumerate(ps):
        g = text(p)
        if "<hp:endNote " in p: continue
        if "학습하기" in g and "STEP" in g: step = 2; stp = k; continue
        if "마무리 하기" in g and "STEP" in g: step = 3; G.append((k, 3, 0)); continue
        m = re.match(r"0(\d)", g)
        if m and re.search("개념묶음" if step == 1 else "유형묶음", g): G.append((stp if step == 2 and m[1] == "1" else k, step, int(m[1])))
    last = max(k for k, p in enumerate(ps) if "<hp:endNote " in p); e = last + 1
    while e < len(ps) and not (re.search(r"(^|\s)%d\. ?\S" % u, text(ps[e])) or re.match(r'<hp:p [^>]*pageBreak="1"', ps[e])): e += 1   # 마지막 문항의 그림·단서까지
    G = [(a, s, t, (G[i + 1][0] if i + 1 < len(G) else e)) for i, (a, s, t) in enumerate(G)]; print("   묶음", [(s, t) for _, s, t, _ in G])
    lab = bogi = None; bins = {}
    if u in (2, 7):
        w = next(k for k, p in enumerate(ps) if "<hp:endNote number=\"%d\"" % {2: 44, 7: 21}[u] in p); lab = re.search(r"<hp:rect .*?</hp:rect>", nolines(noen(ps[w])), re.S)[0]; bogi = nolines(brk(ps[w + 1]))
    cond, hdr2 = port(COND1, HD1, hdr) if any("cond" in q for q in QS if q["u"] == u) else (None, hdr)
    out = ps[:G[0][0]]; force = False; info = []; newids = set()
    for a, s, t, b in G:
        blk = ps[a:b]; en = [k for k, p in enumerate(blk) if "<hp:endNote " in p]; head, B_ = blk[:en[0]] if en else blk, [blk[i:j] for i, j in zip(en, en[1:] + [len(blk)])]
        num = [int(re.search(r'<hp:endNote number="(\d+)"', v[0])[1]) for v in B_]; add = [q for q in QS if q["u"] == u and q["step"] == s and (s == 3 or q["ty"] == t)]; rm = [n for n in num if n in DEL.get(u, [])]
        if force: head[0] = brk(head[0], "C" if s == 2 and t > 1 else "P")
        force = False
        if not add and not rm: out += head + [p for v in B_ for p in v]; continue
        # 지금 단 나눔
        col = []; prev = 0
        for v in B_:
            m = re.match(r'<hp:p [^>]*>', v[0])[0]; l = own_lines(v[0]); y = l[0][0] if l else None
            if not col or 'Break="1"' in m or (y is not None and y < prev): col.append([])
            col[-1].append(v); prev = y if y is not None else prev + 1
        ncol = [[int(re.search(r'<hp:endNote number="(\d+)"', v[0])[1]) for v in w] for w in col]
        i0 = min([i for i, w in enumerate(ncol) if set(w) & set(rm)] + ([len(ncol) - 1] if add else []))
        out += head + [p for w in col[:i0] for v in w for p in v]
        items = []
        for v in [v for w in col[i0:] for v in w]:
            n = int(re.search(r'<hp:endNote number="(\d+)"', v[0])[1])
            if n in rm: continue
            v = v[:]
            while blank(v[-1]): v.pop()
            items.append((v, height(v), n))
        for q in add: w, h = build(q, bins, lab, bogi, cond, hdr2); items.append((w, h, q["i"]))
        y0 = own_lines(B_[0][0]); off = y0[0][0] if i0 == 0 and y0 and 'Break="1"' not in re.match(r'<hp:p [^>]*>', B_[0][0])[0] else 0
        L = layout([h for _, h, _ in items], off, s); k = 0; sh = []
        for ci, (n, bl) in enumerate(L):
            for j in range(n):
                w = [nolines(p) for p in items[k][0]]; w[0] = brk(w[0], "C" if j == 0 and (ci or i0 or off == 0) else ""); out += w
                out += [BLK] * (bl if j < n - 1 else min(bl, 3)); k += 1
            sh.append("%s/빈%d" % ("·".join(str(i) for _, _, i in items[k - n:k]), bl))
        force = True; info.append("   STEP%d-%d 단%s 그대로 | %s" % (s, t, ncol[:i0], " | ".join(sh)))
    out += ps[e:]; print("\n".join(info)); y = pre + "".join(out) + post
    k = [0]
    def rn(m): k[0] += 1; return m[1] + str(k[0]) + m[3]
    y = re.sub(r'(<hp:endNote number=")(\d+)(")', rn, y); N = k[0]; k[0] = 0; y = re.sub(r'(<hp:autoNum num=")(\d+)(" numType="ENDNOTE")', rn, y); assert N == k[0] == WANT[u], (N, k[0], WANT[u])
    MD.parseString(y.encode()); MD.parseString(hdr2.encode()); hpf = z.read("Contents/content.hpf").decode()
    its = "".join('<opf:item id="%s" href="BinData/%s.png" media-type="image/png" isEmbeded="1"/>' % (i, i) for i in bins); hpf2 = hpf.replace("</opf:manifest>", its + "</opf:manifest>"); assert not bins or hpf != hpf2
    dst = os.path.join(OUT, os.path.basename(f))
    with zipfile.ZipFile(dst, "w") as w:
        for i in z.infolist():
            d = {"Contents/section0.xml": y, "Contents/header.xml": hdr2, "Contents/content.hpf": hpf2}.get(i.filename); d = z.read(i) if d is None else d.encode()
            m = zipfile.ZipInfo(i.filename, i.date_time); m.compress_type = i.compress_type; m.external_attr = i.external_attr; w.writestr(m, d)
        for i in bins: w.writestr("BinData/%s.png" % i, NEWBIN[i][0], zipfile.ZIP_DEFLATED)
    assert zipfile.ZipFile(dst).testzip() is None; print("   →", N, "문항", "그림", list(bins.values()))
print(LOG[:10])
