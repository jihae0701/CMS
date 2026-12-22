# -*- coding: utf-8 -*-
"""SKYMATH 대수 8~10단원(수열·수열의 합·수학적 귀납법) 문제 그림 (2026-12-22). 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_sky810.py [파일 …] → 도구/그림/sky8_*.png 등, 폭 sky_widths.json
값은 문제의 값. 바꾼 것:
- 8-8 AC:BC는 답(√6/3)이 드러나지 않게 0.7로(개형)  - 8-57 a=2, b=1.6으로 그린 개형
- 8-50 그림 R1, R2는 해설의 관계(반지름 1/√3배, 사분원이 A_nC_n에 접함)대로
- 9-23 n=5, 9-59 B_n(1.5, √1.5)로 그린 개형  - 10-41 k=2로 그린 개형
- 색이 있던 그림은 연한 색, 사진(9-55 공, 10-43 하노이의 탑)은 선 그림으로
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, dot, right_mark, DASH, STROKE, LN
from extras import bold, graph, pointer, R_END
from draw_alg7 import polar, lerp, dist, apex, foot, circle, disk, lines, name, names, ang, dims, frame
from draw_sky5 import arcpx, labpx, ray, ell, arc, sector
from draw_sky7 import fr, inter, sub, cen

PI = math.pi
D2R = PI / 180
PINK, GREEN, SKY, PURPLE, YEL = "#ffd9e6", "#dcf3d2", "#d6ecfb", "#e8defa", "#fff3bf"
MG = (20, 16, 20, 12)


def S(n, s):
    return r"\mathrm{%s}_{%s}" % (n, s)


def O_(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def fp(F, pts, col):
    """색칠을 그리는 순서대로(위에 덮이게) 넣는다"""
    F.svg.append('<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), col))


def box(F, x, y, w, h, fill=None, wd=LN, top=False):
    P = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if fill:
        fp(F, P, fill) if top else F.poly(P, fill)
    lines(F, *P, P[0], wd=wd)


# ---------------------------------------------------------------- 8단원
def p8_08():
    B, C = (0, 0), (5, 0)
    Dx = 5 - 3.5 ** 2 / 5
    Dd = (Dx, 0); A = (Dx, math.sqrt(Dx * (5 - Dx)))
    F = fr([A, B, C, (-0.4, -0.4), (5.4, A[1] + 0.3)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, A, Dd)
    right_mark(F, A, B, C, 0.25); right_mark(F, Dd, A, C, 0.25)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(Dd, "D", "ct", 0, 8)
    return F.render()


def p8_21():
    A, Dd, B, C = (1, 4), (3, 4), (0, 0), (4, 0)
    F = fr([A, Dd, B, C, (-0.9, -0.6), (4.9, 4.7)])
    lines(F, A, Dd, C, B, A, wd=STROKE)
    for k in (1, 2, 3, 9):
        P, Q = lerp(A, B, k / 10), lerp(Dd, C, k / 10)
        lines(F, P, Q); F.lab(P, S("P", k), "rc", -8, 0); F.lab(Q, S("Q", k), "lc", 8, 0)
    for p in (lerp(A, B, 0.6), lerp(Dd, C, 0.6), ((lerp(A, B, 0.6)[0] + lerp(Dd, C, 0.6)[0]) / 2, 1.6)):
        F.lab(p, r"\vdots", "cc", 0, 0)
    F.pt(A, "A", "rb", -6, -4); F.pt(Dd, "D", "lb", 6, -4); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0)
    dims(F, A, Dd, "2", B, 0.3); dims(F, B, C, "4", A, 0.15)
    return F.render()


def p8_27():
    a = 2
    A1, B1, C1, D1 = (-a, a), (-a, -a), (a, -a), (a, a)
    A2, B2, C2, D2 = (-a, 0), (0, -a), (a, 0), (0, a)
    A3, B3, C3, D3 = lerp(A2, B2, 0.5), lerp(B2, C2, 0.5), lerp(C2, D2, 0.5), lerp(D2, A2, 0.5)
    F = fr([(-2.5, -2.5), (2.5, 2.5)])
    lines(F, A1, B1, C1, D1, A1, wd=STROKE); lines(F, A2, B2, C2, D2, A2); lines(F, A3, B3, C3, D3, A3)
    lines(F, (-1, 0), (0, -1), (1, 0), (0, 1), (-1, 0), wd=1.6)
    lines(F, A1, C1); lines(F, B1, D1)
    O = (0, 0)
    for p, n in ((A1, "A"), (B1, "B"), (C1, "C"), (D1, "D")):
        name(F, p, n, O, 6, sub="1")
    for p, n in ((A2, "A"), (B2, "B"), (C2, "C"), (D2, "D")):
        name(F, p, n, O, 6, sub="2")
    F.lab(A3, S("A", 3), "ct", 0, 18); F.lab(B3, S("B", 3), "ct", 0, 18)
    F.lab(C3, S("C", 3), "cb", 0, -18); F.lab(D3, S("D", 3), "cb", 0, -18)
    F.pt(O, "O", "lc", 10, 0)
    return F.render()


def p8_37():
    F = fr([(-0.2, -0.2), (4.2, 4.2)], 400)

    def rec(x, y, s, d):
        h = s / 2
        F.poly([(x + h, y + h), (x + s, y + h), (x + s, y + s), (x + h, y + s)], PINK)
        for (qx, qy) in ((x, y + h), (x, y), (x + h, y)):
            if d > 1:
                rec(qx, qy, h, d - 1)
        for (qx, qy) in ((x, y + h), (x, y), (x + h, y), (x + h, y + h)):
            box(F, qx, qy, h, h, wd=1.6)
    rec(0, 0, 4, 3)
    box(F, 0, 0, 4, 4, wd=STROKE)
    return F.render()


def p8_38():
    phi = math.asin(1 - 2 ** -0.25)
    d = [1 / math.sin(phi)]
    for _ in range(4):
        d.append(d[-1] / (1 - math.sin(phi)))
    C = [(t * math.cos(phi), t * math.sin(phi)) for t in d]
    R = [t * math.sin(phi) for t in d]
    x0, x1 = 4.2, C[-1][0] + R[-1] + 3.0
    F = fr([(x0, -0.6), (x1, math.tan(2 * phi) * x1 + 0.3)], 560)
    F.seg((x0, 0), (x1, 0)); F.seg((x0, math.tan(2 * phi) * x0), (x1, math.tan(2 * phi) * x1))
    for i, (c, r) in enumerate(zip(C, R)):
        circle(F, c, r, wd=LN); dot(F, c, 4)
        F.lab((c[0], 0), r"C_{%d}" % (i + 1), "ct", 0, 8)
    F.lab((x1 - 1.0, 1.6), r"\cdots", "cc", 0, 0)
    F.lab((x1, 0), "m", "lc", 8, 0); F.lab((x1, math.tan(2 * phi) * x1), "l", "lc", 8, 0)
    return F.render()


def p8_49():
    A, B = (0, 0), (4, 0)
    C = apex(A, B, 2 * math.sqrt(2), 2)
    D1, D2 = apex(B, C, 1, math.sqrt(2), 1), apex(B, C, 1, math.sqrt(2), -1)
    Dd = D1 if D1[0] > D2[0] else D2
    F = fr([A, B, C, Dd, (-0.4, -0.4), (Dd[0] + 0.4, C[1] + 0.3)])
    lines(F, A, B, Dd, C, A, wd=STROKE); lines(F, B, C, wd=STROKE)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "cb", 0, -8); F.pt(Dd, "D", "lc", 8, 0)
    return F.render()


def _r50(F, ox, n):
    """그림 R_n(n=1, 2)을 x축 방향으로 ox만큼 옮겨서"""
    def T(p):
        return (p[0] + ox, p[1])
    a, O = 2.0, (2.0, 0)
    for k in range(n):
        A, B, C = (O[0] - a, 0), (O[0], a), polar(O, a, 120)
        seg = [polar(O, a, 180 - i * 60 / 40) for i in range(41)]
        F.poly([T(p) for p in seg], SKY)
        F.poly([T(O)] + [T(polar(O, a, 90 + i * 30 / 30)) for i in range(31)], SKY)
        arc(F, T(O), a, 90, 180); lines(F, T(O), T(B)); lines(F, T(O), T(A)); lines(F, T(A), T(C), T(O))
        dot(F, T(A), 4); dot(F, T(B), 4); dot(F, T(C), 4); dot(F, T(O), 4)
        yield k + 1, T(A), T(B), T(C), T(O)
        a2 = a / math.sqrt(3)
        O = (O[0] - a2 / math.sqrt(3), 0)
        a = a2


def p8_50():
    F = fr([(-0.4, -0.8), (8.2, 2.3)], 600)
    for ox, n in ((0, 1), (4.6, 2)):
        for k, A, B, C, O in _r50(F, ox, n):
            if k == 1:
                F.lab(A, S("A", 1), "rt", -2, 6); F.lab(B, S("B", 1), "lb", 4, -2); F.lab(C, S("C", 1), "rb", -2, -4)
                F.lab(O, S("O", 1), "lt", 4, 6)
            else:
                F.lab(A, S("A", 2), "ct", 2, 8); F.lab(B, S("B", 2), "lb", 4, -2)
                X, Y = F.P(*C); pointer(F, (X - 52, Y - 34), C); F.labels.append((X - 56, Y - 34, S("C", 2), M.FONT, "rc"))
                F.lab(O, S("O", 2), "ct", 0, 8)
        F.lab((ox + 1.0, 0), r"R_{%d}" % n, "ct", 0, 40)
    F.lab((7.7, 1.0), r"\cdots", "cc")
    return F.render()


def p8_56():
    A, B = (0, 0), (7, 0)
    C = (7, 3)
    n = 8
    F = fr([A, B, C, (-0.5, -0.6), (7.5, 3.4)], 560)
    lines(F, A, B, C, A, wd=STROKE)
    right_mark(F, B, A, C, 0.25)
    for k, s in ((1, "1"), (2, "2"), (3, "3"), (8, "n")):
        P = lerp(A, C, k / (n + 1)); Q = (P[0], 0)
        lines(F, P, Q); right_mark(F, Q, A, P, 0.22)
        F.lab(P, S("P", s), "cb", -6, -8); F.lab(Q, S("Q", s), "ct", 0, 8)
    F.lab((4.6, 1.0), r"\cdots", "cc")
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "lc", 8, 0)
    return F.render()


def p8_57():
    a, b = 2.0, 1.6
    g = lambda x: x * x + a * x + b
    x0 = -b / a
    F = Frame((-2.9, 1.9), (-0.5, 3.9), 110, 110, MG)
    F.axes(); O_(F)
    graph(F, lambda x: x * x, -1.95, 1.95); graph(F, g, -2.95, 0.93)
    for k in range(1, 11):
        x = x0 + 0.08 * k
        F.seg((x, x * x), (x, g(x)), 1.4)
    F.lab((-2.9, g(-2.9)), r"y=x^{2}+ax+b", "rc", -6, 20)
    F.lab((1.95, 1.95 ** 2), r"y=x^{2}", "lc", 6, 10)
    return F.render()


def _quad_shade(F, x, y, s, d, col):
    h = s / 2
    F.poly([(x + h, y + h), (x + s, y + h), (x + s, y + s), (x + h, y + s)], col)
    for (qx, qy) in ((x, y + h), (x, y), (x + h, y)):
        if d > 1:
            _quad_shade(F, qx, qy, h, d - 1, col)
    for (qx, qy) in ((x, y + h), (x, y), (x + h, y), (x + h, y + h)):
        box(F, qx, qy, h, h, wd=1.3)


def p8_65():
    F = fr([(-0.2, -0.5), (4.6, 1.1)], 600)
    for i in range(3):
        x = i * 1.45
        _quad_shade(F, x, 0, 1, i + 1, PURPLE)
        box(F, x, 0, 1, 1, wd=2.2)
        F.lab((x + 0.5, 0), r"R_{%d}" % (i + 1), "ct", 0, 8)
    F.lab((4.25, 0.5), r"\cdots", "cc")
    return F.render()


def _sier(F, A, B, C, d):
    if d == 0:
        F.poly([A, B, C], "#ece5c7"); lines(F, A, B, C, A, wd=1.3)
        return
    ab, bc, ca = lerp(A, B, 0.5), lerp(B, C, 0.5), lerp(C, A, 0.5)
    _sier(F, A, ab, ca, d - 1); _sier(F, ab, B, bc, d - 1); _sier(F, ca, bc, C, d - 1)


def p8_66():
    h = math.sqrt(3) / 2 * 4
    F = fr([(-0.2, -1.4), (14.6, h + 0.2)], 620)
    for i, t in enumerate(("첫 번째", "두 번째", "세 번째")):
        x = i * 5.0
        A, B, C = (x, 0), (x + 4, 0), (x + 2, h)
        _sier(F, A, B, C, i + 1)
        lines(F, A, B, C, A, wd=2.0)
        F.lab((x + 2, 0), r"\text{[%s]}" % t, "ct", 0, 10)
    return F.render()


# ---------------------------------------------------------------- 9단원
def p9_23():
    n = 5
    F = Frame((-0.6, 10.2), (-0.7, 3.6), 54, 54, MG)
    F.poly([(n + 1, 0), (1.5 * n, 0), (1.5 * n, n / 2), (n + 1, n / 2)], SKY)
    F.axes(); O_(F)
    box(F, n, 0, n / 2, n / 2, wd=STROKE); box(F, n + 1, 0, (n + 1) / 2, (n + 1) / 2, wd=STROKE)
    F.lab((n, n / 2), r"A_{n}", "rb", -4, -4); F.lab((n + 1, (n + 1) / 2), r"A_{n+1}", "cb", 0, -8)
    F.lab((n, 0), "n", "ct", -4, 8); F.lab((n + 1, 0), "n+1", "ct", 10, 8)
    return F.render()


def p9_26():
    f = math.sqrt
    F = Frame((-0.4, 6.4), (-0.6, 3.4), 92, 80, MG)
    F.poly([(1, 0), (2, 0)] + [(2 - i / 30, f(2 - i / 30)) for i in range(31)], SKY)
    F.poly([(2, 0), (3, 0)] + [(3 - i / 30, f(3 - i / 30)) for i in range(31)], PINK)
    F.axes(); O_(F)
    for k in (1, 2, 3):
        top = 3.05 if k == 2 else 2.55
        F.seg((k, -0.45), (k, top), LN)
        dot(F, (k, f(k)), R_END)
        F.lab((k, f(k)), S("P", k), "rb", -4, -6); F.lab((k, 0), S("Q", k), "rt", -4, 6)
        F.lab((k, top), "x=%d" % k, "cb", 0, -6)
    lines(F, (1, 1), (2, f(2)), (3, f(3)), wd=1.6)
    graph(F, f, 0, 6.2)
    F.lab((1.5, 0.6), r"S_{1}", "cc"); F.lab((2.5, 0.75), r"S_{2}", "cc")
    F.lab((4.5, 1.4), r"\cdots", "cc"); F.lab((6.2, f(6.2)), r"y=\sqrt{x}", "cb", -10, -8)
    return F.render()


def p9_31():
    R = 1 / (2 * math.sin(36 * D2R))
    P = [polar((0, 0), R, 90 + 72 * k) for k in range(5)]
    F = fr([(-1.2, -1.0), (1.2, 1.25)], 380)
    lines(F, *P, P[0], wd=STROKE)
    for k, p in enumerate(P):
        dot(F, p, 4.5); name(F, p, "P", (0, 0), 8, sub=str(k + 1))
    F.lab(P[0], r"\mathrm{A}", "ct", 0, 12)
    dims(F, P[0], P[1], r"1\,\mathrm{cm}", (0, 0), 0.25)
    (X0, Y0), (X1, Y1) = F.P(*lerp(P[0], (0, 0), 0.28)), F.P(*lerp(P[1], (0, 0), 0.38))
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6" marker-end="url(#ar)"/>'
                 % (X0 - 6, Y0 + 4, (X0 + X1) / 2 + 4, (Y0 + Y1) / 2 + 12, X1 + 4, Y1))
    return F.render()


def _ball(F, c, r):
    disk(F, c, r, "#e4eef7"); circle(F, c, r, wd=1.6)
    (X, Y) = F.P(c[0] - r * 0.35, c[1] + r * 0.35)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#ffffff"/>' % (X, Y, r * F.sx * 0.22))


def p9_55():
    r = 0.5
    F = fr([(-0.7, -1.7), (10.0, 2.2)], 620)
    h = 2 * r * math.sqrt(2 / 3)

    def balls(n):
        out = []
        for l in range(n):
            m = n - l
            for i in range(m):
                for j in range(m - i):
                    x3 = 2 * r * (i + j / 2) + l * r
                    y3 = 2 * r * j * math.sqrt(3) / 2 + l * r / math.sqrt(3)
                    out.append((x3, y3, l * h))
        return out
    for cx, n in ((0.4, 1), (3.3, 2), (7.0, 3)):
        B = balls(n)
        mx = (max(b[0] for b in B) + min(b[0] for b in B)) / 2
        for (x3, y3, z) in sorted(B, key=lambda b: (b[2] * 3 - b[1])):
            _ball(F, (cx + x3 - mx, 0.45 * y3 + z - 0.3), r)
        F.lab((cx, -1.0), r"\text{[%d단계]}" % n, "ct", 0, 6)
    F.lab((9.6, 0.3), r"\cdots", "cc"); F.lab((9.6, -1.0), r"\cdots", "ct", 0, 10)
    return F.render()


def p9_57():
    F = Frame((-7.3, 7.3), (-7.3, 7.3), 52, 52, MG)
    F.grid(list(range(-7, 8)), list(range(-7, 8)), -7, -7)
    F.axes(); O_(F, "lt", 4, 4)
    path = [(0, 0), (-1, 1), (-2, 0), (0, -2), (2, 0), (-1, 3), (-4, 0), (0, -4), (4, 0), (-1, 5), (-6, 0), (0, -6), (6, 0)]
    lines(F, *path, wd=STROKE)
    ray(F, (6, 0), (4.6, 1.4), STROKE)
    for p in path[1:]:
        dot(F, p, 5)
    u = F.sx / 2                     # 평행한 두 선 사이 띠의 한가운데(대각선 방향 0.5칸)
    pos = {1: ("cb", 0, -8), 2: ("cc", -u, u), 3: ("cc", u, u), 4: ("cc", u, u), 5: ("cb", 0, -8), 6: ("cc", -u, u),
           7: ("cc", u, u), 8: ("cc", u, u)}
    for k, (anc, dx, dy) in pos.items():
        F.lab(path[k], S("A", k), anc, dx, dy)
    return F.render()


def p9_58():
    R = 1 / (2 * math.sin(72 * D2R))
    V = [polar((0, 0), R, 90 + 72 * k) for k in range(5)]
    P1, P2, P3, P4, P5 = V[0], V[1], V[2], V[3], V[4]
    F = fr([(-0.75, -0.7), (0.75, 0.75)], 360)
    lines(F, P1, P3, P5, P2, P4, P1, wd=STROKE)
    for k, p in enumerate((P1, P2, P3, P4, P5)):
        dot(F, p, 4.5); name(F, p, "P", (0, 0), 8, sub=str(k + 1))
    F.lab(P1, r"\mathrm{A}", "lc", 14, 10)
    (x0, y0), (x1, y1) = F.P(*P1), F.P(*P3)          # P1P3 왼쪽 바깥 휜 점선, 글자는 별 바깥 빈 곳(위쪽 28%)
    L = math.hypot(x1 - x0, y1 - y0); nx, ny = (y1 - y0) / L, -(x1 - x0) / L
    if nx > 0: nx, ny = -nx, -ny
    cx, cy = (x0 + x1) / 2 + nx * L * 0.5, (y0 + y1) / 2 + ny * L * 0.5
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1) for t in [i / 120 for i in range(121)]]
    Lx, Ly = pts[34]
    for seg in (pts[:34], pts[34:]):
        seg = [p for p in seg if math.hypot(p[0] - Lx, p[1] - Ly) > 38]
        F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="1.5" %s/>' % (" ".join("%.1f,%.1f" % p for p in seg), DASH))
    F.labels.append((Lx, Ly, r"1\,\mathrm{cm}", M.FONT, "cc"))
    return F.render()


def p9_59():
    t = 1.5
    B, C = (t, math.sqrt(t)), (t, -t)
    n = B[1] - C[1]
    A, Dd = (t + n, B[1]), (t + n, C[1])
    F = Frame((-2.4, 6.2), (-2.6, 2.6), 62, 62, MG)
    F.axes(); O_(F)
    graph(F, math.sqrt, 0, 6.0); F.seg((-2.2, 2.2), (2.5, -2.5))
    box(F, t, C[1], n, n, wd=STROKE)
    F.lab(B, S("B", "n"), "rb", -4, -4); F.lab(A, S("A", "n"), "lc", 8, 4); F.lab(C, S("C", "n"), "rt", -6, 4)
    F.lab(Dd, S("D", "n"), "lc", 8, 0)
    F.lab((6.0, math.sqrt(6.0)), r"y=\sqrt{x}", "cb", -10, -8); F.lab((-2.2, 2.2), r"y=-x", "cb", 0, -6)
    return F.render()


# ---------------------------------------------------------------- 10단원
def p10_05():
    F = fr([(-0.7, -0.6), (7.4, 2.6)], 600)
    for y, nm in ((2, "l_{1}"), (0, "l_{2}")):
        F.seg((-0.6, y), (7.1, y), 2.2)
        for x in range(7):
            dot(F, (x, y), 5)
        F.lab((7.1, y), nm, "lc", 8, 0)
    F.seg((6.6, 0), (6.6, 2)); right_mark(F, (6.6, 2), (6.6, 0), (7.1, 2), 0.2); right_mark(F, (6.6, 0), (6.6, 2), (7.1, 0), 0.2)
    dims(F, (0, 2), (1, 2), "1", (0.5, 3), 0.35); dims(F, (6.6, 2), (6.6, 0), "2", (7.6, 1), 0.2)
    return F.render()


def p10_41():
    k = 2
    F = Frame((-1.1, 5.6), (-0.9, 6.4), 56, 56, MG)
    F.axes(); O_(F)
    A0, B0, A1, B1, A2 = (1, 2), (1, 3), (2, 3), (2, 5), (4, 5)
    F.seg((-0.9, 1 - 0.9), (5.3, 6.3)); F.seg((-0.85, 1 - 1.7), (2.65, 6.3))
    F.seg((1, -0.6), (1, 6.2)); F.seg((2, -0.2), (2, 6.2))
    F.seg((-0.6, 3), (5.4, 3)); F.seg((-0.6, 5), (5.4, 5))
    for p, s in ((A0, "0"), (A1, "1"), (A2, "2")):
        dot(F, p, 4.5); F.lab(p, S("A", s), "lt", 6, 4)
    for p, s in ((B0, "0"), (B1, "1")):
        dot(F, p, 4.5); F.lab(p, S("B", s), "rb", -6, -4)
    F.lab((0, 1), "1", "rc", -8, -2)
    F.lab((1, -0.6), "x=1", "ct", 0, 6)
    F.lab((2.65, 6.3), "y=kx+1", "lc", 6, 0); F.lab((5.3, 6.3), "y=x+1", "lc", 6, 0)
    return F.render()


def p10_42():
    F = fr([(-0.8, -0.9), (9.4, 5.6)], 520)
    box(F, 0, 3, 1, 2, GREEN, STROKE); box(F, 2, 3, 2, 2, GREEN, STROKE); box(F, 0, 0, 9, 2, None, STROKE)
    dims(F, (0, 5), (1, 5), "1", (0.5, 3), 0.35); dims(F, (0, 3), (0, 5), "2", (1, 4), 0.25)
    dims(F, (2, 5), (4, 5), "2", (3, 3), 0.25); dims(F, (4, 5), (4, 3), "2", (3, 4), 0.25)
    dims(F, (0, 0), (0, 2), "2", (1, 1), 0.2); dims(F, (0, 0), (9, 0), "n", (4.5, 2), 0.1)
    return F.render()


def p10_43():
    F = fr([(-0.4, -1.1), (10.4, 6.6)], 520)
    fp(F, [(1.4, 2.2), (8.6, 2.2), (10, 0.4), (0, 0.4)], "#e0f0ea"); lines(F, (1.4, 2.2), (8.6, 2.2), (10, 0.4), (0, 0.4), (1.4, 2.2), wd=1.8)
    fp(F, [(0, 0.4), (10, 0.4), (10, 0), (0, 0)], "#c9e3d9"); lines(F, (0, 0.4), (0, 0), (10, 0), (10, 0.4), wd=1.8)
    xs = (2.2, 5.0, 7.8)
    for x in (xs[0], xs[2]):
        box(F, x - 0.1, 1.3, 0.2, 4.4, "#ffffff", 1.6, top=True)
    n = 12
    for i in range(n):
        rw = 1.9 - i * 0.11; y = 1.3 + i * 0.3
        fp(F, [(xs[1] - rw, y)] + [(xs[1] + rw * math.cos(t * D2R), y + 0.18 * math.sin(t * D2R)) for t in range(180, 361, 10)]
           + [(xs[1] + rw, y + 0.3), (xs[1] - rw, y + 0.3)], YEL)
        lines(F, (xs[1] - rw, y), (xs[1] - rw, y + 0.3)); lines(F, (xs[1] + rw, y), (xs[1] + rw, y + 0.3))
        ell(F, (xs[1], y), rw, 0.18, 180, 360, wd=1.4)
    rw = 1.9 - n * 0.11
    fp(F, [(xs[1] + rw * math.cos(t * D2R), 1.3 + n * 0.3 + 0.18 * math.sin(t * D2R)) for t in range(0, 361, 6)], YEL)
    ell(F, (xs[1], 1.3 + n * 0.3), rw, 0.18, 0, 360, wd=1.4)
    box(F, xs[1] - 0.1, 1.3 + n * 0.3, 0.2, 0.5, "#ffffff", 1.6, top=True)
    for x, t in zip(xs, "ABC"):
        F.pt((x, 0), t, "ct", 0, 10)
    return F.render()


PROB = {"sky8_08.png": p8_08, "sky8_21.png": p8_21, "sky8_27.png": p8_27, "sky8_37.png": p8_37, "sky8_38.png": p8_38,
        "sky8_49.png": p8_49, "sky8_50.png": p8_50, "sky8_56.png": p8_56, "sky8_57.png": p8_57, "sky8_65.png": p8_65,
        "sky8_66.png": p8_66,
        "sky9_23.png": p9_23, "sky9_26.png": p9_26, "sky9_31.png": p9_31, "sky9_55.png": p9_55, "sky9_57.png": p9_57,
        "sky9_58.png": p9_58, "sky9_59.png": p9_59,
        "sky10_05.png": p10_05, "sky10_41.png": p10_41, "sky10_42.png": p10_42, "sky10_43.png": p10_43}
SWAP = {"08": {"image4": "sky8_08.png", "image6": "sky8_21.png", "image9": "sky8_27.png", "image11": "sky8_37.png",
               "image13": "sky8_38.png", "image18": "sky8_49.png", "image20": "sky8_50.png", "image21": "sky8_56.png",
               "image22": "sky8_57.png", "image23": "sky8_65.png", "image24": "sky8_66.png"},
        "09": {"image6": "sky9_23.png", "image7": "sky9_26.png", "image9": "sky9_31.png", "image11": "sky9_55.png",
               "image13": "sky9_57.png", "image14": "sky9_58.png", "image15": "sky9_59.png"},
        "10": {"image4": "sky10_05.png", "image10": "sky10_41.png", "image14": "sky10_42.png", "image15": "sky10_43.png"}}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"sky8_08.png": 11700, "sky8_21.png": 12100, "sky8_27.png": 11200, "sky8_37.png": 11200, "sky8_38.png": 17000,
      "sky8_49.png": 13800, "sky8_50.png": 19000, "sky8_56.png": 17000, "sky8_57.png": 16000, "sky8_65.png": 19000,
      "sky8_66.png": 19000,
      "sky9_23.png": 17000, "sky9_26.png": 14400, "sky9_31.png": 13000, "sky9_55.png": 19000, "sky9_57.png": 14200,
      "sky9_58.png": 13000, "sky9_59.png": 16000,
      "sky10_05.png": 17000, "sky10_41.png": 15000, "sky10_42.png": 15000, "sky10_43.png": 16000}

if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json")
    for n in sys.argv[1:] or FIGS:
        w = skyfit.fit(n, FIGS[n], TW.get(n), HERE)
        W = json.load(open(wf)) if os.path.exists(wf) else {}
        W[n] = w
        json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
        print(n, w)
