# -*- coding: utf-8 -*-
"""SKYMATH 미적분Ⅰ 9단원(정적분의 활용) 문제·개념 그림 (2026-12-22).
스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로). 글씨 1.6배·선 1.4배(extras.bold). 색칠은 연분홍·연하늘.
KATEX_DIR=… CHROME=… python3 도구/그림/draw_skm9.py [파일 …] → skm9_*.png, 폭 sky_widths.json
값(해설과 맞춤):
- 9-3 f(x)=3.2x(x+1)(x−1)² (A 아래, B 위)   - 9-4 x=y²+1   - 9-8 y=−x(x−4), y=x (만나는 점 x=3)
- 9-9 개형 y=2+1.6(x−α)(x−β)(x−γ), α=0.6, β=1.6, γ=2.6   - 9-19 v: 3 (0~2), −3 (4~6), 0 (t=3, 7)
- 9-20 v: 0→a (0~2), a (2~4), 0 (6), −a (8)   - 9-21 v: a (0~2), 0 (3), −a (5), 0 (7), a (9~10)
- 9-22 f(t)=2sin(πt/3), g(t)=2sin(πt/6) (t=2에서 만남)   - 9-23 f(x)=2x³/3−2x²+4, y=6x−14 (x=−3, 3)
- 9-28 y=x²   - 9-29 a=3: y=x²+6x+6   - 9-31 a=6: y=x²−6x+6   - 9-32 f=x³−3x, A(−1, 0), B(−1, 2), 원 C 지름 OB
- 9-33 f: (0,0)−(9,18)−(18,0), g(x)=(x−9)²(x+a) 개형 g(0)=9   - 9-38 f=x(x−1)(x−3)   - 9-39 f=−(x+1)³+8, k=17/4
- 9-40 a=9/4   - 9-41 a=1/3, A(2, 0), B(0, 3), 만나는 점 (3/2, 3/4)   - 9-45 g(x)=∛(x−5)
- 9-46 f(x)=x²/3+2/3, g(x)=√(3x−2)   - 9-51 f(t)=t(6−t)/3, g(t)=2t/3 (a=3, b=4, c=6)
- 9-52 f(t)=2t−2, g(t)=3−t/2   - 9-54 원 중심 (0, 5/4), A(√3/2, 3/4)
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, STROKE
from extras import bold, graph, O, pointer, R_END
from draw_skm1 import hollow, run, hcat

PINK, SKY, YEL = "#ffd9e6", "#d6ecfb", "#fdf0c4"


def fr(xr, yr, sx, sy=None, m=(20, 16, 20, 12)):
    return Frame(xr, yr, sx, sy or sx, m)


def ax(F, xname="x", yname="y"):
    F.axes(xname, yname)


def region(F, f, g, x0, x1, fill, n=120):
    """x0~x1에서 y=f와 y=g 사이 색칠(먼저 그린 것이 위)"""
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    F.poly([(x, f(x)) for x in xs] + [(x, g(x)) for x in reversed(xs)], fill)


def yregion(F, f, g, y0, y1, fill, n=120):
    ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
    F.poly([(f(y), y) for y in ys] + [(g(y), y) for y in reversed(ys)], fill)


def ycurve(F, h, y0, y1, n=200):
    F.polyline([(h(y0 + (y1 - y0) * i / n), y0 + (y1 - y0) * i / n) for i in range(n + 1)])


Z = lambda x: 0


# ---------------------------------------------------------------- 개념 그림
def c9_0a():
    f = lambda x: 0.42 * (x + 0.8) * (x - 3.0) * (x - 5.8) / 3.2
    a, c, b = 0.9, 3.0, 4.6
    F = fr((-1.3, 6.3), (-2.1, 2.9), 72)
    region(F, f, Z, a, c, PINK); region(F, f, Z, c, b, SKY)
    ax(F); O(F, "rt", -6, 6)
    F.seg((a, 0), (a, f(a)), 1.4); F.seg((b, 0), (b, f(b)), 1.4)
    graph(F, f, -1.0, 6.05)
    F.lab((a, 0), "a", "ct", 0, 8); F.lab((c, 0), "c", "rt", -4, 6); F.lab((b, 0), "b", "cb", 0, -8)
    F.lab((1.6, f(1.6)), "y=f(x)", "lb", 10, -10)
    return F.render()


def c9_0b():
    g = lambda y: 0.35 * (y + 0.6) * (y - 1.9) * (y - 4.0)
    c, e, d = 1.0, 1.9, 3.5
    F = fr((-1.8, 3.9), (-1.0, 4.7), 72)
    yregion(F, g, Z, c, e, SKY); yregion(F, g, Z, e, d, PINK)
    ax(F); O(F, "rt", -6, 6)
    F.seg((0, c), (g(c), c), 1.4); F.seg((0, d), (g(d), d), 1.4)
    ycurve(F, g, -0.85, 4.45)
    F.lab((0, c), "c", "rc", -8, 0); F.lab((0, e), "e", "lc", 8, 0); F.lab((0, d), "d", "lc", 8, 0)
    F.lab((g(0.4), 0.4), "x=g(y)", "lc", 10, 0)
    return F.render()


def c9_09():
    f = lambda x: x * x / 3 + 0.5                     # 역함수 g(x)=√(3(x−1/2)), 만나는 점 x=(3±√3)/2
    a, b = (3 - math.sqrt(3)) / 2, (3 + math.sqrt(3)) / 2
    gi = lambda x: math.sqrt(3 * (x - 0.5)) if x >= 0.5 else float("nan")
    F = fr((-0.6, 3.4), (-0.6, 3.4), 110)
    region(F, gi, lambda x: x, a, b, PINK); region(F, lambda x: x, f, a, b, SKY)
    ax(F); O(F, "rt", -6, 6)
    F.seg((-0.4, -0.4), (3.0, 3.0), 1.4)
    graph(F, f, -0.5, 2.9); graph(F, gi, 0.5, 3.3)
    F.dashed((a, a), (a, 0)); F.dashed((b, b), (b, 0))
    dot(F, (a, a), R_END); dot(F, (b, b), R_END)
    F.lab((a, 0), "a", "ct", 0, 8); F.lab((b, 0), "b", "ct", 0, 8)
    F.lab((2.9, f(2.9)), "y=f(x)", "rc", -8, 0); F.lab((3.0, 3.0), "y=x", "lc", 4, 0); F.lab((3.3, gi(3.3)), "y=g(x)", "lt", -24, 14)
    return F.render()


def c9_18():
    a, c, b = 1.1, 3.4, 5.2
    v = lambda t: t if t <= 1.8 else (1.8 - (t - 1.8) * 1.8 / 1.6 if t <= 5.0 else -1.8 + (t - 5.0) * 1.8 / 1.6)
    F = fr((-0.6, 8.0), (-2.2, 2.6), 70)
    region(F, v, Z, a, c, PINK, 200); region(F, v, Z, c, b, SKY, 200)
    ax(F, "t", "v(t)"); O(F, "rt", -6, 6)
    F.seg((a, 0), (a, v(a)), 1.4); F.seg((b, 0), (b, v(b)), 1.4)
    F.polyline([(0, 0), (1.8, 1.8), (5.0, -1.8), (7.6, 1.13)])
    F.lab((a, 0), "a", "ct", 0, 8); F.lab((c, 0), "c", "rt", -2, 6); F.lab((b, 0), "b", "cb", 0, -8)
    F.lab((2.15, 0.65), "A", "cc"); F.lab((4.35, -0.65), "B", "cc")
    return F.render()


# ---------------------------------------------------------------- 문제 그림
def p9_03():
    f = lambda x: 3.2 * x * (x + 1) * (x - 1) ** 2
    F = fr((-1.75, 3.2), (-2.3, 2.6), 130)
    region(F, f, Z, -1, 0, YEL); region(F, f, Z, 0, 1, PINK)
    ax(F); O(F, "lt", 6, 6)
    graph(F, f, -1.33, 1.45)
    F.lab((-1, 0), "-1", "rb", -2, -6); F.lab((1, 0), "1", "ct", 0, 8)
    F.lab((-0.5, -0.36), "A", "cc"); F.lab((0.36, 0.25), "B", "cc")
    F.lab((1.4, f(1.4)), "y=f(x)", "lc", 8, 0)
    return F.render()


def p9_04():
    h = lambda y: y * y + 1
    F = fr((-0.7, 5.6), (-2.2, 3.0), 76)
    yregion(F, h, Z, -1, 2, PINK)
    ax(F); O(F, "rt", -6, 6)
    F.seg((0, 2), (5, 2), 1.4); F.seg((0, -1), (2, -1), 1.4)
    ycurve(F, h, -1.95, 2.25)
    F.lab((0, 2), "2", "rc", -8, 0); F.lab((0, -1), "-1", "rc", -8, 0)
    F.lab((h(2.25), 2.25), "x=y^2+k", "rb", -6, -4)
    return F.render()


def p9_08():
    f = lambda x: -x * (x - 4)
    F = fr((-0.7, 5.2), (-1.0, 5.1), 70)
    region(F, f, lambda x: x, 0, 3, PINK); region(F, lambda x: min(x, f(x)), Z, 0, 4, SKY)
    ax(F); O(F, "lt", 6, 6)
    F.seg((-0.5, -0.5), (4.1, 4.1), 1.4); graph(F, f, -0.15, 4.18)
    F.lab((4, 0), "4", "rt", -4, 6)
    F.lab((1.35, 2.7), "S_1", "cc"); F.lab((2.6, 1.1), "S_2", "cc")
    F.lab((4.1, 4.1), "y=x", "lc", 6, 0); F.lab((4.18, f(4.18)), "y=-x(x-4)", "lt", 0, 10)
    return F.render()


def p9_09():
    al, be, ga = 0.6, 1.6, 2.6
    f = lambda x: 2 + 1.6 * (x - al) * (x - be) * (x - ga)
    F = fr((-0.7, 3.9), (-0.9, 5.4), 130, 80)
    region(F, f, lambda x: 2, al, be, PINK); region(F, lambda x: 2, f, be, ga, PINK)
    ax(F); O(F, "rt", -6, 6)
    F.seg((-0.4, 2), (3.4, 2), 1.4)
    graph(F, f, 0.25, 3.05)
    for x in (al, be, ga):
        F.dashed((x, 2), (x, 0))
    F.lab((al, 0), r"\alpha", "ct", 0, 8); F.lab((be, 0), r"\beta", "ct", 0, 8); F.lab((ga, 0), r"\gamma", "ct", 0, 8)
    F.lab((0, 2), "2", "rb", -6, -4); F.lab((3.4, 2), "y=2", "lc", 6, 0)
    F.lab((-0.6, 6.1), "y=4x^3+ax^2+bx+c", "lc", 0, 0)
    return F.render()


def p9_19():
    F = fr((-0.9, 8.3), (-4.0, 4.2), 52, 40)
    ax(F, "t", "v(t)"); O(F, "rt", -6, 6)
    F.polyline([(0, 3), (2, 3), (4, -3), (6, -3), (7.9, 2.7)])
    F.dashed((2, 3), (2, 0)); F.dashed((4, -3), (4, 0)); F.dashed((6, -3), (6, 0)); F.dashed((4, -3), (0, -3))
    F.lab((0, 3), "3", "rc", -8, 0); F.lab((0, -3), "-3", "rc", -8, 0)
    F.lab((2, 0), "2", "ct", 0, 8); F.lab((3, 0), "3", "lt", 4, 6); F.lab((4, 0), "4", "cb", 0, -8); F.lab((6, 0), "6", "cb", 0, -8)
    F.lab((7, 0), "7", "lt", 4, 6)
    return F.render()


def p9_20():
    a = 2.4
    F = fr((-0.9, 9.2), (-3.6, 3.4), 50, 46)
    ax(F, "t", "v(t)"); O(F, "rt", -6, 6)
    F.polyline([(0, 0), (2, a), (4, a), (8.6, -1.3 * a)])
    F.dashed((2, a), (2, 0)); F.dashed((4, a), (4, 0)); F.dashed((0, a), (2, a)); F.dashed((8, -a), (8, 0)); F.dashed((0, -a), (8, -a))
    F.lab((0, a), "a", "rc", -8, 0); F.lab((0, -a), "-a", "rc", -8, 0)
    F.lab((2, 0), "2", "ct", 0, 8); F.lab((4, 0), "4", "ct", 0, 8); F.lab((6, 0), "6", "rt", -4, 6); F.lab((8, 0), "8", "cb", 0, -8)
    return F.render()


def p9_21():
    a = 2.0
    F = fr((-0.9, 11.6), (-3.1, 3.0), 46, 46)
    ax(F, "t", "v(t)"); O(F, "rt", -6, 6)
    F.polyline([(0, a), (2, a), (3, 0), (5, -a), (9, a), (11.0, a)])
    F.dashed((2, a), (2, 0)); F.dashed((2, a), (9, a)); F.dashed((5, -a), (5, 0)); F.dashed((0, -a), (5, -a))
    F.dashed((9, a), (9, 0)); F.dashed((10, a), (10, 0))
    F.lab((0, a), "a", "rc", -8, 0); F.lab((0, -a), "-a", "rc", -8, 0)
    F.lab((2, 0), "2", "ct", 0, 8); F.lab((3, 0), "3", "ct", 2, 8); F.lab((5, 0), "5", "cb", 0, -8); F.lab((7, 0), "7", "lt", 2, 6)
    F.lab((9, 0), "9", "ct", 0, 8); F.lab((10, 0), "10", "ct", 2, 8)
    return F.render()


def p9_22():
    k = 2.0
    f = lambda t: k * math.sin(math.pi * t / 3)
    g = lambda t: k * math.sin(math.pi * t / 6)
    F = fr((-0.6, 7.0), (-2.4, 2.6), 64)
    ax(F, "t"); O(F, "rt", -6, 6)
    F.dashed((0, k), (3, k)); F.dashed((3, k), (3, 0)); F.dashed((2, g(2)), (2, 0))
    graph(F, f, 0, 6); graph(F, g, 0, 6)
    F.lab((2, 0), "2", "ct", 0, 8); F.lab((3, 0), "3", "lt", 4, 6); F.lab((6, 0), "6", "rb", -2, -6)
    F.lab((4.6, g(4.6)), "y=g(t)", "lb", 8, -4); F.lab((5.2, f(5.2)), "y=f(t)", "lt", 10, 6)
    return F.render()


def p9_23():
    f = lambda x: 2 / 3 * x ** 3 - 2 * x * x + 4
    F = fr((-4.0, 4.6), (-36, 14), 52, 8.6)
    region(F, f, lambda x: 6 * x - 14, -3, 3, SKY)
    ax(F); O(F, "rt", -6, 6)
    F.seg((-3.6, 6 * -3.6 - 14), (4.0, 6 * 4.0 - 14), 1.4)
    graph(F, f, -3.25, 3.85)
    F.dashed((3, 4), (3, 0))
    F.lab((3, 0), "3", "ct", 0, 8)
    F.lab((-1.9, f(-1.9)), "y=f(x)", "rc", -8, 0); F.lab((4.0, 10), "y=6x-14", "lt", 6, 4)
    return F.render()


def p9_28():
    f = lambda x: x * x
    a, b = 0.6, 2.1
    k = ((a ** 3 + b ** 3) / 2) ** (1 / 3)
    F = fr((-1.3, 3.9), (-0.9, 5.2), 120, 60)
    region(F, f, Z, a, b, PINK)
    ax(F); O(F, "rt", -6, 6)
    for x in (a, k, b):
        F.seg((x, 0), (x, 4.9), 1.4)
    graph(F, f, -1.1, 2.2)
    F.lab((a, 0), "x=a", "ct", 0, 8); F.lab((k, 0), "x=k", "ct", 0, 34); F.lab((b, 0), "x=b", "lt", 2, 6)
    F.lab((2.2, 4.84), "y=x^2", "lc", 8, 0)
    return F.render()


def p9_29():
    f = lambda x: x * x + 6 * x + 6
    r1, r2 = -3 - math.sqrt(3), -3 + math.sqrt(3)
    F = fr((-6.4, 2.0), (-3.8, 8.6), 54, 38)
    region(F, Z, f, r1, r2, YEL); region(F, f, Z, r2, 0, PINK)
    ax(F); O(F, "rt", -6, 6)
    graph(F, f, -6.1, 0.4)
    F.lab((-3, -1.4), "A", "cc"); F.lab((-0.36, 1.5), "B", "cc")
    F.lab((-6.1, f(-6.1)), "y=x^2+2ax+6", "cb", 0, -8)
    return F.render()


def p9_31():
    f = lambda x: x * x - 6 * x + 6
    r1, r2 = 3 - math.sqrt(3), 3 + math.sqrt(3)
    F = fr((-0.8, 7.2), (-4.0, 9.4), 46, 34)
    region(F, f, Z, 0, r1, YEL); region(F, Z, f, r1, r2, SKY)
    ax(F); O(F, "rt", -6, 6)
    graph(F, f, -0.25, 6.2)
    F.lab((3, -1.3), r"S_{\mathrm{B}}", "cc"); F.lab((1.4, 3.2), r"S_{\mathrm{A}}", "lc", 0, 0)
    pointer(F, F.P(1.4, 3.0), (0.45, 1.3), 0.12)
    F.lab((6.2, f(6.2)), "y=x^2-6x+a", "rb", 4, -6)
    return F.render()


def p9_32():
    f = lambda x: x ** 3 - 3 * x
    A, B = (-1, 0), (-1, 2)
    C, r = (-0.5, 1.0), math.sqrt(1.25)
    F = fr((-2.4, 2.6), (-2.6, 3.2), 74)
    n = 120
    t0 = math.pi - math.atan(2)                       # B에서 A를 지나 O까지 반원(지름 OB)
    arc = [(C[0] + r * math.cos(t0 + math.pi * i / n), C[1] + r * math.sin(t0 + math.pi * i / n)) for i in range(n + 1)]
    F.poly(arc + [(-i / n, f(-i / n)) for i in range(n + 1)], PINK)
    ax(F); O(F, "rt", -4, 6)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#000" stroke-width="1.4"/>' % (F.P(*C) + (r * F.sx,)))
    F.seg((-1, -2.4), (-1, 3.0), 1.4)
    graph(F, f, -2.15, 2.12)
    dot(F, B, R_END)
    F.pt(A, "A", "rt", -4, 6); F.pt(B, "B", "rb", -4, -6); F.lab((C[0] + r * 0.707, C[1] + r * 0.707), "C", "lb", 4, -2)
    F.lab((-1, -2.4), "x=a", "rt", -4, 0); F.lab((2.12, f(2.12)), "y=f(x)", "lc", 6, 0)
    return F.render()


def p9_33a():
    F = fr((-1.5, 20.5), (-2.4, 21.5), 10.5)
    ax(F); O(F, "rt", -6, 6)
    F.polyline([(-1.0, -2.0), (9, 18), (19.2, -2.4)])
    F.dashed((0, 18), (9, 18)); F.dashed((9, 18), (9, 0))
    F.lab((0, 18), "18", "rc", -8, 0); F.lab((9, 0), "9", "ct", 0, 8); F.lab((18, 0), "18", "rt", -4, 6)
    F.lab((9, 18), "y=f(x)", "lb", 14, -2)
    return F.render()


def p9_33b():
    g = lambda x: (x - 9) ** 2 * (x + 9) / 81
    F = fr((-11.5, 15.5), (-2.4, 21.5), 8.6, 10.5)
    region(F, g, Z, 0, 9, SKY)
    ax(F); O(F, "rt", -6, 6)
    graph(F, g, -9.6, 14.2)
    F.lab((0, 9), "9", "rb", -6, -4); F.lab((9, 0), "9", "ct", 0, 8)
    F.lab((14.2, g(14.2)), "y=g(x)", "rc", -10, 0)
    return F.render()


def p9_38():
    f = lambda x: x * (x - 1) * (x - 3)
    F = fr((-0.8, 4.4), (-2.6, 3.0), 86)
    region(F, f, Z, 0, 1, YEL); region(F, Z, f, 1, 3, SKY)
    ax(F); O(F, "rb", -4, -6)
    graph(F, f, -0.4, 3.32)
    F.lab((1, 0), "1", "ct", 2, 8); F.lab((3, 0), "3", "rt", -4, 6)
    F.lab((0.48, 0.2), "A", "cc"); F.lab((2.1, -1.0), "B", "cc")
    F.lab((3.32, f(3.32)), "y=f(x)", "lc", 6, 0)
    return F.render()


def p9_39():
    f = lambda x: -(x + 1) ** 3 + 8
    k = 17 / 4
    xk = 15 ** (1 / 3) / 4 ** (1 / 3) - 1
    F = fr((-2.4, 2.2), (-1.0, 10.2), 92, 30)
    region(F, f, lambda x: k, 0, xk, SKY); region(F, lambda x: k, f, xk, 1, SKY)
    ax(F); O(F, "rt", -6, 6)
    F.seg((-2.3, k), (1.9, k), 1.4); F.seg((1, -0.8), (1, 9.8), 1.4)
    graph(F, f, -2.2, 1.08)
    dot(F, (1, 0), R_END)
    F.lab((0, 7), "7", "rb", -6, -2); F.pt((1, 0), "A", "lt", 6, 4)
    F.lab((1.9, k), "y=k", "lc", 6, 0); F.lab((1, 9.8), "l", "lc", 6, 0)
    F.lab((-1.7, f(-1.7)), "y=f(x)", "ct", 0, 12)
    F.lab((-0.9, 5.2), "S_1", "cc"); pointer(F, F.P(-0.75, 5.0), (0.2, 5.4), 0.12)
    F.lab((1.6, 2.2), "S_2", "cc"); pointer(F, F.P(1.45, 2.5), (0.8, 3.6), 0.12)
    return F.render()


def p9_40():
    a = 9 / 4
    f1, f2 = lambda x: a * x * x, lambda x: x * x / 4
    F = fr((-3.8, 4.6), (-0.7, 3.6), 100)
    region(F, lambda x: 1, f2, -2, 2, SKY)
    ax(F); O(F, "rt", -6, 6)
    F.seg((-3.6, 1), (3.4, 1), 1.4)
    graph(F, f2, -3.6, 3.6); graph(F, f1, -1.2, 1.2)
    F.lab((0, 1), "1", "rb", -6, -4)
    F.lab((1.2, f1(1.2)), "y=ax^2", "lc", 6, 0); F.lab((-3.6, f2(-3.6)), r"y=\dfrac{1}{4}x^2", "rc", -8, 0)
    F.lab((3.4, 1), "y=1", "lc", 6, 0)
    return F.render()


def p9_41():
    a = 1 / 3
    f = lambda x: a * x * x
    L = lambda x: -1.5 * x + 3
    F = fr((-0.6, 4.2), (-0.8, 4.2), 90)
    region(F, L, f, 0, 1.5, SKY); region(F, lambda x: min(f(x), L(x)), Z, 0, 2, YEL)
    ax(F); O(F, "rt", -6, 6)
    F.seg((-0.3, L(-0.3)), (2.45, L(2.45)), 1.4); graph(F, f, -0.6, 3.5)
    dot(F, (2, 0), R_END); dot(F, (0, 3), R_END)
    F.pt((2, 0), "A", "rt", -4, 6); F.pt((0, 3), "B", "rc", -8, 0)
    F.lab((0.42, 1.25), "S_1", "cc"); F.lab((1.45, 0.3), "S_2", "cc")
    F.lab((3.5, f(3.5)), "y=ax^2", "rc", -10, 0)
    return F.render()


def p9_45():
    g = lambda x: math.copysign(abs(x - 5) ** (1 / 3), x - 5)
    F = fr((-1.5, 38), (-0.7, 4.0), 7.0, 30)
    ax(F); O(F, "rt", -6, 6)
    F.dashed((0, 3), (32, 3)); F.dashed((32, 3), (32, 0))
    F.polyline([(5 + 31.5 * (i / 300) ** 3, g(5 + 31.5 * (i / 300) ** 3)) for i in range(301)])
    F.lab((0, 3), "3", "rc", -8, 0); F.lab((5, 0), "5", "ct", 0, 8); F.lab((32, 0), "32", "ct", 0, 8)
    F.lab((36.5, g(36.5)), "y=g(x)", "rb", 0, -8)
    return F.render()


def p9_46():
    f = lambda x: x * x / 3 + 2 / 3
    g = lambda x: math.sqrt(3 * x - 2) if x >= 2 / 3 else float("nan")
    F = fr((-0.5, 5.0), (-0.5, 4.0), 92)
    region(F, f, Z, 0, 2 / 3, YEL); region(F, f, g, 2 / 3, 1, YEL)
    region(F, g, f, 1, 2, SKY)
    ax(F); O(F, "rt", -6, 6)
    graph(F, f, 0, 3.2); graph(F, g, 2 / 3, 4.0)
    F.dashed((1, 1), (1, 0)); F.dashed((2, 2), (2, 0))
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "ct", 0, 8)
    F.lab((0.45, 0.4), "A", "cc"); F.lab((1.1, 2.3), "B", "cc"); pointer(F, F.P(1.1, 2.15), (1.5, 1.6), 0.12)
    F.lab((3.2, f(3.2)), "y=f(x)", "rc", -10, 0); F.lab((4.0, g(4.0)), "y=g(x)", "lt", 4, 6)
    return F.render()


def p9_51():
    f = lambda t: t * (6 - t) / 3
    g = lambda t: 2 * t / 3
    F = fr((-0.6, 7.6), (-0.9, 4.9), 70)
    ax(F, "t"); O(F, "rt", -6, 6)
    F.dashed((3, 3), (3, 0)); F.dashed((4, g(4)), (4, 0)); F.dashed((6, 4), (6, 0))
    graph(F, f, 0, 6); F.seg((0, 0), (6, 4), STROKE)
    F.lab((3, 0), "a", "ct", 0, 8); F.lab((4, 0), "b", "ct", 0, 8); F.lab((6, 0), "c", "ct", 0, 8)
    F.lab((3, 3), "y=f(t)", "cb", 0, -8); F.lab((6, 4), "y=g(t)", "lb", 4, -4)
    return F.render()


def p9_52():
    f = lambda t: 2 * t - 2
    g = lambda t: 3 - t / 2
    F = fr((-0.8, 8.0), (-2.4, 5.4), 64)
    ax(F, "t"); O(F, "rt", -6, 6)
    F.seg((0, f(0)), (3.4, f(3.4)), STROKE); F.seg((0, g(0)), (7.6, g(7.6)), STROKE)
    dot(F, (2, 2), R_END)
    F.lab((1, 0), "1", "lt", 4, 6); F.lab((6, 0), "6", "cb", 0, -8)
    F.lab((2, 2), "(2,\\,2)", "lc", 10, 0)
    F.lab((3.4, f(3.4)), "y=f(t)", "lc", 6, 0); F.lab((7.6, g(7.6)), "y=g(t)", "rt", 0, 8)
    return F.render()


def p9_53():
    a, b, c, d = 2.4, 3.2, 4.9, 5.6
    v = lambda t: 0.65 * math.sqrt(t) * math.exp(-0.3 * t) * (a - t) * (c - t)
    F = fr((-0.6, 6.4), (-1.3, 3.7), 70)
    ax(F, "t"); O(F, "rt", -6, 6)
    F.dashed((b, v(b)), (b, 0)); F.dashed((d, v(d)), (d, 0))
    graph(F, v, 0, d)
    F.lab((a, 0), "a", "rt", -2, 6); F.lab((b, 0), "b", "cb", 0, -8); F.lab((c, 0), "c", "rt", -2, 6); F.lab((d, 0), "d", "ct", 2, 8)
    F.lab((4.6, 3.4), "y=v(t)", "cc")
    return F.render()


def p9_54():
    Cy = 5 / 4
    A = (math.sqrt(3) / 2, 3 / 4); B = (-A[0], A[1])
    F = fr((-1.8, 1.9), (-0.6, 3.0), 120)
    n = 120
    t0, t1 = -math.pi / 6, -5 * math.pi / 6                # A에서 P를 지나 B까지 아래 호
    arc = [(math.cos(t), Cy + math.sin(t)) for t in [t0 + i * (t1 - t0) / n for i in range(n + 1)]]
    F.poly(arc + [(-A[0] + 2 * A[0] * i / n, (-A[0] + 2 * A[0] * i / n) ** 2) for i in range(n + 1)], SKY)
    ax(F); O(F, "rt", -6, 6)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#000" stroke-width="%s"/>' % (F.P(0, Cy) + (F.sx, STROKE)))
    graph(F, lambda x: x * x, -1.62, 1.62)
    F.seg((0, Cy), A, 1.4); dot(F, (0, Cy), R_END)
    M.dim_arc(F, (0, Cy), A, "1", 1, bulge=12)
    F.pt((0, Cy), "C", "rc", -8, 0); F.pt(A, "A", "lt", 6, 2); F.pt(B, "B", "rt", -6, 2); F.pt((0, Cy - 1), "P", "lb", 4, -4)
    F.lab((1.62, 2.62), "y=x^2", "rc", -10, 0)
    return F.render()


PROB = {"skm9_00a.png": c9_0a, "skm9_00b.png": c9_0b, "skm9_09c.png": c9_09, "skm9_18c.png": c9_18,
        "skm9_03.png": p9_03, "skm9_04.png": p9_04, "skm9_08.png": p9_08, "skm9_09.png": p9_09,
        "skm9_19.png": p9_19, "skm9_20.png": p9_20, "skm9_21.png": p9_21, "skm9_22.png": p9_22, "skm9_23.png": p9_23,
        "skm9_28.png": p9_28, "skm9_29.png": p9_29, "skm9_31.png": p9_31, "skm9_32.png": p9_32,
        "skm9_33a.png": p9_33a, "skm9_33b.png": p9_33b, "skm9_38.png": p9_38, "skm9_39.png": p9_39, "skm9_40.png": p9_40,
        "skm9_41.png": p9_41, "skm9_45.png": p9_45, "skm9_46.png": p9_46, "skm9_51.png": p9_51, "skm9_52.png": p9_52,
        "skm9_53.png": p9_53, "skm9_54.png": p9_54}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"skm9_23.png": 13000, "skm9_40.png": 14000, "skm9_33a.png": 9000, "skm9_33b.png": 9000, "skm9_45.png": 16000, "skm9_21.png": 13000}
JOIN = {"skm9_33.png": ["skm9_33a.png", "skm9_33b.png"]}
SWAP = {"image2": "skm9_00a", "image3": "skm9_00b", "image5": "skm9_03", "image6": "skm9_04", "image12": "skm9_08",
        "image13": "skm9_09", "image15": "skm9_09c", "image23": "skm9_18c", "image24": "skm9_19", "image25": "skm9_20",
        "image26": "skm9_21", "image28": "skm9_22", "image29": "skm9_23", "image36": "skm9_28", "image37": "skm9_29",
        "image45": "skm9_31", "image46": "skm9_32", "image48": "skm9_33", "image53": "skm9_38", "image55": "skm9_39",
        "image57": "skm9_40", "image58": "skm9_41", "image63": "skm9_45", "image65": "skm9_46", "image69": "skm9_51",
        "image71": "skm9_52", "image72": "skm9_53", "image74": "skm9_54"}

if __name__ == "__main__":
    run(FIGS, TW, JOIN)
