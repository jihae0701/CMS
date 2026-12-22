# -*- coding: utf-8 -*-
"""SKYMATH 미적분Ⅰ 2단원(함수의 연속) 문제 그림 (2026-12-22). 스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_skm2.py [파일 …] → 도구/그림/skm2_<번호>.png, 폭 sky_widths.json
문제 그림이라 글씨 1.6배·선 1.4배(extras.bold). 값은 원본 그림의 값(해설의 극한값·함숫값과 맞춰 봄: 22, 23, 24, 32, 33, 39, 43, 48, 49).
- 1  p<q<r<s<t는 1~5 자리, 곡선 높이는 원본 꼴   - 33 x<0 곡선은 y=x²−2 꼴
- 48 y=g(x): x≤0에서 y=x, x>0에서 y=3(x−2)²/4   - 49 x<−1에서 y=3(x+1)²−1, x>1에서 y=2−2(x−1)²
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
from mathfig import Frame
from extras import bold, graph, O
from draw_skm1 import hollow, full, xt, yt, seg, run


def fr(xr, yr, s=90, m=(20, 16, 20, 12)):
    F = Frame(xr, yr, s, s, m); F.axes(); return F


def lerp_curve(F, pts, n=30):
    """점들을 지나는 매끈한 곡선(Catmull-Rom)"""
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n + (i == len(P) - 3)):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    F.polyline(out)


# ---------------------------------------------------------------- 1
def p01():
    F = fr((-0.6, 5.9), (-0.7, 3.9), 80); O(F)
    xs = dict(p=1, q=2, r=3, s=4, t=5)
    for x, y in ((1, 2.3), (2, 1.1), (3, 2.8), (4, 1.7), (5, 3.3)):
        F.dashed((x, y), (x, 0))
    lerp_curve(F, [(1, 2.3), (1.5, 1.85), (2, 1.6)]); lerp_curve(F, [(2, 1.6), (2.55, 2.0), (3, 2.8)])
    lerp_curve(F, [(3, 2.3), (3.5, 1.95), (4, 1.7)]); lerp_curve(F, [(4, 2.5), (4.5, 2.75), (5, 3.3)])
    for p in ((1, 2.3), (2, 1.6), (3, 2.3), (4, 2.5), (5, 3.3)):
        hollow(F, p)
    for p in ((2, 1.1), (3, 2.8), (4, 1.7)):
        full(F, p)
    for k, x in xs.items():
        F.lab((x, 0), k, "ct", 0, 8)
    F.lab((4.6, 3.6), "y=f(x)", "rb", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 22
def p22a():
    F = fr((-2.6, 2.0), (-1.4, 2.1)); O(F, "lt", 6, 6)
    F.dashed((-2, 1), (1, 1)); F.dashed((-2, 1), (-2, 0)); F.dashed((1, 1), (1, 0))
    seg(F, (-2.55, 1.55), (-1, 0)); seg(F, (-1, 1), (0, 0)); seg(F, (0, 0), (1, 1)); seg(F, (1, 0), (1.9, 0.9))
    hollow(F, (-1, 1)); full(F, (-1, 0)); hollow(F, (0, 0)); full(F, (0, 1)); hollow(F, (1, 1)); full(F, (1, 0))
    F.lab((-2, 0), "-2", "ct", 0, 8); F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((1, 0), "1", "ct", 0, 8); F.lab((0, 1), "1", "rb", -6, -4)
    F.lab((1.0, 1.2), "y=f(x)", "lb", 0, -4)
    return F.render()


def p22b():
    F = fr((-2.0, 2.0), (-1.7, 2.1)); O(F, "rb", -6, -6)
    F.dashed((-1, 0), (-1, -1)); F.dashed((-1, -1), (0, -1)); F.dashed((1, 1), (1, 0))
    seg(F, (-1, 1), (1.9, 1)); seg(F, (-1.95, -1), (-1, -1))
    hollow(F, (-1, 1)); full(F, (-1, 0)); hollow(F, (-1, -1))
    F.lab((-1, 0), "-1", "rt", -6, 6); F.lab((1, 0), "1", "ct", 0, 8); F.lab((0, 1), "1", "rb", -6, -4); F.lab((0, -1), "-1", "lc", 8, 0)
    F.lab((0.5, 1.1), "y=g(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 23
def p23a():
    F = fr((-1.6, 2.0), (-1.7, 1.7)); O(F)
    F.dashed((1, 1), (1, -1)); F.dashed((0, -1), (1, -1))
    seg(F, (-1.55, 1), (1, 1)); seg(F, (1, -1), (1.95, -1)); full(F, (1, 1)); hollow(F, (1, -1))
    F.lab((1, 0), "1", "lt", 4, 6); yt(F, 1, None, -8, -10); yt(F, -1)
    F.lab((0.3, 1.1), "y=f(x)", "lb", 0, -4)
    return F.render()


def p23b():
    F = fr((-1.6, 2.0), (-1.7, 1.7)); O(F)
    F.dashed((0, 1), (1, 1)); F.dashed((1, 1), (1, -1))
    seg(F, (1, 1), (1.95, 1)); seg(F, (-1.55, -1), (1, -1)); full(F, (1, 1)); hollow(F, (1, -1))
    F.lab((1, 0), "1", "lt", 4, 6); yt(F, 1); yt(F, -1, None, -8, 10)
    F.lab((1.1, 1.1), "y=g(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 24
def p24a():
    F = fr((-1.9, 1.9), (-1.5, 1.9)); O(F, "rt", -6, 6)
    F.polyline([(-1.8, -0.8), (0, 1), (1.8, -0.8)])
    F.lab((-1, 0), "-1", "rb", -2, -6); F.lab((1, 0), "1", "lb", 2, -6); F.lab((0, 1), "1", "rb", -6, -4)
    F.lab((0.2, -1.0), "y=f(x)", "lt", 0, 0)
    return F.render()


def p24b():
    F = fr((-1.7, 2.0), (-1.5, 2.0)); O(F, "lt", 6, 6)
    F.dashed((-1, 1), (1, 1)); F.dashed((-1, 1), (-1, -1)); F.dashed((1, 1), (1, -1)); F.dashed((-1, -1), (1, -1))
    seg(F, (-1.65, 1), (-1, 1)); seg(F, (-1, -1), (1, 1)); seg(F, (1, -1), (1.95, -1))
    full(F, (-1, 1)); hollow(F, (-1, -1)); hollow(F, (1, 1)); full(F, (1, 0)); hollow(F, (1, -1))
    F.lab((-1, 0), "-1", "rt", -6, 6); F.lab((1, 0), "1", "lt", 6, 6); F.lab((0, 1), "1", "rb", -6, -4); F.lab((0, -1), "-1", "lt", 6, 6)
    F.lab((0.25, 1.25), "y=g(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 32
def p32():
    F = fr((-1.5, 4.6), (-1.5, 3.6), 92); O(F, "lt", 6, 6)
    F.dashed((-1, 2), (2, 2)); F.dashed((-1, 2), (-1, 0)); F.dashed((0, 3), (1, 3)); F.dashed((1, 3), (1, 0))
    F.dashed((0, 1), (4, 1)); F.dashed((2, 2), (2, -1)); F.dashed((0, -1), (2, -1)); F.dashed((4, 1), (4, 0))
    graph(F, lambda x: 2 * x * x, -1, 1); seg(F, (1, 3), (2, 2)); seg(F, (2, -1), (4, 1))
    hollow(F, (-1, 2)); hollow(F, (1, 2)); full(F, (1, 3)); hollow(F, (2, 2)); full(F, (2, 1)); hollow(F, (2, -1)); hollow(F, (4, 1))
    F.lab((-1, 0), "-1", "rt", -4, 6)
    for x in (1, 2, 3, 4):
        F.lab((x, 0), str(x), "lt", 4, 6)
    yt(F, 3); yt(F, 2, None, -8, -10); yt(F, 1, None, -8, -10); yt(F, -1)
    F.lab((1.8, 2.9), "y=f(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 33
def p33():
    F = fr((-2.6, 2.6), (-2.6, 3.2), 92); O(F)
    F.dashed((-2, 2), (1, 2)); F.dashed((-2, 2), (-2, 0)); F.dashed((1, 2), (1, 0))
    graph(F, lambda x: x * x - 2, -2, 0)
    seg(F, (0, -1), (1, 0)); seg(F, (1, 2), (2, 0))
    full(F, (-2, 2)); hollow(F, (0, -2)); full(F, (0, -1)); hollow(F, (1, 0)); full(F, (1, 2)); full(F, (2, 0))
    F.lab((-2, 0), "-2", "rt", -6, 6); F.lab((1, 0), "1", "lt", 4, 6); F.lab((2, 0), "2", "ct", 0, 8)
    F.lab((0, 2), "2", "rb", -6, -4); F.lab((0, -1), "-1", "lc", 10, 0); F.lab((0, -2), "-2", "lc", 10, 0)
    F.lab((0.9, 2.2), "y=f(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 35
def p35():
    F = fr((-1.9, 2.6), (-2.7, 2.6), 92); O(F)
    seg(F, (-1.8, 2.8), (0, 1)); seg(F, (0, -2), (2.5, 0.5))
    hollow(F, (0, 1)); full(F, (0, -2))
    F.lab((0, 1), "1", "lc", 10, 0); F.lab((0, -2), "-2", "rc", -10, 0)
    F.lab((1.0, 1.4), "y=f(x)", "lb", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 38
def p38():
    F = fr((-2.1, 3.4), (-1.2, 2.6), 100); O(F, "lt", 6, 6)
    F.dashed((0, 1), (2, 1)); F.dashed((1, 1), (1, 0)); F.dashed((2, 1), (2, 0))
    F.polyline([(-2.0, -1.0), (0, 1), (1, 0)]); seg(F, (1, 0), (3.3, 2.3))
    hollow(F, (1, 0)); full(F, (1, 1))
    F.lab((-1, 0), "-1", "lt", 4, 6); xt(F, 1); xt(F, 2); F.lab((0, 1), "1", "rb", -6, -4)
    F.lab((3.3, 2.3), "y=f(x)", "rc", -12, -4)
    return F.render()


# ---------------------------------------------------------------- 39
def p39():
    F = fr((-0.9, 4.6), (-0.9, 3.7), 92); O(F, "lt", 6, 6)
    F.dashed((0, 3), (1, 3)); F.dashed((0, 2), (2, 2)); F.dashed((0, 1), (3, 1))
    for x, y in ((1, 3), (2, 2), (3, 1)):
        F.dashed((x, y), (x, 0))
    seg(F, (-0.8, -0.8), (1, 1)); seg(F, (1, 3), (3, 1)); seg(F, (3, 1), (4.5, 2.5))
    hollow(F, (0, 0)); full(F, (0, 2)); full(F, (1, 1)); hollow(F, (1, 3)); hollow(F, (2, 2)); full(F, (2, 1))
    for x in (1, 2, 3):
        F.lab((x, 0), str(x), "ct", 0, 8)
    yt(F, 3); yt(F, 2); yt(F, 1, None, -8, -8)
    F.lab((1.3, 3.0), "y=f(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 43
def p43a():
    F = fr((-1.3, 2.9), (-1.5, 2.6)); O(F)
    F.dashed((0, 2), (1, 2)); F.dashed((1, 2), (1, -1)); F.dashed((0, -1), (1, -1))
    seg(F, (-1.2, 1.2), (1, -1)); seg(F, (1, 2), (2.8, 0.2))
    hollow(F, (1, -1)); full(F, (1, 0)); hollow(F, (1, 2))
    F.lab((1, 0), "1", "lt", 6, 6); yt(F, 2); yt(F, -1)
    F.lab((1.2, 2.2), "y=f(x)", "lb", 0, -4)
    return F.render()


def p43b():
    F = fr((-1.3, 2.9), (-2.8, 1.6)); O(F, "lt", 6, 6)
    F.dashed((0, 1), (1, 1)); F.dashed((1, 1), (1, -2)); F.dashed((0, -2), (1, -2))
    seg(F, (-1.2, -1.2), (1, 1)); seg(F, (1, -2), (2.85, -2.75))
    hollow(F, (1, 1)); full(F, (1, 0)); hollow(F, (1, -2))
    F.lab((1, 0), "1", "lt", 6, 6); F.lab((0, 1), "1", "rc", -8, 0); yt(F, -2)
    F.lab((1.2, 1.1), "y=g(x)", "lb", 0, -4)
    return F.render()


# ---------------------------------------------------------------- 48
def p48a():
    F = fr((-1.1, 3.0), (-0.6, 2.9)); O(F)
    F.dashed((0, 1.8), (1, 1.8)); F.dashed((1, 1.8), (1, 0))
    F.polyline([(-0.9, 1.9), (1, 0), (2.9, 1.9)]); hollow(F, (1, 0)); full(F, (1, 1.8))
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((0, 1.8), "k", "rc", -8, 0)
    F.lab((1.5, 2.45), "y=f(x)", "lb", 0, 0)
    return F.render()


def p48b():
    g = lambda x: 0.75 * (x - 2) ** 2
    F = fr((-3.8, 5.0), (-3.8, 4.4), 62); O(F, "lt", 6, 6)
    F.dashed((-3, -3), (-3, 0)); F.dashed((-3, -3), (0, -3)); F.dashed((0, 3), (4, 3)); F.dashed((4, 3), (4, 0))
    seg(F, (-3.7, -3.7), (0, 0)); graph(F, g, 0, 4.4)
    full(F, (0, 0)); hollow(F, (0, 3))
    F.lab((-3, 0), "-3", "cb", 0, -8); F.lab((2, 0), "2", "ct", 0, 8); F.lab((4, 0), "4", "ct", 0, 8)
    F.lab((0, 3), "3", "rc", -10, 0); F.lab((0, -3), "-3", "lc", 8, 0)
    F.lab((4.3, 3.9), "y=g(x)", "rb", -14, -4)
    return F.render()


# ---------------------------------------------------------------- 49
def p49():
    F = fr((-2.2, 3.0), (-2.6, 3.2), 92); O(F, "lt", 6, 6)
    F.dashed((-1, 0), (-1, -1)); F.dashed((-1, -1), (0, -1)); F.dashed((0, 2), (1, 2)); F.dashed((0, 1), (1, 1)); F.dashed((1, 2), (1, 0))
    graph(F, lambda x: 3 * (x + 1) ** 2 - 1, -2.1, -1); seg(F, (-1, 0), (1, 1)); graph(F, lambda x: 2 - 2 * (x - 1) ** 2, 1, 2.6)
    hollow(F, (-1, -1)); full(F, (-1, 0)); full(F, (1, 1)); hollow(F, (1, 2))
    F.lab((-1, 0), "-1", "cb", 0, -10); F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "lt", 4, 6)
    yt(F, 2); yt(F, 1); F.lab((0, -1), "-1", "lc", 8, 0)
    F.lab((1.2, 2.4), "y=f(x)", "lb", 0, -4)
    return F.render()


PROB = {"skm2_01.png": p01, "skm2_22a.png": p22a, "skm2_22b.png": p22b, "skm2_23a.png": p23a, "skm2_23b.png": p23b,
        "skm2_24a.png": p24a, "skm2_24b.png": p24b, "skm2_32.png": p32, "skm2_33.png": p33, "skm2_35.png": p35,
        "skm2_38.png": p38, "skm2_39.png": p39, "skm2_43a.png": p43a, "skm2_43b.png": p43b, "skm2_48a.png": p48a,
        "skm2_48b.png": p48b, "skm2_49.png": p49}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {k: 9000 for k in PROB if k[-5] in "ab"}
JOIN = {"skm2_%s.png" % n: ["skm2_%sa.png" % n, "skm2_%sb.png" % n] for n in ("22", "23", "24", "43", "48")}
SWAP = {"image3": "skm2_01", "image14": "skm2_22", "image15": "skm2_23", "image16": "skm2_24", "image19": "skm2_32",
        "image20": "skm2_33", "image21": "skm2_35", "image22": "skm2_38", "image25": "skm2_39", "image35": "skm2_43",
        "image38": "skm2_48", "image39": "skm2_49"}

if __name__ == "__main__":
    run(FIGS, TW, JOIN)
