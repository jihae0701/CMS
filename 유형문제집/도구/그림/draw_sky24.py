# -*- coding: utf-8 -*-
"""SKYMATH 대수 2·3·4단원 문제 그림 (2026-12-22). 스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… python3 도구/그림/draw_sky24.py [파일 …] → 도구/그림/sky2_*.png, sky3_*.png, sky4_*.png, 폭 sky_widths.json
문제 그림: 글씨 1.6배·선 1.4배(extras.bold). 답이 드러나는 값은 다른 값의 개형으로 그림:
- 2-43  두 칸: y=16/x 위 P(m, n)(x=2.5로), y=−x+1 (0<x<1) 위 Q(α, β)(x=0.4로), 양 끝 빈 점
- 3-5   y=2^x, y=mx, OP:PQ=1:3이 되는 실제 자리(P의 x=2/3, Q의 x=8/3)
- 3-22  f(x)=log_a(x+1), A(4, 4)(a=5^(1/4), 문제 조건 그대로), 사각형 COBA 연노랑
- 3-25  f, g는 서로 역함수인 개형(밑 1.6으로 그림: 실제 밑 2이면 c가 너무 커짐). a=0.4, d=f(a), b=g⁻¹… 점선 관계는 문제대로
- 3-39  m=n=1.6(답 6과 다르게): f(x)=(1/2)^(x−1.6)+1.6, y=log₂(x−1.6)+1.6, A(0, 1), B(1.6, 2.6), C는 B를 지나는 기울기 −1 직선과의 교점
- 3-44  a=2.6, b=0.6(답 a=3, b=1과 다르게), R(0, 4), P(t, 4), Q, 삼각형 PQR 연분홍
- 3-49  d=1.8: c=2^(−d), e=2^d, b=−log₂d, a=−d (a<b<0<c<1<d<e, 점선 관계는 해설대로)
- 3-53  반지름 1인 원, y=a^x(a^√3=4인 실제 값), A(−√3/2, 1/2), B(0, 1), P(1, 0)
- 3-62  a=12(답 24와 다르게, B가 A 오른쪽 위에 오는 값), A(13, 0)
- 3-63  a=4(답 5와 다르게): A(1, 0), B(1/4, −1), C(4, 1), 삼각형 ABC 연분홍
- 4-9   두 곡선의 실제 교점 A(−2, 1), B(3, 32), y절편 4, 25, a
- 4-46  y=|log₂x|, y=(1/2)^x, y=2^x의 실제 그래프
- 4-47  a=2.2, p=0.8, q=1.7
- 4-52  a=0.45(답 b=4와 다르게): A(a, 2^a+1), B(a, 4^a+1), C(2a, 4^a+1), D(2a, 4^(2a)+1)
- 4-61  f(x)=2^x−1, y=x (0, 0), (1, 1)에서 만남
- 4-63  y=2^x, 2^(x−1), log_(1/2)(x+1), log_(1/2)x의 실제 그래프와 교점 A, B, C
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, DASH, STROKE, LN, right_mark, dot
from extras import bold, graph, sq, pointer, R_END

PINK, YELLOW = "#ffd9e6", "#fff3bf"
L2 = math.log(2)


def O(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def solve(f, lo, hi, n=400):
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        if f(a) == 0:
            return a
        if f(a) * f(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                if f(a) * f(m) <= 0:
                    b = m
                else:
                    a = m
            return (a + b) / 2
    raise ValueError("no root")


def hollow(F, p, r=5):
    x, y = F.P(*p)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (x, y, r))


def vdash(F, x, y):          # 점 (x, y)에서 x축까지 점선
    F.dashed((x, y), (x, 0))


def hdash(F, x, y):          # 점 (x, y)에서 y축까지 점선
    F.dashed((x, y), (0, y))


# ================================================================ 2단원
def p2_43a():
    F = Frame((-0.9, 6.2), (-0.9, 9.4), 46, 46, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, lambda x: 16 / x, 1.75, 6.0)
    P = (2.5, 16 / 2.5); dot(F, P, R_END); F.lab(P, r"\mathrm{P}(m,\ n)", "lc", 14, 0)
    F.lab((2.2, 16 / 1.75), r"y=\dfrac{16}{x}", "lc", 10, 0)
    return F.render()


def p2_43b():
    F = Frame((-0.45, 1.9), (-0.45, 1.95), 190, 190, (20, 16, 20, 12)); F.axes(); O(F)
    F.seg((0, 1), (1, 0), STROKE)
    hollow(F, (0, 1)); hollow(F, (1, 0))
    Q = (0.4, 0.6); dot(F, Q, R_END); F.lab(Q, r"\mathrm{Q}(\alpha,\ \beta)", "lb", 8, -2)
    F.lab((0, 1), "1", "rc", -10, 0); F.lab((1, 0), "1", "ct", 0, 10)
    F.lab((0.12, 0.88), "y=-x+1", "lb", 12, -4)
    return F.render()


# ================================================================ 3단원
def p3_05():
    p, q = 2 / 3, 8 / 3
    m = 2 ** p / p
    F = Frame((-1.3, 3.6), (-0.9, 8.6), 64, 64, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, lambda x: 2 ** x, -1.3, 2.88)
    F.seg((-0.3, -0.3 * m), (3.05, 3.05 * m))
    P, Q = (p, 2 ** p), (q, 2 ** q)
    dot(F, P, R_END); dot(F, Q, R_END)
    F.pt(Q, "Q", "lc", 10, 4)
    s = F.P(p + 0.75, 2 ** p - 0.75)
    F.labels.append((s[0] + 4, s[1] + 4, r"\mathrm{P}", 22, "lc")); pointer(F, (s[0] - 2, s[1]), P, -0.3)
    F.lab((2.88, 2 ** 2.88), "y=2^{x}", "rb", -6, -6)
    F.lab((3.05, 3.05 * m), "y=mx", "lb", 6, -4)
    return F.render()


def p3_22():
    a = 5 ** 0.25
    f = lambda x: math.log(x + 1) / math.log(a)
    F = Frame((-1.3, 8.6), (-1.6, 7.9), 52, 52, (20, 16, 20, 12))
    F.poly([(0, 0), (4, 0), (4, 4), (0, 4)], YELLOW); F.axes(); O(F, "lt", 6, 5)
    graph(F, f, -0.995, 8.2)
    F.seg((-0.9, -0.9), (7.2, 7.2))
    F.seg((4, 0), (4, 4)); F.seg((0, 4), (4, 4))
    right_mark(F, (4, 0), (0, 0), (4, 4), 0.35); right_mark(F, (0, 4), (0, 0), (4, 4), 0.35)
    F.pt((4, 4), "A", "rb", -6, -6); F.pt((4, 0), "B", "ct", 0, 10); F.pt((0, 4), "C", "rc", -10, 0)
    F.lab((7.2, 7.2), "y=x", "lc", 8, 0); F.lab((8.2, f(8.2)), "y=f(x)", "lc", 8, 0)
    return F.render()


def p3_25():
    t = 1.6
    f = lambda x: t ** x
    g = lambda x: math.log(x) / math.log(t)
    a = 0.4; d = f(a); b = t ** d; e = f(b); c = t ** e
    F = Frame((-1.0, 4.4), (-1.6, 4.0), 110, 110, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, f, -1.0, 2.85); graph(F, g, 0.16, 4.3)
    F.dashed((0, d), (b, d)); F.dashed((0, e), (c, e))
    F.dashed((a, d), (a, 0)); F.dashed((b, e), (b, 0)); F.dashed((c, e), (c, 0))
    for x, n in ((a, "a"), (b, "b"), (c, "c")):
        F.lab((x, 0), n, "ct", 0, 10)
    F.lab((0, d), "d", "rc", -10, 0); F.lab((0, e), "e", "rc", -10, 0)
    F.lab((2.85, f(2.85)), "y=f(x)", "lc", 8, 0); F.lab((4.3, g(4.3)), "y=g(x)", "lc", 8, 0)
    return F.render()


def p3_39():
    m = 1.6
    h = lambda x: 0.5 ** x
    f = lambda x: 0.5 ** (x - m) + m
    lg = lambda x: math.log(x - m, 2) + m
    A, B = (0, 1), (m, m + 1)
    xc = solve(lambda x: lg(x) - (B[1] - (x - B[0])), m + 0.01, 8)
    C = (xc, lg(xc))
    F = Frame((-2.6, 9.6), (-1.2, 6.6), 58, 58, (20, 16, 20, 12)); F.axes(); O(F, "lt", 5, 5)
    graph(F, h, -2.05, 9.4); graph(F, f, 0.05, 9.4); graph(F, lg, m + 0.005, 9.4)
    F.seg((-2.0, -1.0), (3.2, 4.2))
    F.seg(A, B); F.seg(B, C); F.seg(A, C)
    F.pt(A, "A", "rc", -12, 4); F.pt(B, "B", "cb", 0, -12); F.pt(C, "C", "lt", 6, 6)
    F.lab((-2.05, h(-2.05)), r"y=\left(\frac{1}{2}\right)^{x}", "lb", -90, -4)
    F.lab((9.4, f(9.4)), "y=f(x)", "rt", 0, 10)
    F.lab((3.2, 4.2), "y=x+1", "lc", 10, 0)
    F.lab((9.4, lg(9.4)), r"y=\log_{2}(x-n)+m", "rb", 0, -10)
    return F.render()

def p3_44():
    a, b = 2.6, 0.6
    E = lambda x: a ** (x + 1) - b + 2
    Lg = lambda x: math.log(x + 1 + b, a) + 2
    t = a * a - 1 - b
    R, P = (0, 4), (t, 4)
    xq = solve(lambda x: E(x) - (4 - (x - t)), 0.01, t)
    Q = (xq, E(xq))
    F = Frame((-2.4, 8.8), (-1.4, 9.4), 52, 52, (20, 16, 20, 12))
    F.poly([R, P, Q], PINK); F.axes(); O(F)
    graph(F, E, -2.4, 1.15); graph(F, Lg, -1.6 + 0.0005, 8.6)
    F.seg((-2.4, 4), (8.6, 4)); F.seg(P, Q); F.seg(R, Q)
    F.pt(R, "R", "rb", -6, -6); F.pt(P, "P", "cb", 0, -10); F.pt(Q, "Q", "lc", 12, 0)
    F.lab((1.15, E(1.15)), "y=a^{x+1}-b+2", "lc", 10, 0)
    F.lab((8.6, 4), r"y=\log_{a}(x+1+b)+2", "rt", 0, 30)
    return F.render()


def p3_49():
    d = 1.8
    c, e, b, a = 2 ** -d, 2 ** d, -math.log2(d), -d
    h = lambda x: 0.5 ** x
    F = Frame((-2.6, 4.4), (-1.0, 4.9), 90, 90, (20, 16, 20, 12)); F.axes(); O(F, "rt", -4, 5)
    graph(F, h, -2.1, 4.3); graph(F, lambda x: math.log2(x), 0.45, 4.3)
    F.seg((-0.9, -0.9), (4.1, 4.1))
    F.dashed((a, e), (e, e)); F.dashed((b, d), (e, d)); F.dashed((c, c), (d, c))
    for x, y in ((a, e), (b, d), (c, c), (d, d), (e, e)):
        F.dashed((x, y), (x, 0))
    F.lab((0, 1), "1", "lb", 6, -4)
    for x, n in ((a, "a"), (b, "b"), (c, "c"), (d, "d"), (e, "e")):
        F.lab((x, 0), n, "ct", 0, 10)
    F.lab((1, 0), "1", "ct", 0, 10)
    F.lab((-2.1, h(-2.1)), r"y=\left(\dfrac{1}{2}\right)^{x}", "cb", 0, -8)
    F.lab((4.1, 4.1), "y=x", "lc", 8, 0)
    F.lab((4.3, math.log2(4.3)), r"y=\log_{2}x", "lc", 8, 0)
    return F.render()


def p3_53():
    k = math.log(4) / math.sqrt(3)              # a = e^k, a^√3 = 4
    f = lambda x: math.exp(k * x)
    A, B, P = (-math.sqrt(3) / 2, 0.5), (0, 1), (1, 0)
    F = Frame((-1.4, 1.6), (-1.3, 1.65), 190, 190, (20, 16, 20, 12)); F.axes(); O(F, "rt", -5, 5)
    F.polyline([(math.cos(2 * math.pi * i / 240), math.sin(2 * math.pi * i / 240)) for i in range(241)])
    graph(F, f, -1.4, 0.48)
    F.seg(A, P); F.seg(B, P)
    F.pt(A, "A", "rb", -8, -6); F.pt(B, "B", "rb", -8, -6); F.pt(P, "P", "lt", 6, 6)
    F.lab((0.48, f(0.48)), "y=a^{x}", "lc", 6, 0)
    return F.render()


def p3_62():
    a = 12.0
    E = lambda x: 3 ** (x - a) - 3
    Lg = lambda x: a * math.log(x - a, 3)
    xb = solve(lambda x: E(x) - Lg(x), a + 1.5, a + 4)
    A, B = (a + 1, 0), (xb, E(xb))
    F = Frame((-1.0, 16.6), (-6.0, 19.0), 34, 22, (20, 16, 20, 12)); F.axes(); O(F, "rt", -5, 5)
    graph(F, E, a - 1.5, 15.2); graph(F, Lg, a + 0.002, 16.4)
    F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "lt", 8, 4)
    xe = solve(lambda x: E(x) - 19.0, a, 16)
    F.lab((xe, 19.0), "y=3^{x-a}-3", "rc", -10, 8)
    F.lab((16.4, Lg(16.4)), r"y=a\log_{3}(x-a)", "lc", 8, 0)
    return F.render()


def p3_63():
    a = 4.0
    f = lambda x: math.log(x, a)
    A, B, C = (1, 0), (1 / a, -1), (a, 1)
    F = Frame((-0.6, 5.4), (-1.6, 1.8), 96, 96, (20, 16, 20, 12))
    F.poly([A, B, C], PINK); F.axes(); O(F, "rt", -5, 5)
    graph(F, f, 0.06, 5.3)
    F.seg(A, B); F.seg(B, C); F.seg(A, C)
    F.pt(A, "A", "cb", -4, -10); F.pt(B, "B", "lt", 6, 2); F.pt(C, "C", "ct", 4, 10)
    F.lab((5.3, f(5.3)), r"y=\log_{a}x", "rb", 0, -8)
    return F.render()


# ================================================================ 4단원
def p4_09():
    f = lambda x: 2 ** (x + 2)
    g = lambda x: -2 ** (3 - x) + 33
    A, B = (-2, 1), (3, 32)
    s = (B[1] - A[1]) / (B[0] - A[0]); ia = A[1] - s * A[0]
    F = Frame((-3.4, 5.6), (-5, 41), 52, 9.6, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, f, -3.4, 3.25); graph(F, g, -1.9, 5.5)
    F.seg((-2.7, ia - 2.7 * s), (3.6, ia + 3.6 * s))
    F.pt(A, "A", "rb", -8, -4); F.pt(B, "B", "rb", -6, -6)
    F.lab((0, 4), "4", "lt", 6, 4); F.lab((0, 25), "25", "rc", -8, 0); F.lab((0, ia), "a", "lt", 6, 4)
    F.lab((3.25, f(3.25)), "y=2^{x+2}", "lc", 8, 0)
    F.lab((3.7, 22), "y=-2^{3-x}+33", "lc", 0, 0)
    return F.render()


def p4_46():
    F = Frame((-1.6, 3.6), (-0.6, 3.7), 150, 150, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, lambda x: abs(math.log2(x)), 0.11, 3.5)
    graph(F, lambda x: 0.5 ** x, -1.5, 3.5)
    graph(F, lambda x: 2 ** x, -1.6, 1.6)
    x1 = solve(lambda x: -math.log2(x) - 0.5 ** x, 0.3, 0.99)
    x2 = solve(lambda x: math.log2(x) - 0.5 ** x, 1.0, 3)
    x3 = solve(lambda x: -math.log2(x) - 2 ** x, 0.1, 0.99)
    F.pt((x1, 0.5 ** x1), "P", "rt", -6, 8); F.pt((x2, 0.5 ** x2), "Q", "cb", -6, -10); F.pt((x3, 2 ** x3), "R", "lc", 10, 0)
    F.lab((0, 1), "1", "rb", -8, -4); F.lab((1, 0), "1", "ct", 0, 10)
    F.lab((1.6, 2 ** 1.6), "y=2^{x}", "lc", 8, 0)
    F.lab((-1.5, 0.5 ** -1.5), r"y=\left(\dfrac{1}{2}\right)^{x}", "lb", -20, -8)
    F.lab((3.5, math.log2(3.5)), r"y=\left|\log_{2}x\right|", "rb", 0, -10)
    return F.render()


def p4_47():
    a, p, q = 2.2, 0.8, 1.7
    f = lambda x: a ** x
    P, Q = (p, f(p)), (q, f(q))
    F = Frame((-0.6, 2.5), (-0.6, 4.6), 130, 130, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, f, -0.6, 1.93)
    for X in (P, Q):
        s = (X[1] - 1) / X[0]
        F.seg((-0.3, 1 - 0.3 * s), (2.35, 1 + 2.35 * s) if 1 + 2.35 * s < 4.5 else ((4.5 - 1) / s, 4.5))
    F.dashed(P, (p, 0)); F.dashed(Q, (q, 0))
    F.pt(P, "P", "lt", 8, 4); F.pt(Q, "Q", "rb", -8, -4)
    F.lab((0, 1), "1", "rb", -6, -4); F.lab((p, 0), "p", "ct", 0, 10); F.lab((q, 0), "q", "ct", 0, 10)
    F.lab((1.93, f(1.93)), "y=a^{x}", "lc", 10, 0)
    return F.render()


def p4_52():
    a = 0.6
    f, g = (lambda x: 2 ** x + 1), (lambda x: 4 ** x + 1)
    A, B, C, D = (a, f(a)), (a, g(a)), (2 * a, g(a)), (2 * a, g(2 * a))
    xg = math.log(6, 4)
    F = Frame((-1.3, 1.95), (-0.6, 7.2), 96, 96, (20, 16, 20, 12)); F.axes(); O(F)
    graph(F, f, -1.3, 1.9); graph(F, g, -1.3, xg)
    F.seg(A, B); F.seg(B, C); F.seg(C, D)
    dot(F, A, R_END)
    F.lab(A, r"\mathrm{A}(a,\ b)", "lt", 8, 6); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lt", 8, 6); F.pt(D, "D", "rc", -8, 0)
    F.lab((0, 2), "2", "rc", -8, -6)
    F.lab((xg, 7), "y=4^{x}+1", "lc", 8, 0); F.lab((1.9, f(1.9)), "y=2^{x}+1", "lc", 8, 0)
    return F.render()


def p4_61():
    f = lambda x: 2 ** x - 1
    F = Frame((-0.9, 2.3), (-0.9, 2.5), 160, 160, (20, 16, 20, 12)); F.axes(); O(F, "lt", 5, 5)
    graph(F, f, -0.9, 1.75)
    F.seg((-0.7, -0.7), (2.15, 2.15))
    F.dashed((1, 1), (1, 0)); F.dashed((1, 1), (0, 1))
    F.lab((0, 1), "1", "rc", -8, 0); F.lab((1, 0), "1", "ct", 0, 10)
    F.lab((1.75, f(1.75)), "y=f(x)", "rc", -8, 0); F.lab((2.15, 2.15), "y=x", "lc", 8, 0)
    return F.render()


def p4_63():
    e1 = lambda x: 2 ** x
    e2 = lambda x: 2 ** (x - 1)
    l1 = lambda x: -math.log2(x + 1)
    l2 = lambda x: -math.log2(x)
    a = solve(lambda x: e1(x) - l1(x), -0.9, 0)
    b = solve(lambda x: e1(x) - l2(x), 0.01, 1)
    c = solve(lambda x: e2(x) - l2(x), 0.01, 1)
    A, B, C = (a, e1(a)), (b, e1(b)), (c, e2(c))
    F = Frame((-1.0, 2.5), (-1.3, 3.2), 170, 170, (20, 16, 20, 40)); F.axes(); O(F, "rt", -6, 6)
    graph(F, e1, -1.0, 1.58); graph(F, e2, -1.0, 2.45)
    graph(F, l1, -0.885, 0.75); graph(F, l2, 0.11, 2.3)
    for X in (A, B, C):
        F.dashed(X, (X[0], 0))
    F.pt(A, "A", "rc", -10, -4); F.pt(B, "B", "cb", 0, -12); F.pt(C, "C", "lc", 10, 2)
    F.lab((a, 0), "a", "ct", 0, 10); F.lab((b, 0), "b", "ct", 0, 10); F.lab((c, 0), "c", "ct", 6, 10)
    F.lab((1.58, 3.0), "y=2^{x}", "lc", 8, 0); F.lab((2.45, e2(2.45)), "y=2^{x-1}", "lc", 8, 0)
    F.lab((0.75, l1(0.75)), r"y=\log_{\frac{1}{2}}(x+1)", "ct", 0, 10)
    F.lab((2.3, l2(2.3)), r"y=\log_{\frac{1}{2}}x", "lc", 8, 0)
    return F.render()


PROB = {"sky2_43a.png": p2_43a, "sky2_43b.png": p2_43b,
        "sky3_05.png": p3_05, "sky3_22.png": p3_22, "sky3_25.png": p3_25, "sky3_39.png": p3_39, "sky3_44.png": p3_44,
        "sky3_49.png": p3_49, "sky3_53.png": p3_53, "sky3_62.png": p3_62, "sky3_63.png": p3_63,
        "sky4_09.png": p4_09, "sky4_46.png": p4_46, "sky4_47.png": p4_47, "sky4_52.png": p4_52, "sky4_61.png": p4_61, "sky4_63.png": p4_63}
FIGS = {k: bold(v) for k, v in PROB.items()}
# 문서 폭: 원래 그림 폭에 맞춤(글자처럼 놓인 큰 그림은 16000까지). 2-43은 두 칸을 옆으로 붙여 한 그림으로
TW = {"sky2_43a.png": 9000, "sky2_43b.png": 9000,
      "sky3_05.png": 10500, "sky3_22.png": 12700, "sky3_25.png": 12100, "sky3_39.png": 17000, "sky3_44.png": 16400,
      "sky3_49.png": 16000, "sky3_53.png": 13000, "sky3_62.png": 15000, "sky3_63.png": 14000,
      "sky4_09.png": 13200, "sky4_46.png": 16000, "sky4_47.png": 11500, "sky4_52.png": 11600, "sky4_61.png": 10700, "sky4_63.png": 16000}
JOIN = {"sky2_43.png": ["sky2_43a.png", "sky2_43b.png"]}


def hcat(out, parts, gap=1200):
    """같은 배율로 찍은 그림을 옆으로 붙인다(사이 gap HWPUNIT). 돌려주는 값: 문서 폭"""
    from PIL import Image
    ims = [Image.open(os.path.join(HERE, p)).convert("RGBA") for p in parts]
    g = int(round(gap / M.K_HWP))
    W = sum(i.width for i in ims) + g * (len(ims) - 1); H = max(i.height for i in ims)
    c = Image.new("RGBA", (W, H), (255, 255, 255, 0)); x = 0
    for i in ims:
        c.paste(i, (x, (H - i.height) // 2)); x += i.width + g
    c.save(os.path.join(HERE, out))
    return int(round(W * M.K_HWP))

if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        W[n] = skyfit.fit(n, FIGS[n], TW.get(n), HERE)
        print(n, W[n])
    for out, parts in JOIN.items():
        if all(p in W for p in parts):
            W[out] = hcat(out, parts); print(out, W[out])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
