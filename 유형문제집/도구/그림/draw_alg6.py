# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 6단원 '삼각함수의 그래프' 그림 — 올림포스 고난도 대수 03의 그래프·방정식 부분 스캔 그림, 수능완성 02강 9·10번,
유형ON 0683을 그림 규칙(그림규칙/math-figure-rules)대로 다시 그림 (2026-11-30).
python 도구/그림/draw_alg6.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/alg6_*.png, 문서 폭은 alg6_widths.json
값은 문제·해설의 값을 따름(문자로 된 값은 알맞은 수를 하나 골라 개형으로). 원본의 색 면은 연한 색, 점선은 보조선.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH, SKY
from draw_alg3 import cv, O, hdash, vdash, hole

PI = math.pi
sin, cos, tan = math.sin, math.cos, math.tan
GREEN = "#d8ecc4"
LILAC = "#e6dcef"


def pts(F, L):
    for p, n, a, dx, dy in L:
        dot(F, p); F.pt(p, n, a, dx, dy)


def hline(F, y, x0, x1, name=None, side="r", dy=0):
    F.seg((x0, y), (x1, y), 1.5)
    if name:
        F.lab((x1, y), name, "lc", 6, dy)


def xt(F, x, tex, dy=6, anc="ct", dx=0):
    F.lab((x, 0), tex, anc, dx, dy)


# ---------------------------------------------------------------- 14번: y=cos(ax+b) (a=π, b=π/2)
def k14():
    f = lambda x: cos(PI * x + PI / 2)
    F = Frame((-0.4, 3.6), (-1.5, 1.6), 64, 50, (20, 16, 20, 12)); F.axes(); O(F)
    cv(F, f, -0.15, 3.3)
    for k in (1, 2, 3):
        xt(F, k, str(k), 6, "ct", 6)
    F.lab((3.3, f(3.3)), r"y=\cos(ax+b)", "rb", -2, -8)
    return F.render()


# ---------------------------------------------------------------- 19번 해설: y=cos x, y=-1/3, y=-1
def k19s():
    F = Frame((-0.5, 7.0), (-1.6, 1.6), 46, 56, (20, 16, 110, 30)); F.axes(); O(F)
    cv(F, cos, 0, 2 * PI)
    a = math.acos(-1 / 3); b = 2 * PI - a
    hline(F, -1 / 3, -0.3, 6.9, r"y=-\frac{1}{3}", dy=6); hline(F, -1, -0.3, 6.9, "y=-1")
    pts(F, (((a, -1 / 3), r"\alpha", "lb", 2, -4), ((b, -1 / 3), r"\beta", "rb", -2, -4), ((PI, -1), r"\pi", "ct", 0, 6)))
    vdash(F, a, -1 / 3, 0); vdash(F, b, -1 / 3, 0)
    F.lab((0, 1), "1", "rc", -6, 0); xt(F, 2 * PI, r"2\pi", -6, "cb", 0)
    F.lab((2 * PI, 1), r"y=\cos x", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 20번 해설: y=cos t (-π/2<t<π/2), y=1/2
def k20s():
    F = Frame((-2.1, 2.2), (-0.5, 1.4), 90, 90, (20, 16, 80, 12)); F.axes("t"); O(F)
    cv(F, cos, -PI / 2, PI / 2)
    hole(F, (-PI / 2, 0)); hole(F, (PI / 2, 0))
    hline(F, 0.5, -1.95, 2.0, r"y=\frac{1}{2}")
    for s in (-1, 1):
        dot(F, (s * PI / 3, 0.5)); vdash(F, s * PI / 3, 0, 0.5)
    xt(F, -PI / 3, r"-\frac{\pi}{3}", 6, "ct", -4); xt(F, PI / 3, r"\frac{\pi}{3}", 6, "ct", 4)
    xt(F, -PI / 2, r"-\frac{\pi}{2}", 6, "ct", -6); xt(F, PI / 2, r"\frac{\pi}{2}", 6, "ct", 6)
    F.lab((0, 1), "1", "lb", 4, -2); F.lab((1.0, cos(1.0)), r"y=\cos t", "lb", 8, -4)
    return F.render()


# ---------------------------------------------------------------- 21번 해설: y=sin x, y=1, y=-1/2
def k21s():
    F = Frame((-0.5, 7.0), (-1.5, 1.7), 46, 56, (20, 16, 110, 12)); F.axes(); O(F)
    cv(F, sin, 0, 2 * PI); hole(F, (2 * PI, 0))
    hline(F, 1, -0.3, 6.9, "y=1"); hline(F, -0.5, -0.3, 6.9, r"y=-\frac{1}{2}")
    for x in (7 * PI / 6, 11 * PI / 6):
        dot(F, (x, -0.5)); vdash(F, x, -0.5, 0)
    dot(F, (PI / 2, 1))
    F.lab((7 * PI / 6, -0.5), r"\frac{7}{6}\pi", "rt", -4, 6); F.lab((11 * PI / 6, -0.5), r"\frac{11}{6}\pi", "rt", -4, 6)
    xt(F, PI, r"\pi", -6, "cb", 0); xt(F, 2 * PI, r"2\pi", -6, "cb", -4)
    F.lab((2.6, sin(2.6)), r"y=\sin x", "lb", 8, -4)
    return F.render()


# ---------------------------------------------------------------- 32번 해설: f(x)=2^n sin(2^(-n+1)πx) (-2^n<x<=0), 개형(주기 4로)
def k32s():
    P = 4.0; A = 2.0
    f = lambda x: A * sin(2 * PI * x / P)
    F = Frame((-4.8, 0.9), (-2.6, 2.7), 60, 50, (20, 16, 40, 12)); F.axes(); O(F)
    cv(F, f, -P, 0); hole(F, (-P, 0))
    al = -3 * P / 4
    dot(F, (al, A)); vdash(F, al, 0, A); hdash(F, A, al, 0)
    xt(F, -P, r"-2^n", 6, "ct", -4); xt(F, al, r"\alpha", 6, "ct", 0); xt(F, -P / 2, r"-2^{n-1}", 6, "rt", -4)
    F.lab((0, A), r"\beta", "lc", 6, 0); F.lab((-P + 0.3, f(-P + 0.3)), r"y=f(x)", "rb", -6, -10)
    return F.render()


# ---------------------------------------------------------------- 33번 해설: y=a cos x+b (a=1, b=3), 직선 y=1, 2, 3
def _k33(lines):
    a, b = 1.0, 3.0
    f = lambda x: a * cos(x) + b
    F = Frame((-0.5, 7.0), (-0.5, 4.8), 46, 46, (80, 16, 130, 12)); F.axes(); O(F)
    cv(F, f, 0, 2 * PI)
    dot(F, (0, a + b)); dot(F, (2 * PI, a + b)); dot(F, (PI, b - a))
    hdash(F, a + b, 0, 2 * PI); hdash(F, b - a, 0, PI); vdash(F, PI, 0, b - a); vdash(F, 2 * PI, 0, a + b)
    F.lab((0, a + b), "a+b", "rc", -6, 0); F.lab((0, b - a), "-a+b", "rc", -6, 0)
    xt(F, PI, r"\pi", 6, "ct", 0); xt(F, 2 * PI, r"2\pi", 6, "ct", 0)
    F.lab((2 * PI, a + b), r"y=a\cos x+b", "rb", -14, -10)
    if lines:
        for y in (1, 2, 3):
            hline(F, y, 0, 6.9, "y=%d" % y)
    return F.render()


def k33s1(): return _k33(False)
def k33s2(): return _k33(True)


# ---------------------------------------------------------------- 34번 해설: y=2x/((2n-1)π)와 y=sin x (n=4로 개형)
def k34s():
    n = 4; m = 2 / ((2 * n - 1) * PI)
    F = Frame((-12.6, 13.0), (-2.4, 2.0), 13.5, 40, (16, 16, 16, 30)); F.axes(); O(F)
    cv(F, sin, -12.4, 12.8, n=1200)
    F.seg((-12.4, -12.4 * m), (12.8, 12.8 * m), 1.6)
    xm = (2 * n - 1) * PI / 2
    dot(F, (xm, 1)); vdash(F, xm, 0, 1); hdash(F, 1, 0, xm)
    F.lab((0, 1), "1", "rb", -4, -2); F.lab((xm, -1), r"\frac{2n-1}{2}\pi", "ct", 0, 8)
    F.lab((-12.4, -12.4 * m), r"y=\frac{2}{(2n-1)\pi}x", "lt", 0, 10); F.lab((-PI / 2 - 2 * PI, 1), r"y=\sin x", "cb", 0, -6)
    return F.render()


# ---------------------------------------------------------------- 35번 해설: y=tan π/3 (x-1) (-1/2<x<11/2), y=k(2x-5), A(0,-√3), B(5,√3)
def k35s():
    f = lambda x: tan(PI / 3 * (x - 1))
    k = 3 ** 0.5 / 5
    F = Frame((-1.1, 6.2), (-3.2, 3.9), 56, 40, (30, 30, 170, 12)); F.axes(); O(F)
    cv(F, f, -0.5 + 0.005, 2.5 - 0.005); cv(F, f, 2.5 + 0.005, 5.5 - 0.005)
    for x in (-0.5, 2.5, 5.5):
        vdash(F, x, -3.1, 3.3)
    F.seg((-0.4, k * (2 * -0.4 - 5)), (6.0, k * (12 - 5)), 1.6)
    A, B = (0, -3 ** 0.5), (5, 3 ** 0.5)
    pts(F, ((A, "A", "lt", 4, 4), (B, "B", "rb", -4, -2)))
    dot(F, (2.5, 0))
    xt(F, -0.5, r"-\frac{1}{2}", 6, "rt", -2); xt(F, 2.5, r"\frac{5}{2}", 6, "lt", 4); xt(F, 5.5, r"\frac{11}{2}", 6, "rt", -4)
    F.lab((6.0, k * 7), "y=k(2x-5)", "lc", 6, 0); F.lab((0.3, 3.6), r"y=\tan\frac{\pi}{3}(x-1)", "lc", 4, 0)
    return F.render()


# ---------------------------------------------------------------- 36번 해설: y=|2 sin(x/b) - 1| (b=1로 개형)
def k36s():
    g = lambda x: 2 * sin(x) - 1
    F = Frame((-0.5, 10.2), (-1.2, 4.0), 64, 56, (20, 30, 230, 50)); F.axes(); O(F)
    cv(F, lambda x: abs(g(x)), 0, 9.4)
    hdash(F, 3, 0, 9.4); hdash(F, 1, 0, 9.4)
    F.lab((0, 3), "3", "rc", -6, 4); F.lab((0, 1), "1", "rc", -6, 0)
    for x, t, a, dx in ((PI / 6, r"\frac{b}{6}\pi", "ct", 4), (5 * PI / 6, r"\frac{5b}{6}\pi", "ct", 0), (13 * PI / 6, r"\frac{13b}{6}\pi", "ct", 0), (17 * PI / 6, r"\frac{17b}{6}\pi", "ct", -4)):
        dot(F, (x, 0)); xt(F, x, t, 8, a, dx)
    F.lab((9.4, abs(g(9.4))), r"y=\left|2\sin\frac{x}{b}-1\right|", "lb", 4, -6)
    return F.render()


# ---------------------------------------------------------------- 37번 해설: f(x)=2cos(ax+2π/3)+1 (0<=x<=4π/a), a=1로 개형, y=3, A, B
def k37s():
    f = lambda x: 2 * cos(x + 2 * PI / 3) + 1
    F = Frame((-0.6, 13.3), (-1.6, 3.8), 30, 44, (20, 16, 100, 30)); F.axes(); O(F)
    cv(F, f, 0, 4 * PI)
    A, B = (4 * PI / 3, 3), (10 * PI / 3, 3)
    hline(F, 3, -0.4, 13.0, "y=3")
    F.seg((0, 0), A); F.seg((0, 0), B)
    pts(F, ((A, "A", "cb", 0, -6), (B, "B", "cb", 0, -6)))
    vdash(F, A[0], 0, 3); vdash(F, B[0], 0, 3)
    F.lab((0, 3), "3", "rc", -6, 0)
    xt(F, A[0], r"\frac{4}{3a}\pi", 6, "ct", -6); xt(F, B[0], r"\frac{10}{3a}\pi", 6, "ct", 2)
    xt(F, 2 * PI, r"\frac{2}{a}\pi", -6, "cb", 0); xt(F, 4 * PI, r"\frac{4}{a}\pi", 8, "ct", -6)
    F.lab((11.5, f(11.5)), "y=f(x)", "lc", 12, 0)
    return F.render()


# ---------------------------------------------------------------- 42번 해설: y=sin 3x, y=cos 2x (0<=x<2π)
def k42s():
    f = lambda x: sin(3 * x); g = lambda x: cos(2 * x)
    F = Frame((-0.5, 7.0), (-1.7, 1.8), 64, 70, (20, 16, 100, 30)); F.axes(); O(F)
    cv(F, f, 0, 2 * PI, n=800); cv(F, g, 0, 2 * PI, DASH, n=800)
    import numpy as np
    xs = [PI / 10 + 2 * k * PI / 5 for k in range(5)]
    sols = sorted(set(round(x, 6) for x in xs if 0 <= x < 2 * PI))
    for i, x in enumerate(sols):
        dot(F, (x, f(x))); vdash(F, x, 0, f(x))
        xt(F, x, r"\alpha_%d" % (i + 1), 6 if f(x) > 0 else -6, "ct" if f(x) > 0 else "cb", 8)
    F.lab((0, 1), "1", "rc", -6, 0); F.lab((0, -1), "-1", "rc", -6, 0); xt(F, 2 * PI, r"2\pi", 6, "lt", 2)
    F.lab((2 * PI, f(2 * PI)), "y=f(x)", "lb", 4, -16); F.lab((2 * PI, g(2 * PI)), "y=g(x)", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 44번 해설: f(x)=sin 1/2(x+π/3) (0<=x<=4π), 짝함수로 확장
def _k44(full):
    f = lambda x: sin(0.5 * (abs(x) + PI / 3))
    x0 = -4 * PI if full else -0.6
    F = Frame((x0 - 0.3, 13.6), (-1.5, 1.7), 34 if full else 44, 84, (30, 56, 120, 56)); F.axes(); O(F)
    cv(F, f, -4 * PI if full else 0, 4 * PI, n=900)
    for s in ((-1, 1) if full else (1,)):
        dot(F, (s * 2 * PI / 3, 1)); dot(F, (s * 8 * PI / 3, -1)); dot(F, (s * 4 * PI, 0.5))
        vdash(F, s * 2 * PI / 3, 0, 1); vdash(F, s * 8 * PI / 3, -1, 0)
        F.lab((s * 2 * PI / 3, 1), (r"-" if s < 0 else "") + r"\frac{2}{3}\pi", ("rb" if s < 0 else "lb") if full else "cb", -2 * s if full else 0, -6)
        F.lab((s * 8 * PI / 3, -1), (r"-" if s < 0 else "") + r"\frac{8}{3}\pi", "ct", 0, 6)
    if full:
        hdash(F, 1, -4 * PI, 4 * PI); hdash(F, -1, -4 * PI, 4 * PI)
        F.lab((-4 * PI, 0.5), r"-4\pi", "cb", 0, -6)
    else:
        hdash(F, 1, 0, 2 * PI / 3); hdash(F, -1, 0, 8 * PI / 3)
        F.lab((0, 0.5), r"\frac{1}{2}", "rc", -6, 6)
    if not full:
        F.lab((0, 1), "1", "lb", 4, -2); F.lab((0, -1), "-1", "lt", 4, 2)
    xt(F, 4 * PI, r"4\pi", 6, "ct", 0)
    F.lab((4 * PI, 0.5), "y=f(x)", "lc", 10, 0)
    return F.render()


def k44s1(): return _k44(False)
def k44s2(): return _k44(True)


# ---------------------------------------------------------------- 45번 해설: f(t)=(t-1/2)^2 - 1/4 (-1<=t<=1)
def k45s():
    f = lambda t: (t - 0.5) ** 2 - 0.25
    F = Frame((-1.6, 1.6), (-0.6, 2.5), 100, 70, (20, 16, 20, 12)); F.axes("t"); O(F)
    cv(F, f, -1, 1)
    dot(F, (-1, 2)); dot(F, (1, 0)); dot(F, (0.5, -0.25))
    hdash(F, 2, -1, 0); vdash(F, -1, 0, 2); vdash(F, 0.5, -0.25, 0); hdash(F, -0.25, 0, 0.5)
    F.lab((0, 2), "2", "lc", 6, 0); xt(F, -1, "-1", 6, "ct", 0); xt(F, 1, "1", -6, "cb", 4)
    xt(F, 0.5, r"\frac{1}{2}", -6, "cb", 0); F.lab((0, -0.25), r"-\frac{1}{4}", "rc", -6, 4)
    F.lab((-0.5, f(-0.5)), "y=f(t)", "lb", 10, 0)
    return F.render()


# ---------------------------------------------------------------- 48번 해설: y=cos θ (0<=θ<2π), y=1/2, y=-1
def k48s():
    F = Frame((-0.5, 7.0), (-1.6, 1.7), 50, 60, (20, 16, 110, 40)); F.axes(r"\theta"); O(F)
    cv(F, cos, 0, 2 * PI); hole(F, (2 * PI, 1))
    hline(F, 0.5, -0.3, 6.9, r"y=\frac{1}{2}"); hline(F, -1, -0.3, 6.9, "y=-1")
    for x in (PI / 3, 5 * PI / 3):
        dot(F, (x, 0.5)); vdash(F, x, 0, 0.5)
    dot(F, (PI, -1)); dot(F, (0, 1))
    xt(F, PI / 3, r"\frac{\pi}{3}", 8, "ct", 4); xt(F, 5 * PI / 3, r"\frac{5}{3}\pi", 8, "ct", -4); xt(F, PI, r"\pi", -8, "cb", 0)
    F.lab((0, 1), "1", "rc", -6, 0); xt(F, 2 * PI, r"2\pi", 6, "ct", 4)
    F.lab((2 * PI, 1), r"y=\cos\theta", "lc", 8, 0)
    return F.render()


# ---------------------------------------------------------------- 54번 해설: g(t)
def k54s():
    def g(t):
        return -t + 1 if t < -6 else (t * t / 12 + 4 if t <= 6 else t + 1)
    F = Frame((-8.4, 10.6), (-0.8, 11.4), 24, 24, (20, 16, 20, 40)); F.axes("t"); O(F)
    cv(F, g, -8.2, 10.4, n=1200)
    for t in (-6, -3, 6, 9):
        dot(F, (t, g(t))); vdash(F, t, 0, g(t))
    dot(F, (0, 4))
    hdash(F, 7, -6, 6); hdash(F, 10, 0, 9); hdash(F, 19 / 4, -3, 0)
    F.lab((0, 10), "10", "rc", -6, 0); F.lab((0, 7), "7", "lb", 4, -2); F.lab((0, 4), "4", "lt", 4, 2); F.lab((-3, 19 / 4), r"\frac{19}{4}", "rc", -6, 0)
    for t in (-6, -3, 6, 9):
        xt(F, t, str(t), 6, "ct", 0)
    F.lab((-8.0, g(-8.0)), "y=g(t)", "lb", 4, -4)
    return F.render()


# ---------------------------------------------------------------- 59번 해설: y=-log_{4π}(x+π/2)+1, y=|sin nx| (n=3, n=4)
def _k59(n):
    h = lambda x: -math.log(x + PI / 2, 4 * PI) + 1
    F = Frame((-0.4, 11.8), (-0.4, 1.5), 34, 130, (20, 16, 40, 30)); F.axes(); O(F)
    cv(F, lambda x: abs(sin(n * x)), 0, 3.5 * PI + 0.5, n=1600)
    cv(F, h, 0, 3.5 * PI + 0.4)
    dot(F, (3.5 * PI, 0)); xt(F, 3.5 * PI, r"\frac{7}{2}\pi", 6, "ct", 0)
    F.lab((0, 1), "1", "rc", -6, 0)
    F.lab((0.2, h(0.2)), r"y=-\log_{4\pi}\left(x+\frac{\pi}{2}\right)+1", "lb", 4, -20)
    F.lab((8.0, 1.0), r"y=|\sin nx|", "lb", 0, -14)
    return F.render()


def k59s1(): return _k59(3)
def k59s2(): return _k59(4)


# ---------------------------------------------------------------- 60번 해설: f(x)=a sin bπx (-1/b<=x<=2/b), a=2, b=1로 개형
def k60s():
    a, b = 2.0, 1.0
    f = lambda x: a * sin(b * PI * x)
    F = Frame((-1.5, 2.6), (-2.7, 2.8), 90, 42, (40, 20, 110, 30))
    A, B, P = (-1 / (2 * b), -a), (3 / (2 * b), -a), (1 / (2 * b), a)
    F.poly([A, P, B], SKY)
    F.axes(); O(F)
    cv(F, f, -1 / b, 2 / b)
    hline(F, -a, -1.4, 2.4, "y=-a")
    F.seg(A, P); F.seg(P, B)
    pts(F, ((A, "A", "ct", 0, 8), (B, "B", "ct", 0, 8), (P, "P", "cb", 0, -6)))
    dot(F, (-1 / b, 0)); dot(F, (2 / b, 0))
    xt(F, -1 / b, r"-\frac{1}{b}", -6, "cb", 0); xt(F, 2 / b, r"\frac{2}{b}", -6, "cb", 0)
    xt(F, 1 / b, r"\frac{1}{b}", -6, "cb", 6)
    hdash(F, a, 0, P[0]); F.lab((0, a), "a", "rc", -6, 0)
    F.lab((2.0, 1.0), "y=f(x)", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 수능완성 02강 9번: f(x)=√2 sin 2(x+π/3)+√2
def sn09():
    f = lambda x: 2 ** 0.5 * sin(2 * (x + PI / 3)) + 2 ** 0.5
    F = Frame((-0.9, 5.1), (-0.7, 3.4), 58, 58, (20, 16, 110, 50)); F.axes(); O(F)
    cv(F, f, -0.75, 4.95)
    hdash(F, 2 * 2 ** 0.5, -0.75, 4.95)
    F.lab((0, 2 * 2 ** 0.5), r"2\sqrt{2}", "lb", 6, -8)
    for x, t in ((5 * PI / 12, r"\frac{5}{12}\pi"), (17 * PI / 12, r"\frac{17}{12}\pi")):
        xt(F, x, t, 6, "ct", 0)
    F.lab((4.95, f(4.95)), "y=f(x)", "lc", 8, 0)
    return F.render()


# ---------------------------------------------------------------- 수능완성 02강 10번: f(x)=|tan(πx/(2a))| (a=3/2), 정삼각형 OPQ
def sn10():
    a = 1.5
    f = lambda x: abs(tan(PI * x / (2 * a)))
    F = Frame((-1.9, 2.1), (-0.5, 3.0), 76, 76, (20, 16, 60, 12)); F.axes(); O(F)
    cv(F, f, -1.44, 1.44)
    P, Q = (1, 3 ** 0.5), (-1, 3 ** 0.5)
    F.seg(P, Q); F.seg((0, 0), P); F.seg((0, 0), Q)
    pts(F, ((P, "P", "lc", 8, 0), (Q, "Q", "rc", -8, 0)))
    F.lab((1.4, f(1.4)), "y=f(x)", "lc", 8, 0)
    return F.render()


# ---------------------------------------------------------------- 유형ON 0683: y=a sin bπx (0<=x<=3/b), y=a, 삼각형 OAB (a=5/2, b=1/2)
def on683():
    a, b = 2.5, 0.5
    f = lambda x: a * sin(b * PI * x)
    A, B = (1 / (2 * b), a), (5 / (2 * b), a)
    F = Frame((-0.6, 7.2), (-2.9, 3.4), 46, 40, (20, 16, 120, 12))
    F.poly([(0, 0), A, B], GREEN)
    F.axes(); O(F)
    cv(F, f, 0, 3 / b)
    hline(F, a, -0.4, 7.0, "y=a")
    F.seg((0, 0), A); F.seg((0, 0), B); F.seg(A, B)
    pts(F, ((A, "A", "cb", 0, -6), (B, "B", "cb", 0, -6)))
    F.lab((6, f(5.6)), r"y=a\sin b\pi x", "lc", 10, 0)
    return F.render()


FIGS = {"alg6_k14.png": k14, "alg6_k19s.png": k19s, "alg6_k20s.png": k20s, "alg6_k21s.png": k21s, "alg6_k32s.png": k32s,
        "alg6_k33s1.png": k33s1, "alg6_k33s2.png": k33s2, "alg6_k34s.png": k34s, "alg6_k35s.png": k35s, "alg6_k36s.png": k36s,
        "alg6_k37s.png": k37s, "alg6_k42s.png": k42s, "alg6_k44s1.png": k44s1, "alg6_k44s2.png": k44s2, "alg6_k45s.png": k45s,
        "alg6_k48s.png": k48s, "alg6_k54s.png": k54s, "alg6_k59s1.png": k59s1, "alg6_k59s2.png": k59s2, "alg6_k60s.png": k60s,
        "alg6_sn09.png": sn09, "alg6_sn10.png": sn10, "alg6_on683.png": on683}

if __name__ == "__main__":
    wf = os.path.join(HERE, "alg6_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name] if isinstance(FIGS[name], tuple) else (FIGS[name], None)
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
