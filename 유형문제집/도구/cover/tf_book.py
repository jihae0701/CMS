#!/usr/bin/env python3
"""대수실전(방학특강) 합본: 차례 + 간지 + 단원 1~10 + 빠른 정답 → 재단 210×285, 도련 3mm, 재단선이 있는 인쇄용 PDF.
python3 tf_book.py <단원 PDF 폴더(1.pdf … 10.pdf, q.pdf)> <간지 바탕 폴더(간지.pdf, 차례.pdf)> <우리 책 PDF> <나올 PDF>
간지 바탕은 special_front.py … 대수실전_간지 대수실전_차례 → special_print.py 로 만든다(확정 앞표지와 같은 바탕·타원; 간지는 로고·고리 없음).
짝수 쪽 = 간지, 홀수 쪽 = 단원 시작. 차례와 간지에는 쪽 번호를 찍지 않는다."""
import os, sys
import pypdf
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject
import foot_common, tf_patch
from foot_common import f
IN, DV, REF, OUT = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__)); MM = 72 / 25.4
BOOK = "대수실전 2027겨울특강"
UNIT = ["등차수열과 등비수열", "수열의 합", "수학적 귀납법", "지수", "로그", "지수함수와 로그함수", "지수·로그 방정식과 부등식", "삼각함수", "삼각함수의 그래프", "삼각형과 삼각함수"]
TWO = {7: ("지수·로그", "방정식과 부등식")}
OFF = 15 * MM; TW, TH = 210 * MM, 285 * MM; MW, MH = TW + 2 * OFF, TH + 2 * OFF; BL = 3 * MM
INK = "1 .9 .28 .5 k"                    # 짙은 남색 글자(표지의 책 이름 색)
NAVY = ".91 .79 0 .37 k"                # 표지 바탕색
FT = {n: TTFont(os.path.join(HERE, "fonts/Pretendard-%s.otf" % n)) for n in ("Black", "Bold", "Medium")}


def width(t, s, font="Black", ls=0):
    a = FT[font]; g, c = a.getGlyphSet(), a.getBestCmap(); return sum(g[c[ord(x)]].width for x in t) * s / a["head"].unitsPerEm + ls * s * (len(t) - 1)


def text(x, y, s, t, col="0 0 0 1 k", font="Bold", anchor="l", ls=0):
    """글자를 윤곽선으로. 단위 pt, 아래가 0"""
    a = FT[font]; g, c = a.getGlyphSet(), a.getBestCmap(); k = s / a["head"].unitsPerEm
    if anchor != "l": x -= width(t, s, font, ls) * (1 if anchor == "r" else .5)
    o = "q %s\n" % col
    for ch in t:
        q = g[c[ord(ch)]]; p = RecordingPen(); q.draw(p)
        for op, v in p.value:
            if op == "closePath": o += "h\n"; continue
            o += " ".join(f(z) for r in v for z in (x + r[0] * k, y + r[1] * k)) + {"moveTo": " m\n", "lineTo": " l\n", "curveTo": " c\n"}[op]
        x += q.width * k + ls * s
    return o + "f Q\n"


def marks():
    o = "q .25 w 1 1 1 1 K\n"
    for x in (OFF, OFF + TW):
        for a, b in ((OFF + TH + BL, OFF + TH + BL + 8 * MM), (OFF - BL, OFF - BL - 8 * MM)): o += "%s %s m %s %s l S\n" % tuple(map(f, (x, a, x, b)))
    for y in (OFF, OFF + TH):
        for a, b in ((OFF - BL, OFF - BL - 8 * MM), (OFF + TW + BL, OFF + TW + BL + 8 * MM)): o += "%s %s m %s %s l S\n" % tuple(map(f, (a, y, b, y)))
    return o + "Q\n"


X = lambda mm: OFF + mm * MM
Y = lambda mm: OFF + TH - mm * MM                    # 재단선 위 끝에서 잰 mm


def divider(no, lines):
    """번호는 크게, 단원 이름은 타원의 밝은 띠 위에 오른쪽 맞춤"""
    s, top = 14.5 * MM, 176 if len(lines) == 1 else 176 - 18.5
    if no: o = text(X(192), Y(top - 21), 32 * MM, "%02d" % no, INK, "Black", "r", -.03)
    else: o = ""
    for i, l in enumerate(lines): o += text(X(192), Y(top + 18.5 * i), s, l, INK, "Black", "r", -.03)
    return o


PANEL = (18, 90, 174, 168, 6)            # 차례 판: 왼쪽, 위, 폭, 높이, 모서리(mm)
TINT = float(os.environ.get("TINT", .2))  # 판 아래로 비치는 그림의 진하기(0 = 흰 판)


def panel():
    x, y, a, b, r = PANEL; x0, x1, y0, y1, r = X(x), X(x + a), Y(y + b), Y(y), r * MM; c = r * .4477
    P = "%s %s m %s %s l %s %s %s %s %s %s c %s %s l %s %s %s %s %s %s c %s %s l %s %s %s %s %s %s c %s %s l %s %s %s %s %s %s c h\n"
    return P % tuple(map(f, (x0 + r, y0, x1 - r, y0, x1 - c, y0, x1, y0 + c, x1, y0 + r, x1, y1 - r, x1, y1 - c, x1 - c, y1, x1 - r, y1, x0 + r, y1, x0 + c, y1, x0, y1 - c, x0, y1 - r, x0, y0 + r, x0, y0 + c, x0 + c, y0, x0 + r, y0)))


def contents(start, last):
    """차례: 쪽 전체가 표지 바탕, 목록 자리에는 같은 그림을 옅게(잉크 TINT배) 깐 둥근 판. 투명 효과를 쓰지 않아 인쇄에 안전함"""
    o = "q %sW n 1 0 0 1 %s %s cm /Lt Do Q\n" % (panel(), f(OFF - BL), f(OFF - BL)) + text(X(18), Y(66), 17 * MM, "차례", "0 0 0 0 k", "Black", ls=-.02)
    y, dy = 103.4, 14.6
    for i, (t, p) in enumerate(list(zip(UNIT, start)) + [("빠른 정답", last)]):
        if i < 10: o += text(X(27), Y(y), 7.2 * MM, "%02d" % (i + 1), NAVY, "Black")
        o += text(X(43), Y(y), 5.4 * MM, t, INK, "Bold", ls=-.01) + text(X(183), Y(y), 5.4 * MM, str(p), NAVY, "Black", "r")
        if i < 10: o += "q .5 w .45 .35 0 .15 K %s %s m %s %s l S Q\n" % tuple(map(f, (X(27), Y(y + 4.9), X(183), Y(y + 4.9))))
        y += dy
    return o


w = pypdf.PdfWriter(); M = marks(); foot_common.setup(REF)
R = {str(u): pypdf.PdfReader(os.path.join(IN, "%s.pdf" % u)) for u in list(range(1, 11)) + ["q"]}
box = lambda *v: ArrayObject([FloatObject(round(q, 4)) for q in v])
BLEED = "q %s %s %s %s re W n\n" % tuple(map(f, (OFF - BL, OFF - BL, TW + 2 * BL, TH + 2 * BL)))


def form(pdf, tint=None):
    p = pypdf.PdfReader(pdf).pages[0]; st = DecodedStreamObject(); c = p.get_contents().get_data()
    if tint is not None:                                            # 바탕색과 그러데이션만 남기고 잉크를 tint배로
        c = c[:c.index(b"Q\n", c.index(b"/Sh0 sh")) + 2] + b"Q\n"; a = c.split(b"\n"); k = next(i for i, l in enumerate(a) if l.endswith(b" k"))
        a[k] = b" ".join(b"%.4f" % (float(v) * tint) for v in a[k].split()[:4]) + b" k"; c = b"\n".join(a)
        p["/Resources"]["/Shading"]["/Sh0"]["/Function"].get_object()[NameObject("/Decode")] = box(*[0, tint] * 4)
    st.set_data(c)
    st.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"), NameObject("/BBox"): box(*map(float, p.mediabox)), NameObject("/Resources"): p["/Resources"].clone(w)})
    return w._add_object(st.flate_encode())


BASE = {k: form(os.path.join(DV, k + ".pdf")) for k in ("간지", "차례")}; LIGHT = form(os.path.join(DV, "차례.pdf"), TINT)
plan = [("차례", None)]; start = []
for u in list(range(1, 11)) + ["q"]:
    plan.append(("간지", u)); assert len(plan) % 2 == 0, u          # 간지는 왼쪽(짝수) 쪽
    start.append(len(plan) + 1); plan += [(str(u), i) for i in range(len(R[str(u)].pages))]
N = len(plan); log = []
for n, (k, a) in enumerate(plan, 1):
    if k in BASE:
        pg = w.add_blank_page(MW, MH); pg[NameObject("/Resources")] = DictionaryObject({NameObject("/XObject"): DictionaryObject({NameObject("/Bg"): BASE[k], **({NameObject("/Lt"): LIGHT} if k == "차례" else {})})})
        s = BLEED + "q 1 0 0 1 %s %s cm /Bg Do Q\n" % (f(OFF - BL), f(OFF - BL))
        s += (contents(start[:10], start[10]) if k == "차례" else divider(0, ("빠른 정답",)) if a == "q" else divider(a, TWO.get(a, (UNIT[a - 1],)))) + "Q\n" + M
    else:
        pg = w.add_page(R[k].pages[a]); c, msg = tf_patch.fix(k, a + 1, pg.get_contents().get_data())
        if msg: log.append((n, k, a + 1, msg))
        x0, y0, x1, y1 = map(float, pg.mediabox); assert x0 == y0 == 0 and not pg.get("/Rotate", 0) and (a % 2 == 0) == (n % 2 == 1)
        G = (55.5, 557.3, 306.3, 70.04, 1) if n % 2 else (37.02, 537.9, 287.76, 69.62, 1); z = 1.0; x = OFF + (TW - x1 * z) / 2          # CLIMATH(m)처럼 A4를 100%로 위에 맞춤(아래 빈 12mm는 재단)
        s = (BLEED + "q %s 0 0 %s %s %s cm\nq\n" % tuple(map(f, (z, z, x, OFF + TH - y1 * z)))).encode() + c + ("\nQ\n%sQ\nQ\n%s" % (foot_common.number(n, G), M)).encode()
    s = s if isinstance(s, bytes) else s.encode()
    s += text(OFF + 12 * MM, 5 * MM, 6, "%s  |  %d/%d  |  재단 210x285mm, 도련 3mm" % (BOOK, n, N)).encode()
    st = DecodedStreamObject(); st.set_data(s); pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
    pg[NameObject("/MediaBox")] = pg[NameObject("/CropBox")] = box(0, 0, MW, MH)
    pg[NameObject("/TrimBox")] = box(OFF, OFF, OFF + TW, OFF + TH); pg[NameObject("/BleedBox")] = box(OFF - BL, OFF - BL, OFF + TW + BL, OFF + TH + BL); pg.pop("/ArtBox", None)
for t, p in [("차례", 1)] + [("%d. %s" % (i + 1, t), start[i] - 1) for i, t in enumerate(UNIT)] + [("빠른 정답", start[10] - 1)]: w.add_outline_item(t, p - 1)
w.add_metadata({"/Title": BOOK})
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
w.write(OUT); print("저장", OUT, N, "쪽", os.path.getsize(OUT), "시작 쪽", start)
for l in log: print("고침: %d쪽(%s단원 %d쪽) %s" % l)
