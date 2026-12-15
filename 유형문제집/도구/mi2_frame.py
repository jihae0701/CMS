# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 단원 틀 만들기 — 1단원 완성본의 짜임(STEP 1 개념 상자 / STEP 2 유형 / STEP 3)을 본으로,
단원 모듈(도구/mi2/uNN.py)의 개념·유형으로 새 단원 hwpx를 만든다. 문제 자리는 비워 둔다.

사용: python3 도구/mi2_frame.py <1단원.hwpx> <단원모듈.py> <출력.hwpx>

단원 모듈:
  UNIT = (2, "급수")
  CONCEPTS = [("개념 제목", ["줄", ...]), ...]   # 제목·줄에 $수식$ (한글 수식 스크립트)
  TYPES = ["유형 제목", ...]
줄 앞 표지: "[tip] "(1등급 tip), "[예] ", "[참고] " → 1단원의 표지 그림. 줄 안 "\t" → 탭.
그림 줄: "[그림] a.png b.png" → 도구/그림/의 PNG를 가운데 문단에 나란히(폭은 도구/그림/<접두>_widths.json, HWPUNIT).
"""
import sys, os, re, json, zipfile, importlib.util
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SRC, UNITFILE, OUT = sys.argv[1:4]
spec = importlib.util.spec_from_file_location("unit", UNITFILE)
U = importlib.util.module_from_spec(spec)
spec.loader.exec_module(U)
UNO, UNAME = U.UNIT

zf = zipfile.ZipFile(SRC)
FILES = {i.filename: zf.read(i.filename) for i in zf.infolist()}
INFOS = zf.infolist()
X = FILES["Contents/section0.xml"].decode()


def tops_of(x):
    tops, depth = [], 0
    for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", x):
        if m.group(0).startswith("<hp:p "):
            if depth == 0:
                start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                tops.append((start, m.end()))
    return tops


T = tops_of(X)
TP = [X[a:b] for a, b in T]
nolines = lambda s: re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", s, flags=re.S)


def find(pred, what):
    for i, p in enumerate(TP):
        if pred(p):
            return i
    raise SystemExit("1단원에서 찾지 못함: " + what)


txt = lambda p: re.sub(r"<[^>]+>", "", re.sub(r"<hp:equation\b.*?</hp:equation>", "$", p, flags=re.S))
i_step1 = 0
i_con = find(lambda p: 'paraPrIDRef="25" styleIDRef="6"' in p[:200] and "<hp:t>01</hp:t>" in p, "개념 01")
i_step2 = find(lambda p: "유형별 학습하기" in txt(p) and "STEP 2" in txt(p), "STEP 2")
i_type = i_step2 + 1
assert "유형" in txt(TP[i_type]) and "<hp:t>01</hp:t>" in TP[i_type]
i_step3 = find(lambda p: "단원 마무리 하기" in txt(p), "STEP 3")
i_end = find(lambda p: 'paraPrIDRef="23" styleIDRef="6"' in p[:200] and "1. 수열의 극한" in txt(p), "끝 제목")
AFTER_END = [nolines(p) for p in TP[i_end + 1:]]
SEC_HEAD = X[:T[0][0]]
SEC_TAIL = X[T[-1][1]:]
BLANK = nolines(TP[4])                       # 빈 문단(문단 24)
assert txt(BLANK).strip() == ""

# 표지 그림(1단원 개념 상자 안 그림 문단에서): image2 1등급 tip, image5 예, image6 참고
MARK = {}
for b, k in (("image2", "tip"), ("image5", "예"), ("image6", "참고")):
    m = re.search(r'<hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="%s".*?</hp:pic>' % b, X, re.S)
    MARK[k] = m.group(0)

# 그림 틀(1단원 문제 그림 image8)
PIC_T = re.search(r'<hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="image8".*?</hp:pic>', X, re.S).group(0)
FIGDIR = os.path.join(HERE, "그림")
NEWBIN = []          # (이름, png 바이트)


def fig_xml(fname):
    from PIL import Image
    import io
    data = open(os.path.join(FIGDIR, fname), "rb").read()
    wj = os.path.join(FIGDIR, fname.split("_")[0] + "_widths.json")
    W = json.load(open(wj)).get(fname, 10000) if os.path.exists(wj) else 10000
    pw, ph = Image.open(io.BytesIO(data)).size
    w, h = W, int(W * ph / pw)
    name = "mi2fig%d" % (len(NEWBIN) + 1)
    NEWBIN.append((name, data))
    ow, oh = pw * 75, ph * 75
    t = PIC_T.replace('binaryItemIDRef="image8"', 'binaryItemIDRef="%s"' % name)
    t = re.sub(r'<hp:orgSz width="\d+" height="\d+"/>', '<hp:orgSz width="%d" height="%d"/>' % (ow, oh), t)
    t = re.sub(r'<hp:curSz width="\d+" height="\d+"/>', '<hp:curSz width="%d" height="%d"/>' % (w, h), t)
    t = re.sub(r'centerX="\d+" centerY="\d+"', 'centerX="%d" centerY="%d"' % (w // 2, h // 2), t)
    t = re.sub(r'<hc:scaMatrix e1="[\d.]+" e2="0" e3="0" e4="0" e5="[\d.]+" e6="0"/>',
               '<hc:scaMatrix e1="%.6f" e2="0" e3="0" e4="0" e5="%.6f" e6="0"/>' % (w / ow, h / oh), t)
    t = re.sub(r'<hp:imgRect>.*?</hp:imgRect>', '<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="%d" y="0"/><hc:pt2 x="%d" y="%d"/><hc:pt3 x="0" y="%d"/></hp:imgRect>' % (ow, ow, oh, oh), t, flags=re.S)
    t = re.sub(r'<hp:imgClip [^>]*/>', '<hp:imgClip left="0" right="%d" top="0" bottom="%d"/>' % (ow, oh), t)
    t = re.sub(r'<hp:imgDim [^>]*/>', '<hp:imgDim dimwidth="%d" dimheight="%d"/>' % (ow, oh), t)
    t = re.sub(r'<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="\d+"', '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d"' % (w, h), t)
    t = re.sub(r"<hp:shapeComment>.*?</hp:shapeComment>", "<hp:shapeComment>그림입니다.</hp:shapeComment>", t, flags=re.S)
    return t, h


# ---------------------------------------------------------------- id
_nid = [max(int(v) for v in re.findall(r'\b(?:id|instid)="(\d+)"', X)) + 5000]


def nid():
    _nid[0] += 1
    return _nid[0]


def renum(s):
    s = re.sub(r'(<hp:(?:tbl|pic|rect|container|equation|ellipse|line|polygon|curve|arc) id=")\d+', lambda m: m.group(1) + str(nid()), s)
    return re.sub(r'instid="\d+"', lambda m: 'instid="%d"' % nid(), s)


# ---------------------------------------------------------------- 수식
from eqmeasure import measure  # noqa: E402

CACHE = os.path.join(HERE, "eqcache.json")
EQ = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def eq_sizes(scripts):
    todo = sorted(s for s in scripts if s not in EQ)
    if not todo:
        return
    res, latex = measure(todo)
    for sc, r, lx in zip(todo, res, latex):
        if r[3]:
            print("수식 측정 근사:", sc, lx, r[3][:100])
            r = [0.62 * len(sc) * 10, 18, 14, None]
        w, h, asc = r[0], r[1], r[2]
        W = int(68.8 * w + 61)
        if h > 20.5:
            H = int(max(1125, 57.14 * h + 303))
        elif "sqrt" in sc or "root" in sc:
            H = 1538
        elif "_" in sc:
            H = 1350
        elif "^" in sc:
            H = 1313
        else:
            H = 1125
        BL = int(max(50, min(90, 111.7 * (asc / h) - 2.6))) if h else 85
        EQ[sc] = (W, H, BL)
    json.dump(EQ, open(CACHE, "w"), ensure_ascii=False)


def eq_xml(sc):
    W, H, BL = EQ[sc]
    return ('<hp:equation id="%d" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" '
            'lock="0" dropcapstyle="None" version="Equation Version 60" baseLine="%d" textColor="#000000" baseUnit="1100" '
            'lineMode="CHAR" font="HancomEQN"><hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
            '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
            'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
            '<hp:outMargin left="56" right="56" top="0" bottom="0"/><hp:shapeComment>수식입니다.</hp:shapeComment>'
            '<hp:script>%s</hp:script></hp:equation>') % (nid(), BL, W, H, escape(sc))


TAB = '<hp:tab width="4000" leader="0" type="1"/>'


def inline(text):
    out = []
    for i, part in enumerate(re.split(r"\$(.+?)\$", text, flags=re.S)):
        if i % 2:
            out.append(eq_xml(part.strip()))
        elif part:
            out.append("<hp:t>%s</hp:t>" % escape(part).replace("\t", TAB))
    return "".join(out) or "<hp:t/>"


# ---------------------------------------------------------------- 높이 어림 (1단원 상자로 맞춤)
LINE_W = 26336          # 상자 안 글 너비
HANG = 1648             # 문단 34 내어쓰기


def _cw(ch):
    if ch == " ":
        return 475
    if "가" <= ch <= "힣" or "ㄱ" <= ch <= "ㆎ" or ch in "①②③④⑤⑴⑵⑶⑷⑸ⅰⅱⅲ➡⇨":
        return 950
    if ch in ".,()[]:;'\"":
        return 330
    return 520


def line_heights(line, lead=0):
    """한 문단의 줄별 높이 목록"""
    words, cw, ch = [], 0, 1000
    for i, part in enumerate(re.split(r"\$(.+?)\$", line, flags=re.S)):
        if i % 2:
            W, H, _ = EQ[part.strip()]
            cw += W + 112
            ch = max(ch, H)
            continue
        for c in part:
            if c in " \t":
                if cw:
                    words.append((cw, ch))
                cw, ch = (0, 1000)
                if c == "\t":
                    words.append((4000, 1000))
            else:
                cw += _cw(c)
    if cw:
        words.append((cw, ch))
    hs, x, h, limit = [], lead, 1000, LINE_W
    for w, wh in words:
        add = w if x == 0 else 475 + w
        if x and x + add > limit:
            hs.append(h)
            x, h, limit = HANG + w, wh, LINE_W
        else:
            x += add
            h = max(h, wh)
    hs.append(h)
    return hs


# ---------------------------------------------------------------- 개념 블록
CON = nolines(TP[i_con])
ib = CON.index('lineShape color="#AEC174" width="198"')
ib_rect = CON.rindex("<hp:rect ", 0, ib)
sl_a = CON.index(">", CON.index("<hp:subList", ib)) + 1
sl_b = CON.index("</hp:subList>", sl_a)
FIRST_P = re.match(r'<hp:p [^>]*>.*?</hp:p>', CON[sl_a:sl_b], re.S).group(0)   # 맨 앞 빈 줄(높이 600)
assert "<hp:t" not in FIRST_P
P34 = '<hp:p id="2147483648" paraPrIDRef="34" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="16">%s</hp:run></hp:p>'


P12 = '<hp:p id="2147483648" paraPrIDRef="12" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="16">%s</hp:run></hp:p>'


def fig_para(line):
    xs, hs = [], []
    for fn in line.split()[1:]:
        x, h = fig_xml(fn)
        xs.append(renum(x)); hs.append(h)
    return P12 % ("<hp:t>    </hp:t>".join(xs) + "<hp:t/>"), max(hs)


def con_para(line):
    m = re.match(r"\[(tip|예|참고)\] ?", line)
    body = line[m.end():] if m else line
    pre = renum(MARK[m.group(1)]) + ("<hp:t> </hp:t>" if body else "") if m else ""
    return P34 % (pre + (inline(body) if body else "<hp:t/>")), m


def concept_block(no, title, lines, page_break):
    paras, hs = [FIRST_P], []
    for ln in lines:
        if ln.startswith("[그림] "):
            p, fh = fig_para(ln)
            paras.append(p)
            hs.append(fh + 400)
            continue
        p, m = con_para(ln)
        paras.append(p)
        lead = (4281 + 475) if m else 0
        h = line_heights(ln[m.end():] if m else ln, lead)
        if m:
            h[0] = max(h[0], 1221)
        hs += h
    inner_h = 960 + sum(hs) + 600 * (len(hs) - 1) + 2268
    outer_h = inner_h + 1600
    s = CON[:sl_a] + "".join(paras) + CON[sl_b:]
    # 번호·제목
    s = s.replace("<hp:t>01</hp:t>", "<hp:t>%s</hp:t>" % no, 1)
    s = s.replace("<hp:t>수열의 수렴과 발산</hp:t>", inline(title), 1)
    # 높이: 바깥 상자(첫 rect) / 안 상자
    s = re.sub(r'<hp:curSz width="29620" height="\d+"/>', '<hp:curSz width="29620" height="%d"/>' % outer_h, s, count=1)
    k = s.index('lineShape color="#AEC174" width="198"')
    r0 = s.rindex("<hp:rect ", 0, k)
    s = s[:r0] + re.sub(r'<hp:curSz width="29170" height="\d+"/>', '<hp:curSz width="29170" height="%d"/>' % inner_h, s[r0:], count=1)
    s = re.sub(r'(<hp:sz width="9848" widthRelTo="COLUMN" height=")\d+', lambda m: m.group(1) + str(inner_h), s, count=1)
    s = re.sub(r'(<hp:sz width="10000" widthRelTo="PARA" height=")\d+', lambda m: m.group(1) + str(outer_h), s, count=1)
    s = re.sub(r'pageBreak="\d"', 'pageBreak="%d"' % page_break, s, count=1)
    return renum(s)


TYP = nolines(TP[i_type])
TYP_TITLE = re.search(r"<hp:t>수열의 극한에 대한 기본 성질</hp:t>", TYP).group(0)


def type_block(no, title):
    s = TYP.replace("<hp:t>01</hp:t>", "<hp:t>%s</hp:t>" % no, 1).replace(TYP_TITLE, inline(title), 1)
    return renum(s)


# ---------------------------------------------------------------- 조립
scripts = set()
for t, lines in U.CONCEPTS:
    for s_ in [t] + list(lines):
        scripts |= {m.strip() for m in re.findall(r"\$(.+?)\$", s_, re.S)}
for t in U.TYPES:
    scripts |= {m.strip() for m in re.findall(r"\$(.+?)\$", t, re.S)}
eq_sizes(scripts)

body = [nolines(TP[i_step1])]
for k, (t, lines) in enumerate(U.CONCEPTS):
    body.append(concept_block("%02d" % (k + 1), t, lines, 0 if k == 0 else 1))
    body += [BLANK] * 3
body.append(renum(nolines(TP[i_step2])))
for k, t in enumerate(U.TYPES):
    body.append(type_block("%02d" % (k + 1), t))
    body += [BLANK] * 3
body.append(renum(nolines(TP[i_step3])))
body += [BLANK] * 3
body.append(renum(nolines(TP[i_end]).replace("<hp:t>1. 수열의 극한</hp:t>", "<hp:t>%d. %s</hp:t>" % (UNO, escape(UNAME)))))
body += AFTER_END
sec = SEC_HEAD + "".join(body) + SEC_TAIL

# 바탕쪽 단원명
mp0 = FILES["Contents/masterpage0.xml"].decode().replace("<hp:t>수열의 극한</hp:t>", "<hp:t>%s</hp:t>" % escape(UNAME))
mp0 = mp0.replace("<hp:t>ⓒ</hp:t>", "<hp:t>%s</hp:t>" % getattr(U, "BRAND", "ⓒ"))
mp1 = FILES["Contents/masterpage1.xml"].decode().replace("<hp:t>1. 수열의 극한</hp:t>", "<hp:t>%d. %s</hp:t>" % (UNO, escape(UNAME)))
assert UNAME in mp0 and UNAME in mp1
FILES["Contents/masterpage0.xml"] = mp0.encode()
FILES["Contents/masterpage1.xml"] = mp1.encode()
FILES["Contents/section0.xml"] = sec.encode()

# 쓰지 않는 그림 빼기
used = set(re.findall(r'binaryItemIDRef="(\w+)"', sec + mp0 + mp1))
drop = [n for n in FILES if n.startswith("BinData/") and n.split("/")[1].split(".")[0] not in used]
hpf = FILES["Contents/content.hpf"].decode()
for n in drop:
    bid = n.split("/")[1].split(".")[0]
    hpf = re.sub(r'<opf:item id="%s" [^>]*/>' % bid, "", hpf)
    del FILES[n]
for name, data in NEWBIN:
    FILES["BinData/%s.png" % name] = data
    hpf = hpf.replace("</opf:manifest>", '<opf:item id="%s" href="BinData/%s.png" media-type="image/png" isEmbeded="1"/></opf:manifest>' % (name, name))
FILES["Contents/content.hpf"] = hpf.encode()

zo = zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED)
for it in INFOS:
    if it.filename in FILES:
        zo.writestr(it, FILES[it.filename], compress_type=zipfile.ZIP_STORED if it.filename == "mimetype" else zipfile.ZIP_DEFLATED)
names = {i.filename for i in INFOS}
for name, _ in NEWBIN:
    fn = "BinData/%s.png" % name
    if fn not in names:
        zo.writestr(fn, FILES[fn], compress_type=zipfile.ZIP_STORED)
zo.close()
print("%s: 개념 %d · 유형 %d, 수식 %d, 그림 뺌 %d" % (OUT, len(U.CONCEPTS), len(U.TYPES), sec.count("<hp:equation "), len(drop)))
