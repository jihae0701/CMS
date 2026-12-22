# -*- coding: utf-8 -*-
"""SKYMATH 미적분Ⅰ 1단원(함수의 극한) 문제 그림 (2026-12-22). 스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_skm1.py [파일 …] → 도구/그림/skm1_<번호>.png, 폭 sky_widths.json
문제 그림이라 글씨 1.6배·선 1.4배(extras.bold). 값은 원본 그림·문제의 값.
- 78 r=0.75(개형). 두 그래프 그림(10·11·53·71)은 나란히 붙임
- 25 f=√x, g=√(3x−2), A의 x좌표 2.3   - 33 a=4(개형), 정사각형 한 변은 방정식으로
- 77 정삼각형 한 변 2, D는 AB의 0.4 자리   - 78 C(2, 0), r=0.55, C′(3, 3)   - 79 m=1, A(x<0)
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, dot, right_mark, DASH, STROKE, LN
from extras import bold, graph, sq, pointer, O, R_END

SKYC = "#d6ecfb"


def hollow(F, p, r=5.5):
    x, y = F.P(*p)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (x, y, r))


def full(F, p):
    dot(F, p, 5.5)


def xt(F, x, t=None, dx=0, dy=8):
    F.lab((x, 0), t if t is not None else ("%g" % x).replace("-", "-"), "ct", dx, dy)


def yt(F, y, t=None, dx=-8, dy=0):
    F.lab((0, y), t if t is not None else "%g" % y, "rc", dx, dy)


def seg(F, p, q):
    F.polyline([p, q])


# ---------------------------------------------------------------- 1
def p01():
    F = Frame((-2.4, 2.7), (-1.9, 2.7), 92, 92, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    F.dashed((-1, 1), (0, 1)); F.dashed((-1, 1), (-1, 0)); F.dashed((0, 2), (1, 2)); F.dashed((1, 2), (1, -1)); F.dashed((0, -1), (1, -1))
    seg(F, (-2.3, 2.3), (-1, 1)); seg(F, (-1, 0), (0, -1)); seg(F, (0, 1), (1, 2)); seg(F, (1, -1), (2.6, 0.6))
    hollow(F, (-1, 1)); full(F, (-1, 0)); hollow(F, (0, -1)); full(F, (0, 2)); hollow(F, (0, 1)); hollow(F, (1, 2)); full(F, (1, -1))
    xt(F, -1, "-1", -10, 8); F.lab((1, 0), "1", "cb", 0, -8)
    yt(F, 2); yt(F, 1, None, -8, -6); yt(F, -1)
    F.lab((1.1, 2.15), "y=f(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 6
def p06():
    F = Frame((-0.5, 9.0), (-2.8, 2.8), 62, 62, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    for x, y in ((2, 1), (4, 1), (5, 1), (7, 1), (8, 1), (3, -2), (4, -2), (5, -2), (6, -2)):
        F.dashed((x, y), (x, 0))
    F.dashed((0, 2), (1, 2)); F.dashed((1, 2), (1, 0)); F.dashed((0, 1), (8, 1)); F.dashed((0, -2), (6, -2))
    seg(F, (0, 0), (1, 1)); seg(F, (1, 2), (3, -2)); seg(F, (3, -2), (4, -2)); seg(F, (4, 1), (5, 1))
    seg(F, (5, -2), (6, 0)); seg(F, (6, -2), (7, 0)); seg(F, (7, 1), (8, 1))
    for p in ((0, 0), (1, 2), (2, 0), (3, -2), (4, -2), (5, 1), (5, -2), (6, 0), (7, 1), (8, 1)):
        hollow(F, p)
    for p in ((1, 1), (2, 1), (3, 0), (4, 1), (5, 0), (6, -2), (7, 0)):
        full(F, p)
    for x in range(1, 9):
        F.lab((x, 0), str(x), "lt", 4, 6)
    yt(F, 2); yt(F, 1); yt(F, -2)
    F.lab((7.1, 1.25), "y=f(x)", "cb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 10 (두 그래프)
def p10a():
    F = Frame((-0.9, 2.2), (-1.7, 2.3), 100, 100, (20, 16, 20, 12)); F.axes(); O(F)
    F.dashed((0, 1), (1, 1)); F.dashed((1, 1), (1, -1)); F.dashed((0, -1), (1, -1))
    seg(F, (-0.6, 1.8), (1, 1)); seg(F, (1, -1), (2.1, -1)); hollow(F, (1, 1)); full(F, (1, -1))
    F.lab((1, 0), "1", "lb", 6, -6); yt(F, 1); yt(F, -1)
    F.lab((0.2, 1.55), "y=f(x)", "lb", 6, -4)
    return F.render()


def p10b():
    F = Frame((-0.9, 2.2), (-2.0, 2.0), 100, 100, (20, 16, 20, 12)); F.axes(); O(F)
    F.dashed((0, 1), (1, 1)); F.dashed((1, 1), (1, -1)); F.dashed((0, -1), (1, -1))
    seg(F, (1, 1), (2.1, 1)); seg(F, (-0.6, -1.9), (1, -1)); hollow(F, (1, 1)); full(F, (1, -1))
    F.lab((1, 0), "1", "lt", 6, 6); yt(F, 1); yt(F, -1)
    F.lab((1.2, 1.1), "y=g(x)", "lb", 0, -6)
    return F.render()


# ---------------------------------------------------------------- 11 (두 그래프)
def p11a():
    F = Frame((-0.6, 2.0), (-1.0, 1.8), 110, 110, (20, 16, 20, 12)); F.axes(); O(F)
    F.dashed((0, 1), (1, 1)); F.dashed((1, 1), (1, 0))
    seg(F, (-0.55, 1.55), (0, 1)); seg(F, (0, 0), (1, 1)); seg(F, (1, 0), (1.85, -0.85))
    hollow(F, (0, 1)); full(F, (0, 0)); hollow(F, (1, 1)); full(F, (1, 0))
    F.lab((1, 0), "1", "rt", -4, 6); yt(F, 1, None, -8, -10)
    F.lab((0.6, 1.2), "y=f(x)", "lb", 0, -4)
    return F.render()


def p11b():
    F = Frame((-0.9, 2.0), (-1.0, 1.8), 110, 110, (20, 16, 20, 12)); F.axes(); O(F)
    F.dashed((1, 1), (1, 0))
    seg(F, (-0.85, 1), (1, 1)); seg(F, (1, 0), (1.85, 0.85)); full(F, (1, 1)); hollow(F, (1, 0))
    F.lab((1, 0), "1", "ct", 0, 10); yt(F, 1, None, -8, -10)
    F.lab((1.1, 1.15), "y=g(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 25
def p25():
    f, g = math.sqrt, lambda x: math.sqrt(3 * x - 2)
    P = (1, 1); xa = 2.3; A, B, C = (xa, g(xa)), (xa, f(xa)), (xa, 1)
    F = Frame((-0.4, 3.1), (-0.5, 2.6), 130, 130, (20, 16, 20, 70)); F.axes(); O(F, "rt", -6, 6)
    sq(F, 1, 1, 0, 0, 0, 3.0); sq(F, 1, 3, 2 / 3, 0, 2 / 3, 3.0)
    F.seg((-0.3, 1), (3.0, 1)); F.seg((xa, -0.4), (xa, 2.5))
    right_mark(F, (xa, 0), (xa - 1, 0), (xa, 1), 0.09)
    F.pt(P, "P", "rb", -4, -6); F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "lt", 6, 4)
    F.lab((2 / 3, 0), r"\dfrac{2}{3}", "lt", 2, 6)
    F.lab((3.0, 1), "l", "lc", 8, 0)
    F.lab((3.0, g(3.0)), "y=g(x)", "lb", -40, -10); F.lab((3.0, f(3.0)), "y=f(x)", "lt", 4, 6)
    return F.render()


# ---------------------------------------------------------------- 33
def p33():
    a = 4.0
    f = lambda x: math.sqrt(x / a)
    lo, hi = 0.0, a                                   # 정사각형: A(t,0), B(a,0), D(t, f(t)), a−t = f(t)
    for _ in range(80):
        t = (lo + hi) / 2
        if a - t > f(t):
            lo = t
        else:
            hi = t
    s = a - t
    F = Frame((-0.5, 6.6), (-0.7, 1.75), 70, 170, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    sq(F, 1, 1 / a, 0, 0, 0, 5.9)
    F.seg((a, -0.7), (a, 1.7))
    F.polyline([(t, 0), (t, s), (a, s)])
    F.pt((t, 0), "A", "ct", 0, 6); F.pt((a, 0), "B", "lt", 6, 6); F.pt((a, s), "C", "lt", 6, 4); F.pt((t, s), "D", "rb", -4, -6)
    F.lab((a, -0.7), "x=a", "lb", 8, 0); F.lab((4.6, 1.78), r"y=\sqrt{\dfrac{x}{a}}", "lt", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 45
def p45():
    f = lambda x: -(x + 1) * (x - 2) * 0.9
    F = Frame((-2.2, 2.9), (-3.0, 2.5), 92, 92, (20, 16, 20, 12)); F.axes(); O(F, "lt", 6, 6)
    graph(F, f, -2.1, 2.85)
    F.lab((-1, 0), "-1", "rt", -6, 6); F.lab((2, 0), "2", "rt", -6, 6)
    F.lab((2.75, f(2.75)), "y=f(x)", "rc", -10, 0)
    return F.render()


# ---------------------------------------------------------------- 53 (두 그래프)
def p53a():
    F = Frame((-1.5, 1.6), (-1.0, 1.7), 110, 110, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    F.dashed((-1, 1), (1, 1)); F.dashed((-1, 1), (-1, 0)); F.dashed((1, 1), (1, 0))
    F.polyline([(-1.4, 1.4), (0, 0), (1.4, 1.4)])
    F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((1, 0), "1", "ct", 0, 8); F.lab((0, 1), "1", "rb", -6, -6)
    F.lab((0.55, 1.45), "y=f(x)", "lb", 0, -4)
    return F.render()


def p53b():
    F = Frame((-1.4, 1.6), (-1.6, 1.7), 110, 110, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    seg(F, (0, 1), (1.4, 1)); seg(F, (-1.35, -1), (0, -1)); hollow(F, (0, 1)); hollow(F, (0, -1)); full(F, (0, 0))
    F.lab((0, 1), "1", "rc", -10, 0); F.lab((0, -1), "-1", "lc", 10, 0)
    F.lab((0.2, 1.1), "y=g(x)", "lb", 0, -6)
    return F.render()


# ---------------------------------------------------------------- 54 (두 그래프)
def p54a():
    F = Frame((-2.6, 2.9), (-1.6, 2.3), 90, 90, (20, 16, 20, 12)); F.axes(); O(F, "lt", 6, 6)
    F.dashed((-2, 1), (2, 1)); F.dashed((-2, 1), (-2, -1)); F.dashed((2, 1), (2, -1)); F.dashed((-2, -1), (2, -1))
    F.dashed((-1, -1), (-1, 0)); F.dashed((1, 1), (1, 0))
    seg(F, (-2.55, 1), (-2, 1)); seg(F, (-2, -1), (-1, -1)); seg(F, (-1, -1), (1, 1)); seg(F, (1, 1), (2, 1)); seg(F, (2, -1), (2.6, -1))
    hollow(F, (-2, 1)); full(F, (-2, -1)); hollow(F, (2, 1)); full(F, (2, -1))
    F.lab((-2, 0), "-2", "rb", -6, -6); F.lab((-1, 0), "-1", "rb", -4, -8); F.lab((1, 0), "1", "lt", 4, 6); F.lab((2, 0), "2", "lt", 6, 6)
    F.lab((0, 1), "1", "rb", -6, -6); F.lab((0, -1), "-1", "rt", -6, 6)
    F.lab((0.9, 1.5), "y=f(x)", "lb", 0, -4)
    return F.render()


def p54b():
    F = Frame((-2.0, 3.1), (-2.5, 2.9), 90, 90, (20, 16, 20, 12)); F.axes(); O(F, "lt", 6, 6)
    F.dashed((-1, 1), (-1, 0)); F.dashed((-1, 1), (1, 1)); F.dashed((1, 1), (1, -2))
    F.polyline([(-1.95, 1), (-1, 1)])
    F.polyline([(-1 + math.cos(t), math.sin(t)) for t in [math.pi / 2 - i * math.pi / 2 / 120 for i in range(121)]])
    seg(F, (0, -2), (1, -2)); seg(F, (1, -2), (2.95, 2.875))
    hollow(F, (0, 0)); full(F, (1, 1)); full(F, (0, -2)); hollow(F, (1, -2))
    F.lab((-1, 0), "-1", "rt", -4, 6); F.lab((1, 0), "1", "lt", 6, 6); F.lab((0, 1), "1", "lb", 6, -6); F.lab((0, -2), "-2", "rc", -10, 0)
    F.lab((2.2, -1.1), "y=g(x)", "lc", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 70
def p70():
    F = Frame((-1.9, 4.2), (-1.2, 3.8), 90, 90, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    F.dashed((0, 3), (1, 3)); F.dashed((0, 2), (1, 2)); F.dashed((1, 3), (1, 0)); F.dashed((0, 1), (2, 1)); F.dashed((2, 1), (2, 0))
    seg(F, (-1.6, -0.6), (1, 2)); seg(F, (1, 3), (2, 1)); seg(F, (2, 0), (4.0, 3.7))
    hollow(F, (1, 2)); full(F, (1, 3)); hollow(F, (2, 1)); full(F, (2, 0))
    F.lab((-1, 0), "-1", "rb", -2, -6); xt(F, 1); xt(F, 2); yt(F, 3); yt(F, 2); yt(F, 1, None, -8, -6)
    F.lab((3.2, 3.5), "y=f(x)", "rc", -16, 0)
    return F.render()


# ---------------------------------------------------------------- 71 (두 그래프)
K = 2 ** (1 / 3)


def f71(x):
    if x <= 1:
        return 2.8 - 0.2 * (x + 1) ** 2
    d = 3 - x
    return math.copysign(abs(d) ** (1 / 3), d) / K


def p71a():
    F = Frame((-1.1, 4.1), (-1.3, 4.5), 90, 90, (20, 16, 20, 12)); F.axes(); O(F)
    F.dashed((0, 2), (1, 2)); F.dashed((0, 1), (1, 1)); F.dashed((1, 2), (1, 0))
    F.curve(f71, -1.05, 1); F.curve(f71, 1.0001, 3.95)
    full(F, (1, 2)); hollow(F, (1, 1))
    xt(F, 1); F.lab((3, 0), "3", "rt", -6, 6); yt(F, 2); yt(F, 1)
    F.lab((1.2, 2.2), "y=f(x)", "lb", 0, -4)
    return F.render()


def g71(x):
    if x < 1:
        return 1 - 0.75 * (1 - x) ** 2
    if x < 2:
        t = x - 1
        return 3 - t + 10.6 * t * (1 - t) ** 2
    return 1 - 2.3 * math.sqrt(x - 2)


def p71b():
    F = Frame((-0.6, 3.2), (-1.3, 4.5), 90, 90, (20, 16, 20, 12)); F.axes(); O(F, "lt", 6, 6)
    F.dashed((0, 3), (1, 3)); F.dashed((0, 2), (2, 2)); F.dashed((0, 1), (2, 1)); F.dashed((1, 3), (1, 0)); F.dashed((2, 2), (2, 0))
    F.curve(g71, -0.45, 0.9999); F.curve(g71, 1, 1.9999); F.curve(g71, 2, 2.92)
    hollow(F, (1, 1)); full(F, (1, 3)); hollow(F, (2, 2)); full(F, (2, 1))
    xt(F, 1, None, -8); F.lab((2, 0), "2", "lt", 6, 6); yt(F, 3); yt(F, 2); yt(F, 1, None, -8, -6)
    F.lab((1.85, 3.6), "y=g(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 73
def p73():
    F = Frame((-1.6, 1.7), (-1.5, 1.6), 140, 140, (20, 16, 20, 12)); F.axes(); O(F)
    F.polyline([(math.cos(t), math.sin(t)) for t in [math.pi / 2 + i * math.pi / 2 / 120 for i in range(121)]])
    F.polyline([(math.cos(t), math.sin(t)) for t in [-math.pi / 2 + i * math.pi / 2 / 120 for i in range(121)]])
    hollow(F, (-1, 0)); hollow(F, (0, 1)); hollow(F, (1, 0)); full(F, (0, -1))
    F.lab((-1, 0), "-1", "ct", 0, 10); F.lab((1, 0), "1", "cb", 0, -10); F.lab((0, 1), "1", "lc", 10, 0); F.lab((0, -1), "-1", "rc", -10, 0)
    F.lab((-0.75, 1.1), "y=f(x)", "rb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 77
def p77():
    s3 = math.sqrt(3)
    B, C, A = (0, 0), (2, 0), (1, s3)
    k = 0.42; D = (A[0] * k, A[1] * k); E = (D[0], 0)
    F = Frame((-0.35, 2.35), (-0.4, 2.0), 250, 250, (20, 16, 20, 12))
    F.poly([D, E, C], SKYC)
    F.polyline([A, B, C, A]); F.seg(D, E); F.seg(D, C)
    right_mark(F, E, C, D, 0.08)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(D, "D", "rc", -10, 0); F.pt(E, "E", "ct", 0, 8)
    return F.render()


# ---------------------------------------------------------------- 78
def p78():
    r = 0.75; s5 = math.sqrt(5)
    C, C2 = (2, 0), (3, 3)
    T = (C[0] + 2 * r / s5, C[1] + r / s5)                  # 직선 l: 2x+y=c, 원 C와 위쪽 접점
    c = 2 * T[0] + T[1]
    R2 = abs(2 * C2[0] + C2[1] - c) / s5
    T2 = (C2[0] - 2 * R2 / s5, C2[1] - R2 / s5)
    l = lambda x: c - 2 * x
    F = Frame((-0.6, 4.7), (-1.1, 4.7), 110, 110, (20, 16, 20, 12)); F.axes(); O(F)
    for (cx, cy), rr in ((C, r), (C2, R2)):
        F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#000" stroke-width="%s"/>' % (F.P(cx, cy) + (rr * F.sx, STROKE)))
    F.seg(((c - 4.55) / 2, 4.55), ((c + 0.95) / 2, -0.95))
    F.seg(C, T); F.seg(C2, T2)
    dot(F, C, R_END); dot(F, C2, R_END)
    M.dim_arc(F, C, T, "r", -1); M.dim_arc(F, T2, C2, "f(r)", -1)
    F.pt(C, "C", "rt", -6, 6); F.lab(C2, r"\mathrm{C}'", "lt", 8, 4)
    F.lab(((c - 4.55) / 2, 4.55), "l", "rt", -8, 0)
    return F.render()


# ---------------------------------------------------------------- 79
def p79():
    m = 1.0
    xa = (m - math.sqrt(m * m + 4)) / 2; A = (xa, xa * xa); B = (-1 / m, 0); H = (xa, 0)
    F = Frame((-2.0, 1.6), (-0.6, 2.6), 150, 150, (20, 16, 20, 12)); F.axes(); O(F, "rt", -6, 6)
    graph(F, lambda x: x * x, -1.6, 1.6)
    F.seg((-1.5, -0.5), (1.55, 2.55)); F.seg(A, H)
    right_mark(F, H, (0, 0), A, 0.07)
    F.pt(A, "A", "cb", 0, -12); F.pt(B, "B", "rb", -4, -6); F.pt(H, "H", "ct", 0, 6); F.pt((0, 1), "P", "lt", 6, 4)
    F.lab((0, 1), "1", "rb", -6, -4); F.lab((1.55, 2.4), "y=x^{2}", "lc", 8, 0)
    return F.render()


PROB = {"skm1_01.png": p01, "skm1_06.png": p06, "skm1_10a.png": p10a, "skm1_10b.png": p10b,
        "skm1_11a.png": p11a, "skm1_11b.png": p11b, "skm1_25.png": p25, "skm1_33.png": p33, "skm1_45.png": p45,
        "skm1_53a.png": p53a, "skm1_53b.png": p53b, "skm1_54a.png": p54a, "skm1_54b.png": p54b, "skm1_70.png": p70,
        "skm1_71a.png": p71a, "skm1_71b.png": p71b, "skm1_73.png": p73, "skm1_77.png": p77, "skm1_78.png": p78,
        "skm1_79.png": p79}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {k: 9000 for k in PROB if k[-5] in "ab" and k[-6].isdigit()}
TW["skm1_71b.png"] = 7400
TW["skm1_06.png"] = 14000
JOIN = {"skm1_10.png": ["skm1_10a.png", "skm1_10b.png"], "skm1_11.png": ["skm1_11a.png", "skm1_11b.png"],
        "skm1_53.png": ["skm1_53a.png", "skm1_53b.png"], "skm1_71.png": ["skm1_71a.png", "skm1_71b.png"]}
SWAP = {"image4": "skm1_01", "image6": "skm1_06", "image7": "skm1_10", "image8": "skm1_11", "image10": "skm1_25",
        "image12": "skm1_33", "image13": "skm1_45", "image14": "skm1_53", "image15": "skm1_54a", "image16": "skm1_54b",
        "image18": "skm1_70", "image19": "skm1_71", "image22": "skm1_73", "image24": "skm1_77", "image25": "skm1_78",
        "image26": "skm1_79"}


def hcat(out, parts, gap=1200):
    from PIL import Image
    ims = [Image.open(os.path.join(HERE, p)).convert("RGBA") for p in parts]
    g = int(round(gap / M.K_HWP))
    W = sum(i.width for i in ims) + g * (len(ims) - 1); H = max(i.height for i in ims)
    c = Image.new("RGBA", (W, H), (255, 255, 255, 0)); x = 0
    for i in ims:
        c.paste(i, (x, (H - i.height) // 2)); x += i.width + g
    c.save(os.path.join(HERE, out))
    return int(round(W * M.K_HWP))


def run(FIGS, TW, JOIN):
    wf = os.path.join(HERE, "sky_widths.json")
    for n in sys.argv[1:] or FIGS:
        if n not in FIGS:
            continue
        w = skyfit.fit(n, FIGS[n], TW.get(n), HERE)
        W = json.load(open(wf)) if os.path.exists(wf) else {}
        W[n] = w; json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
        print(n, w)
    W = json.load(open(wf))
    for out, parts in JOIN.items():
        if all(p in W and os.path.exists(os.path.join(HERE, p)) for p in parts):
            W[out] = hcat(out, parts); print(out, W[out])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    run(FIGS, TW, JOIN)
