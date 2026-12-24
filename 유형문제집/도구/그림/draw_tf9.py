# -*- coding: utf-8 -*-
"""TF 대수 실전 9단원 '삼각함수의 그래프' 문제·개념 그림 (2026-12-24).
python 도구/그림/draw_tf9.py [이름 …] → 도구/그림/tf9_*.png, 문서 폭은 tf9_widths.json
해설 그림은 원본 그대로 두되 s17(직선 식이 y=10/3x로 잘못 적힘)만 다시 그림. 개념 그림의 α, β 값도 바로잡음.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold
from draw_tf6 import shoot, xl, yl
from draw_alg3 import cv, O
from mathfig import dot, right_mark, DASH, STROKE, LN
from extras import R_END
from draw_alg7 import polar, lerp, circle, lines, names, ang, dims
from draw_sky5 import arcpx, labpx
pi, sin, cos, tan = math.pi, math.sin, math.cos, math.tan
SKY = "#d6ecfb"
MG = (40, 34, 40, 34)
WD = (40, 40, 130, 40)


def fr_(t, n, neg=False): return (r"-" if neg else "") + r"\dfrac{%s}{%s}" % (t, n)


def q06():
    F = Frame((-1.35, 3.6), (-2.7, 2.9), 62, 42, MG); F.axes(); F.pt((0, 0), "O", "lt", 6, 5)
    cv(F, lambda x: -2 * sin(pi * x), -1, 3)
    F.dashed((-1, 2), (3.3, 2)); F.dashed((-1, -2), (3.3, -2)); F.lab((0, 2), "2", "lb", 6, -4); F.lab((0, -2), "-2", "rt", -7, 3)
    F.lab((-1, 0), "-1", "rt", -2, 7); F.lab((1, 0), "1", "rt", -5, 7); F.lab((2, 0), "2", "rt", -5, 7); F.lab((3, 0), "3", "lt", 5, 7)
    return F.render()


def q07():
    F = Frame((-.7, 3.8), (-.7, 2.6), 76, 76, MG); F.axes(); F.pt((0, 0), "O", "lt", 6, 7)
    cv(F, sin, 0, pi); cv(F, lambda x: x, -.55, 2.25); xl(F, pi, r"\pi")
    F.lab((2.25, 2.25), "y=x", "lc", 8, 0); F.lab((2.2, sin(2.2)), r"y=\sin x", "lb", 8, -4)
    return F.render()


def q08():
    F = Frame((-1.1, 1.1), (-1.1, 1.1), 135, 135, MG); C = (0, 0); A, B = (1, 0), polar(C, .8, 128)
    circle(F, C, 1); circle(F, C, .8); lines(F, A, C, B, A); dot(F, C, R_END); dot(F, A, R_END); dot(F, B, R_END)
    F.pt(C, "O", "rt", -5, 5); F.pt(A, "A", "lc", 8, 0); F.pt(B, "B", "rb", -4, -20)
    dims(F, C, A, r"100\,\mathrm{m}", (0, 1), .22); dims(F, B, C, r"80\,\mathrm{m}", A, .22); ang(F, A, B, C, r"\theta", r=48, far=66)
    return F.render()


def q10():
    F = Frame((-.35, 1.7), (-.5, 4.3), 90, 46, WD); a = pi / 3
    F.poly([(a * i / 60, tan(a * i / 60)) for i in range(61)] + [(a * i / 60, tan(a * i / 60) + 2) for i in range(60, -1, -1)], SKY); F.axes(); F.pt((0, 0), "O", "rt", -5, 5)
    cv(F, tan, 0, 1.24); cv(F, lambda x: tan(x) + 2, 0, 1.13); F.seg((a, 0), (a, 4.2)); xl(F, a, fr_(r"\pi", 3)); yl(F, 2, "2")
    F.lab((1.24, tan(1.24)), r"y=\tan x", "lc", 8, 8); F.lab((1.13, tan(1.13) + 2), r"y=\tan x+2", "lc", 8, 0)
    return F.render()


def q19():
    F = Frame((-1.4, 1.6), (-1.35, 1.45), 85, 85, MG); F.axes(); C = (0, 0); P = polar(C, 1, 46)
    circle(F, C, 1); lines(F, C, P); dot(F, P, R_END); arcpx(F, C, 0, 46, 22); labpx(F, C, 21, 46, r"\theta"); F.pt(C, "O", "rt", -5, 5)
    F.lab(P, r"\mathrm{P}(x,\;y)", "lb", 6, -2); F.lab((1, 0), "1", "lt", 5, 6); F.lab((0, 1), "1", "lb", 6, -5)
    return F.render()


def q32():
    F = Frame((-.35, 3.7), (-1.35, 1.6), 82, 62, WD); F.axes(); O(F); k = cos(pi * 2 / 9)
    cv(F, lambda x: cos(pi * x), 0, 3); F.seg((0, k), (3.2, k)); yl(F, 1, "1")
    for x, t in ((2 / 9, "a"), (16 / 9, "4b"), (20 / 9, "5b")): F.dashed((x, 0), (x, k)); xl(F, x, t)
    F.lab((3, 0), "3", "lt", 5, 8); F.lab((3.2, k), "y=k", "lc", 8, 0); F.lab((2, 1), r"y=\cos\pi x", "lb", 6, -6)
    return F.render()


def q38():
    F = Frame((-1.0, 4.3), (-3.6, 3.9), 62, 26, MG); F.axes(); F.pt((0, 0), "O", "rt", -5, 5)
    f = lambda x: 3 * sin(2 * x - pi / 3); cv(F, f, -.75, 3.95)
    F.dashed((0, 3), (3.95, 3)); F.dashed((0, -3), (3.95, -3)); yl(F, 3, "3"); F.lab((0, -3), "-3", "rt", -8, 6)
    F.lab((pi / 6, 0), fr_(r"\pi", 6), "lt", 5, 8); F.lab((2 * pi / 3, 0), r"\dfrac{2}{3}\pi", "rt", -4, 8); F.lab((3.67, 3), r"y=a\sin(bx-c)", "cb", 0, -10)
    return F.render()


def q39():
    F = Frame((-.35, 7.4), (-1.4, 1.75), 48, 56, WD); F.axes(); O(F); a = .62; s = math.asin(a)
    cv(F, sin, 0, 6.9); F.seg((0, a), (7.1, a)); F.seg((0, -a), (7.1, -a)); yl(F, a, "a"); yl(F, -a, "-a")
    for x, t in ((s, r"\alpha"), (pi - s, r"\beta")): F.dashed((x, 0), (x, a)); xl(F, x, t)
    for x, t in ((pi + s, r"\gamma"), (2 * pi - s, r"\delta")): F.dashed((x, 0), (x, -a)); F.lab((x, 0), t, "cb", 0, -7)
    F.lab((7.1, a), "y=a", "lc", 8, 0); F.lab((7.1, -a), "y=-a", "lc", 8, 0); F.lab((pi / 2, 1), r"y=\sin\dfrac{k}{2}x", "lb", 26, -4)
    return F.render()


def s17():
    F = Frame((-4.3, 4.5), (-1.45, 1.7), 92, 84, (40, 60, 130, 60)); F.axes(); F.pt((0, 0), "O", "lt", 6, 6)
    cv(F, lambda x: sin(pi * x), -4, 4, 480); cv(F, lambda x: .3 * x, -4, 4)
    F.dashed((-4, 1), (4.1, 1)); F.dashed((-4, -1), (4.1, -1)); F.lab((0, 1), "1", "rb", -6, -5); F.lab((0, -1), "-1", "lt", 5, 5)
    for x in (-4, -3, -2, -1, 1, 2, 3, 4): F.lab((x, 0), str(x), *(("lt", 5, 7) if x % 2 == 0 else ("rt", -5, 7) if x > 0 else ("lb", 5, -6))) if x != 4 else F.lab((x, 0), "4", "lb", 5, -5)
    F.dashed((10 / 3, 0), (10 / 3, 1)); F.lab((10 / 3, 1), r"\left(\dfrac{10}{3},\;1\right)", "cb", -6, -8); F.dashed((-10 / 3, 0), (-10 / 3, -1)); F.lab((-10 / 3, -1), r"\left(-\dfrac{10}{3},\;-1\right)", "ct", 0, 10)
    F.lab((4, 1.2), r"y=\dfrac{3}{10}x", "lc", 8, 0); F.lab((-3.5, 1), r"y=\sin\pi x", "cb", 0, -8)
    return F.render()


def wave(f, t, z):
    def g():
        F = Frame((-2.1, 7.6), (-1.5, 1.7), 62, 62, WD); F.axes(); F.pt((0, 0), "O", "lt", 6, 6)
        cv(F, f, -1.9, 7.1); F.dashed((-1.9, 1), (7.1, 1)); F.dashed((-1.9, -1), (7.1, -1)); F.lab((0, 1), "1", "rb", -7, -3); F.lab((0, -1), "-1", "rt", -7, 3) if z else F.lab((0, -1), "-1", "lt", 5, 4)
        T = [(-pi / 2, fr_(r"\pi", 2, True)), (pi / 2, fr_(r"\pi", 2)), (pi, r"\pi"), (3 * pi / 2, r"\dfrac{3}{2}\pi"), (2 * pi, r"2\pi")]
        for x, s in T:
            if z and abs(f(x)) < .01: F.lab((x, 0), s, "lt" if f(x + .1) > 0 else "rt", 6 if f(x + .1) > 0 else -6, 7)
            elif not z and abs(f(x)) < .01: F.lab((x, 0), s, "lb" if f(x + .1) > 0 and False else ("lt" if f(x + .1) > 0 else "rt"), 5 if f(x + .1) > 0 else -5, 7)
            else:
                xl(F, x, s) if f(x) > 0 else F.lab((x, 0), s, "cb", 0, -6)
        F.lab((7.1, f(7.1)), t, "lc", 8, 0)
        return F.render()
    return g


def c_tan():
    F = Frame((-2.2, 7.0), (-2.3, 2.6), 62, 42, MG); F.axes(); F.pt((0, 0), "O", "lt", 6, 5)
    for c in (0, pi):
        cv(F, tan, c - 1.13, c + 1.13)
    cv(F, tan, 2 * pi - 1.13, 6.75); F.lab((2 * pi, 0), r"2\pi", "lt", 6, 7)
    for x, s, k in ((-pi / 2, fr_(r"\pi", 2, True), 0), (pi / 2, fr_(r"\pi", 2), 0), (3 * pi / 2, r"\dfrac{3}{2}\pi", 0)): F.dashed((x, -2.2), (x, 2.2)); F.lab((x, 0), s, "lt", 4, 6)
    F.lab((pi, 0), r"\pi", "lt", 6, 7); F.lab((pi + 1.13, 2.2), r"y=\tan x", "cb", -10, -6)
    return F.render()


def unit(kind):
    def g():
        F = Frame((-1.4, 1.5), (-1.35, 1.45), 112, 112, WD); F.axes(); C = (0, 0); circle(F, C, 1)
        a, b = {"s": (30, 150), "c": (60, 300), "t": (45, 225)}[kind]; P, Q = polar(C, 1, a), polar(C, 1, b)
        if kind == "s": lines(F, C, P); lines(F, C, Q); F.dashed((-1.2, .5), (1.2, .5)); F.lab((1.2, .5), r"y=\dfrac{1}{2}", "lc", 7, 0)
        if kind == "c": lines(F, C, P); lines(F, C, Q); F.dashed((.5, -1.2), (.5, 1.2)); F.lab((.5, 1.2), r"x=\dfrac{1}{2}", "lc", 7, 0)
        if kind == "t": cv(F, lambda x: x, -1.05, 1.05); F.dashed((1, 0), (1, 1)); F.lab((1, 1), r"(1,\;1)", "lb", 4, -2); dot(F, (1, 1), R_END)
        arcpx(F, C, 0, a, 40); labpx(F, C, {"s": 15, "c": 28, "t": 22}[kind], 78 if kind == "s" else 58, r"\alpha"); arcpx(F, C, 0, b, 24)
        labpx(F, C, {"s": 112, "c": 150, "t": 135}[kind], 46, r"\beta")
        F.pt(C, "O", "rt" if kind != "t" else "lt", (-6 if kind == "s" else -20) if kind != "t" else 5, 6 if kind != "c" else 16); F.lab((1, 0), "1", "lt", 5, 5); F.lab((-1, 0), "-1", "rt", -4, 5); F.lab((0, 1), "1", "lb", 5, -5); F.lab((0, -1), "-1", "rt", -5, 4)
        return F.render()
    return g


def sol(kind):
    def g():
        F = Frame((-.5, 7.2), (-1.45, 1.75), 56, 62, WD); F.axes(); O(F)
        a, b, y = {"s": (pi / 6, 5 * pi / 6, .5), "c": (pi / 3, 5 * pi / 3, .5), "t": (pi / 4, 5 * pi / 4, 1)}[kind]
        if kind == "s": cv(F, sin, 0, 2 * pi); F.lab((pi, 0), r"\pi", "lb", 4, -4); F.lab((1.9, sin(1.9)), r"y=\sin x", "lb", 10, -4)
        if kind == "c": cv(F, cos, 0, 2 * pi); F.lab((pi, 0), r"\pi", "cb", 0, -6); F.lab((2 * pi, 1), r"y=\cos x", "cb", -14, -8); yl(F, 1, "1")
        if kind == "t":
            cv(F, tan, 0, .98); cv(F, tan, pi - .93, pi + .98); cv(F, tan, 2 * pi - .93, 2 * pi)
            for x, s in ((pi / 2, fr_(r"\pi", 2)), (3 * pi / 2, r"\dfrac{3}{2}\pi")): F.dashed((x, -1.35), (x, 1.5)); F.lab((x, 0), s, "lt", 5, 6)
            F.lab((pi, 0), r"\pi", "rb", -6, -5); F.lab((pi + .98, 1.5), r"y=\tan x", "cb", 0, -6)
        F.seg((0, y), (6.7, y)); y == 1 and yl(F, y, "1"); F.lab((6.7, y), "y=1" if y == 1 else r"y=\dfrac{1}{2}", "lc", 8, 0)
        for x, s in ((a, r"\alpha"), (b, r"\beta")): F.dashed((x, 0), (x, y)); xl(F, x, s)
        F.lab((2 * pi, 0), r"2\pi", "ct", 0, 8)
        return F.render()
    return g


c_sin, c_cos = wave(sin, r"y=\sin x", True), wave(cos, r"y=\cos x", False)
u_s, u_c, u_t = unit("s"), unit("c"), unit("t")
g_s, g_c, g_t = sol("s"), sol("c"), sol("t")
FIGS = {}
for n, w in dict(q06=17000, q07=16500, q08=15500, q10=12500, q19=14000, q32=17000, q38=20500, q39=21000, s17=25000, c_sin=23000, c_cos=23000, c_tan=21000, u_s=11500, u_c=11500, u_t=11500, g_s=17500, g_c=17500, g_t=17500).items():
    FIGS["tf9_%s.png" % n] = (bold(globals()[n]), w, True)

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf9_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = shoot(n, fn, w, chk, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
