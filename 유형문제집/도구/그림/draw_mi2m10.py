# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 10단원 정적분의 활용 문제 그림 (2026-12-31). draw_mi2m.py가 불러 씀(그림 이름 mi2p_<목록>_<번호>.png).
값(문자로만 주어진 것은 답이 드러나지 않게 보기 좋은 값으로):
- G33_1187 넓이 비가 2:5쯤 되게 만든 곡선 / G33_1191 k=4.6, 끝 직선 x=13(개형) / G33_1193 t=-0.5 / G33_1205 k=0.38
- G33_1207 f=1.9cos x, g=0.5(e^{0.55x}-1)(개형) / G33_1211 n=1 / G33_1222 a=3.6
"""
import math
import mathfig as M
from mathfig import Frame, DASH, SKY, GREEN, PINK, YELLOW, STROKE, LN, AX, right_mark, dot
from extras import graph, pointer
from draw_alg7 import lines, circle, frame, ang, dims
from draw_skm9 import region

PI = math.pi
_dot = dot


def dot(F, p, r=5.0):
    _dot(F, p, r)


DEEP = "#a8d2f0"                    # 입체도형의 가운데 단면


def path(F, pts, wd=STROKE, dashed=False):
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"%s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*q) for q in pts), wd, " " + DASH if dashed else ""))


def runs(F, pts, hid, wd=STROKE):
    """점마다 가려졌는지(hid) 보고 이어진 부분을 실선·점선으로"""
    i = 0
    while i < len(pts) - 1:
        j = i; h = hid(pts[i], pts[i + 1])
        while j < len(pts) - 1 and hid(pts[j], pts[j + 1]) == h:
            j += 1
        yield pts[i:j + 1], h
        i = j


def ell(c, rx, ry, a0, a1, n=90):
    return [(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def fdots(F, pts, r=2.2):
    for p in pts:
        dot(F, p, r)


def G33_1138():                     # y=xe^x (0≤x≤1)
    f = lambda x: x * math.exp(x); e = math.e
    F = Frame((-0.55, 2.0), (-0.45, 3.4), 125, 100, (20, 16, 20, 12)); F.axes()
    graph(F, f, 0, 1)
    F.dashed((1, 0), (1, e)); F.dashed((0, e), (1, e))
    dot(F, (0, 0)); dot(F, (1, e))
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((0, e), "e", "rc", -8, 0)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((1, e), "y=f(x)", "lb", 4, -4)
    return F.render()


def G33_1140():                     # 포물면 모양 그릇, 물의 높이 x cm, 수면의 넓이
    R, H, h = 2.9, 2.7, 1.5
    w = R * math.sqrt(h / H); k = 0.17
    g = lambda x: H * (x / R) ** 2
    F = frame([(-R, H + R * k), (R, H), (0, 0)], L=520, m=(24, 16, 330, 24))
    F.poly(ell((0, h), w, w * k, 0, 180) + [(-w + 2 * w * i / 80, g(-w + 2 * w * i / 80)) for i in range(81)], SKY)
    path(F, [(-R + 2 * R * i / 160, g(-R + 2 * R * i / 160)) for i in range(161)])
    path(F, ell((0, H), R, R * k, 0, 360)); path(F, ell((0, h), w, w * k, 0, 360), LN)
    F.seg((0, h), (0, 0)); dot(F, (0, h))
    dims(F, (0, h), (0, 0), r"x\ \mathrm{cm}", (-1, h / 2), 0.3)
    F.lab((R - 0.1, h - 0.2), r"4x\sqrt{x^{2}+9}\ \mathrm{cm}^{2}", "lc", 12, 0)
    pointer(F, (F.P(R - 0.1, h)[0] + 4, F.P(0, h - 0.2)[1]), (w * 0.55, h + 0.03), 0.18)
    return F.render()


def G33_1182():                     # 지름 AB=2a인 반원, 호를 n등분한 점
    p = lambda d: (math.cos(math.radians(d)), math.sin(math.radians(d)))
    F = Frame((-1.2, 1.2), (-0.3, 1.25), 190, 190, (125, 16, 125, 40))
    path(F, ell((0, 0), 1, 1, 0, 180)); F.seg((-1, 0), (1, 0), STROKE)
    for d in (180, 165, 150, 75, 15, 0):
        dot(F, p(d))
    q = lambda d: (1.13 * p(d)[0], 1.13 * p(d)[1])
    fdots(F, [q(d) for d in (124, 119, 114)]); fdots(F, [q(d) for d in (51, 46, 41)])
    F.lab((-1, 0), r"\mathrm{P}_{0}(=\mathrm{A})", "rc", -8, 4); F.lab((1, 0), r"\mathrm{P}_{n}(=\mathrm{B})", "lc", 8, 4)
    F.lab(p(165), r"\mathrm{P}_{1}", "rc", -8, -4); F.lab(p(150), r"\mathrm{P}_{2}", "rb", -6, 0)
    F.lab(p(75), r"\mathrm{P}_{k}", "cb", 4, -8); F.lab(p(15), r"\mathrm{P}_{n-1}", "lc", 8, -6)
    dims(F, (-1, 0), (1, 0), "2a", (0, 1), 0.14)
    return F.render()


def G33_1184():                     # 부채꼴 OAB(반지름 1, 중심각 π/2), 호의 등분점, 삼각형 P_kQ_kO
    p = lambda d: (math.cos(math.radians(d)), math.sin(math.radians(d)))
    A, B, O_ = (1, 0), (0, 1), (0, 0); K = p(50); Q = (K[0], 0)
    F = Frame((-0.2, 1.3), (-0.2, 1.18), 330, 330, (20, 16, 20, 60))
    path(F, ell(O_, 1, 1, 0, 90)); lines(F, B, O_, A, wd=STROKE)
    lines(F, O_, K, Q)
    right_mark(F, Q, A, K, 0.05); right_mark(F, O_, A, B, 0.05)
    for d in (10, 20, 30, 50, 80):
        dot(F, p(d))
    q = lambda d: (1.07 * p(d)[0], 1.07 * p(d)[1])
    fdots(F, [q(d) for d in (42.5, 40, 37.5)]); fdots(F, [q(d) for d in (69, 66.5, 64)])
    F.lab(p(10), r"\mathrm{P}_{1}", "lc", 10, 0); F.lab(p(20), r"\mathrm{P}_{2}", "lc", 10, -2); F.lab(p(30), r"\mathrm{P}_{3}", "lc", 10, -4)
    F.lab(K, r"\mathrm{P}_{k}", "lb", 4, -4); F.lab(p(80), r"\mathrm{P}_{n-1}", "cb", 10, -8)
    F.lab(Q, r"\mathrm{Q}_{k}", "ct", 0, 6)
    F.pt(O_, "O", "rc", -8, 4); F.pt(A, "A", "lc", 8, 4); F.pt(B, "B", "rc", -8, 0)
    dims(F, O_, A, "1", (0.5, 1), 0.46)
    return F.render()


def G33_1187():                     # y=f(x)와 x축으로 둘러싸인 A(0~1), B(1~3)
    f = lambda x: x * (x - 1) * (x - 3) * math.exp(-0.6 * x)
    z = lambda x: 0
    F = Frame((-0.75, 4.3), (-0.85, 1.15), 125, 190, (20, 16, 20, 12))
    region(F, f, z, 0, 1, SKY); region(F, f, z, 1, 3, PINK)
    F.axes()
    graph(F, f, -0.22, 3.75)
    F.lab((0.45, 0.2), "A", "cc"); F.lab((2.05, -0.27), "B", "cc")
    F.pt((0, 0), "O", "lt", 6, 6); F.lab((1, 0), "1", "lb", 4, -4); F.lab((3, 0), "3", "lt", 6, 6)
    F.lab((3.75, f(3.75)), "y=f(x)", "rb", -8, -2)
    return F.render()


def G33_1191():                     # y=lnx/x, 두 직선 x=k, x=e^{3√2}
    f = lambda x: math.log(x) / x
    F = Frame((-1.3, 15.2), (-0.24, 0.52), 42, 560, (20, 16, 50, 40)); F.axes()
    graph(F, f, 0.8, 14.6)
    for x, t in ((4.6, "x=k"), (13, r"x=e^{3\sqrt{2}}")):
        F.seg((x, -0.13), (x, 0.5)); F.lab((x, -0.13), t, "ct", 0, 6)
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((1, 0), "1", "lt", 8, 6)
    F.lab((6.3, f(6.3)), r"y=\dfrac{\ln x}{x}", "lb", 4, -8)
    return F.render()


def G33_1193():                     # y=t+sin(πx/2) (0≤x≤2), A(y축 쪽), B
    t = -0.5; f = lambda x: t + math.sin(PI * x / 2); z = lambda x: 0
    F = Frame((-0.4, 2.75), (-0.95, 1.05), 210, 210, (20, 16, 20, 12))
    region(F, f, z, 0, 1 / 3, SKY); region(F, f, z, 1 / 3, 5 / 3, PINK)
    F.axes()
    graph(F, f, 0, 2)
    F.dashed((2, 0), (2, t)); F.dashed((0, t), (2, t))
    F.lab((0.62, -0.26), "A", "cc"); pointer(F, (F.P(0.54, 0)[0], F.P(0, -0.25)[1]), (0.1, -0.13), 0.15); F.lab((1, 0.22), "B", "cc")
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((2, 0), "2", "cb", 0, -6); F.lab((0, t), "t", "rc", -8, 0)
    F.lab((1, 0.5), r"y=t+\sin\dfrac{\pi x}{2}", "cb", 0, -10)
    return F.render()


def G33_1204():                     # y=e^x, y=xe^x, y축, x=2
    f, g = math.exp, lambda x: x * math.exp(x)
    F = Frame((-1.9, 3.4), (-1.7, 17.0), 105, 25, (20, 16, 60, 12))
    region(F, f, g, 0, 1, SKY); region(F, g, f, 1, 2, PINK)
    F.axes()
    graph(F, f, -1.7, math.log(15.9)); graph(F, g, -1.7, 2.06)
    F.seg((2, -1.2), (2, 16.4))
    F.lab((1.79, 8.4), "B", "cc"); F.lab((-0.75, 5.6), "A", "cc")
    pointer(F, (F.P(-0.6, 5.2)[0], F.P(0, 5.0)[1]), (0.2, 0.75), -0.12)
    F.pt((0, 0), "O", "lt", 6, 6); F.lab((2, 0), "2", "lt", 6, 6)
    F.lab((math.log(12), 12), "y=e^{x}", "lc", 10, 0); F.lab((1.9, 13), "y=xe^{x}", "rc", -10, 0)
    return F.render()


def G33_1205():                     # y=e^{-2x}, y=√e, x=k
    f = lambda x: math.exp(-2 * x); s = math.sqrt(math.e); k = 0.38; z = lambda x: 0
    F = Frame((-0.75, 2.0), (-0.55, 2.7), 200, 150, (20, 16, 20, 30))
    region(F, lambda x: s, f, -0.25, 0, SKY); region(F, f, z, 0, k, PINK)
    F.axes()
    graph(F, f, -0.48, 1.6)
    F.seg((-0.7, s), (1.9, s)); F.seg((k, -0.32), (k, 2.45))
    F.lab((k / 2, 0.36), "B", "cc"); F.lab((-0.52, 1.15), "A", "cc")
    pointer(F, (F.P(-0.45, 0)[0], F.P(0, 1.2)[1]), (-0.06, 1.38), -0.2)
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((k, -0.32), "x=k", "ct", 0, 6)
    F.lab((1.55, s), r"y=\sqrt{e}", "cb", 0, -6); F.lab((0.95, f(0.95)), "y=e^{-2x}", "lb", 0, -8)
    return F.render()


def G33_1207():                     # y=kcosx, y=e^x-1, x=π, S₁·S₂
    k = 1.9; f = lambda x: k * math.cos(x); g = lambda x: 0.5 * (math.exp(0.55 * x) - 1); z = lambda x: 0
    lo, hi = 1, 1.5
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) > g(m) else (lo, m)
    F = Frame((-0.6, 4.6), (-0.8, 2.95), 130, 130, (20, 16, 110, 36))
    region(F, f, g, 0, lo, SKY)
    F.poly([(lo + (PI - lo) * i / 80, g(lo + (PI - lo) * i / 80)) for i in range(81)] + [(PI, 0), (PI / 2, 0)]
           + [(PI / 2 - (PI / 2 - lo) * i / 20, f(PI / 2 - (PI / 2 - lo) * i / 20)) for i in range(21)], PINK)
    F.axes()
    graph(F, f, -0.35, 1.93); graph(F, g, 0, 3.4)
    F.seg((PI, -0.45), (PI, 2.85))
    F.lab((0.5, 0.95), "S_{1}", "cc"); F.lab((2.5, 0.62), "S_{2}", "cc")
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((0, k), "k", "rb", -6, -4)
    F.lab((PI / 2, 0), r"\frac{\pi}{2}", "rt", -6, 6); F.lab((PI, -0.45), r"x=\pi", "ct", 0, 6)
    F.lab((0.62, f(0.62)), r"y=k\cos x", "lb", 6, -4); F.lab((3.25, g(3.05)), "y=e^{x}-1", "lc", 14, 0)
    return F.render()


def G33_1211():                     # y=e^{nx}, 원점을 지나는 접선, y축
    f = math.exp; m = math.e
    F = Frame((-1.5, 2.3), (-0.75, 4.6), 160, 100, (20, 16, 20, 12))
    region(F, f, lambda x: m * x, 0, 1, SKY)
    F.axes()
    graph(F, f, -1.35, 1.42); F.seg((-0.2, -0.2 * m), (1.55, 1.55 * m))
    F.dashed((1, 0), (1, m)); F.dashed((0, m), (1, m)); dot(F, (1, m))
    F.pt((0, 0), "O", "lt", 6, 6); F.lab((1, 0), "t", "ct", 0, 8)
    F.lab((0, m), "f(t)", "rc", -8, 0); F.lab((0, 1), "1", "rb", -6, -6)
    F.lab((1.3, f(1.3)), "y=f(x)", "rb", -8, 0)
    return F.render()


def G33_1222():                     # 높이 12인 입체도형, 높이 a인 단면
    H, R, k, a = 5.6, 2.3, 0.2, 3.6 / 12
    r = lambda t: R * math.sqrt(max(0.0, math.cos(PI * t / 2)))
    ts = [1 - (1 - i / 120) ** 2 for i in range(121)]
    F = frame([(-R, 0), (R, H), (0, -R * k)], L=520, m=(40, 20, 40, 24))
    side = [(r(t), H * t) for t in ts]; left = [(-x, y) for x, y in side]
    F.poly(ell((0, 0), R, R * k, 180, 360) + side + left[::-1], SKY)
    path(F, side); path(F, left)
    path(F, ell((0, 0), R, R * k, 180, 360)); path(F, ell((0, 0), R, R * k, 0, 180), LN, True)
    ra = r(a)
    path(F, ell((0, a * H), ra, ra * k, 180, 360), LN); path(F, ell((0, a * H), ra, ra * k, 0, 180), LN, True)
    F.seg((0, 0), (0, H)); F.seg((0, 0), (R, 0))
    right_mark(F, (0, 0), (1, 0), (0, 1), 0.22)
    dot(F, (0, 0)); dot(F, (0, a * H))
    dims(F, (0, 0), (0, H), "12", (1, H / 2), 0.2); dims(F, (0, 0), (0, a * H), "a", (-1, 1), 0.3)
    return F.render()


def G33_1225():                     # 반지름 5인 구, 중심 O에서 4만큼 떨어진 평면
    n = (0.5, 0.72, 0.4817); s = math.hypot(n[0], n[1])
    u = (n[1] / s, -n[0] / s, 0)
    v = (n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], 0)
    v = (v[0], v[1])
    C = (4 * n[0], 4 * n[1])
    q = lambda a, b: (C[0] + a * u[0] + b * v[0], C[1] + a * u[1] + b * v[1])
    U, V = 5.6, 4.7
    par = [q(-U, -V), q(U, -V), q(U, V), q(-U, V)]
    F = frame(par + [(-5, 0), (0, -5), (5, 5)], L=520, m=(24, 20, 24, 24))
    disc = [q(3 * math.cos(2 * PI * i / 120), 3 * math.sin(2 * PI * i / 120)) for i in range(121)]
    F.poly(disc, SKY)
    path(F, par + par[:1], LN); path(F, disc)

    def inside(p, _):
        x, y = p[0] - C[0], p[1] - C[1]
        a = x * u[0] + y * u[1]; b = (x * v[0] + y * v[1]) / (v[0] ** 2 + v[1] ** 2)
        return p[0] * n[0] + p[1] * n[1] > 4 or (abs(a) < U and abs(b) < V)
    for r, h in runs(F, ell((0, 0), 5, 5, 200, 560, 720), inside):
        path(F, r, STROKE if not h else LN, h)
    F.seg((0, 0), C); dot(F, (0, 0)); dot(F, C)
    F.pt((0, 0), "O", "rc", -8, 0)
    dims(F, (0, 0), C, "4", (0, 4), 0.3)
    return F.render()


def G33_1226():                     # 반구에 외접한 입체도형(밑면 정삼각형)과 단면
    e = math.radians(23); ce, se = math.cos(e), math.sin(e)
    pr = lambda x, y, z: (x, z * ce + y * se)
    az = [math.radians(d) for d in (170, 296, 56)]           # 왼쪽, 앞, 뒤 오른쪽 꼭짓점
    V = lambda i, z: pr(2 * math.sqrt(max(0, 1 - z * z)) * math.cos(az[i]), 2 * math.sqrt(max(0, 1 - z * z)) * math.sin(az[i]), z)
    zs = [math.sin(PI / 2 * i / 80) for i in range(81)]
    crv = [[V(i, z) for z in zs] for i in range(3)]
    psi = math.atan(math.sin(math.radians(113)) / math.tan(e)); zt = math.sin(psi)
    ox, k2, oy = 3.75, 0.78, -0.05
    F = Frame((-2.1, ox + 1.5), (-1.0, 1.3), 100, 100, (20, 20, 20, 20))
    tr = [(ox + 2 * k2 * math.cos(math.radians(d)), oy + 2 * k2 * math.sin(math.radians(d))) for d in (90, 210, 330)]
    F.poly(ell((ox, oy), k2, k2, 0, 360), "#fff"); F.poly(tr, SKY)
    path(F, tr + tr[:1]); path(F, ell((ox, oy), k2, k2, 0, 360), LN)
    lt, rt = V(0, zt), V(2, zt)
    L = [V(0, z * zt) for z in zs]; Rr = [V(2, z * zt) for z in zs]
    F.poly(L + Rr[::-1] + [V(1, 0)], SKY)
    path(F, L); path(F, Rr); path(F, [lt, rt]); path(F, crv[1])
    path(F, [V(0, 0), V(1, 0), V(2, 0)]); path(F, [V(0, 0), V(2, 0)], LN, True)
    for i in (0, 2):
        path(F, [V(i, zt + (1 - zt) * j / 10) for j in range(11)], LN)
    path(F, [pr(math.cos(2 * PI * i / 90), math.sin(2 * PI * i / 90), 0) for i in range(91)], LN, True)
    path(F, [(math.cos(PI * i / 90), math.sin(PI * i / 90)) for i in range(91)], LN, True)
    F.seg((0, 0), pr(0, 0, 1)); F.seg((0, 0), (1, 0))
    right_mark(F, (0, 0), (1, 0), (0, 1), 0.1)
    F.lab((-1.5, 1.05), "1", "cc"); pointer(F, (F.P(-1.38, 0)[0], F.P(0, 1.05)[1]), (0, 0.62), -0.15)
    return F.render()


def G33_1230():                     # 밑면 y=4sinx(0≤x≤π)와 x축, x축에 수직인 단면(직각이등변삼각형 − 사분원)
    ex, ey, ez = (1.0, -0.5), (0.36, 0.19), (0, 0.42)
    pr = lambda x, y, z: (x * ex[0] + y * ex[0] * 0 + y * ey[0] + z * ez[0], x * ex[1] + y * ey[1] + z * ez[1])
    c = 1.15; w = 4 * math.sin(c); r = w / math.sqrt(2)
    P, Q, R = pr(c, 0, 0), pr(c, w, 0), pr(c, w, w)
    F = frame([pr(-0.5, 0, 0), pr(3.9, 0, 0), pr(0, 5.0, 0), R, pr(0, -1.4, 0)], L=560, m=(24, 50, 175, 60))
    sec = [pr(c, w - r * math.cos(PI / 2 * i / 40), r * math.sin(PI / 2 * i / 40)) for i in range(41)]
    F.poly(sec + [Q], "#fff"); F.poly([P, Q, R], SKY)
    a = 'marker-end="url(#ar)"'
    F.seg(pr(-0.5, 0, 0), pr(3.9, 0, 0), AX, a); F.seg(pr(0, -1.4, 0), pr(0, 5.0, 0), AX, a)
    path(F, [pr(PI * i / 160, 4 * math.sin(PI * i / 160), 0) for i in range(161)])
    path(F, [P, Q, R, P]); path(F, sec, LN)

    def rm3(o, d1, d2, k):
        A = [o[j] + k * d1[j] for j in range(3)]; B = [o[j] + k * d2[j] for j in range(3)]
        path(F, [pr(*A), pr(*[A[j] + k * d2[j] for j in range(3)]), pr(*B)], LN)
    rm3((c, w, 0), (0, -1, 0), (0, 0, 1), 0.4)
    A, B = pr(c + 0.14, 0, 0), pr(c, 0.4, 0); path(F, [A, pr(c + 0.14, 0.4, 0), B], LN)
    F.pt((0, 0), "O", "ct", -10, 12); F.pt(P, "P", "rt", -2, 8); F.pt(Q, "Q", "lt", 6, 2); F.pt(R, "R", "cb", 0, -6)
    F.lab(pr(PI, 0, 0), r"\pi", "rt", -4, 8)
    F.lab(pr(3.9, 0, 0), "x", "rt", -6, 10); F.lab(pr(0, 5.0, 0), "y", "rb", -10, -2)
    q = pr(2.3, 4 * math.sin(2.3), 0); F.lab(q, r"y=4\sin x", "lb", 8, 0)
    return F.render()


def G33_1232():                     # y=sin(πx), y=-x, x축에 수직인 직선 PQ, R
    f = lambda x: math.sin(PI * x); p = 0.35
    F = Frame((-0.33, 1.45), (-0.85, 1.3), 260, 220, (20, 16, 20, 12)); F.axes()
    graph(F, f, -0.17, 1.15); F.seg((-0.27, 0.27), (0.68, -0.68))
    F.seg((p, f(p)), (p, -p)); right_mark(F, (p, 0), (0, 0), (p, 1), 0.05)
    F.pt((0, 0), "O", "rt", -20, 4); F.pt((p, 0), "P", "lt", 6, 6); F.pt((p, f(p)), "Q", "cb", -4, -8); F.pt((p, -p), "R", "ct", -2, 8)
    F.lab((1, 0), "1", "lb", 6, -4); F.lab((0.68, -0.68), "y=-x", "lc", 8, 0)
    F.lab((0.72, f(0.72)), r"y=\sin(\pi x)", "lb", 8, -2)
    return F.render()


def G33_1235():                     # 정삼각형 ABC(한 변 2), AB에 수직인 단면이 반원
    ex, ey, ez = (0.62, -0.62), (0.52, 0.55), (0, 0.8)
    pr = lambda x, y, z: (x * ex[0] + y * ey[0], x * ex[1] + y * ey[1] + z * ez[1])
    s3 = math.sqrt(3); A, B, C = pr(-1, 0, 0), pr(1, 0, 0), pr(0, s3, 0)
    p = -0.45; d = s3 * (1 + p); P, Q = pr(p, 0, 0), pr(p, d, 0)
    half = [pr(p, d / 2 - d / 2 * math.cos(PI * i / 80), d / 2 * math.sin(PI * i / 80)) for i in range(81)]
    F = frame([A, B, C, half[40]], L=430, m=(56, 40, 50, 50))
    F.poly(half, SKY); path(F, half); path(F, [P, Q])

    def ins(q):
        c = False
        for (x1, y1), (x2, y2) in zip(half, half[1:] + half[:1]):
            if (y1 > q[1]) != (y2 > q[1]) and q[0] < (x2 - x1) * (q[1] - y1) / (y2 - y1) + x1:
                c = not c
        return c
    ac = [(A[0] + (C[0] - A[0]) * i / 300, A[1] + (C[1] - A[1]) * i / 300) for i in range(301)]
    for r, h in runs(F, ac, lambda a, b: ins(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))):
        path(F, r, STROKE if not h else LN, h)
    path(F, [A, B, C])
    k = 0.13; path(F, [pr(p + k, 0, 0), pr(p + k, k, 0), pr(p, k, 0)], LN)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "ct", 0, 8); F.pt(C, "C", "lb", 6, 0)
    dims(F, A, B, "2", C, 0.24)
    return F.render()


def G33_1236():                     # 반지름 6 cm인 반구 그릇을 30° 기울임
    R = 6.0; w = R * math.cos(math.radians(30)); y0 = -3.0; k = 0.17
    E1, E2 = (w, y0), (-w, 3.0)
    F = frame([(-R, 4.4), (R, -R), (R, 0)], L=520, m=(24, 24, 24, 24))
    F.poly(ell((0, y0), w, w * k, 0, 180) + ell((0, 0), R, R, 210, 330), SKY)
    path(F, ell((0, 0), R, R, 150, 330))
    a = math.radians(-30); m = 1.05
    path(F, [(R * math.cos(t) * math.cos(a) - m * math.sin(t) * math.sin(a), R * math.cos(t) * math.sin(a) + m * math.sin(t) * math.cos(a))
             for t in [2 * PI * i / 160 for i in range(161)]])
    path(F, ell((0, y0), w, w * k, 0, 360), LN)
    F.seg(E2, E1); F.seg((-w, y0), E1); F.seg((0, 0), (0, -R)); dot(F, (0, 0))
    ang(F, E1, (0, y0), E2, None, r=56)
    F.lab((2.5, -4.75), r"30^{\circ}", "cc"); pointer(F, (F.P(2.9, 0)[0], F.P(0, -4.2)[1]), (3.75, -2.6), -0.15)
    F.pt((0, 0), "O", "cb", 4, -10)
    def arc2(p, q, c):                                    # p에서 q까지 휜 점선(길이 표시)
        path(F, [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * c[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * c[1] + t * t * q[1]) for t in [i / 40 for i in range(41)]], 1.5, True)
    arc2((0, 0), E1, (3.1, 0.15)); arc2((0, 0), (0, -R), (-1.5, -3))
    F.lab((4.6, 2.0), r"6\ \mathrm{cm}", "cc"); pointer(F, (F.P(4.3, 0)[0], F.P(0, 1.5)[1]), (2.7, -0.55), -0.2)
    F.lab((-3.2, -0.9), r"6\ \mathrm{cm}", "cc"); pointer(F, (F.P(-2.2, 0)[0], F.P(0, -1.0)[1]), (-0.65, -1.7), 0.15)
    return F.render()


def G33_1237():                     # 밑면 반지름 a, 높이 2a인 원기둥, 밑면의 중심을 지나고 60° 기운 평면
    k = 0.17; t0 = math.radians(24)
    pr = lambda x, y, z: (x, y * k + z)
    cy = lambda t, z: pr(math.cos(t), math.sin(t), z)
    S, T, U = cy(t0 - PI / 2, 0), cy(t0 + PI / 2, 0), cy(t0, math.sqrt(3))
    F = frame([(-1, 2 + k), (1.5, 0), (0, -k - 0.18)], L=520, m=(24, 20, 40, 40))
    cut = [cy(t0 - PI / 2 + PI * i / 120, math.sqrt(3) * math.sin(PI * i / 120)) for i in range(121)]
    F.poly(cut, SKY)
    path(F, ell((0, 2), 1, k, 0, 360)); path(F, ell((0, 0), 1, k, 180, 360)); path(F, ell((0, 0), 1, k, 0, 180), LN, True)
    F.seg((-1, 0), (-1, 2), STROKE); F.seg((1, 0), (1, 2), STROKE)
    path(F, cut, LN); path(F, [S, T], LN); path(F, [(0, 0), U], LN); path(F, [(0, 0), cy(t0, 0)], LN)
    dot(F, (0, 0))
    ang(F, (0, 0), cy(t0, 0), U, r"60^{\circ}", r=30, far=42)
    dims(F, (0, 0), cy(t0, 0), "a", (0, 1), 0.52); dims(F, (1, 0), (1, 2), "2a", (0, 1), 0.16)
    return F.render()


def SN_203():                       # y=sin(x/2), y=cos(x/2), n등분점 P_k와 삼각형 P_kQ_kR_{k-1}
    f, g = lambda x: math.sin(x / 2), lambda x: math.cos(x / 2)
    h = PI / 16; p = lambda i: (i * h, 0)
    F = Frame((-0.25, 2.2), (-0.32, 1.4), 440, 250, (20, 16, 120, 30))
    K, K1 = p(5), p(4); Q = (K[0], f(K[0])); R1, R = (K1[0], g(K1[0])), (K[0], g(K[0]))
    F.poly([K, Q, R1], SKY)
    F.axes()
    graph(F, f, -0.18, 1.8); graph(F, g, -0.18, 1.8)
    F.dashed(K1, R1); F.dashed(Q, R); F.dashed(p(8), (PI / 2, f(PI / 2)))
    lines(F, R1, Q, K, R1)
    for i in (1, 2, 4, 5, 7, 8):
        dot(F, p(i))
    F.pt((0, 0), "O", "rt", -6, 6)
    for i, t in ((1, r"\mathrm{P}_{1}"), (2, r"\mathrm{P}_{2}"), (4, r"\mathrm{P}_{k-1}"), (5, r"\mathrm{P}_{k}"), (7, r"\mathrm{P}_{n-1}")):
        F.lab(p(i), t, "ct", 6 if i == 5 else -6 if i in (4, 7) else 0, 8)
    fdots(F, [(3 * h + d, -0.12) for d in (-0.03, 0, 0.03)]); fdots(F, [(6 * h + d, -0.12) for d in (-0.03, 0, 0.03)])
    F.lab(p(8), r"\frac{\pi}{2}", "ct", 4, 8); F.pt(p(8), "P", "lb", 6, -4)
    F.lab(R1, r"\mathrm{R}_{k-1}", "cb", -6, -8); F.lab(R, r"\mathrm{R}_{k}", "lb", 2, -8); F.lab(Q, r"\mathrm{Q}_{k}", "lt", 6, 4)
    F.lab((1.8, f(1.8)), r"y=\sin\frac{x}{2}", "lc", 8, -34); F.lab((1.8, g(1.8)), r"y=\cos\frac{x}{2}", "lc", 8, 40)
    return F.render()


def SN_206():                       # y=cosx, y=(7/12)tanx, y축 (0≤x<π/2)
    f, g = math.cos, lambda x: 7 / 12 * math.tan(x); th = math.asin(0.75)
    F = Frame((-0.4, 2.35), (-0.4, 2.05), 230, 210, (20, 16, 60, 12))
    region(F, f, g, 0, th, SKY)
    F.axes()
    graph(F, f, 0, PI / 2); graph(F, g, 0, 1.265)
    F.dashed((PI / 2, 0), (PI / 2, 1.9))
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="6" fill="#fff" stroke="#000" stroke-width="2"/>' % F.P(PI / 2, 0))
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((0, 1), "1", "rc", -8, 0); F.lab((PI / 2, 0), r"\frac{\pi}{2}", "ct", 0, 10)
    F.lab((1.23, g(1.23)), r"y=\dfrac{7}{12}\tan x", "rb", -6, 0); F.lab((1.68, 0.62), r"y=\cos x", "lc", 0, 0)
    pointer(F, (F.P(1.66, 0)[0], F.P(0, 0.62)[1]), (1.17, f(1.17)), 0.18)
    return F.render()


def solid(F, h, x0, x1, xm, pr, d, full, ext=0.0, lw=0.0):
    """밑면이 y=h(x)(x0≤x≤x1)와 x축 사이, x축에 수직인 단면이 정사각형인 입체. d: 보는 쪽 방향, full: 곡선 전체의 x 범위"""
    N = 80; X = [x0 + (x1 - x0) * i / N for i in range(N + 1)]
    E = lambda f, a, b, n=80: [f(a + (b - a) * i / n) for i in range(n + 1)]

    def hidden(a, b):
        p = [(a[i] + b[i]) / 2 for i in range(3)]
        for s in (0.02, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1, 1.4, 1.9, 2.5, 3.2):
            q = [p[i] + s * d[i] for i in range(3)]
            if x0 + 0.004 < q[0] < x1 - 0.004 and 0.004 < q[1] < h(q[0]) - 0.004 and 0.004 < q[2] < h(q[0]) - 0.004:
                return True
        return False

    def draw(pts, wd=LN, hide=True):
        for r, hd in runs(F, pts, hidden):
            if hd and not hide:
                continue
            path(F, [pr(*q) for q in r], wd, hd)
    sq = lambda x: [(x, 0, 0), (x, h(x), 0), (x, h(x), h(x)), (x, 0, h(x))]
    faces = [[(x, 0, 0) for x in X] + [(x, 0, h(x)) for x in reversed(X)],
             [(x, h(x), 0) for x in X] + [(x, h(x), h(x)) for x in reversed(X)],
             [(x, 0, h(x)) for x in X] + [(x, h(x), h(x)) for x in reversed(X)], sq(x0), sq(x1)]
    F.poly([pr(*q) for q in sq(xm)], DEEP)
    for f_ in faces:
        F.poly([pr(*q) for q in f_], SKY)
    for x in (x0, x1):
        H = h(x)
        for a, b in (((x, 0, 0), (x, 0, H)), ((x, 0, H), (x, H, H)), ((x, H, H), (x, H, 0)), ((x, 0, 0), (x, H, 0))):
            draw(E(lambda t: tuple(a[i] + (b[i] - a[i]) * t for i in range(3)), 0, 1, 60))
    draw([(x, 0, h(x)) for x in X]); draw([(x, h(x), h(x)) for x in X]); draw([(x, h(x), 0) for x in X])
    path(F, [pr(*q) for q in sq(xm) + sq(xm)[:1]], LN)
    a, b = full
    for u, v in ((a, x0), (x1, b)):
        if v > u:
            path(F, [pr(*q) for q in E(lambda x: (x, h(x), 0), u, v, 120)], LN, True)
    if ext:
        for x in (x0, x1):
            draw(E(lambda y: (x, y, 0), h(x), h(x) + ext, 60)); draw(E(lambda y: (x, y, 0), -lw, 0, 20))
    return hidden


def _view(ex, ey, ez):
    """보는 방향: x·ex+y·ey+z·ez=0이고 z>0"""
    D = ex[0] * ey[1] - ex[1] * ey[0]                       # x ex + y ey = (0, -ez)
    x, y = (0 * ey[1] + ez * ey[0]) / D, (-ez * ex[0]) / D
    n = math.sqrt(x * x + y * y + 1)
    return (x / n, y / n, 1 / n)


def _solidfig(h, x0, x1, xm, full, ex, ey, ez, xr, yr, labs, curve_lab, L=560, ext=1.0, lw=0.6, m=(30, 30, 300, 120)):
    pr = lambda x, y, z: (x * ex[0] + y * ey[0], x * ex[1] + y * ey[1] + z * ez)
    hm = max(h(x0), h(x1), h(xm))
    F = frame([pr(xr[0], 0, 0), pr(xr[1], 0, 0), pr(0, yr[0], 0), pr(0, yr[1], 0), pr(x0, h(x0), h(x0)), pr(x1, h(x1), h(x1)), pr(xm, hm, hm)], L=L, m=m)
    a = 'marker-end="url(#ar)"'
    hid = solid(F, h, x0, x1, xm, pr, _view(ex, ey, ez), full, ext, lw)
    F.seg(pr(xr[0], 0, 0), pr(xr[1], 0, 0), AX, a)
    ys = [(0, yr[0] + (yr[1] - yr[0]) * i / 100, 0) for i in range(101)]
    for rn, hd in runs(F, ys, hid):
        path(F, [pr(*q) for q in rn], AX if not hd else 1.5, hd)
    F.seg(pr(*ys[97]), pr(*ys[100]), AX, a)
    F.lab(pr(xr[1], 0, 0), "x", "rt", -4, 10); F.lab(pr(0, yr[1], 0), "y", "rb", -10, 6)
    for x, t, anc, dx, dy in labs:
        F.lab(pr(x, -lw, 0), t, anc, dx, dy)
    (x, t, anc, dx, dy) = curve_lab
    F.lab(pr(x, h(x), 0), t, anc, dx, dy)
    return F, pr


def SN_207():
    h = lambda x: max(0.0, -math.log(x / 2) / math.sqrt(x))
    F, pr = _solidfig(h, 0.5, 1, 0.72, (0.36, 2), (2.3, -0.62), (0.55, 0.6), 0.82, (-0.35, 2.35), (-0.8, 2.0),
                      [(0.5, r"x=\frac{1}{2}", "rt", 10, 6), (1, "x=1", "ct", 14, 6)], (1.42, r"y=-\dfrac{1}{\sqrt{x}}\ln\dfrac{x}{2}", "lb", 14, -6), ext=0.9, lw=0.7, m=(30, 30, 160, 100))
    F.pt((0, 0), "O", "ct", 0, 12)
    return F.render()


def GM_399():
    h = lambda x: math.sqrt(max(0.0, (1 - 2 * x) * math.cos(x)))
    F, pr = _solidfig(h, 0.75 * PI, 1.25 * PI, PI, (PI / 2, 1.5 * PI), (1.05, -0.12), (0.42, 0.52), 0.8, (-0.5, 5.7), (-0.9, 4.6),
                      [(0.75 * PI, r"x=\frac{3}{4}\pi", "ct", -16, 6), (1.25 * PI, r"x=\frac{5}{4}\pi", "ct", 6, 6)],
                      (4.5, r"y=\sqrt{(1-2x)\cos x}", "lb", 16, 0), ext=1.6, lw=0.8, m=(30, 30, 330, 120))
    F.pt((0, 0), "O", "lt", 8, 8)
    return F.render()


def GM_400():
    h = lambda x: math.sqrt(max(0.0, (5 - x) * math.log(x)))
    F, pr = _solidfig(h, 2, 4, 3, (1, 5), (1.05, -0.14), (0.4, 0.52), 0.85, (-0.5, 6.4), (-0.7, 3.3),
                      [(2, "x=2", "ct", -8, 6), (4, "x=4", "ct", 0, 6)], (4.75, r"y=\sqrt{(5-x)\ln x}", "lb", 14, -4), ext=1.5, lw=0.8)
    F.pt((0, 0), "O", "lt", 8, 8)
    return F.render()


def GM_405():
    h = lambda x: 1 + 0.5 * x + 0.55 * x * x               # 개형(원래 식은 오른쪽 끝이 너무 가팔라 완만하게)
    F, pr = _solidfig(h, 0, PI / 3, 0.52, (-0.22, 1.2), (2.2, -0.2), (0.55, 0.56), 0.85, (-0.3, 2.1), (-0.5, 4.0),
                      [(PI / 3, r"x=\frac{\pi}{3}", "ct", -4, 6)], (1.2, r"y=\sqrt{\sec^{2}x+\tan x}", "lt", -30, 14), ext=0.8, lw=0.6, m=(30, 30, 320, 130))
    F.pt((0, 0), "O", "lt", 6, 10)
    return F.render()


def SN_209():                       # y=x², x축 위의 P, P를 지나고 x축에 수직인 직선과 곡선의 교점 Q
    f = lambda x: x * x; p = 1.45
    F = Frame((-1.5, 2.6), (-0.65, 3.9), 120, 105, (20, 16, 60, 12)); F.axes()
    graph(F, f, -1.25, 1.88); F.seg((p, -0.5), (p, 3.6))
    dot(F, (p, 0)); dot(F, (p, f(p)))
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((p, 0), "P", "lt", 8, 6); F.pt((p, f(p)), "Q", "lt", 10, 2)
    F.lab((1.88, f(1.88)), "y=x^{2}", "lc", 8, 4)
    return F.render()


def SN_210():                       # y=x/(x+1)과 원점을 지나는 직선 l
    f = lambda x: x / (x + 1); t = 0.38
    F = Frame((-0.85, 3.4), (-0.95, 1.45), 145, 190, (20, 16, 165, 12))
    region(F, f, lambda x: t * x, 0, 1 / t - 1, SKY)
    F.axes()
    graph(F, f, -0.46, 2.75); F.seg((-0.7, -0.7 * t), (2.75, 2.75 * t))
    ang(F, (0, 0), (1, 0), (1, t), None, r=60)
    F.lab((0.62, 0), r"\theta", "ct", 6, 14); pointer(F, (F.P(0.62, 0)[0], F.P(0, 0)[1] + 22), (0.42, 0.05), 0.25)
    F.pt((0, 0), "O", "lt", 6, 6)
    F.lab((0.55, 0.95), r"S(\theta)", "cc"); pointer(F, (F.P(0.62, 0)[0], F.P(0, 0.82)[1]), (0.75, 0.36), -0.12)
    F.lab((2.75, 2.75 * t), "l", "lb", 6, 0); F.lab((2.75, f(2.75)), r"y=\dfrac{x}{x+1}", "lt", 6, -14)
    return F.render()


def SN_211():                       # y=g(x)와 x축에 평행한 직선 l, 교점 a, b, c, d
    b = -math.sqrt(math.log(3) / 8); a, c, d = 3 * b, -2 * b, -6 * b
    g = lambda x: -2 * x * math.exp(-x * x) if x < 0 else x * math.exp(-x * x / 4)
    t = g(b)
    F = Frame((-3.0, 4.6), (-0.33, 1.5), 105, 220, (20, 16, 40, 12))
    region(F, g, lambda x: t, a, b, SKY); region(F, g, lambda x: t, c, d, SKY)
    F.axes()
    graph(F, g, -2.55, 0); graph(F, g, 0, 3.9)
    F.seg((-2.8, t), (4.1, t))
    for x, n in ((a, "a"), (b, "b"), (c, "c"), (d, "d")):
        F.dashed((x, 0), (x, t)); F.lab((x, 0), n, "ct", 0, 8)
    F.pt((0, 0), "O", "lt", 6, 6); F.lab((4.1, t), "l", "lc", 8, 0)
    F.lab((2.35, g(2.05)), "y=g(x)", "lb", 0, -8)
    return F.render()


def SOL_G33_1128():                 # (해설) y=sinx, y=1-cosx, x=0, x=π로 둘러싸인 도형
    f, g = math.sin, lambda x: 1 - math.cos(x)
    F = Frame((-0.75, 4.35), (-0.75, 2.75), 130, 130, (20, 16, 235, 40))
    region(F, f, g, 0, PI / 2, SKY); region(F, g, f, PI / 2, PI, SKY)
    F.axes()
    graph(F, f, -0.6, 3.75); graph(F, g, -0.5, 3.75)
    F.seg((PI, -0.3), (PI, 2.25))
    F.dashed((PI / 2, 0), (PI / 2, 1)); F.dashed((0, 1), (PI / 2, 1)); F.dashed((0, 2), (PI, 2))
    F.lab((0, 0), "\\mathrm{O}", "lt", 6, 6); F.lab((0, 1), "1", "rc", -8, 0); F.lab((0, 2), "2", "rc", -8, 0)
    F.lab((PI / 2, 0), r"\dfrac{\pi}{2}", "ct", 0, 8); F.lab((PI, 0), r"\pi", "rt", -8, 6)
    F.lab((3.75, g(3.75)), r"y=1-\cos x", "lc", 8, 0); F.lab((3.75, f(3.75)), r"y=\sin x", "lt", 8, -6)
    return F.render()


PROB10 = {"mi2p_%s.png" % n: fn for n, fn in list(globals().items()) if n[:4] in ("G33_", "GM_3", "GM_4", "SN_2") and callable(fn)}
PROB10["mi2s_G33_1128.png"] = SOL_G33_1128
