# -*- coding: utf-8 -*-
"""SKYMATH 대수 6단원(삼각함수의 그래프 활용) 문제 그림 (2026-12-22). 그림 약속대로 다시 그림(해설 그림은 그대로).
- 6-16 f(x)=sin x (0≤x≤5π/2, k=1로 그린 개형)와 y=3/4
- 6-17 y=tan(2x+π/2)(=−cot2x: 점근선 x=0, π/2, π — 원래 그림은 y축이 점근선이 아니게 잘못 그려져 바로잡음), y=√3
- 6-29 f(x)=2sin(2x−π/2)(원래 그림은 투명 배경이 검게 깨져 있었음)
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, dot
from extras import bold, graph, R_END

PI = math.pi


def O_(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def p16():
    f = math.sin
    a = math.asin(0.75); b = PI - a; g = 2 * PI + a
    F = Frame((-0.5, 8.4), (-1.35, 1.6), 52, 70, (20, 16, 20, 12)); F.axes(); O_(F)
    graph(F, f, 0, 2.5 * PI)
    F.seg((-0.4, 0.75), (8.2, 0.75))
    for x, t in ((a, r"\alpha"), (b, r"\beta"), (g, r"\gamma")):
        F.dashed((x, 0.75), (x, 0)); F.lab((x, 0), t, "ct", 0, 8)
    F.lab((8.2, 0.75), r"y=\dfrac{3}{4}", "lc", 8, 0)
    F.lab((2.5 * PI, 1), "y=f(x)", "cb", 0, -10)
    return F.render()


def p17():
    s3 = math.sqrt(3)
    f = lambda x: -1 / math.tan(2 * x)
    a, b = 5 * PI / 12, 3 * PI / 4
    F = Frame((-1.75, 4.2), (-2.6, 2.9), 60, 50, (20, 16, 20, 12)); F.axes(); O_(F)
    e = 0.17
    for k in (-1, 0, 1, 2):
        lo, hi = k * PI / 2, (k + 1) * PI / 2
        graph(F, f, max(lo + 0.02, -1.7), min(hi - 0.02, 4.15))
    for x in (-PI / 2, PI / 2, PI):
        F.dashed((x, 2.8), (x, -2.5))
    F.seg((-1.7, s3), (4.15, s3))
    F.dashed((a, s3), (a, 0))
    dot(F, (a, s3), R_END); dot(F, (b, 0), R_END)
    F.pt((a, s3), "A", "rb", -6, -4); F.pt((b, 0), "B", "rb", -6, -4)
    F.lab((a, 0), "a", "ct", -4, 8); F.lab((b, 0), "b", "lt", 6, 8)
    F.lab((0, s3), r"\sqrt{3}", "lt", 6, 6)
    F.lab((4.15, s3), r"y=\sqrt{3}", "lc", 8, 0)
    F.lab((PI + 0.08, 2.55), r"y=\tan\left(2x+\dfrac{\pi}{2}\right)", "lc", 0, 0)
    return F.render()


def p29():
    f = lambda x: 2 * math.sin(2 * x - PI / 2)
    F = Frame((-0.5, 7.2), (-2.7, 2.9), 62, 52, (20, 16, 20, 12)); F.axes(); O_(F, "rt", -5, -4)
    graph(F, f, 0, 7.0)
    F.dashed((0, 2), (PI / 2, 2)); F.dashed((0, -2), (PI, -2))
    for x in (PI / 2, 1.5 * PI):
        F.dashed((x, 2), (x, 0))
    for x in (PI, 2 * PI):
        F.dashed((x, -2), (x, 0))
    F.lab((0, 2), "2", "rc", -8, 0); F.lab((0, -2), "-2", "rc", -8, 0)
    F.lab((PI / 2, 0), r"\dfrac{\pi}{2}", "ct", 0, 8); F.lab((1.5 * PI, 0), r"\dfrac{3}{2}\pi", "ct", 0, 8)
    F.lab((PI, 0), r"\pi", "cb", 0, -8); F.lab((2 * PI, 0), r"2\pi", "cb", 0, -8)
    return F.render()


PROB = {"sky6_16.png": p16, "sky6_17.png": p17, "sky6_29.png": p29}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"sky6_16.png": 16000, "sky6_17.png": 16000, "sky6_29.png": 16000}

if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        W[n] = skyfit.fit(n, FIGS[n], TW.get(n), HERE)
        print(n, W[n])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
