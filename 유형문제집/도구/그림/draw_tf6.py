# -*- coding: utf-8 -*-
"""TF 대수 실전 6단원 '지수함수와 로그함수' 문제 그림 (2026-12-24).
python 도구/그림/draw_tf6.py [이름 …] → 도구/그림/tf6_*.png, 문서 폭은 tf6_widths.json
원본의 스캔 그림을 그림 규칙대로 다시 그림(값은 문제의 값, 답이 그림에서 읽히는 문항은 개형). 해설 그림은 원본 그대로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold, dim_arc
from draw_alg3 import cv, O
DASH = M.DASH
lg = lambda x, b=2: math.log(x) / math.log(b)


def shoot(n, fn, w, chk, out):
    """그린 뒤 바깥 흰 여백을 자르고(12px 남김) 문서 폭도 같은 비로 줄임"""
    from PIL import Image, ImageChops
    W = M.fit_shoot(n, fn, w, out, fix=chk); f = os.path.join(out, n); im = Image.open(f).convert("RGB")
    b = ImageChops.difference(im, Image.new("RGB", im.size, "#fff")).getbbox(); p = 12
    b = (max(0, b[0] - p), max(0, b[1] - p), min(im.size[0], b[2] + p), min(im.size[1], b[3] + p)); im.crop(b).save(f)
    return int(W * (b[2] - b[0]) / im.size[0])


def xl(F, x, t, dy=8, dx=0): F.lab((x, 0), t, "ct", dx, dy)
def yl(F, y, t, dx=-9, dy=0): F.lab((0, y), t, "rc", dx, dy)


def q07():
    F = Frame((-2.6, 2.7), (-1.7, 2.3), 56, 56, (14, 14, 30, 14)); F.axes(); O(F)
    F.polyline([(-2.3, 1.3), (0, -1), (2.3, 1.3)])
    F.lab((-1, 0), "-1", "rt", -4, 8); F.lab((1, 0), "1", "lt", 4, 8); F.lab((0, -1), "-1", "rt", -8, 0); F.lab((2.3, 1.3), "y=f(x)", "cb", -14, -8)
    return F.render()


def mini(fs, yr=(-1.2, 1.9), asy=None, lab=None, o=None, xr=(-1.7, 1.8), extra=()):
    def g():
        F = Frame(xr, yr, 52, 52, (12, 12, 14, 12)); F.axes()
        if o:
            F.pt((0, 0), "O", *o)
        else:
            O(F)
        if asy is not None:
            F.dashed((asy, yr[0]), (asy, yr[1])); F.lab((asy, 0), lab[0], *lab[1])
        for f, a, b in fs:
            cv(F, f, a, b)
        for e in extra:
            e(F)
        return F.render()
    return g


P7 = [mini([(lambda x: 1.35 * math.exp(-1.6 * abs(x)) + .0, -1.6, 1.6)], (-.9, 2.1)),
      mini([(lambda x: .35 * math.exp(1.05 * abs(x)), -1.6, 1.6)], (-.9, 2.1)),
      mini([(lambda x: 1.3 - .45 * (math.exp(1.05 * abs(x)) - 1), -1.6, 1.6)], (-1.1, 2.1), o=("rt", -5, 5)),
      mini([(lambda x: -1.2 * math.exp(-1.6 * abs(x)) - .0, -1.6, 1.6)], (-1.7, 1.2), o=("rb", -6, -5)),
      mini([(lambda x: .55 + .8 * math.log(abs(x)), -1.6, -.04), (lambda x: .55 + .8 * math.log(abs(x)), .04, 1.6)], (-1.5, 1.8), o=("rt", -1, 4))]
P18 = [mini([(lambda x: .55 * math.exp(-x), -1.6, 1.6)], (-.9, 2.1)),
       mini([(lambda x: .55 * math.exp(x), -1.6, 1.6)], (-.9, 2.1)),
       mini([(lambda x: -.62 * math.sinh(1.25 * x), -1.6, 1.6)], (-1.5, 1.8)),
       mini([(lambda x: .62 * math.sinh(1.25 * x), -1.6, 1.6)], (-1.5, 1.8), o=("lt", 6, 5)),
       mini([(lambda x: .5 * math.cosh(1.25 * x), -1.6, 1.6)], (-.9, 2.1))]
R = lambda x: ("a", x)
P47 = [mini([(lambda x: .95 + .95 * math.log(x + .8), -.75, 1.6)], (-1.4, 1.9), -.8, ("a", ("rt", -5, 6)), ("lt", 5, 5)),
       mini([(lambda x: .55 + .95 * math.log(x - .6), .65, 2.5)], (-1.4, 1.9), .6, ("a", ("rt", -5, 6)), xr=(-.9, 2.7)),
       mini([(lambda x: -.95 * math.log(x - .6), .65, 2.5)], (-1.4, 1.9), .6, ("a", ("rt", -5, 6)), xr=(-.9, 2.7)),
       mini([(lambda x: -.45 - .95 * math.log(x + .8), -.75, 1.6)], (-1.4, 1.9), -.8, ("a", ("rt", -5, 6)), ("lt", 5, 5)),
       mini([(lambda x: -.25 - .95 * math.log(1.0 - x), -1.6, .95)], (-1.4, 1.9), 1.0, ("a", ("lt", 5, 6)), ("lt", 8, 5))]


def q12():
    F = Frame((-1.6, 3.6), (-4.6, 6.2), 62, 30, (14, 14, 14, 14)); F.axes(); O(F)
    cv(F, lambda x: 3 ** (1 - x) - 3, -1.05, 3.4); F.dashed((-1.6, -3), (3.6, -3)); F.lab((0, -3), "-3", "rt", -8, 6)
    return F.render()


def q13():
    f = lambda x: -2 ** (-x - 2) - 1
    F = Frame((-3.6, 2.6), (-3.8, 1.5), 52, 52, (14, 14, 14, 14)); F.axes(); F.pt((0, 0), "O", "lb", 8, -6)
    cv(F, f, -3.4, 2.5); F.dashed((-2, 0), (-2, -2)); F.dashed((-2, -2), (0, -2))
    F.lab((-2, 0), "-2", "cb", 0, -8); F.lab((0, -2), "-2", "lc", 8, 4); F.lab((0, -1.25), r"-\dfrac{5}{4}", "rb", -8, 10)
    return F.render()


def q14():
    a = .9; b = 2 * 2 ** a; c = 2 * 2 ** b
    # 개형: 실제 비율이면 c가 너무 커지므로 y=k^x(k=1.55), 직선의 기울기 .62로 그림
    k, m = 1.46, .56
    f = lambda x: k ** x; g = lambda x: m * x
    a = .8; b = f(a) / m; c = f(b) / m
    F = Frame((-1.0, 6.9), (-.9, 5.2), 46, 46, (14, 14, 60, 14)); F.axes(); F.pt((0, 0), "O", "lt", 8, 6)
    cv(F, f, -1.0, 4.0); cv(F, g, -.9, 6.6)
    F.dashed((a, 0), (a, f(a))); F.dashed((a, f(a)), (b, f(a))); F.dashed((b, 0), (b, f(b))); F.dashed((b, f(b)), (c, f(b))); F.dashed((c, 0), (c, g(c)))
    for x, t in ((a, "a"), (b, "b"), (c, "c")):
        xl(F, x, t)
    F.lab((0, 1), "1", "rb", -9, -2); F.lab((4.0, f(4.0)), "y=2^x", "lt", 8, -4); F.lab((6.0, g(6.0)), r"y=\dfrac{1}{2}x", "lt", 8, 16)
    return F.render()


def q15():
    F = Frame((-3.1, 3.2), (-.9, 7.6), 46, 46, (14, 14, 14, 14)); F.axes(); O(F)
    cv(F, lambda x: 3 ** x, -3.0, 1.82); cv(F, lambda x: 3 ** -x, -1.82, 3.0)
    for p, q in (((1, 3), (1, 5)), ((1, 5), (-1, 5)), ((-1, 5), (-1, 3)), ((-1, 3), (1, 3))):
        F.seg(p, q)
    F.dashed((1, 0), (1, 3)); xl(F, 1, "1"); F.lab((0, 1), "1", "rt", -8, 8)
    F.pt((1, 3), "A", "lt", 6, 2); F.pt((-1, 3), "B", "rt", -6, 2); F.pt((-1, 5), "C", "rb", -4, -4); F.pt((1, 5), "D", "lb", 4, -4)
    F.lab((1.82, 7.4), "y=3^x", "lc", 10, 6); F.lab((-1.82, 7.4), "y=3^{-x}", "rc", -10, 6)
    return F.render()


def q17():
    F = Frame((-.8, 3.4), (-.75, 3.4), 72, 72, (14, 14, 60, 14)); F.axes(); F.pt((0, 0), "O", "lt", 8, 6)
    cv(F, lambda x: 2 ** x - 1, -.75, 2.08); F.seg((-.6, -.6), (3.0, 3.0))
    F.dashed((1, 0), (1, 1)); F.dashed((0, 1), (1, 1)); xl(F, 1, "1"); yl(F, 1, "1")
    F.lab((2.08, 3.22), "y=f(x)", "rc", -12, 0); F.lab((3.0, 3.0), "y=x", "lt", 2, 6)
    return F.render()


def q20():
    f = lambda x: .62 ** x
    m, n = .9, -1.7
    F = Frame((-3.6, 3.6), (-.8, 4.6), 52, 52, (14, 14, 14, 14)); F.axes(); O(F)
    cv(F, f, -3.15, 3.4)
    for x, y, t, d in ((m, "a", "A", ("lb", 4, -4)), (n, "b", "B", ("lb", 4, -4)), (n - m, "c", "C", ("rt", -6, 2))):
        F.dashed((x, 0), (x, f(x))); F.dashed((0, f(x)), (x, f(x))); M.dot(F, (x, f(x)), 5); F.pt((x, f(x)), t, *d)
        F.lab((0, f(x)), y, "lc" if x < 0 else "rc", 9 if x < 0 else -9, 0)
    xl(F, m, "m"); xl(F, n, "n"); xl(F, n - m, "n-m")
    F.lab((1.6, f(1.6)), r"y=\left(\dfrac{1}{3}\right)^x", "lb", 0, -10)
    return F.render()


def q21():
    F = Frame((-3.7, 3.6), (-1.4, 11.6), 50, 24, (14, 14, 14, 14))
    n = 60
    F.poly([(-2 + 2 * k / n, 3 ** (2 * k / n)) for k in range(n + 1)] + [(2 - 2 * k / n, 3 ** (2 - 2 * k / n)) for k in range(n + 1)], M.SKY); F.axes(); O(F)
    cv(F, lambda x: 3 ** (x + 2), -3.5, .18); cv(F, lambda x: 3 ** x, -3.5, 2.18)
    F.seg((-3.6, 9), (3.4, 9)); F.seg((-3.6, 1), (3.4, 1))
    F.lab((0, 9), "9", "rb", -8, -5); F.lab((0, 1), "1", "rb", -8, -5); F.lab((-3.6, 9), "y=9", "lb", 0, -6); F.lab((3.4, 1), "y=1", "rb", 0, -6)
    F.lab((.18, 11), "y=3^{x+2}", "lc", 8, 0); F.lab((2.18, 11), "y=3^x", "lc", 8, 0)
    return F.render()


def q22():
    F = Frame((-1.4, 9.2), (-1.5, 6.2), 40, 40, (14, 14, 26, 14)); F.axes(); F.pt((0, 0), "O", "lt", 8, 6)
    cv(F, lambda x: 2 ** x, -1.3, 2.5); F.seg((-1.1, -1.1), (5.6, 5.6)); cv(F, lambda x: lg(x), .36, 8.9)
    F.dashed((8, 0), (8, 3)); F.dashed((0, 3), (8, 3)); xl(F, 8, "k"); xl(F, 1, "1", dx=6); F.lab((0, 3), "3", "rc", -9, 0); F.lab((0, 1), "1", "rb", -9, -4)
    F.lab((2.5, 5.7), "y=2^x", "rb", -4, 6); F.lab((5.2, 5.2), "y=x", "lt", 6, 6); F.lab((8.3, 3), "y=g(x)", "cb", 0, -12)
    return F.render()


def q44():
    F = Frame((-4.0, 4.3), (-2.9, 2.9), 48, 48, (24, 14, 24, 14)); F.axes(); O(F)
    cv(F, lambda x: lg(-x), -3.8, -.14); cv(F, lambda x: lg(x), .14, 3.8); cv(F, lambda x: -lg(x, 3), .06, 3.9); cv(F, lambda x: -lg(x), .14, 3.9)
    F.lab((1, 0), "1", "ct", -11, 9)
    F.lab((-3.8, lg(3.8)), "a", "rc", -6, 0); F.lab((3.8, lg(3.8)), "b", "lc", 6, 0); F.lab((3.9, -lg(3.9, 3)), "c", "lc", 6, 0); F.lab((3.9, -lg(3.9)), "d", "lc", 6, 0)
    return F.render()


def q47():
    f = lambda x: -1.55 * math.log(x + .55)
    F = Frame((-1.1, 3.6), (-2.2, 3.0), 58, 58, (14, 14, 20, 14)); F.axes(); O(F)
    f = lambda x: -1.7 * math.log((x + 1.3)) + 1.35
    cv(F, f, -.92, 3.3); F.lab((3.3, f(3.3)), r"y=\log_a (x+b)", "rt", 4, 8)
    return F.render()


def q48():
    F = Frame((-2.6, 4.3), (-2.4, 3.8), 50, 50, (14, 14, 14, 14)); F.axes(); O(F)
    cv(F, lambda x: lg(3 - x, 3) + 1, -2.5, 2.975); F.dashed((3, -2.4), (3, 3.6)); xl(F, 3, "3", dx=12); F.lab((0, 2), "2", "rt", -9, 6)
    return F.render()


def q50():
    f = lambda x: abs(lg(x * x))
    F = Frame((-3.6, 3.7), (-1.0, 5.0), 48, 38, (14, 14, 14, 14)); F.axes(); O(F)
    for a, b in ((-3.4, -1), (-1, -.21), (.21, 1), (1, 3.4)):
        cv(F, f, a, b)
    xl(F, 1, "1"); xl(F, -1, "-1", dx=-6)
    return F.render()


def q53():
    p = 2.35; q = p ** (4 / 3)
    F = Frame((-.9, 6.3), (-1.2, 5.6), 54, 40, (30, 14, 14, 14)); F.axes(); O(F)
    cv(F, lambda x: 2 * lg(x), .66, 5.4); cv(F, lambda x: lg(x), .44, 5.6)
    for x, y, t, l in ((p, 2 * lg(p), "p", "P"), (q, lg(q), "q", "Q")):
        F.dashed((x, 0), (x, y)); F.dashed((0, y), (x, y)); xl(F, x, t); F.pt((0, y), l, "rc", -9, 0)
        F.svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (F.P(x, 0)[0] + 13, F.P(x, 0)[1], F.P(x, 0)[0] + 13, F.P(x, 0)[1] - 13, F.P(x, 0)[0], F.P(x, 0)[1] - 13))
        F.svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (F.P(0, y)[0] + 13, F.P(0, y)[1], F.P(0, y)[0] + 13, F.P(0, y)[1] - 13, F.P(0, y)[0], F.P(0, y)[1] - 13))
    F.lab((1, 0), "1", "lt", 4, 8); F.lab((5.2, 2 * lg(5.2)), r"y=\log_{\sqrt{2}}x", "rb", -10, -4); F.lab((5.6, lg(5.6)), r"y=\log_2 x", "rt", 10, 16)
    return F.render()


def q55():
    a, b, c = .72, .5, .3
    F = Frame((-.7, 3.0), (-1.9, 2.7), 80, 60, (14, 14, 70, 14)); F.axes(); O(F)
    cv(F, lambda x: lg(x, a), .4, 1.75); cv(F, lambda x: lg(x, b), .16, 2.0); cv(F, lambda x: c ** x, -.6, 2.4)
    F.lab((0, 1), "1", "rt", -9, 8); F.lab((1, 0), "1", "rt", -4, 8)
    F.lab((2.4, c ** 2.4), "y=c^x", "lb", -10, -8); F.lab((2.0, -1.0), r"y=\log_b x", "lc", 8, 4); F.lab((1.75, lg(1.75, a)), r"y=\log_a x", "lc", 8, 4)
    return F.render()


def q58():
    f = lambda x: lg(x, 1.7)
    F = Frame((-.8, 5.2), (-1.3, 3.9), 56, 56, (14, 14, 14, 14)); F.axes(); O(F)
    cv(F, f, .52, 5.0); F.lab((4.9, f(4.9)), r"f(x)=\log_a x", "rb", 10, -14); F.lab((1, 0), "1", "lt", 4, 8)
    for x, t, y in ((2, "2", "m"), (3, "3", "n")):
        F.dashed((x, 0), (x, f(x))); F.dashed((0, f(x)), (x, f(x))); xl(F, x, t); yl(F, f(x), y)
    return F.render()


def q63():
    F = Frame((-1.9, 6.4), (-1.3, 3.7), 48, 48, (14, 14, 200, 14))
    n = 50
    F.poly([(2 * k / n, lg(2 * k / n + 2)) for k in range(n + 1)] + [(2 + 2 * k / n, 2) for k in range(n + 1)] + [(4 - 2 * k / n, lg(4 - 2 * k / n)) for k in range(n + 1)], M.SKY); F.axes(); O(F)
    cv(F, lambda x: lg(x + 2), -1.6, 5.9); cv(F, lg, .42, 5.9)
    F.dashed((0, 1), (2, 1)); F.dashed((0, 2), (4, 2)); F.dashed((2, 0), (2, 2)); F.dashed((4, 0), (4, 2)); F.lab((1, 0), "1", "lt", 4, 8)
    F.pt((0, 1), "A", "rb", -7, -2); F.pt((2, 1), "B", "lt", 6, 2); F.pt((2, 2), "C", "rb", 2, -7); F.pt((4, 2), "D", "lt", 4, 3)
    F.lab((5.0, lg(7.0)), r"y=\log_2(x+2)", "rb", 0, -8); F.lab((5.9, lg(5.9)), r"y=\log_2 x", "lc", 6, 4)
    return F.render()


def q64():
    F = Frame((-1.0, 9.6), (-1.6, 4.6), 38, 38, (14, 14, 14, 14)); F.axes(); O(F)
    cv(F, lg, .33, 9.2)
    for p, q in (((8, 0), (8, 3)), ((8, 3), (5, 3)), ((5, 3), (5, 0))):
        F.seg(p, q)
    F.pt((8, 3), "A", "lt", 5, 6); F.pt((5, 3), "B", "rb", -2, -5); F.pt((5, 0), "C", "ct", 0, 8); F.pt((8, 0), "D", "ct", 0, 8); F.pt((5, lg(5)), "E", "lt", 6, 6)
    dim_arc(F, (8, 0), (8, 3), "3", 1, 22); F.lab((9.0, lg(9.0)), r"y=\log_2 x", "rb", 16, -10)
    return F.render()


def q65():
    k = 1.5; f = lambda x: lg(x, k); X = [1.28]
    for _ in range(4):
        X.append(k ** X[-1])
    F = Frame((-.5, 3.1), (-.7, 3.1), 100, 100, (14, 14, 200, 14)); F.axes(); F.pt((0, 0), "O", "lt", 8, 6)
    F.seg((-.5, -.5), (2.85, 2.85)); cv(F, f, .78, 2.85)
    for i, t in enumerate("abcde"):
        x = X[i]; top = x if i < 4 else f(x)
        F.dashed((x, 0), (x, top)); xl(F, x, t)
        if i < 4:
            F.dashed((x, x), (X[i + 1], x))
    F.lab((2.85, 2.85), "y=x", "rb", -14, 6); F.lab((2.85, f(2.85)), r"y=\log_3 x", "lc", 6, 8)
    return F.render()


def q66():
    A, B, C, D = (.25, 2), (.25, -1), (4, -2), (4, 1)
    F = Frame((-.6, 5.6), (-3.2, 3.6), 56, 44, (20, 14, 250, 20)); F.axes(); O(F)
    cv(F, lambda x: -lg(x), .125, 5.0); cv(F, lambda x: lg(x) / 2, .02, 5.0)
    F.seg((.25, -3.2), (.25, 3.3)); F.seg((4, -3.0), (4, 3.3)); F.seg(A, D); F.seg(B, C)
    F.pt(A, "A", "lb", 8, -2); F.pt(B, "B", "lt", 8, 4); F.pt(C, "C", "rt", -7, 6); F.pt(D, "D", "rb", -7, -8)
    F.lab((4, 3.3), "x=k_2", "lc", 8, 8); F.lab((.25, -3.2), "x=k_1", "lb", 8, 0)
    F.lab((5.0, lg(5) / 2), r"y=\dfrac{1}{2}\log_2 x", "lc", 6, 0); F.lab((5.0, -lg(5)), r"y=-\log_2 x", "lc", 6, 4)
    return F.render()


def q67():
    d = 1.5; e = 2 ** d; c = 2 ** -d; a = -d; b = -lg(d)
    F = Frame((-2.3, 4.6), (-1.7, 4.4), 58, 58, (210, 40, 200, 14)); F.axes(); F.pt((0, 0), "O", "lt", 6, 6)
    cv(F, lambda x: .5 ** x, -2.0, 4.3); cv(F, lg, .33, 4.2); F.seg((-1.4, -1.4), (3.8, 3.8))
    F.dashed((a, 0), (a, e)); F.dashed((a, e), (e, e)); F.dashed((e, 0), (e, e)); F.dashed((b, 0), (b, d)); F.dashed((b, d), (e, d)); F.dashed((d, 0), (d, d)); F.dashed((c, c), (d, c)); F.dashed((c, 0), (c, c))
    for x, t in ((a, "a"), (b, "b"), (d, "d"), (e, "e")):
        xl(F, x, t)
    F.lab((c, 0), "c", "ct", 12, 8); F.lab((1, 0), "1", "ct", 8, 8)
    F.lab((-2.0, 4.0), r"y=\left(\dfrac{1}{2}\right)^x", "rc", -4, 4); F.lab((3.8, 3.8), "y=x", "lc", 6, 0); F.lab((4.2, lg(4.2)), r"y=\log_2 x", "lc", 4, 4)
    return F.render()


def q68():
    F = Frame((-1.2, 7.4), (-1.6, 6.6), 46, 46, (14, 14, 220, 14)); F.axes(); O(F)
    A, B, C, D = (2, 2), (4, 2), (5, 4), (4, 4)
    cv(F, lambda x: 2 ** (x - 3), -1.2, 5.6); cv(F, lambda x: 2 * lg(x), .6, 7.0)
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        F.seg(p, q)
    for p in (A, B, C):
        F.dashed((p[0], 0), p)
    F.dashed((0, 2), A); F.dashed((0, 4), D); F.dashed(B, D)
    F.pt(A, "A", "rb", -6, -3); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "lt", 8, 2); F.pt(D, "D", "rb", -4, -6)
    F.lab((5.6, 6.06), "y=2^{x-3}", "rb", 0, -2); F.lab((7.0, 2 * lg(7)), r"y=2\log_2 x", "lc", 6, 4)
    return F.render()


def ex(f, r):          # 개념 그림: 지수함수
    def g():
        F = Frame((-2.3, 2.5), (-.9, 3.4), 52, 52, (14, 14, 14, 14)); F.axes(); O(F)
        k = 1.9 if r else 1 / 1.9
        cv(F, lambda x: k ** x, -2.2, 2.2); F.dashed((1, 0), (1, k)); F.dashed((0, k), (1, k)); xl(F, 1, "1")
        F.lab((0, k), "a", "rc" , -9, 0); F.lab((0, 1), "1", *(("rb", -9, 0) if r else ("lb", 8, -4)))
        F.lab((-1.2 if r else 1.2, 2.6), "a>1" if r else "0<a<1", "cc")
        return F.render()
    return g


def lo(r):          # 개념 그림: 로그함수
    def g():
        F = Frame((-2.1, 3.4), (-2.1, 3.4), 48, 48, (120, 40, 200, 40)); F.axes(); F.pt((0, 0), "O", *(("lt", 6, 6) if r else ("rt", -5, 5)))
        k = 2.2 if r else 1 / 2.2
        cv(F, lambda x: k ** x, -2.0, 3.2); cv(F, lambda x: lg(x, k), .05, 3.2); F.seg((-1.6, -1.6), (3.0, 3.0), 1.5, DASH)
        F.lab((3.0, 3.0), "y=x", "lc", 4, 4)
        if r:
            F.lab((1.5, 3.2), "y=a^x", "rb", -14, 0); F.lab((3.2, lg(3.2, k)), r"y=\log_a x", "lt", -30, 8); F.lab((1, 0), "1", "lt", 4, 8); F.lab((0, 1), "1", "rb", -9, 0); F.lab((2.3, -1.5), "a>1", "cc")
        else:
            F.lab((-1.4, 3.2), "y=a^x", "rt", -8, 14); F.lab((3.2, lg(3.2, k)), r"y=\log_a x", "lc", 2, 6); F.lab((1, 0), "1", "rt", -4, 8); F.lab((0, 1), "1", "rt", -8, 4); F.lab((1.9, 3.2), "0<a<1", "cc")
        return F.render()
    return g


FIGS = {}
for n, w in dict(q07=14000, q12=14500, q13=14500, q14=16500, q15=14500, q17=14500, q20=16000, q21=15500, q22=16500, q44=16000, q47=13500, q48=14000, q50=14500, q53=15500, q55=15500,
                 q58=14500, q63=20000, q64=16000, q65=18500, q66=20500, q67=22500, q68=20000).items():
    FIGS["tf6_%s.png" % n] = (bold(globals()[n]), w, True)
for n, L in (("q07", P7), ("q18", P18), ("q47", P47)):
    for k, g in enumerate(L):
        FIGS["tf6_%s_%d.png" % (n, k + 1)] = (bold(g), 9500, True)
FIGS.update({"tf6_c1a.png": (bold(ex(0, True)), 11500, True), "tf6_c1b.png": (bold(ex(0, False)), 11500, True), "tf6_c2a.png": (bold(lo(True)), 15500, True), "tf6_c2b.png": (bold(lo(False)), 15500, True)})

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf6_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = shoot(n, fn, w, chk, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
