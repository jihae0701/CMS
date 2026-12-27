#!/usr/bin/env python3
"""고1 모의고사 대비 본문 PDF: 머리띠의 'CMS' 칸을 넓혀 CLIMATH 로고로, 바닥글을 우리 책 바탕쪽(대수 실전·CLIMATH)과 똑같이.
python3 mock_master.py <in.pdf> <out.pdf> <우리 책 PDF(쪽 번호 글꼴·'CMS 고등부' 글자 모양을 가져올 것)>
홀수 쪽: 바닥 선 + 오른쪽 'CMS 고등부 CLIMATH'  짝수 쪽: 바닥 선 + 왼쪽 책 이름  가운데: 쪽 번호. 단위는 원고 B4(728.5×1031.8pt, 아래가 0)."""
import os, re, sys
import pypdf
from pypdf.generic import DecodedStreamObject, NameObject
from foot_common import climath, f, foot, setup
SRC, OUT, REF = sys.argv[1:4]
K = 728.504 / 595.22                       # 우리 책 A4 인쇄본 → B4 원고
L, R, MID, Y0 = 51.02362, 677.48037, 364.252, 1031.811 - 946.77      # 본문 좌우 끝·가운데 선·바닥 선(대수 실전 바탕쪽 세로 위치 94677)
BOX = (168, 66); LOGO = 130                # 진회색 칸(폭·높이), 그 안 로고 폭
TB = 932.611                               # 문제 쪽 제목의 글자 밑줄 높이(틀 2번)


H = setup(REF)
w = pypdf.PdfWriter(clone_from=SRC); N = len(w.pages)
box = "%s 896.111 66 49.7 re" % "51.02362"; nbox = "51.02362 896.111 %s %s re" % BOX
head = climath(L + (BOX[0] - LOGO) / 2, 896.111 + BOX[1] / 2 + LOGO * H / 2, LOGO, "1 1 1")
num = lambda c, a, b: (c.count(a) == 1 or sys.exit("없음: " + a)) and c.replace(a, b)
for i, pg in enumerate(w.pages):
    n = i + 1; X = pg["/Resources"]["/XObject"]; fr = X[list(X)[0]].get_object(); XO = fr["/Resources"]["/XObject"]; ref = XO.raw_get("/fullpage"); o = ref.get_object()
    c = o.get_data().decode("latin1"); c = num(c, box, nbox)
    line = "q\n51.02362 48 m\n677.48037 48 l\n1.35 w\n.18 .18 .18 RG S\nQ\n"
    if n < N:
        for k in (0, 9, 10): c = num(c, "q /fzFrm%d Do Q" % k, "")           # CMS 글씨·쪽 번호·오른쪽 책 이름
        c = num(num(c, line, ""), "364.25199 62 l", "364.25199 %s l" % f(Y0))
        def name(x, y, s):                                                     # 제목(28pt, 틀 안 가운데 맞춤) 서식을 줄여 씀
            k = s / 28; return "q %s 0 0 %s %s %s cm /fzFrm2 Do Q\n" % (f(k), f(k), f(x - 259.476 * k), f(y - TB * k))
    else:
        c, m = re.subn(r"q\nBT\n1 0 0 1 64\.82662 916\.81106 Tm\n[^\n]*\nET\nQ\n", "", c); assert m == 1
        a, tail = c.split(line); assert re.fullmatch(r"\s*q\nBT\n1 0 0 1 356\.75199 28 Tm\n[^\n]*\nET\nQ\s*", tail)
        k = a.index("q\n51.02362 789.81106 150.61418 21 re"); s = (810.81 - 94) / (810.81 - 78.81)
        c = a[:k] + "q 1 0 0 %s 0 %s cm\n" % (f(s), f(810.81 * (1 - s))) + a[k:] + "\nQ\n"
        name = lambda x, y, s: "q BT 1 0 0 1 %s %s Tm /KeyBold %g Tf .08 g [<001d000700010029003a001d002f00010025002d>]TJ ET Q\n" % (f(x), f(y), s)
    st = DecodedStreamObject(); st.set_data((c + "\n" + head + foot(n, (L, R, MID, Y0, K), name)).encode("latin1"))
    for k in o:
        if k not in ("/Length", "/Filter", "/DecodeParms"): st[NameObject(k)] = o.raw_get(k)
    XO[NameObject("/fullpage")] = w._add_object(st.flate_encode())
w.compress_identical_objects(remove_identicals=True, remove_orphans=True) if hasattr(w, "compress_identical_objects") else None
w.write(OUT); print("저장", OUT, N, "쪽", os.path.getsize(OUT))
