# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 7단원 '명제의 증명' — 사용자 파일의 스캔(BMP) 그림 1개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c07.py   (KATEX_DIR 필요) → 도구/그림/c2c07_s37.png, 문서 폭은 c2c07_widths.json
- c2c07_p37.png (image2): 37번 문제 그림 — 같은 사각형, 대각선 없음, 8·4 표시(8 호 휨 60%, 글씨 1.6배, 선 1.5배)
- c2c07_s37.png (image3): 37번 해설 — 사각형 ABCD, AB=8, AD=4, ∠A=∠C=90°, 대각선 BD, BC=x, CD=y (x²+y²=80)
  모양은 같은 문항의 문제 그림(image2, 이미 기준대로 그린 PNG)과 같게: BC=5.21, CD=7.29.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, right_mark, STROKE, LN
from draw_c2c02 import darc

X = 5.21
Y = math.sqrt(80 - X * X)
B, C, D = (0.0, 0.0), (X, 0.0), (X, Y)
_t = math.atan2(Y, X) + math.acos(8 / math.sqrt(80))
A = (8 * math.cos(_t), 8 * math.sin(_t))


def s37():
    F = Frame((-1.9, X + 1.6), (-1.3, Y + 1.3), 46, 46, (20, 16, 20, 16))
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        F.seg(p, q, STROKE)
    F.seg(B, D, LN)
    right_mark(F, A, B, D, 0.5)
    right_mark(F, C, B, D, 0.5)
    darc(F, A, B, "8", 1)
    darc(F, A, D, "4", -1)
    darc(F, B, C, "x", 1)
    darc(F, C, D, "y", 1)
    F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "rt", -8, 2)
    F.pt(C, "C", "lt", 8, 2); F.pt(D, "D", "lb", 8, -2)
    return F.render()


def p37():
    """37번 문제 그림(image2, 2026-12-04 다시 그림) — 해설 그림과 같은 사각형 ABCD, 대각선 없음, 길이 8·4만 표시.
    사용자 요청: AB(8) 점선 호의 휨을 전보다 60%로(kmin 0.2 → 0.12), 글씨 크기는 원래 그림 비율의 1.6배(22 → 35.2px),
    선 굵기는 1.5배(도형 테두리·직각 표시·점선 모두; 점선 무늬 간격도 같은 비율로). (처음엔 2배·1.8배였다가 다시 요청으로 줄임)"""
    import re
    FS, KW = 1.6 * M.FONT, 1.5
    F = Frame((-2.3, X + 1.3), (-1.5, Y + 2.0), 46, 46, (24, 24, 24, 24))
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        F.seg(p, q, STROKE)
    right_mark(F, A, B, D, 0.45)
    right_mark(F, C, B, D, 0.45)
    darc(F, A, B, "8", 1, kmin=0.12, size=FS)
    darc(F, A, D, "4", -1, size=FS)
    for v, nm, anc, dx, dy in ((A, "A", "rb", -6, -10), (B, "B", "rt", -10, 6),
                               (C, "C", "lt", 10, 6), (D, "D", "lc", 14, 0)):
        X_, Y_ = F.P(*v)
        F.labels.append((X_ + dx, Y_ + dy, r"\mathrm{%s}" % nm, FS, anc))
    sc = lambda m: m.group(1) + ",".join("%g" % round(float(t) * KW, 2) for t in m.group(2).split(",")) + '"'
    F.svg = [re.sub(r'(stroke-dasharray=")([\d.,]+)"', sc,
                    re.sub(r'stroke-width="([\d.]+)"', lambda m: 'stroke-width="%g"' % round(float(m.group(1)) * KW, 2), e))
             for e in F.svg]
    return F.render()


FIGS = {"c2c07_s37.png": (s37, None), "c2c07_p37.png": (p37, None)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c07_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
