#!/usr/bin/env python3
"""문제지 + 해설지(B4) → 한 권(재단 210×285, 도련 3mm, 재단선).
python3 mock_book.py <문제지.pdf> <해설지.pdf> <나올.pdf> <우리 책 PDF(쪽 번호 숫자 모양)> [책 이름] [아는체 제목 PDF]
· 가운데 큰 CLIMATH 로고(그림 3조각)를 맨 뒤에 '곱하기'로 다시 그림 → 흰 바탕 그림에 가려 잘리던 곳이 없어짐. 로고가 없던 쪽에도 넣음
· 해설이 오른쪽(홀수) 쪽에서 시작하도록 필요하면 틀만 있는 짝수 쪽을 끼움. 쪽 번호는 이어서 매기고 윤곽선으로 그림(원고의 Helvetica-Bold는 PDF에 들어 있지 않음)
· 바닥글은 원고 것을 빼고 CLIMATH(m)과 똑같이 다시 그림(foot_common.place): 짝수 쪽 왼쪽에 '대수', 가운데 세로 선은 바닥 선까지 늘임
· 문제 첫머리의 1pt짜리 회색 점(한글 표시 그림)을 지움
· [아는체 제목 PDF](원고 1·2쪽을 아는체가 있는 컴퓨터에서 저장한 것)를 주면 1쪽 큰 제목과 쪽마다 위 제목을 그 PDF 의 글자 윤곽선으로 바꿈(받은 문제지·해설지 PDF 는 바탕체로 바뀌어 있었음)"""
import os, re, sys
import pypdf, pymupdf
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject, NumberObject
from foot_common import f, place, setup
Q, A, OUT, REF = sys.argv[1:5]; HD = (sys.argv[6:7] or [None])[0]; BOOK = (sys.argv[5:6] or ["대수 모의고사 2027겨울특강"])[0]
MM = 72 / 25.4; OFF, BL, TW, TH = 15 * MM, 3 * MM, 210 * MM, 285 * MM; MW, MH = TW + 2 * OFF, TH + 2 * OFF
K = 728.504 / 595.22; ENDS = ((56.4, 670.3), (62.3, 676.2)); MID = 364.2                                  # 바닥 선 좌우 끝(짝수·홀수 쪽)·가운데 선(B4 원고)
FT = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/Pretendard-Bold.otf")); GS, CM = FT.getGlyphSet(), FT.getBestCmap(); EM = FT["head"].unitsPerEm


def text(x, y, s, t):
    o = "q 0 0 0 1 k\n"; k = s / EM
    for c in t:
        g = GS[CM[ord(c)]]; p = RecordingPen(); g.draw(p)
        for op, a in p.value: o += "h\n" if op == "closePath" else " ".join(f(v) for q in a for v in (x + q[0] * k, y + q[1] * k)) + {"moveTo": " m\n", "lineTo": " l\n", "curveTo": " c\n"}[op]
        x += g.width * k
    return o + "f Q\n"


def marks():
    o = "q .25 w 1 1 1 1 K\n"; L = 8 * MM
    for x in (OFF, OFF + TW):
        for a, b in ((OFF + TH + BL, L), (OFF - BL, -L)): o += "%s %s m %s %s l S\n" % tuple(map(f, (x, a, x, a + b)))
    for y in (OFF, OFF + TH):
        for a, b in ((OFF - BL, -L), (OFF + TW + BL, L)): o += "%s %s m %s %s l S\n" % tuple(map(f, (a, y, a + b, y)))
    return o + "Q\n"


setup(REF); w = pypdf.PdfWriter(); w.append(Q, import_outline=False); nq = len(w.pages)
names = [p.get_text() for p in pymupdf.open(Q)]
if nq % 2:                                                                          # 해설을 홀수 쪽에서 시작 → 원고의 빈 틀(짝수) 쪽을 한 번 더
    blank = [i for i, t in enumerate(names) if i % 2 and len(t.split()) < 12]; assert len(blank) == 1, blank
    w.append(Q, pages=(blank[0], blank[0] + 1), import_outline=False)
na = len(w.pages); w.append(A, import_outline=False); N = len(w.pages)
WM = {}; wm = dots = 0; seen = set()


def clean(ref):
    """폼 안의 큰 로고(폭 1766px)와 1pt 점 그림을 그리는 명령을 뺌"""
    global wm, dots
    o = ref.get_object()
    if id(o) in seen: return
    seen.add(id(o)); X = o.get("/Resources", {}).get_object().get("/XObject", {}).get_object(); c = c0 = o.get_data().decode("latin1")
    for k, v in X.items():
        g = v.get_object()
        if g["/Subtype"] == "/Form": clean(v); continue
        if g["/Width"] == 1766 or (g["/Width"] <= 20 and g["/Height"] <= 9):
            def cut(m):
                global wm, dots
                a, d = float(m[1]), float(m[2])
                if g["/Width"] == 1766 and abs(a - 565.12) < .01: WM.setdefault(round(-d, 2), X.raw_get(k)); wm += 1
                elif g["/Width"] < 1766 and a < 2.6 and -d < 1.7: dots += 1
                else: return m[0]
                return m[0][:-len(m[3])]
            c = re.sub(r"(\S+) \S+ \S+ (-\S+) \S+ \S+ cm\s(%s Do)(?=\s)" % re.escape(k), cut, c)
    if c != c0: o._data = c.encode("latin1"); [o.pop(k, None) for k in ("/Filter", "/DecodeParms")]


for pg in w.pages:
    for v in list(pg["/Resources"]["/XObject"].values()): clean(v)
assert sorted(WM) == [17.28, 23.04, 74.88], WM
mul = w._add_object(DictionaryObject({NameObject("/Type"): NameObject("/ExtGState"), NameObject("/BM"): NameObject("/Multiply")}))
LOGO = "q /GMul gs\n" + "".join("q 423.84 0 0 %s 152.4 %s cm /WM%d Do Q\n" % (f(h * .75), f(1031.811 - y), i) for i, (h, y) in enumerate(((17.28, 482.64), (74.88, 543.12), (23.04, 564.72)))) + "Q\n"


def form(pg, bbox):
    k = [k for k, v in pg["/Resources"]["/XObject"].items() if [round(float(q), 1) for q in v.get("/BBox", [])] == bbox]; assert len(k) == 1, k
    return k[0]


def windows(pg, c, bbox, W, more=""):
    """폼 하나를 창(x0, y0, x1, y1, 옮길 dx, dy)으로 나눠 그림(좌표는 원고 위에서부터 잰 pt, dy>0 이면 위로)"""
    k = form(pg, bbox); H = 1031.76
    o = "".join("q 1 0 0 1 %s %s cm %s %s %s %s re W n %s Do Q\n" % (tuple(map(f, (dx, dy, x0, H - y1, x1 - x0, y1 - y0))) + (k,)) for x0, y0, x1, y1, dx, dy in W)
    n = c.replace("q %s Do Q" % k, o + more); assert n != c
    return n


def fix3(pg, c):
    """3쪽 6번: 5번보다 한 줄(18.96pt) 내려가 있던 것을 올림(번호와 내용)"""
    for b in ([366, 681.4, 691, 939.8], [379.5, 869.3, 398.7, 883.4]):
        k = form(pg, b); n = c.replace("q %s Do Q" % k, "q 1 0 0 1 0 18.96 cm %s Do Q" % k); assert n != c; c = n
    return c


def fix40(pg, c):
    """40쪽 76번: 누런 스캔 그림(383.76~669.24, 232.44~396.72) 자리만 비우고 새로 그린 그림(도구/그림/draw_mock.py)을 넣음"""
    from PIL import Image
    im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "그림", "mock_076.png")).convert("L")
    x = DecodedStreamObject(); x.set_data(im.tobytes()); x = x.flate_encode()
    for a, b in (("/Type", NameObject("/XObject")), ("/Subtype", NameObject("/Image")), ("/Width", NumberObject(im.width)), ("/Height", NumberObject(im.height)), ("/ColorSpace", NameObject("/DeviceGray")), ("/BitsPerComponent", NumberObject(8))): x[NameObject(a)] = b
    R = pg["/Resources"]; X = DictionaryObject(R["/XObject"].get_object()); X[NameObject("/P76")] = w._add_object(x); R[NameObject("/XObject")] = X
    h = 162.; b = h * im.width / im.height; print("76번 그림", round(b, 1), h)
    return windows(pg, c, [366, 568.4, 691, 939.8], ((366, 92, 691, 231.6, 0, 0), (366, 397.6, 691, 463.4, 0, 0)), "q %s 0 0 %s %s %s cm /P76 Do Q\n" % tuple(map(f, (b, h, 526.5 - b / 2, 1031.76 - 395.6))))


def fix67(pg, c):
    """67쪽 127번: 보기 ③의 값이 다음 줄로 내려간 것 → ③ 옆으로 옮기고 ④⑤ 줄을 한 줄(34.92pt) 올림"""
    return windows(pg, c, [366, 701.4, 691, 939.8], ((366, 92, 691, 263.6, 0, 0), (376, 263.6, 414, 298.5, 170.6, 34.92), (366, 298.5, 691, 330.3, 0, 34.92)))


FIX = {3: fix3, 40: fix40, 67: fix67}


def heads(path):
    """아는체 제목 PDF → 1쪽 제목·쪽마다 위 제목의 윤곽선(원고 좌표). 글자마다 (유니코드, x, PDF 그리기 명령)"""
    out = []
    for p in pymupdf.open(path).pages(0, 2):
        v = p.get_svg_image(text_as_path=True); D = dict(re.findall(r'<path id="(font_\d+_\d+)" d="([^"]*)"', v)); L = []
        for t, k, m in re.findall(r'<use data-text="([^"]*)" xlink:href="#(\w+)" transform="matrix\(([^)]*)\)"', v):
            a, b, c, d, x, y = map(float, m.split(",")); u = chr(int(t[3:-1], 16)) if t.startswith("&#x") else t
            if not (y < 135 and -d > 17 and 200 < x < 540) or not D.get(k): continue
            o = ""; X = Y = 0.
            for op, nums in re.findall(r"([A-Za-z])([^A-Za-z]*)", D[k]):
                q = [float(z) for z in re.findall(r"-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?", nums)]; n = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "Z": 0}[op]
                if op == "Z": o += "h\n"; continue
                for i in range(0, len(q), n):
                    g = q[i:i + n]; g = [g[0], Y] if op == "H" else [X, g[0]] if op == "V" else g; X, Y = g[-2:]
                    o += " ".join(f(z) for j in range(0, len(g), 2) for z in (x + a * g[j], 1031.76 - y - d * g[j + 1])) + {"M": " m\n", "C": " c\n"}.get(op, " l\n")
            L.append((u, x, o))
        out.append(L)
    t = ["".join(u for u, *_ in L) for L in out]; assert t == ["2027고2대수수능모의고사기출심화특강수학영역", "대수모의고사기출특강"], t
    return ["q 0 g\n%sf Q\n" % "".join(o for *_, o in L) for L in out]


def head(pg, c, n):
    """제목 자리만 비우고(짝홀 오려내기) 아는체 제목을 얹음. 홀수 쪽 제목은 짝수 쪽보다 12.72pt 왼쪽(원고 그대로)"""
    big = n == 1; k = form(pg, [0.0, 870.8 if big else 939.8, 728.5, 1031.8]); y0, y1 = (45, 138) if big else (48, 79.5)
    q = "q %s Do Q" % k; assert c.count(q) == 1, n
    return c.replace(q, "q 0 800 728.52 231.76 re %s %s %s %s re W* n %s Do Q\nq 1 0 0 1 %s 0 cm\n%sQ" % (180 if big else 215, f(1031.76 - y1), 370 if big else 340, f(y1 - y0), k, f(0 if big or n % 2 == 0 else -12.72), HEAD[0 if big else 1]))


HEAD = heads(HD) if HD else None
def vline(pdf, i):
    """원고 쪽의 가운데 세로 선이 아래까지 있는가(그림으로 확인)"""
    p = pdf[i].get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=pymupdf.Rect(361, 925, 368, 939), colorspace=pymupdf.csGRAY, alpha=False); a = p.samples; w_ = p.stride
    return all(min(a[y * w_:(y + 1) * w_]) < 200 for y in range(p.height))


_q, _a = pymupdf.open(Q), pymupdf.open(A); VL = {i + 1 for i in range(len(_q)) if vline(_q, i)} | {na + 1 + i for i in range(len(_a)) if vline(_a, i)}
if na > nq and blank[0] + 1 in VL: VL.add(na)
print("세로 선 없는 쪽", sorted(set(range(1, N + 1)) - VL))
box = lambda *v: ArrayObject([FloatObject(round(q, 4)) for q in v]); M = marks()
for i, pg in enumerate(w.pages):
    n = i + 1; c = pg.get_contents().get_data().decode("latin1"); c, m = re.subn(r"q\nBT\n1 0 0 1 \S+ 36\.76001 Tm\n/hebo 11\.8 Tf \[<[0-9a-f]+>\]TJ\nET\nQ", "", c); assert m == 1, n
    if n in FIX: c = FIX[n](pg, c)
    if HEAD: c = head(pg, c, n)
    q = "q %s Do Q" % form(pg, [0.0, 0.0, 728.5, 69.8]); assert c.count(q) == 1, n; c = c.replace(q, "")      # 원고 바닥글
    R = DictionaryObject(pg["/Resources"].get_object()); X = DictionaryObject(R["/XObject"].get_object()); E = DictionaryObject(R.get("/ExtGState", DictionaryObject()).get_object()); F = DictionaryObject(R.get("/Font", DictionaryObject()).get_object())
    F.pop("/hebo", None); E[NameObject("/GMul")] = mul
    for j, h in enumerate((17.28, 74.88, 23.04)): X[NameObject("/WM%d" % j)] = WM[h]
    for k, v in (("/XObject", X), ("/ExtGState", E), ("/Font", F)): R[NameObject(k)] = v
    pg[NameObject("/Resources")] = R; pw, ph = float(pg.mediabox.width), float(pg.mediabox.height); k = TH / ph; assert abs(ph - 1031.811) < .1, ph
    X0 = OFF + (TW - pw * k) / 2; Lx, Rx = ENDS[n % 2]; mid = X0 + MID * k; base = OFF + (35.91 if n % 2 else 35.49)
    ft = place(n, X0 + Lx * k, X0 + Rx * k, mid, OFF, "대수") + ("q 0 0 0 RG %s w %s %s m %s %s l S Q\n" % (f(.36 * k), f(mid), f(OFF + 92 * k), f(mid), f(base)) if n in VL else "")
    s = "q %s %s %s %s re W n\nq %s 0 0 %s %s %s cm\nq\n" % (tuple(map(f, (OFF - BL, OFF - BL, TW + 2 * BL, TH + 2 * BL))) + tuple(map(f, (k, k, OFF + (TW - pw * k) / 2, OFF)))) + c + "\nQ\n" + LOGO + "Q\n" + ft + "Q\n" + M
    s += text(OFF + 12 * MM, 5 * MM, 6, "%s  |  %d/%d  |  재단 210x285mm, 도련 3mm" % (BOOK, n, N))
    st = DecodedStreamObject(); st.set_data(s.encode("latin1")); pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
    pg[NameObject("/MediaBox")] = pg[NameObject("/CropBox")] = box(0, 0, MW, MH); pg.pop("/ArtBox", None)
    pg[NameObject("/TrimBox")] = box(OFF, OFF, OFF + TW, OFF + TH); pg[NameObject("/BleedBox")] = box(OFF - BL, OFF - BL, OFF + TW + BL, OFF + TH + BL)
for i, t in enumerate(names):
    m = re.search(r"제(\d+)회 \(([\d~]+)번\)", t)
    if len(re.findall(r"제\d+회 \(", t)) > 2: w.add_outline_item("빠른 정답", i); break
    if m: w.add_outline_item("제%s회 (%s번)" % m.groups(), i)
w.add_outline_item("해설", na)
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True); w.write(OUT)
print("저장", OUT, N, "쪽", os.path.getsize(OUT), "해설 시작", na + 1, "로고 지움", wm, "점 지움", dots)
