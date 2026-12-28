#!/usr/bin/env python3
"""기하 겨울방학특강 본문 PDF(한글 A4) → 바닥글을 우리 책 바탕쪽과 같게 + 재단 210×285, 도련 3mm, 재단선이 있는 인쇄용 PDF.
python3 geo_master.py <in.pdf> <out.pdf> <우리 책 PDF> [책 이름] [선 아래에 넣을 과목 이름]
앞 2쪽(차례·빈 쪽)은 바닥글 없음, 3쪽 = 1쪽. 바닥 선은 재단 끝에서 12.5mm(CLIMATH(m)·방학특강 모두 같음)."""
import os, re, sys
import pypdf
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject, NumberObject
import foot_common
from foot_common import f, place, setup
SRC, OUT, REF = sys.argv[1:4]; BOOK = (sys.argv[4:5] or ["기하 2027겨울특강"])[0]; SUBJ = (sys.argv[5:6] or ["기하"])[0]
HERE = os.path.dirname(os.path.abspath(__file__)); MM = 72 / 25.4
G = (46.175, 549.664, 297.2, 37.2)                                         # 본문 좌우 끝·가운데 선·바닥 선(A4 원고, 아래가 0)
OFF = 15 * MM; TW, TH = 210 * MM, 285 * MM; MW, MH = TW + 2 * OFF, TH + 2 * OFF; BL = 3 * MM   # 고1 모의고사 PDF와 같은 바깥 여백 15mm
FT = TTFont(os.path.join(HERE, "fonts/Pretendard-Bold.otf")); GS, CM = FT.getGlyphSet(), FT.getBestCmap(); EM = FT["head"].unitsPerEm


def text(x, y, s, t, col="0 0 0"):
    """글자 모양을 선으로(글꼴을 안 넣어도 됨)"""
    o = "q %s rg\n" % col; k = s / EM
    for c in t:
        g = GS[CM[ord(c)]]; p = RecordingPen(); g.draw(p)
        for op, a in p.value:
            if op == "closePath": o += "h\n"; continue
            assert op in ("moveTo", "lineTo", "curveTo"), op
            o += " ".join(f(v) for q in a for v in (x + q[0] * k, y + q[1] * k)) + {"moveTo": " m\n", "lineTo": " l\n", "curveTo": " c\n"}[op]
        x += g.width * k
    return o + "f Q\n"


def marks():
    o = "q .25 w 1 1 1 1 K\n"
    for x in (OFF, OFF + TW):
        for a, b in ((OFF + TH + BL, OFF + TH + BL + 8 * MM), (OFF - BL, OFF - BL - 8 * MM)): o += "%s %s m %s %s l S\n" % tuple(map(f, (x, a, x, b)))
    for y in (OFF, OFF + TH):
        for a, b in ((OFF - BL, OFF - BL - 8 * MM), (OFF + TW + BL, OFF + TW + BL + 8 * MM)): o += "%s %s m %s %s l S\n" % tuple(map(f, (a, y, b, y)))
    return o + "Q\n"


setup(REF); foot_common.NUM = ".502 .4196 0"                                    # 쪽 번호 색만 원고의 황토색(사용자), 나머지 바닥글은 CLIMATH(m)과 같게
w = pypdf.PdfWriter(clone_from=SRC); N = len(w.pages); M = marks()
TXT = re.compile(r"q\n0\.119935 [^\n]*cm\n(?:[^\n]* (?:G|RG|g|rg)\n){2}BT\n/F\d+ [^\n]*Tf\n(?:2 Tr [^\n]*w\n)?1\.0+ 0\.0+ 0\.0+ -1\.0+ \S+ (?:6759|6816)\.0+ Tm\n[^\n]*TJ\nET\nQ\n")
IMG = re.compile(r"q\n64\.285000 0\.0+ 0\.0+ 20\.857000 482\.141000 17\.621000 cm\n/Im\d+ Do\nQ\n")
RULE = "0.3765 0.3922 0.3765 RG\n1.919000 w\n[] 0 d\n0 J\n0 j\n10.000000 M\n46.175000 45.670000 m 549.664000 45.670000 l \nS\n"
VERT = "297.200000 769.438000 m 297.200000 56.338000 l"
for i, pg in enumerate(w.pages):
    c = pg.get_contents().get_data().decode("latin1"); n = i - 1; mb = pg.mediabox; pw, ph = float(mb.width), float(mb.height); extra = ""; k = TH / ph; x = OFF + (TW - pw * k) / 2
    if n > 0:
        c, a = TXT.subn("", c); c, b = IMG.subn("", c); assert (a, b, c.count(RULE), c.count(VERT) >= 1) == (7, 1, 1, True), (i + 1, a, b)
        c = c.replace(RULE, "").replace(VERT, VERT.replace("56.338000", f(G[3]))); extra = place(n, x + G[0] * k, x + G[1] * k, x + G[2] * k, OFF, SUBJ)
    res = pg["/Resources"]
    s = "q %s %s %s %s re W n\nq %s 0 0 %s %s %s cm\nq\n" % (tuple(map(f, (OFF - BL, OFF - BL, TW + 2 * BL, TH + 2 * BL))) + tuple(map(f, (k, k, x, OFF)))) + c + "\nQ\nQ\n" + extra + "Q\n" + M
    s += text(OFF + 12 * MM, 5 * MM, 6, "%s  |  %d/%d  |  재단 210x285mm, 도련 3mm" % (BOOK, i + 1, N), "0 0 0")
    st = DecodedStreamObject(); st.set_data(s.encode("latin1")); pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
    box = lambda *v: ArrayObject([FloatObject(round(q, 4)) for q in v])
    pg[NameObject("/MediaBox")] = pg[NameObject("/CropBox")] = box(0, 0, MW, MH)
    pg[NameObject("/TrimBox")] = box(OFF, OFF, OFF + TW, OFF + TH); pg[NameObject("/BleedBox")] = box(OFF - BL, OFF - BL, OFF + TW + BL, OFF + TH + BL); pg.pop("/ArtBox", None)
w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
w.write(OUT); print("저장", OUT, N, "쪽", os.path.getsize(OUT))
