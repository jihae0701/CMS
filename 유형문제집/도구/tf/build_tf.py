# -*- coding: utf-8 -*-
"""TF 대수 실전 단원 → CLIMATH(M) 폼 한글 파일 (2026-12-24).
python3 도구/tf/build_tf.py <틀 M 단원.hwpx> <prep.py가 만든 글> <fixNN.py> <원본.hwpx(해설 그림용)> <출력.hwpx>

틀(CLIMATH(m) 대수 8단원)에서 줄칸 표·STEP 머리·개념 상자·유형 머리·조건/보기 상자·쪽 바탕을 그대로 쓰고 글·수식·그림만 새로 넣는다.
글 표시: '#N' 문항, '=' 가운데 줄 식, '&' 오른쪽 단서, '▶ ' 정답(뒤는 풀이), [[cond/bogi/grid …]] 상자·표, {fig 그림 너비 높이}
"""
import sys, os, re, io, json, zipfile, importlib.util, html as H
from xml.sax.saxutils import escape
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); TOOL = os.path.join(HERE, "..")
sys.path.insert(0, TOOL)
from eqmeasure import measure           # noqa: E402
sys.path.insert(0, HERE)
from sup_it import fix as sup_fix       # noqa: E402  {a_{n}}^{2} → {a_{n}}it^{2}

TPL, TXT, FX, SRC, OUT = sys.argv[1:6]
sp = importlib.util.spec_from_file_location("fx", FX); fx = importlib.util.module_from_spec(sp); sp.loader.exec_module(fx)
COLW, COLH, BLH = 29620, 85000, 1600

zt = zipfile.ZipFile(TPL); FILES = {i.filename: zt.read(i.filename) for i in zt.infolist()}; INFOS = zt.infolist()
X = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", FILES["Contents/section0.xml"].decode(), flags=re.S)
tops, d = [], 0
for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", X):
    if m.group(0)[1] != "/":
        if d == 0:
            s0 = m.start()
        d += 1
    else:
        d -= 1
        if d == 0:
            tops.append((s0, m.end()))
HEAD, TAIL = X[:tops[0][0]], X[tops[-1][1]:]
TP = [X[a:b] for a, b in tops]
txt = lambda p: re.sub(r"<[^>]+>", "", re.sub(r"<hp:equation\b.*?</hp:equation>|<hp:shapeComment>.*?</hp:shapeComment>|<hp:endNote\b.*?</hp:endNote>", "", p, flags=re.S))
find = lambda f: next(p for p in TP if f(p))
P0 = TP[0]
S1 = find(lambda p: "개념 익히기" in txt(p)); S2 = find(lambda p: "유형별 학습하기" in txt(p)); S3 = find(lambda p: "단원 마무리 하기" in txt(p))
CON = [p for p in TP if txt(p)[2:].startswith(("등차수열개념", "등차수열의 합개념", "등비수열개념", "등비수열의 합개념")) and "<hp:container" in p]
assert len(CON) == 4
TYP = find(lambda p: 'paraPrIDRef="13"' in p[:60] and "유형" in txt(p) and "<hp:container" in p)
COND = find(lambda p: "<hp:tbl " in p and p.count("<hp:tbl ") == 1 and txt(p).startswith("(가) ") and 'paraPrIDRef="12"' in p[:60])
BOGI = find(lambda p: "<hp:tbl " in p and txt(p).startswith("ㄱ. ") and 'binaryItemIDRef="image4"' in p)
LABEL = next(m.group(0) for m in re.finditer(r'<hp:rect id="\d+"(?:(?!</hp:rect>).)*</hp:rect>', X, re.S) if txt(m.group(0)).replace(" ", "") == "보기")
PIC = next(m.group(0) for m in re.finditer(r"<hp:pic\b.*?</hp:pic>", X, re.S) if 'image2"' in m.group(0))
LASTT, LASTP = TP[-2], TP[-1]; LASTB = TP[-3]
HMARK = re.search(r"<hp:run charPrIDRef=\"11\"><hp:t>\uf076 </hp:t></hp:run>", X).group(0)

_n = [max(int(v) for v in re.findall(r'\b(?:id|instid|instId)="(\d+)"', X) if int(v) < 2147483648) + 5000]


def nid():
    _n[0] += 1
    return _n[0]


def renum(s):
    s = re.sub(r'(<hp:(?:tbl|pic|rect|container|equation|ellipse|line|polygon|curve|arc) id=")([1-9]\d*)"', lambda m: m.group(1) + str(nid()) + '"', s)
    return re.sub(r'instid="\d+"', lambda m: 'instid="%d"' % nid(), s)


# ------------------------------------------------------------ 수식
CACHE = os.path.join(TOOL, "eqcache.json"); EQ = json.load(open(CACHE))


def sizes(scripts):
    todo = sorted({s for s in scripts if s not in EQ})
    if not todo:
        return
    res, _ = measure(todo)
    bad = []
    for sc, r in zip(todo, res):
        if r[3]:
            bad.append(sc); r = [0.55 * len(sc) * 8, 18, 14, None]
        w, h, asc = r[:3]
        Hh = int(max(1125, 57.14 * h + 303)) if h > 20.5 else 1538 if "sqrt" in sc else 1350 if "_" in sc else 1313 if "^" in sc else 1125
        EQ[sc] = (int(68.8 * w + 61), Hh, int(max(50, min(90, 111.7 * (asc / h) - 2.6))) if h else 85)
    if bad:
        print("수식 크기 어림:", bad)
    json.dump({k: v for k, v in EQ.items() if k not in bad}, open(CACHE, "w"), ensure_ascii=False)


def eq_xml(sc):
    W, Hh, BL = EQ[sc]
    return ('<hp:equation id="%d" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" '
            'lock="0" dropcapstyle="None" version="Equation Version 60" baseLine="%d" textColor="#000000" baseUnit="1100" '
            'lineMode="CHAR" font="HancomEQN"><hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
            '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
            'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
            '<hp:outMargin left="56" right="56" top="0" bottom="0"/><hp:shapeComment>수식입니다.</hp:shapeComment>'
            '<hp:script>%s</hp:script></hp:equation>') % (nid(), BL, W, Hh, escape(sc))


# ------------------------------------------------------------ 글 → 조각 → XML·높이
def parts(s):
    """'글 $수식$ 글⏎글 [보기]' → [('t',글)|('e',식)|('br',)|('label',)]"""
    out = []
    for i, a in enumerate(s.split("$")):
        if i % 2:
            out.append(("e", sup_fix(a.strip())))
        else:
            for j, b in enumerate(re.split(r"(⏎|\[보기\])", a)):
                if b == "⏎":
                    out.append(("br",))
                elif b == "[보기]":
                    out.append(("label",))
                elif b:
                    out.append(("t", b))
    return out


def inline(s, label=True):
    o = []
    for p in parts(s):
        o.append(eq_xml(p[1]) if p[0] == "e" else "<hp:t><hp:lineBreak/></hp:t>" if p[0] == "br" else renum(LABEL) if p[0] == "label" else "<hp:t>%s</hp:t>" % escape(p[1]))
    r = "".join(o).replace("</hp:t><hp:t>", "")
    return r + ("" if r.endswith("</hp:t>") else "<hp:t/>")


def _cw(c):
    if c == " ":
        return 475
    if c in ".,()[]:;'\"":
        return 330
    return 520 if c.isascii() else 950


def lines(s, width, first=0):
    ws, cw, ch = [], 0, 1000
    for p in parts(s):
        if p[0] == "e":
            cw += EQ[p[1]][0] + 112; ch = max(ch, EQ[p[1]][1])
        elif p[0] == "br":
            ws += [(cw, ch), ("BR", 0)]; cw, ch = 0, 1000
        elif p[0] == "label":
            cw += 3000; ch = max(ch, 1300)
        else:
            for c in p[1]:
                if c == " ":
                    ws.append((cw, ch)); cw, ch = 0, 1000
                else:
                    cw += _cw(c)
    ws.append((cw, ch))
    hs, x, h = [], first, 1000
    for w, wh in ws:
        if w == "BR":
            hs.append(h); x, h = 0, 1000; continue
        if x and x + 475 + w > width:
            hs.append(h); x, h = w, wh
        else:
            x += w + (475 if x else 0); h = max(h, wh)
    return hs + [h]


ph = lambda s, width=COLW, first=0: sum(h + 600 for h in lines(s, width, first))


def P(pp, st, cp, inner, page=0, col=0):
    return ('<hp:p id="2147483648" paraPrIDRef="%s" styleIDRef="%s" pageBreak="%d" columnBreak="%d" merged="0"><hp:run charPrIDRef="%s">%s</hp:run></hp:p>') % (pp, st, page, col, cp, inner)


BL = P(29, 2, 17, "")


# ------------------------------------------------------------ 그림
NEW = {}                 # 이름 → (데이터, 확장자)
zs = zipfile.ZipFile(SRC)
FIGW = {k: v for f in sorted(os.listdir(os.path.join(TOOL, "그림"))) if re.fullmatch(r"tf\d+_widths\.json", f) for k, v in json.load(open(os.path.join(TOOL, "그림", f))).items()}


def pic(ref, w, h, stem):
    if stem or ref.startswith("tf"):      # 해설 그림이라도 새로 그린 것은 tf…
        ref, _, ww = ref.partition(":"); fn = fx.FIG.get(ref, ref) + ".png"; data = open(os.path.join(TOOL, "그림", fn), "rb").read(); w = int(ww or FIGW[fn])
        im = Image.open(io.BytesIO(data)); h = int(w * im.size[1] / im.size[0]); key = fn
    else:                # 해설 그림은 원본 그대로(bmp는 같은 화소의 png로)
        path = next(n for n in zs.namelist() if re.match(r"BinData/%s\." % ref, n)); im = Image.open(io.BytesIO(zs.read(path)))
        b = io.BytesIO(); im.convert("RGB").save(b, "PNG", optimize=True); data = b.getvalue(); key = "s" + ref
    if key not in NEW:
        NEW[key] = ("image%d" % (101 + len(NEW)), data)
    name = NEW[key][0]
    ow, oh = im.size[0] * 75, im.size[1] * 75
    s = PIC.replace('binaryItemIDRef="image2"', 'binaryItemIDRef="%s"' % name)
    for a, b in ((r'<hp:orgSz [^>]*/>', '<hp:orgSz width="%d" height="%d"/>' % (ow, oh)), (r'<hp:curSz [^>]*/>', '<hp:curSz width="%d" height="%d"/>' % (w, h)),
                 (r'centerX="\d+" centerY="\d+"', 'centerX="%d" centerY="%d"' % (w // 2, h // 2)),
                 (r'<hc:scaMatrix [^>]*/>', '<hc:scaMatrix e1="%.6f" e2="0" e3="0" e4="0" e5="%.6f" e6="0"/>' % (w / ow, h / oh)),
                 (r'<hp:imgRect>.*?</hp:imgRect>', '<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="%d" y="0"/><hc:pt2 x="%d" y="%d"/><hc:pt3 x="0" y="%d"/></hp:imgRect>' % (ow, ow, oh, oh)),
                 (r'<hp:imgClip [^>]*/>', '<hp:imgClip left="0" right="%d" top="0" bottom="%d"/>' % (ow, oh)),
                 (r'<hp:imgDim [^>]*/>', '<hp:imgDim dimwidth="%d" dimheight="%d"/>' % (ow, oh)),
                 (r'<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="\d+"', '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d"' % (w, h)),
                 (r"<hp:shapeComment>.*?</hp:shapeComment>", "<hp:shapeComment>그림입니다.</hp:shapeComment>")):
        s, c = re.subn(a, b, s, count=1, flags=re.S); assert c == 1, a
    return renum(s) + "<hp:t/>", h


def figs(l):
    """{figs ① tf6_q07_1 ② tf6_q07_2[:너비]}: 한 줄에 그림 여러 개(그래프 선지, 개념 그림)"""
    x, mh = "", 0
    for k in l.strip("{}").split()[1:]:
        if k.startswith("tf"):
            a, ih = pic(k, 0, 0, True); x += a; mh = max(mh, ih)
        else:
            x += "<hp:t>%s%s </hp:t>" % ("  " if x else "", k)
    return x, mh


# ------------------------------------------------------------ 상자
def inner_rect(t, start, paras, new_h, old_sz):
    """start부터 처음 나오는 rect의 글 문단과 높이를 바꾼다"""
    i = t.index("<hp:rect ", start)
    dt = re.compile(r"(<hp:drawText[^>]*><hp:subList[^>]*>)(.*?)(</hp:subList>)", re.S).search(t, i)
    old = int(re.compile(r'<hp:curSz width="\d+" height="(\d+)"').search(t, i).group(1))
    g = t[i:dt.start(2)]
    g = re.sub(r'(<hp:curSz width="\d+" height=")\d+', lambda m: m.group(1) + str(new_h), g, count=1)
    g = re.sub(r'(centerX="\d+" centerY=")\d+', lambda m: m.group(1) + str(new_h // 2), g, count=1)
    g = re.sub(r'(<hc:scaMatrix e1="[\d.]+" e2="0" e3="0" e4="0" e5=")[\d.]+', lambda m: m.group(1) + "%.6f" % (new_h / 8504), g, count=1)
    z = re.sub(r'(<hp:sz width="\d+" widthRelTo="COLUMN" height=")\d+', lambda m: m.group(1) + str(new_h), t[dt.end(2):], count=1)
    return t[:i] + g + paras + z, old


def box(kind, ls):
    t = COND if kind == "cond" else BOGI
    hs = [h for l in ls for h in lines(l, 29187 - 850 - 200)]
    paras = "".join(P(29, 2, 14, inline(l)) for l in ls)
    bh = sum(max(h, 1125) for h in hs) + 600 * len(hs) + 567 + 200
    t, old = inner_rect(t, 0, paras, bh, None)
    ot = int(re.search(r'<hp:tbl .*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="(\d+)"', t, re.S).group(1)); nt = ot - old + bh
    t = re.sub(r'(<hp:tbl .*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height=")\d+', lambda m: m.group(1) + str(nt), t, count=1, flags=re.S)
    return renum(t), nt + 600


def grid(nc, cells, cw, rh, cp):
    rows = [cells[i:i + nc] for i in range(0, len(cells), nc)]; trs, tot = [], 0
    for ri, r in enumerate(rows):
        r_h = max([rh] + [ph(c, cw[i] - 300) for i, c in enumerate(r)]); tot += r_h
        trs.append("<hp:tr>%s</hp:tr>" % "".join(
            '<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="4"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" '
            'linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">%s</hp:subList><hp:cellAddr colAddr="%d" rowAddr="%d"/><hp:cellSpan colSpan="1" rowSpan="1"/>'
            '<hp:cellSz width="%d" height="%d"/><hp:cellMargin left="141" right="141" top="141" bottom="141"/></hp:tc>' % (P(5, 0, cp, inline(c) if c else ""), ci, ri, cw[ci], r_h) for ci, c in enumerate(r)))
    return ('<hp:tbl id="%d" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="0" rowCnt="%d" colCnt="%d" cellSpacing="0" '
            'borderFillIDRef="4" noAdjust="0"><hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" '
            'holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="0" right="0" top="0" bottom="0"/>'
            '<hp:inMargin left="141" right="141" top="141" bottom="141"/>%s</hp:tbl><hp:t/>' % (nid(), len(rows), nc, sum(cw), tot, "".join(trs))), tot


# ------------------------------------------------------------ 글 읽기
items = {}
for m in re.finditer(r"^#(\d+)\n(.*?)(?=^#\d+\n|\Z)", open(TXT, encoding="utf-8").read() + "\n", re.S | re.M):
    a, b = re.split(r"^▶ ", m.group(2), maxsplit=1, flags=re.M)
    items[int(m.group(1))] = (a.strip("\n").split("\n"), b.strip("\n").split("\n"))
allsc = set()
for src in [open(TXT, encoding="utf-8").read()] + [c[1] for c in fx.CONCEPT]:
    for l in src.split("\n"):
        assert l.count("$") % 2 == 0, l
        allsc |= {sup_fix(a.strip()) for a in l.split("$")[1::2]}
sizes(allsc)


def body(ls, sol):
    """줄들 → [(종류, xml 만들기 재료)] : 상자·그림·표를 묶는다"""
    out, i = [], 0
    while i < len(ls):
        l = ls[i]
        if l.startswith("[["):
            j = ls.index("]]", i); k = l[2:].split(); out.append((k[0], ls[i + 1:j], k[1:])); i = j + 1; continue
        f = re.match(r"\{fig (\w+) (\d+) (\d+)\}", l)
        if l.startswith("{figs "):
            out.append(("figs", l))
        elif f:
            out.append(("fig", f.group(1), int(f.group(2)), int(f.group(3))))
        elif l.startswith("&"):
            out.append(("dan", l[1:]))
        else:
            out.append(("p", l))
        i += 1
    return out


def endnote(no, ls):
    ans, rest = ls[0], ls[1:]
    ps = ['<hp:p id="2147483648" paraPrIDRef="2" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="30"><hp:ctrl><hp:autoNum num="%d" numType="ENDNOTE">'
          '<hp:autoNumFormat type="DIGIT" userChar="" prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl>%s</hp:run></hp:p>' % (no, ("<hp:t> \U000f00bc </hp:t>" + inline(ans)).replace("</hp:t><hp:t>", ""))]
    for b in body(rest, True):
        if b[0] == "p":
            ps.append(P(2, 0, 30, inline(b[1].lstrip("="), False)))
        elif b[0] == "fig":
            ps.append(P(5, 0, 30, pic(b[1], b[2], b[3], False)[0]))
        elif b[0] == "grid":
            n = int(b[2][0]); cw = [4200] * 3 if n == 3 and all(len(c) < 8 for c in b[1]) else [5000, 9000, 11500]
            ps.append(P(5, 0, 30, grid(n, b[1], cw, 1900, 30)[0]))
        else:
            raise SystemExit("풀이 상자 %d" % no)
    return ('<hp:ctrl><hp:endNote number="%d" suffixChar="46" instId="%d"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" '
            'textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">%s</hp:subList></hp:endNote></hp:ctrl>') % (no, nid(), "".join(ps))


def problem(no):
    stem, sol = items[no]; xs, h = [], 0
    bs = body(stem, False)
    # 첫 문단: 이어지는 글·가운데 식을 한 문단에(줄바꿈)
    i, cur = 0, ""
    groups = []
    for b in bs:
        if b[0] == "p" and groups and groups[-1][0] == "p":
            t = b[1]; groups[-1][1] += "⏎" + ("     " + t[1:] if t.startswith("=") else t)
        elif b[0] == "p":
            groups.append(["p", ("     " + b[1][1:]) if b[1].startswith("=") else b[1]])
        else:
            groups.append(list(b))
    assert groups[0][0] == "p"
    for k, b in enumerate(groups):
        if k == 0:
            xs.append('<hp:p id="0" paraPrIDRef="37" styleIDRef="2" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="54">%s</hp:run><hp:run charPrIDRef="17">%s</hp:run></hp:p>' % (endnote(no, sol), inline(b[1])))
            h += ph(b[1], COLW - 100, 1700) + 400
        elif b[0] == "p":
            xs.append(P(29, 2, 17, inline(b[1]))); h += ph(b[1])
        elif b[0] == "dan":
            xs.append(P(39, 2, 17, inline(b[1]))); h += ph(b[1])
        elif b[0] == "fig":
            x, ih = pic(b[1], b[2], b[3], True); xs.append(P(3, 2, 17, x)); h += ih + 600
        elif b[0] == "figs":
            x, ih = figs(b[1]); xs.append(P(29, 2, 17, x)); h += ih + 600
        elif b[0] == "grid":
            x, ih = grid(int(b[2][0]), ["" if c == "-" else c for c in b[1]], [COLW - int(b[2][1]) * (int(b[2][0]) - 1)] + [int(b[2][1])] * (int(b[2][0]) - 1) if len(b[2]) > 1 else [4200 if int(b[2][0]) < 6 else 3300] * int(b[2][0]), 2800 if int(b[2][0]) < 6 else 2000, 17); xs.append(P(3, 2, 17, x)); h += ih + 600
        else:
            x, ih = box(b[0], b[1]); xs.append(x); h += ih
    return xs, h


# ------------------------------------------------------------ 배치
def brk(p, page=0, col=0):
    return re.sub(r'pageBreak="\d" columnBreak="\d"', 'pageBreak="%d" columnBreak="%d"' % (page, col), p, count=1)


REPORT = []


MINGAP = 10          # 문항마다 남길 풀이 줄(사용자 2단원: 11~23줄)


def split(ps, lead, most, full=False):
    """한 단 most문항까지, 앞 단부터 적게(사용자 2단원: 7·8 | 9·10·11). 풀이 자리가 모자라면 단을 늘림. full: 앞 단부터 채움(STEP 3)"""
    for nc in range(-(-len(ps) // most), len(ps) + 1):
        a, b = divmod(len(ps), nc); cols, i = [], 0
        for k in range(nc):
            m = a + (k < b if full else k >= nc - b); cols.append(ps[i:i + m]); i += m
        if all(COLH - (0 if k else lead) - sum(q[2] for q in c) >= len(c) * MINGAP * BLH for k, c in enumerate(cols)):
            return cols
    raise AssertionError(ps[0][0])


def columns(nos, lead, title):
    """lead: 첫 단에 이미 쓴 높이. 유형은 한 단에 3문항까지, STEP 3은 2문항. fx.COLS가 있으면 {첫 문항: [단별 문항 수]} 그대로"""
    ps = [(n,) + problem(n) for n in nos]; man = getattr(fx, "COLS", {}).get(nos[0])
    if man:
        assert sum(man) == len(ps); it = iter(ps); cols = [[next(it) for _ in range(m)] for m in man]
    else:
        cols = split(ps, lead, 2, True) if title == "STEP 3" else split(ps, lead, 3)
    out = []
    for ci, c in enumerate(cols):
        top = lead if ci == 0 else 0
        free = COLH - top - sum(q[2] for q in c)
        assert free > 0, c[0][0]
        for k, (n, xs, h) in enumerate(c):
            xs = list(xs)
            if ci and k == 0:
                xs[0] = brk(xs[0], 0, 1)
            out += xs
            if k < len(c) - 1:
                out += [BL] * max(3, int(free / len(c) / BLH))
            else:
                out += [BL] * 3
        REPORT.append("%s %s 남는 줄 %d" % (title, [q[0] for q in c], free // BLH))
    return out


def concept(t, no, title, src):
    ls = src.strip("\n").split("\n"); ps, h = [], 0
    for k, l in enumerate(ls):
        ctl = '<hp:run charPrIDRef="11"><hp:ctrl><hp:colPr id="" type="NEWSPAPER" layout="LEFT" colCount="1" sameSz="1" sameGap="0"/></hp:ctrl></hp:run>' if k == 0 else ""
        base = '<hp:p id="2147483648" paraPrIDRef="%s" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">' % ("18" if not l or l[0] in "*" else "33" if l[0] in "⑴⑵⑶⑷⑸⑹" else "2")
        if not l:
            ps.append(base + '<hp:run charPrIDRef="11"/></hp:p>'); h += 1600; continue
        if l.startswith("{figs "):
            x, ih = figs(l); ps.append(base + '<hp:run charPrIDRef="11">%s</hp:run></hp:p>' % x); h += ih + 600; continue
        if l[0] == "*":
            ps.append(base + ctl + HMARK + '<hp:run charPrIDRef="12">%s</hp:run></hp:p>' % inline(l[1:]))
        else:
            ps.append(base + ctl + '<hp:run charPrIDRef="11">%s</hp:run></hp:p>' % inline(l))
        h += ph(l, 29170 - 2834 - 300)
    bh = int(h * 1.02) + 1984 + 1134 + 600
    a = t.index("<hp:container ")
    t = re.sub(r"(<hp:t>)0\d(</hp:t>)", r"\g<1>%02d\2" % no, t, count=1)
    i = [m.start() for m in re.finditer(r"<hp:rect ", t)][-1]            # 안쪽 글 상자
    assert "NEWSPAPER" in t[i:]
    seg, old = inner_rect(t[i:], 0, "".join(ps), bh, None)
    old = "<hp:t>%s</hp:t>" % ("등차수열", "등차수열의 합", "등비수열", "등비수열의 합")[no - 1]; assert t[:i].count(old) == 1, old
    t = t[:i].replace(old, "<hp:t>%s</hp:t>" % title) + seg
    # 바깥 상자 높이
    oh = int(re.search(r'<hp:curSz width="\d+" height="(\d+)"', t).group(1)); nh = bh + 2617 + 600
    t = re.sub(r'(<hp:curSz width="\d+" height=")\d+', lambda m: m.group(1) + str(nh), t, count=1)
    t = re.sub(r'(centerX="\d+" centerY=")\d+', lambda m: m.group(1) + str(nh // 2), t, count=1)
    t = re.sub(r'(<hc:scaMatrix e1="[\d.]+" e2="0" e3="0" e4="0" e5=")[\d.]+', lambda m: m.group(1) + "%.6f" % (nh / 8504), t, count=1)
    j = [m.start() for m in re.finditer(r'<hp:sz width="\d+" widthRelTo="COLUMN" height="\d+"', t)][-1]
    t = t[:j] + re.sub(r'height="\d+"', 'height="%d"' % nh, t[j:], count=1)
    REPORT.append("개념 %02d %s 높이 %d" % (no, title, nh)); assert nh < COLH - 4000, nh
    return re.sub(r'paraPrIDRef="\d+" styleIDRef="\d+"', 'paraPrIDRef="7" styleIDRef="6"', t, count=1)


# 앞부분(2026-12-24에 정하신 구성): 맨 앞 줄칸 6쪽 없이 STEP 1부터 시작하고, 개념 두 상자(한 쪽)마다 뒤에 줄칸 한 쪽(두 단)
NOTE = re.findall(r"<hp:tbl .*?</hp:tbl>", P0, re.S)[:2]
assert len(NOTE) == 2 and all(t.count("<hp:tbl ") == 1 and 'rowCnt="28"' in t[:900] for t in NOTE)
SEC = re.search(r"<hp:secPr .*?</hp:secPr>", P0, re.S).group(0); COLP = re.search(r"<hp:ctrl><hp:colPr .*?</hp:ctrl>", P0[P0.index("</hp:secPr>"):], re.S).group(0)
S1 = re.sub(r'paraPrIDRef="\d+" styleIDRef="\d+"', 'paraPrIDRef="7" styleIDRef="6"', brk(S1), count=1)
body_x = [re.sub(r"(<hp:run [^>]*>)", lambda m: '<hp:run charPrIDRef="21">' + SEC + COLP + "</hp:run>" + m.group(1), S1, count=1)]
for k, (title, src) in enumerate(fx.CONCEPT):
    c = concept(CON[k], k + 1, title, src)
    if k:
        c = renum(c)
    if k % 2:
        assert c.endswith("</hp:p>"); c = c[:-7] + '<hp:run charPrIDRef="17">%s<hp:t/></hp:run></hp:p>' % "".join(renum(t) for t in NOTE)
    body_x.append(brk(c, 1 if k and k % 2 == 0 else 0, k % 2))
body_x.append(brk(S2, 1, 0))
for k, (title, a, b) in enumerate(fx.TYPES):
    t = renum(TYP).replace("<hp:t>01</hp:t>", "<hp:t>%02d</hp:t>" % (k + 1), 1)
    old = re.search(r'charPrIDRef="8"><hp:t>(.*?)</hp:t>', t).group(1); t = t.replace("<hp:t>%s</hp:t>" % old, "<hp:t>%s</hp:t>" % title, 1)
    body_x.append(brk(t, 0, 1 if k else 0))
    body_x += columns(range(a, b + 1), 7500 if k == 0 else 3400, "유형 %02d" % (k + 1))
body_x.append(brk(S3, 1, 0)); body_x += columns(range(fx.STEP3[0], fx.STEP3[1] + 1), 4800, "STEP 3")
body_x += [brk(LASTB, 1, 0), re.sub(r"<hp:t>[^<]*수열[^<]*</hp:t>", "<hp:t>%s</hp:t>" % fx.TITLE, LASTT, count=1), LASTP]
NX = HEAD + "".join(body_x) + TAIL

# ------------------------------------------------------------ 묶기
used = set(re.findall(r'binaryItemIDRef="(\w+)"', NX + "".join(FILES[n].decode() for n in FILES if n.startswith("Contents/masterpage")) + FILES["Contents/header.xml"].decode()))
hpf = FILES["Contents/content.hpf"].decode()
for n in list(FILES):
    b = re.match(r"BinData/(\w+)\.", n)
    if b and b.group(1) not in used:
        del FILES[n]; hpf = re.sub(r'<opf:item id="%s" [^>]*/>' % b.group(1), "", hpf)
for name, data in NEW.values():
    FILES["BinData/%s.png" % name] = data
    hpf = hpf.replace('<opf:item id="section0"', '<opf:item id="%s" href="BinData/%s.png" media-type="image/png" isEmbeded="1"/><opf:item id="section0"' % (name, name))
hpf = re.sub(r'(<opf:title>).*?(</opf:title>)', r"\g<1>%s\2" % fx.TITLE, hpf)
HT = "<hp:t>8.<hp:fwSpace/>등차수열과<hp:fwSpace/>등비수열</hp:t>"; no = "<hp:t>%s</hp:t>" % fx.TITLE.replace(" ", "<hp:fwSpace/>")   # 쪽 바탕: 틀의 단원 번호·이름 → 이 단원, ⓜ 뺌, 홀수 쪽은 '대수실전'(1단원에서 정하신 대로)
for k, reps in (("Contents/masterpage0.xml", [(HT, no), ("<hp:t>ⓜ</hp:t>", "<hp:t></hp:t>")]),
                ("Contents/masterpage1.xml", [(HT, no), ("<hp:t>대수</hp:t>", "<hp:t>대수실전</hp:t>")])):
    t = FILES[k].decode()
    for old, new in reps:
        assert t.count(old) == 1, (k, old); t = t.replace(old, new)
    FILES[k] = t.encode()
FILES["Contents/content.hpf"] = hpf.encode(); FILES["Contents/section0.xml"] = NX.encode()
FILES["Preview/PrvText.txt"] = (fx.TITLE + "\r\n").encode("utf-8")
with zipfile.ZipFile(OUT, "w") as z:
    for i in INFOS:
        if i.filename in FILES:
            z.writestr(i.filename, FILES[i.filename], compress_type=zipfile.ZIP_STORED if i.filename in ("mimetype", "version.xml") or i.filename.endswith((".png", ".jpg")) else zipfile.ZIP_DEFLATED)
    for name, data in NEW.values():
        z.writestr("BinData/%s.png" % name, data, compress_type=zipfile.ZIP_STORED)
print("\n".join(REPORT)); print("문항", len(items), "그림", len(NEW), "수식", NX.count("<hp:equation "))
