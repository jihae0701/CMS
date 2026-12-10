# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 8단원 '등차수열과 등비수열' 그림 (2026-12-10).
올림포스 고난도 대수 05의 스캔 그림(문제 42·53, 해설 41·51·54·55)을 그림 규칙(그림규칙/math-figure-rules)대로 다시 그림.
python 도구/그림/draw_alg8.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/alg8_*.png, 문서 폭은 alg8_widths.json
- 값은 문제·해설의 값을 따름. 42번의 k는 답(2/7)과 다른 0.6으로 그림.
- 문제 그림은 글씨 1.6배·선 1.4배(extras.bold, 그림 규칙 8), 해설 그림(…s)은 기본 크기.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH
from extras import bold
from draw_alg3 import cv, O, hdash, vdash
from draw_alg7 import lines, name, apex, foot, lerp, ang, dims, frame

SKY, GREEN = "#d6ecfb", "#dcf3d2"


def xt(F, x, tex, anc="ct", dx=0, dy=6):
    F.lab((x, 0), tex, anc, dx, dy)


# ---------------------------------------------------------------- 41번 해설: 사각형 A(2n-1) B(2n-1) A(2n) B(2n)
def k41s():
    A1, A2, B1, B2 = (8, 0), (-4, 0), (0, 5), (0, -2.5)
    F = Frame((-5.6, 10.2), (-3.6, 6.4), 30, 30, (20, 16, 20, 12)); F.axes(); O(F)
    lines(F, A1, B1, A2, B2, A1)
    for p in (A1, A2, B1, B2):
        dot(F, p)
    F.lab(A1, r"\mathrm{A}_{2n-1}", "ct", 0, 8)
    F.lab(A2, r"\mathrm{A}_{2n}", "ct", -6, 8)
    F.lab(B1, r"\mathrm{B}_{2n-1}", "lc", 10, -4)
    F.lab(B2, r"\mathrm{B}_{2n}", "lt", 8, 4)
    return F.render()


# ---------------------------------------------------------------- 42번: y=x, y=kx, x=a(2n-1), a(2n), a(2n+1), S(n)·T(n)
def k42():
    k = 0.6
    a1, a2, a3 = 0.5, 0.25, 0.125
    F = Frame((-0.06, 0.74), (-0.06, 0.6), 760, 760, (20, 16, 120, 132))
    F.poly([(a2, a2), (a1, a1), (a1, k * a1), (a2, k * a2)], SKY)
    F.poly([(a3, 0), (a2, 0), (a2, k * a2), (a3, k * a3)], GREEN)
    F.axes(); O(F)
    F.seg((-0.04, -0.04), (0.58, 0.58)); F.seg((-0.04, -0.04 * k), (0.62, 0.62 * k))
    for x in (a1, a2, a3):
        F.seg((x, -0.03), (x, 0.58), 1.5)
    F.lab((0.58, 0.58), "y=x", "lc", 6, 0)
    F.lab((0.62, 0.62 * k), "y=kx", "lc", 6, 0)
    F.lab((0.40, 0.315), "S_n", "cc")
    F.lab((0.195, 0.046), "T_n", "cc")
    for i_, (x, t) in enumerate(((a1, "x=a_{2n-1}"), (a2, "x=a_{2n}"), (a3, "x=a_{2n+1}"))):
        F.lab((x, -0.03), t, "ct", 0, 4 + 44 * i_)
    return F.render()


# ---------------------------------------------------------------- 51번 해설: S(n)=f(n), y=f(x)의 대칭
def par51(R, up):
    c = 3.0 / (R / 2) ** 2 * up
    f = lambda x: c * x * (x - R)
    yr = (-3.9, 1.5) if up > 0 else (-2.0, 3.9)
    e = R + (1.2 if up > 0 else 1.6)                       # 곡선 오른쪽 끝
    F = Frame((-1.2, R + 2.2), yr, 40, 40, (20, 16 if up > 0 else 60, 110, 70 if up > 0 else 44)); F.axes(); O(F)
    cv(F, f, -0.7, e)
    m = R / 2
    F.dashed((m, yr[0] + 0.1), (m, yr[1] - 0.2))
    inner = (6, 7) if R == 13 else (6, 8)
    xs = [1, 2, R - 2, R - 1, inner[0], inner[1]]
    for x in xs:
        dot(F, (x, f(x))); vdash(F, x, 0, f(x))
    for p, q in ((1, R - 1), (2, R - 2), inner):
        hdash(F, f(p), p, q)
    side, anc = (-6, "cb") if up > 0 else (6, "ct")         # 눈금 수: 곡선 반대쪽
    for x, dx in ((1, -2), (2, 2), (R - 2, -6), (R - 1, 6)):
        xt(F, x, str(x), anc, dx, side)
    xt(F, inner[0], str(inner[0]), anc, -5, side); xt(F, inner[1], str(inner[1]), anc, 5, side)
    xt(F, 4, r"\cdots", anc, 0, side); xt(F, R - 4.2, r"\cdots", anc, 0, side)
    xt(F, R, str(R), "ct" if up > 0 else "cb", 12, -side)
    t = r"x=\frac{13}{2}" if R == 13 else "x=7"
    if up > 0:
        F.lab((m, yr[0] + 0.1), t, "ct", 0, 6)
    else:
        F.lab((m, yr[1] - 0.2), t, "cb", 0, -6)
    F.lab((e, f(e)), "y=f(x)", "lc", 6, 0)
    return F.render()


def k51s1():
    return par51(13, 1)


def k51s2():
    return par51(13, -1)


def k51s3():
    return par51(14, 1)


def k51s4():
    return par51(14, -1)


def k51s5():
    f = lambda x: abs(x * (x - 14))
    F = Frame((-1.0, 17.4), (-4, 57), 38, 5.2, (40, 16, 120, 64)); F.axes(); O(F)
    cv(F, f, -0.25, 15.9)
    F.seg((-0.6, 26), (16.6, 26), 1.5); F.lab((16.6, 26), "y=26", "lc", 6, 0)
    F.dashed((7, 0), (7, 49)); hdash(F, 49, 0, 7); F.lab((0, 49), "49", "rc", -6, 0)
    for x in (1, 2, 3, 11, 12, 13, 15):
        dot(F, (x, f(x))); vdash(F, x, 0, f(x))
    for x, dx, dy in ((1, -2, 6), (2, 4, 6), (12, 0, 6), (13, 0, 32), (14, 0, 6), (15, 0, 32)):
        xt(F, x, str(x), "ct", dx, dy)
    xt(F, 7, "x=7", "ct", 0, 6)
    F.lab((8, 49), r"y=|x(x-14)|", "lb", 12, -2)
    return F.render()


# ---------------------------------------------------------------- 53번: cosB=4/5, cosC=4√17/17, BC=10, A1·B1, A2·B2
def k53():
    B, C = (0, 0), (10, 0)
    A = (2.5, 1.875)
    B1 = (A[0], 0)
    A1 = lerp(A, C, 1 - 0.75)                       # 닮음비 4:3 → A1은 AC를 1:3으로
    B2 = (A1[0], 0)
    A2 = lerp(A1, C, 1 - 0.75)
    F = frame([A, B, C], L=560, m=(40, 52, 40, 80))
    lines(F, B, C); lines(F, B, A, C)
    lines(F, A, B1); lines(F, B1, A1, B2); lines(F, B2, A2)
    right_mark(F, B1, A, C, 0.32); right_mark(F, B2, A1, C, 0.32)
    name(F, A, "A", (A[0], -3), 6)
    F.lab(A1, r"\mathrm{A}_1", "cb", 4, -8); F.lab(A2, r"\mathrm{A}_2", "cb", 4, -8)
    F.lab(B1, r"\mathrm{B}_1", "ct", 0, 8); F.lab(B2, r"\mathrm{B}_2", "ct", 0, 8)
    name(F, B, "B", C); name(F, C, "C", B)
    return F.render()


# ---------------------------------------------------------------- 54번 해설: AB:AC=1:2, BD=p, DC=q (q/p=(1+√5)/2)
def k54s():
    p = 1.0; q = (1 + 5 ** 0.5) / 2
    B, C = (0, 0), (p + q, 0)
    A = apex(B, C, 1.5, 3.0)
    D = (p, 0)
    F = frame([A, B, C], dl=[(B, D, "p", A, 0.3), (D, C, "q", A, 0.3)])
    lines(F, A, B, C, A); lines(F, A, D)
    ang(F, A, B, D, None, 26); ang(F, A, D, C, None, 34)
    name(F, A, "A", (A[0] + 0.3, -1)); name(F, B, "B", C); name(F, C, "C", B)
    F.lab(D, r"\mathrm{D}", "cb", 8, -6)
    dims(F, B, D, "p", A, 0.3); dims(F, D, C, "q", A, 0.3)
    return F.render()


# ---------------------------------------------------------------- 55번 해설: f(x)=7b/16-3b(x-1)/32, g=b(1/2)^(x-1), h=-g (b=1)
def k55s():
    g = lambda x: 0.5 ** (x - 1)
    h = lambda x: -g(x)
    f = lambda x: 7 / 16 - 3 / 32 * (x - 1)
    F = Frame((-0.6, 8.4), (-0.62, 1.12), 62, 300, (20, 16, 110, 40)); F.axes(); O(F)
    cv(F, g, 0.86, 8.0); cv(F, h, 0.86, 8.0)
    F.seg((-0.4, f(-0.4)), (8.1, f(8.1)))
    b = [g(1), h(2), g(3), h(4), g(5), h(6), g(7)]
    for n in range(1, 8):
        dot(F, (n, f(n))); dot(F, (n, b[n - 1]))
        y0, y1 = sorted((f(n), b[n - 1]))
        if y1 - y0 > 1e-6:
            vdash(F, n, y0, y1)
    for n in range(1, 8):
        if n <= 3:
            xt(F, n, str(n), "cb", 9, -6)
        else:
            vdash(F, n, -0.5, min(f(n), b[n - 1]))
            F.lab((n, -0.5), str(n), "ct", 0, 6)
    F.lab((1.12, g(1.12)), "y=g(x)", "lc", 10, 0)
    F.lab((1.66, -0.55), "y=h(x)", "rc", -10, 0)
    F.lab((8.1, f(8.1)), "y=f(x)", "lc", 6, 0)
    return F.render()


PROB = {"alg8_k42.png": k42, "alg8_k53.png": k53}
SOLS = {"alg8_k41s.png": k41s, "alg8_k51s1.png": k51s1, "alg8_k51s2.png": k51s2, "alg8_k51s3.png": k51s3,
        "alg8_k51s4.png": k51s4, "alg8_k51s5.png": k51s5, "alg8_k54s.png": k54s, "alg8_k55s.png": k55s}
FIGS = dict({k: bold(v) for k, v in PROB.items()}, **SOLS)

if __name__ == "__main__":
    wf = os.path.join(HERE, "alg8_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        fn, w = FIGS[name_] if isinstance(FIGS[name_], tuple) else (FIGS[name_], None)
        W[name_] = M.fit_shoot(name_, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
