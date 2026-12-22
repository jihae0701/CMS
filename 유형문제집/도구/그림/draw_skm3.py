# -*- coding: utf-8 -*-
"""SKYMATH 미적분Ⅰ 3단원(미분계수와 도함수)·4단원(접선의 방정식) 문제 그림 (2026-12-22).
스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로). 글씨 1.6배·선 1.4배(extras.bold).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_skm3.py [파일 …] → skm3_*.png, skm4_*.png, 폭 sky_widths.json
값:
- 3-0  f(x)=x³−4x²+3x+2.6, a=1, b=3.2, x=b에서의 접선(개념 그림)
- 3-17 해설과 맞춤: x=3에서 증가, x=4·6에서 불연속, x=2·4·6에서 미분가능하지 않음
- 3-54 g(x)=(x+3.2)(x−0.6)(x−3)/4, k=2.6   - 3-55 f(x)=0.687+0.1151eˣ (f(1)=1, f(3)=3, 아래로 볼록 증가)
- 4-13 y=x²+4, 접점 (±2, 8), R(0, 17/2)   - 4-15 접선 y=1.9+0.45(x−2), f=접선+(x−2)²(x+0.95)/2, g=접선−0.7(x−2)²
- 4-20 a=0.5, b=4.5, 평균값 정리의 c₁, c₂   - 4-25 P의 x좌표 √(10/3), l의 기울기 2, m의 기울기 −1/2
- 4-32 P는 a=0.9(개형)   - 4-34 R은 t=2.2(개형)   - 4-39 f(x)=x³−3x²+3x   - 4-47 a=0.6
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH
from extras import bold, graph, O, pointer, R_END
from draw_skm1 import hollow, full, run
from draw_skm2 import lerp_curve
from draw2_1 import angle_arc

PINK, SKY, PEACH = "#ffd9e6", "#d6ecfb", "#ffe2c6"


def fr(xr, yr, sx, sy=None, m=(20, 16, 20, 12), axes=True):
    F = Frame(xr, yr, sx, sy or sx, m)
    if axes:
        F.axes()
    return F


def line(F, f, x0, x1):
    F.seg((x0, f(x0)), (x1, f(x1)))


# ================================================================ 3단원
def p3_00():
    f = lambda x: x ** 3 - 4 * x * x + 3 * x + 2.6
    df = lambda x: 3 * x * x - 8 * x + 3
    a, b = 1.0, 3.2
    A, B = (a, f(a)), (b, f(b))
    F = fr((-0.9, 4.3), (-0.9, 6.2), 70, 48); O(F)
    graph(F, f, -0.75, 3.55)
    m = (B[1] - A[1]) / (b - a)
    line(F, lambda x: A[1] + m * (x - a), -0.8, 4.2)
    line(F, lambda x: B[1] + df(b) * (x - b), 2.55, 3.95)
    F.dashed(A, (a, 0)); F.dashed(A, (0, A[1])); F.dashed(B, (b, 0)); F.dashed(B, (0, B[1]))
    dot(F, A, R_END); dot(F, B, R_END)
    F.lab((a, 0), "a", "ct", 0, 8); F.lab((b, 0), "b", "ct", 0, 8)
    F.lab((0, A[1]), "f(a)", "rc", -8, 0); F.lab((0, B[1]), "f(b)", "rc", -8, 0)
    F.lab((2.3, 6.0), "y=f(x)", "rc", 0, 0); pointer(F, F.P(2.35, 5.85), (3.36, f(3.36)), -0.3)
    return F.render()


def p3_17():
    F = fr((-0.5, 7.9), (-0.6, 4.7), 66); O(F)
    for x, y in ((1, 1.6), (2, 1.1), (3, 2.8), (4, 3.4), (5, 2.75), (6, 3.0), (7, 4.3)):
        F.dashed((x, y), (x, 0))
    lerp_curve(F, [(0, 0), (0.35, 1.0), (0.65, 1.45), (1, 1.6), (1.5, 1.45), (2, 1.1)])
    lerp_curve(F, [(2, 1.1), (2.5, 2.0), (3, 2.8), (3.5, 3.25), (4, 3.4)])
    lerp_curve(F, [(4, 3.4), (4.5, 3.25), (5, 2.75), (5.5, 2.0), (6, 1.1)])
    lerp_curve(F, [(6, 3.0), (6.4, 3.2), (6.75, 3.65), (7, 4.3)])
    hollow(F, (0, 0)); hollow(F, (4, 3.4)); full(F, (4, 1.7)); hollow(F, (6, 1.1)); full(F, (6, 3.0)); hollow(F, (7, 4.3))
    for x in range(1, 8):
        F.lab((x, 0), str(x), "ct", 0, 8)
    F.lab((7, 4.3), "y=f(x)", "rb", -12, -6)
    return F.render()


def p3_54():
    g = lambda x: 0.25 * (x + 3.2) * (x - 0.6) * (x - 3)
    k = 2.6
    c = (0.8 - math.sqrt(0.64 + 116.64)) / 6
    r = sorted(M.roots(lambda x: g(x) - k, -3.5, 4.0, 0))
    b, f_ = r[0], r[-1]
    F = fr((-3.9, 4.4), (-2.4, 4.9), 62); O(F, "rt", -6, 6)
    graph(F, g, -3.55, 3.95)
    F.seg((-3.85, k), (4.1, k))
    F.dashed((b, k), (b, 0)); F.dashed((f_, k), (f_, 0)); F.dashed((c, g(c)), (c, 0)); F.dashed((c, g(c)), (0, g(c)))
    F.lab((-3.2, 0), "a", "rt", -6, 6); F.lab((b, 0), "b", "lt", 4, 6); F.lab((c, 0), "c", "ct", 0, 8)
    F.lab((0.6, 0), "d", "lt", 4, 6); F.lab((3.0, 0), "e", "rb", -6, -6); F.lab((f_, 0), "f", "lt", 4, 6)
    F.lab((4.1, k), "y=k", "lc", 8, 0); F.lab((3.9, g(3.9)), "y=g(x)", "rc", -12, 0)
    return F.render()


def p3_55():
    f = lambda x: 0.687 + 0.1151 * math.exp(x)
    F = fr((-0.6, 4.1), (-0.6, 3.9), 95); O(F)
    graph(F, f, -0.55, 3.35)
    F.dashed((1, 1), (1, 0)); F.dashed((1, 1), (0, 1)); F.dashed((3, 3), (3, 0)); F.dashed((3, 3), (0, 3))
    F.lab((1, 0), "a", "ct", 0, 8); F.lab((3, 0), "b", "ct", 0, 8); F.lab((0, 1), "a", "rc", -8, 0); F.lab((0, 3), "b", "rc", -8, 0)
    F.lab((3.3, f(3.3)), "y=f(x)", "rc", -14, 0)
    return F.render()


# ================================================================ 4단원
def p4_13():
    f = lambda x: x * x + 4
    P, Q, R = (-2, 8), (2, 8), (0, 8.5)
    F = fr((-3.3, 3.3), (-1.0, 11.0), 48); O(F, "rt", -6, 6)
    graph(F, f, -2.75, 2.75)
    F.seg((0.27, -1.08), (-2.7, 10.8)); F.seg((-0.27, -1.08), (2.7, 10.8))       # 두 접선 y=±4x
    F.seg((-2.7, 8 + (-2.7 + 2) / 4), (1.2, 8 + (1.2 + 2) / 4))                    # P에서의 수선 y=8+(x+2)/4
    F.seg((2.7, 8 - (2.7 - 2) / 4), (-1.2, 8 - (-1.2 - 2) / 4))                    # Q에서의 수선 y=8−(x−2)/4
    right_mark(F, P, (P[0] - 1, P[1] + 4), (P[0] + 4, P[1] + 1), 0.35)
    right_mark(F, Q, (Q[0] + 1, Q[1] + 4), (Q[0] - 4, Q[1] + 1), 0.35)
    angle_arc(F, R, P, Q, 18)
    F.pt(P, "P", "rc", -12, 6); F.pt(Q, "Q", "lc", 12, 6); F.pt(R, "R", "lb", 6, -8)
    F.lab(R, r"\theta", "ct", 0, 26)
    F.lab((2.7, 10.8), "y=x^{2}+4", "lb", 4, 0)
    return F.render()


def p4_15():
    L = lambda x: 1.9 + 0.45 * (x - 2)
    f = lambda x: L(x) + 0.5 * (x - 2) ** 2 * (x + 0.95)
    g = lambda x: L(x) - 0.7 * (x - 2) ** 2
    F = fr((-0.7, 4.0), (-0.9, 4.2), 88); O(F)
    graph(F, f, -0.65, 2.95); graph(F, g, 0.25, 3.45)
    line(F, L, -0.65, 3.95)
    F.dashed((2, L(2)), (2, 0))
    F.lab((2, 0), "a", "ct", 0, 8)
    F.lab((2.9, f(2.9)), "y=f(x)", "lc", 10, 0); F.lab((3.4, g(3.4)), "y=g(x)", "lc", 6, 8)
    return F.render()


def p4_20():
    a, b, mid = 0.5, 4.5, 2.5
    fa, fb = 1.4, 2.8
    m = (fb - fa) / (b - a)
    K = -0.42
    f = lambda x: fa + m * (x - a) + K * (x - a) * (x - mid) * (x - b)
    df = lambda x: m + K * (3 * (x - mid) ** 2 - 4)
    c1, c2 = mid - 2 / math.sqrt(3), mid + 2 / math.sqrt(3)
    F = fr((-0.5, 5.4), (-0.6, 4.6), 70); O(F)
    graph(F, f, a, b)
    F.seg((a, fa), (b, fb))
    for c in (c1, c2):
        F.seg((c - 0.75, f(c) - 0.75 * m), (c + 0.75, f(c) + 0.75 * m)); F.dashed((c, f(c)), (c, 0))
    F.dashed((a, fa), (a, 0)); F.dashed((a, fa), (0, fa)); F.dashed((b, fb), (b, 0)); F.dashed((b, fb), (0, fb))
    dot(F, (a, fa), R_END); dot(F, (b, fb), R_END)
    F.lab((a, 0), "a", "ct", 0, 8); F.lab((c1, 0), "c_{1}", "ct", 0, 8); F.lab((c2, 0), "c_{2}", "ct", 0, 8); F.lab((b, 0), "b", "ct", 0, 8)
    F.lab((0, fa), "f(a)", "rc", -8, 0); F.lab((0, fb), "f(b)", "rc", -8, 0)
    F.lab((1.3, 4.3), "y=f(x)", "lc", 0, 0)
    pointer(F, F.P(2.25, 4.0), (2.55, f(2.55)), 0.25)
    return F.render()


def p4_25():
    f = lambda x: x ** 3 / 3 - 4 * x / 3
    p = math.sqrt(10 / 3); P = (p, f(p))
    lf = lambda x: P[1] + 2 * (x - p)
    mf = lambda x: P[1] - 0.5 * (x - p)
    F = fr((-2.7, 3.2), (-2.4, 2.7), 82); O(F, "rt", -6, 6)
    graph(F, f, -2.6, 2.95)
    line(F, lf, p - 1.2, p + 0.75); line(F, mf, -2.0, 3.15)
    right_mark(F, P, (p + 1, lf(p + 1)), (p - 1, mf(p - 1)), 0.2)
    F.pt(P, "P", "ct", 4, 10)
    F.lab((-2.0, mf(-2.0)), "m", "rb", -4, -2); F.lab((p + 0.75, lf(p + 0.75)), "l", "lb", 4, 0)
    F.lab((2.7, f(2.7)), "y=f(x)", "rc", -14, 0)
    return F.render()


def p4_32():
    f = lambda x: x ** 3 - 6 * x * x + 16
    a = 0.9; P = (a, f(a)); A, B = (2, 0), (0, 16)
    F = fr((-1.8, 6.0), (-18.5, 27), 56, 7.5, axes=False)
    F.poly([(0, 0), A, P, B], PINK); F.axes(); O(F, "rt", -6, 6)
    graph(F, f, -1.72, 5.75)
    F.polyline([B, P, A])
    F.pt(B, "B", "rc", -8, 0); F.pt(P, "P", "lb", 6, -4); F.pt(A, "A", "rt", -4, 6)
    F.lab((1.6, 25), "y=x^{3}-6x^{2}+16", "lc", 0, 0)
    return F.render()


def p4_34():
    f = lambda x: x ** 3 - 12 * x * x + 45 * x - 34
    t = 2.2
    P, Q, R = (1, 0), (3, 20), (t, f(t))
    F = fr((-0.6, 7.0), (-4.5, 31), 84, 14, axes=False)
    n = 60
    F.poly([(1 + (t - 1) * i / n, f(1 + (t - 1) * i / n)) for i in range(n + 1)], SKY)
    F.poly([(t + (3 - t) * i / n, f(t + (3 - t) * i / n)) for i in range(n + 1)], PEACH)
    F.axes(); O(F)
    graph(F, f, 0.75, 6.3)
    F.seg(P, R); F.seg(R, Q)
    F.dashed(Q, (0, 20)); F.dashed(Q, (3, 0)); F.dashed(R, (t, 0))
    F.pt(P, "P", "rc", -10, 0); F.pt(Q, "Q", "cb", 0, -10); F.pt(R, "R", "rc", -10, 0)
    F.lab((1, 0), "1", "lt", 4, 6); F.lab((t, 0), "t", "ct", 0, 8); F.lab((3, 0), "3", "ct", 0, 8); F.lab((0, 20), "20", "rc", -8, 0)
    F.lab((0.2, 9.5), "S_{1}", "rc", 0, 0); pointer(F, F.P(0.25, 9.0), (1.5, 6.0), -0.3)
    F.lab((3.6, 13.5), "S_{2}", "lc", 0, 0); pointer(F, F.P(3.55, 14.0), (2.65, 18.0), 0.3)
    F.lab((0.6, 29.5), "y=x^{3}-12x^{2}+45x-34", "lc", 0, 0)
    return F.render()


def p4_39():
    f = lambda x: x ** 3 - 3 * x * x + 3 * x
    F = fr((-0.6, 2.6), (-1.0, 3.8), 110); O(F, "lt", 6, 6)
    graph(F, f, -0.3, 2.45)
    F.lab((2.45, 3.7), "y=f(x)", "rc", -20, 0)
    return F.render()


def p4_47():
    a = 0.6
    P, A, B = (2 * a, 4 * a * a), (a, 0), (0, 0.25)
    oa, ob, ab = a, 0.25, math.hypot(a, 0.25)
    r = (oa + ob - ab) / 2
    F = fr((-1.2, 2.4), (-0.55, 2.15), 190); O(F, "rt", -6, 6)
    graph(F, lambda x: x * x, -1.15, 1.45)
    l = lambda x: 4 * a * (x - a)
    F.seg((a - 0.13, l(a - 0.13)), (1.5, l(1.5)))
    F.seg((-1.15, (a + 1.15) / (4 * a)), (2.2, (a - 2.2) / (4 * a)))              # A를 지나고 l에 수직
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#000" stroke-width="%s"/>' % (F.P(r, r) + (r * F.sx, M.STROKE)))
    right_mark(F, A, (a + 1, l(a + 1)), (0, 0.25), 0.05)
    dot(F, P, R_END)
    F.lab(P, r"\mathrm{P}(2a,\ 4a^{2})", "lc", 10, 0)
    F.pt(A, "A", "lt", 4, 6); F.pt(B, "B", "lb", 6, -8)
    F.lab((a - 0.13, l(a - 0.13)), "l", "rt", -4, 2)
    F.lab((1.45, 1.45 ** 2), "y=x^{2}", "lc", 10, 0)
    return F.render()


PROB = {"skm3_00.png": p3_00, "skm3_17.png": p3_17, "skm3_54.png": p3_54, "skm3_55.png": p3_55,
        "skm4_13.png": p4_13, "skm4_15.png": p4_15, "skm4_20.png": p4_20, "skm4_25.png": p4_25,
        "skm4_32.png": p4_32, "skm4_34.png": p4_34, "skm4_39.png": p4_39, "skm4_47.png": p4_47}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"skm4_34.png": 12500, "skm4_32.png": 11000}
JOIN = {}
SWAP = {"03": {"image2": "skm3_00", "image5": "skm3_17", "image13": "skm3_54", "image14": "skm3_55"},
        "04": {"image5": "skm4_13", "image6": "skm4_15", "image7": "skm4_20", "image9": "skm4_25",
               "image13": "skm4_32", "image14": "skm4_34", "image15": "skm4_39", "image17": "skm4_47"}}

if __name__ == "__main__":
    run(FIGS, TW, JOIN)
