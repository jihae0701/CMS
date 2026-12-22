# -*- coding: utf-8 -*-
"""SKYMATH 대수 5단원(삼각함수) 본문 그림 (2026-12-22). 스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_sky5.py [파일 …] → 도구/그림/sky5_*.png, 폭 sky_widths.json
문제 그림은 글씨 1.6배·선 1.4배(extras.bold). 값은 문제의 값(답이 드러나지 않는 것은 그대로):
- 5-0 일반각(개념), 5-15b 삼각함수의 정의(개념, 파란 선 → 검은 선)
- 5-11 반지름 1, A는 100°  - 5-13 반지름 6, ∠AOB=60°, 색칠한 부분 연분홍
- 5-14 원뿔대 반지름 4, 6, 높이 4  - 5-15 구와 실  - 5-17 P(1, √3), 마름모 두 개
- 5-18 P는 42°  - 5-22 삼등분점(개형 AC:BC=3:2)  - 5-25 AP=4, BP=3
- 5-35 f(x)=3cos2(x−π/6)+2 (그래프에 적힌 값)  - 5-38 r=2.6(답의 범위 밖 개형)
- 5-40 A(4, 3)  - 5-41 tanα=2/3  - 5-42 P(5.2, 0)(답 OQ=5와 다르게)  - 5-43 θ=50°(개형)
- 5-46 2n=12 개형  - 5-57 θ=50°  - 5-58 굴렁쇠  - 5-61 반지름 √13, A(3, 2)  - 5-62 2n=8 개형
- 5-63 검은 부분 → 연하늘  - 5-64 θ=1(라디안)  - 5-65 θ=28°(개형)  - 5-69 y=tan x, y=2sin2x
5-31·33·35(앞쪽)·48은 한글 그리기 개체(벡터)라 그대로 둠.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, dot, right_mark, DASH, STROKE, LN
from extras import bold, graph, R_END
from draw_alg7 import polar, lerp, circle, disk, lines, name, names, ang, dims, dall, ck, foot, solve
from draw2_1 import angle_arc, tick

PI = math.pi
D2R = PI / 180
PINK, GREEN, SKY, PURPLE, YEL = "#ffd9e6", "#dcf3d2", "#d6ecfb", "#e8defa", "#fff3bf"


def O_(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def arc(F, c, r, a0, a1, extra="", wd=None, n=240):
    """중심 c, 반지름 r(수학 단위), 각 a0→a1(도)"""
    pts = [polar(c, r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), wd or STROKE, extra))


def arcpx(F, v, a0, a1, r=24, arrow=False, wd=1.6):
    """꼭짓점 v에서 화면 반지름 r px, 각 a0→a1(도, 수학 방향) 호. 큰 각도 됨"""
    X, Y = F.P(*v)
    n = 120
    pts = [(X + r * math.cos((a0 + (a1 - a0) * i / n) * D2R), Y - r * math.sin((a0 + (a1 - a0) * i / n) * D2R)) for i in range(n + 1)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" %s/>'
                 % (" ".join("%.1f,%.1f" % p for p in pts), wd, 'marker-end="url(#ar)"' if arrow else ""))


def labpx(F, v, a, r, tex, anc="cc"):
    X, Y = F.P(*v)
    F.labels.append((X + r * math.cos(a * D2R), Y - r * math.sin(a * D2R), tex, M.FONT, anc))


def ray(F, p, q, wd=LN):
    """p→q 화살표 선"""
    (x0, y0), (x1, y1) = F.P(*p), F.P(*q)
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                 % (x0, y0, x1, y1, wd))


def ell(F, c, rx, ry, a0, a1, extra="", wd=None, n=200):
    pts = [(c[0] + rx * math.cos((a0 + (a1 - a0) * i / n) * D2R), c[1] + ry * math.sin((a0 + (a1 - a0) * i / n) * D2R)) for i in range(n + 1)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" %s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), wd or STROKE, extra))


def sector(F, c, r, a0, a1, color, n=120):
    F.poly([c] + [polar(c, r, a0 + (a1 - a0) * i / n) for i in range(n + 1)], color)


def sub(n, s):
    return r"\mathrm{%s}_{%s}" % (n, s)


def F_box(xr, yr, s, m=(20, 16, 20, 12)):
    return Frame(xr, yr, s, s, m)


# ---------------------------------------------------------------- 그림
def k00():                      # 일반각(개념)
    F = F_box((-0.4, 5.6), (-0.9, 4.4), 60)
    O, X, P = (0, 0), (5.2, 0), polar((0, 0), 5.4, 43)
    ray(F, O, X); ray(F, O, P)
    arcpx(F, O, 0, 43, 70)
    F.pt(O, "O", "rc", -8, 0); F.pt(X, "X", "lc", 6, 0); F.pt(P, "P", "lb", 4, -2)
    F.lab(polar(O, 2.6, 43), r"\text{동경}", "rb", -16, -6)
    labpx(F, O, 21, 96, r"\text{각의 크기}", "lc")
    F.lab((2.6, 0), r"\text{시초선}", "ct", 0, 14)
    return F.render()


def k11():
    O, R = (0, 0), 1
    A, B, C = polar(O, R, 100), (-1, 0), (1, 0)
    F = F_box((-1.1, 1.1), (-1.1, 1.15), 160)
    circle(F, O, R); lines(F, B, C); lines(F, A, B); lines(F, A, C); lines(F, A, O)
    dot(F, O, R_END)
    ang(F, B, A, C, r"\theta", r=30)
    names(F, O, (A, "A"), (B, "B"), (C, "C")); F.pt(O, "O", "ct", 0, 8)
    dims(F, O, C, "1", A, 0.25)
    return F.render()


def k13():
    O, R = (0, 0), 6
    A, B = polar(O, R, 30), polar(O, R, -30)
    P = (R / math.cos(30 * D2R), 0)
    F = F_box((-6.3, 9.2), (-7.2, 7.2), 24)
    F.poly([A, P, B] + [polar(O, R, -30 + 60 * i / 60) for i in range(61)], PINK)
    circle(F, O, R)
    F.seg(lerp(P, A, 1.7), P); F.seg(P, lerp(P, B, 1.7))
    lines(F, O, A); lines(F, O, B)
    dot(F, O, R_END); dot(F, P, R_END)
    ang(F, O, A, B, r"60^{\circ}", r=30, far=44)
    F.pt(O, "O", "rc", -8, 0); name(F, A, "A", O); name(F, B, "B", O); F.pt(P, "P", "lc", 8, 0)
    dims(F, O, A, "6", B, 0.25)
    return F.render()


def k14():                      # 원뿔대
    F = F_box((-6.5, 6.5), (-1.9, 5.3), 40)
    side = [(4 * math.cos(t * D2R), 4 + 1.0 * math.sin(t * D2R)) for t in range(180, 361, 3)] + [(6, 0)] \
        + [(6 * math.cos(t * D2R), 1.5 * math.sin(t * D2R)) for t in range(360, 179, -3)]
    F.poly(side, PINK)
    F.poly([(4 * math.cos(t * D2R), 4 + 1.0 * math.sin(t * D2R)) for t in range(0, 361, 3)], "#fff0f5")
    ell(F, (0, 4), 4, 1.0, 0, 360)
    ell(F, (0, 0), 6, 1.5, 180, 360); ell(F, (0, 0), 6, 1.5, 0, 180, DASH, wd=1.5)
    F.seg((-4, 4), (-6, 0), STROKE); F.seg((4, 4), (6, 0), STROKE)
    F.dashed((0, 4), (0, 0)); F.seg((0, 4), (4, 4)); F.dashed((0, 0), (6, 0))
    right_mark(F, (0, 4), (0, 0), (4, 4), 0.4); right_mark(F, (0, 0), (0, 4), (6, 0), 0.4)
    F.lab((2, 4), "4", "cb", 0, -8); F.lab((3, 0), "6", "ct", 0, 8); F.lab((0, 2), "4", "rc", -10, 0)
    return F.render()


def k15():                      # 구와 실
    R = 3
    F = F_box((-3.3, 3.3), (-3.3, 3.8), 46)
    disk(F, (0, 0), R, YEL)
    circle(F, (0, 0), R)
    ell(F, (0, 0), R, 0.75, 180, 360, wd=LN); ell(F, (0, 0), R, 0.75, 0, 180, DASH, wd=1.5)
    N = (0, R)
    pts = [(1.25 * math.sin(t * D2R), R * math.cos(t * D2R)) for t in range(0, 41)]
    F.polyline(pts, 'stroke-width="2"')
    dot(F, N, R_END); F.pt(N, "N", "cb", 0, -8)
    (x, y) = pts[-1]
    (X, Y) = F.P(x + 0.25, y - 0.15)
    F.svg.append('<path d="M%.1f,%.1f q14,-4 26,-14" fill="none" stroke="#000" stroke-width="1.4" marker-end="url(#ar)"/>' % (X, Y))
    return F.render()


def k15b():                     # 삼각함수의 정의(개념)
    r = 1
    P = polar((0, 0), r, 125)
    F = F_box((-1.45, 1.45), (-1.4, 1.5), 150)
    F.axes(); O_(F, "lt", 6, 6)
    circle(F, (0, 0), r)
    ray(F, (0, 0), polar((0, 0), 1.6, 125))
    F.dashed(P, (P[0], 0)); F.dashed(P, (0, P[1]))
    right_mark(F, (P[0], 0), P, (0, 0), 0.09); right_mark(F, (0, P[1]), P, (0, 0), 0.09)
    dot(F, P, 5)
    arcpx(F, (0, 0), 0, 125, 26)
    labpx(F, (0, 0), 62, 50, r"\theta")
    F.pt(P, "P", "rb", -8, -4)
    F.lab((P[0], 0), "x", "ct", 0, 8); F.lab((0, P[1]), "y", "lc", 8, 0)
    F.lab((0, 1), "r", "lb", 6, -4); F.lab((0, -1), "-r", "rt", -6, 4)
    F.lab((-1, 0), "-r", "rt", -4, 8); F.lab((1, 0), "r", "lt", 6, 8)
    return F.render()


def k17():
    s3 = math.sqrt(3)
    P, Q, R, A, B = (1, s3), (3, s3), (-1, s3), (2, 0), (-2, 0)
    F = F_box((-2.6, 3.8), (-0.7, 2.5), 80)
    F.axes(); O_(F)
    lines(F, (0, 0), P); lines(F, A, Q); lines(F, B, R); F.seg((0, 0), Q, 1.6); F.seg((0, 0), R, 1.6)
    F.dashed(R, Q)
    arcpx(F, (0, 0), 0, 30, 60); labpx(F, (0, 0), 13, 80, r"\alpha")
    arcpx(F, (0, 0), 0, 120, 30); labpx(F, (0, 0), 104, 84, r"\beta")
    F.lab(P, r"\mathrm{P}(1,\ \sqrt{3})", "cb", 0, -8)
    F.pt(Q, "Q", "lb", 4, -4); F.pt(R, "R", "rb", -4, -4); F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "ct", 0, 8)
    return F.render()


def k18():
    P = polar((0, 0), 1, 42)
    F = F_box((-0.25, 1.45), (-0.25, 1.45), 220)
    F.axes(); O_(F)
    arc(F, (0, 0), 1, 0, 90)
    ray(F, (0, 0), polar((0, 0), 1.38, 42))
    arcpx(F, (0, 0), 0, 42, 34); labpx(F, (0, 0), 21, 54, r"\theta")
    F.pt(P, "P", "lt", 8, 4)
    F.lab((0, 1), "1", "rc", -8, 0); F.lab((1, 0), "1", "ct", 0, 8)
    return F.render()


def k22():
    C, A, B = (0, 0), (4.2, 0), (0, 3.2)
    D, E = lerp(B, A, 1 / 3), lerp(B, A, 2 / 3)
    F = F_box((-0.5, 4.7), (-0.5, 3.6), 170)
    lines(F, B, A, C, B, wd=STROKE)
    lines(F, C, D); lines(F, C, E)
    right_mark(F, C, A, B, 0.22)
    tick(F, B, D); tick(F, D, E); tick(F, E, A)
    names(F, (1.4, 0.93), (A, "A"), (B, "B"), (C, "C"))
    F.pt(D, "D", "lb", 4, -4); F.pt(E, "E", "lb", 4, -4)
    F.lab(lerp(C, D, 0.62), r"\sin x", "lc", 10, 4); F.lab(lerp(C, E, 0.62), r"\cos x", "lt", 4, 8)   # 삼각형 안쪽 선분: 선 옆에 글자
    return F.render()


def k25():
    O, R = (0, 0), 2.5
    A, B, P = (-2.5, 0), (2.5, 0), (0.7, 2.4)
    F = F_box((-2.8, 2.8), (-0.4, 3.0), 90)
    arc(F, O, R, 0, 180); lines(F, A, B, wd=STROKE); lines(F, A, P, B)
    ang(F, A, P, B, r"\alpha", r=30); ang(F, B, A, P, r"\beta", r=30)
    names(F, O, (A, "A"), (B, "B"), (P, "P"))
    M.dim_circ(F, O, R, A, P, "4", B); M.dim_circ(F, O, R, P, B, "3", A)
    return F.render()


def k35():
    f = lambda x: 3 * math.cos(2 * (x - PI / 6)) + 2
    F = Frame((-0.55, 4.5), (-2.0, 6.6), 64, 38, (20, 16, 20, 12))
    F.axes(); O_(F)
    graph(F, f, -0.5, 4.35)
    F.dashed((0, 5), (7 * PI / 6, 5)); F.dashed((0, -1), (2 * PI / 3, -1))
    F.dashed((PI / 6, 5), (PI / 6, 0)); F.dashed((7 * PI / 6, 5), (7 * PI / 6, 0))
    F.lab((0, 5), "5", "rc", -8, 0); F.lab((0, -1), "-1", "rc", -8, 0)
    F.lab((PI / 6, 0), r"\dfrac{\pi}{6}", "ct", 0, 8)
    F.lab((2 * PI / 3, 0), r"\dfrac{2}{3}\pi", "cb", 0, -8)
    F.lab((7 * PI / 6, 0), r"\dfrac{7}{6}\pi", "ct", 0, 8)
    F.lab((2.2, 6.5), r"f(x)=a\cos b\left(x-\dfrac{\pi}{6}\right)+c", "cb", 0, 0)
    return F.render()


def k38():
    r = 2.6
    F = F_box((-3.1, 3.3), (-3.0, 3.1), 70)
    F.axes(); O_(F)
    circle(F, (0, 0), 1); circle(F, (0, 0), r)
    P, Q = polar((0, 0), 1, 130), polar((0, 0), r, 130 / r)
    dot(F, P, R_END); dot(F, Q, R_END); dot(F, (1, 0), R_END); dot(F, (r, 0), R_END)
    F.pt(P, "P", "rb", -4, -4); F.pt(Q, "Q", "lb", 6, -2)
    arc(F, (0, 0), 1.22, 70, 105, 'marker-end="url(#ar)"', wd=1.4)
    arc(F, (0, 0), r + 0.22, 25, 42, 'marker-end="url(#ar)"', wd=1.4)
    F.lab((1, 0), "1", "lt", 4, 6); F.lab((r, 0), "r", "lt", 4, 6)
    F.lab(polar((0, 0), 1, -60), r"C_{1}", "lt", 4, 4); F.lab(polar((0, 0), r, -45), r"C_{2}", "lt", 6, 6)
    return F.render()


def k40():
    A, B, C = (4, 3), (1, 7), (-3, 4)
    F = F_box((-4.0, 5.6), (-1.3, 7.8), 50)
    F.axes(); O_(F)
    lines(F, (0, 0), A, B, C, (0, 0))
    th = math.degrees(math.atan2(4, -3))
    arcpx(F, (0, 0), 0, th, 26); labpx(F, (0, 0), 60, 46, r"\theta")
    F.lab(A, r"\mathrm{A}(4,\ 3)", "lc", 8, 0); F.pt(B, "B", "cb", 0, -8); F.pt(C, "C", "rc", -8, 0)
    return F.render()


def k41():
    P = (12 / 13, 5 / 13); Q = (-P[0], -P[1]); A = (0, 1); X = (1.5, 0)
    F = F_box((-1.4, 2.3), (-1.35, 1.6), 150)
    F.axes(); O_(F, "lt", 6, 6)
    circle(F, (0, 0), 1)
    F.seg((-0.75, 1.5), (2.15, 1 - 2 / 3 * 2.15))
    lines(F, (0, 0), Q)
    for p in (A, P, Q):
        dot(F, p, R_END)
    th = 180 + math.degrees(math.atan2(5, 12))
    arcpx(F, (0, 0), 0, th, 24); labpx(F, (0, 0), 120, 42, r"\theta")
    ang(F, X, A, (0, 0), r"\alpha", r=30)
    F.pt(A, "A", "lb", 6, -4); F.pt(P, "P", "lb", 6, -4); F.pt(Q, "Q", "rt", -6, 4)
    F.lab((1, 0), "1", "lt", 4, 6); F.lab((-1, 0), "-1", "rt", -4, 6); F.lab((0, -1), "-1", "rt", -6, 6)
    return F.render()


def k42():
    R = 3
    P = (5.2, 0)
    q = math.sqrt(9 * 5.2 ** 2 / (5.2 ** 2 - 9))
    Q = (0, q)
    H = foot((0, 0), P, Q)
    F = F_box((-3.4, 6.6), (-3.4, 4.6), 52)
    F.axes(); O_(F)
    circle(F, (0, 0), R)
    lines(F, P, Q); lines(F, (0, 0), H)
    right_mark(F, H, (0, 0), Q, 0.32); right_mark(F, (0, 0), P, Q, 0.32)
    ang(F, P, (6.4, 0), Q, r"\pi-\theta", r=24, far=30)
    F.pt(P, "P", "ct", -4, 8); F.pt(Q, "Q", "rc", -8, 0)
    return F.render()


def k43():
    t = 50
    B, T, H, A = polar((0, 0), 1, t), (1, math.tan(t * D2R)), (math.cos(t * D2R), 0), (1, 0)
    F = F_box((-1.35, 1.5), (-1.3, 1.45), 150)
    F.axes(); O_(F)
    circle(F, (0, 0), 1)
    lines(F, (0, 0), T); lines(F, A, T); F.dashed(B, H)
    right_mark(F, H, (0, 0), B, 0.08); right_mark(F, A, (0, 0), T, 0.08)
    arcpx(F, (0, 0), 0, t, 30); labpx(F, (0, 0), t / 2, 50, r"\theta")
    F.pt(B, "B", "rb", -4, -4); F.pt(T, "T", "lb", 4, -4); F.pt(H, "H", "ct", -4, 8); F.pt(A, "A", "lb", 4, -4)
    F.lab((1, 0), "1", "lt", 6, 6); F.lab((-1, 0), "-1", "rt", -4, 6)
    F.lab((0, 1), "1", "rb", -6, -4); F.lab((0, -1), "-1", "rt", -6, 4)
    return F.render()


def k46():
    O, R = (0, 0), 1
    A, B = (-1, 0), (1, 0)
    F = F_box((-1.25, 1.3), (-0.25, 1.2), 210)
    arc(F, O, R, 0, 180); lines(F, A, B, wd=STROKE)
    for k, s in ((1, "1"), (2, "2"), (3, "3"), (11, "2n-1")):
        p = polar(O, R, 15 * k); dot(F, p, 5); name(F, p, "P", O, 8, sub=s)
    dot(F, polar(O, R, 90), 5)
    F.lab(polar(O, R, 62), r"\cdots", "lb", 6, -6)
    F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "ct", 0, 8)
    return F.render()


def k57():
    th = 50
    O = (0, 0)
    A, B = polar(O, 1, -90 - th / 2), polar(O, 1, -90 + th / 2)
    Mm = lerp(A, B, 0.5); r = (B[0] - A[0]) / 2
    P, Q = foot(B, O, A), foot(A, O, B)
    aP = math.degrees(math.atan2(P[1] - Mm[1], P[0] - Mm[0])); aQ = math.degrees(math.atan2(Q[1] - Mm[1], Q[0] - Mm[0]))
    F = F_box((-0.5, 0.5), (-1.0, 0.08), 420)
    sector(F, Mm, r, aQ, aP, SKY)
    arc(F, Mm, r, 0, 180)
    lines(F, O, A, B, O); lines(F, Mm, P); lines(F, Mm, Q)
    ang(F, O, A, B, r"\theta", r=36)
    F.pt(O, "O", "cb", 0, -8); F.pt(A, "A", "ct", -4, 8); F.pt(B, "B", "ct", 4, 8); F.pt(Mm, "M", "ct", 0, 8)
    F.pt(P, "P", "rc", -8, 0); F.pt(Q, "Q", "lc", 8, 0)
    return F.render()


def k58():                      # 굴렁쇠
    c, R = (0, 1.2), 1.2
    F = F_box((-2.2, 3.2), (-0.6, 2.9), 80)
    F.poly([(-2.0, 0), (3.0, 0), (3.0, -0.5), (-2.0, -0.5)], YEL)
    F.seg((-2.0, 0), (3.0, 0))
    circle(F, c, R); circle(F, c, R - 0.06, wd=1.2)
    h = polar(c, R, -35)
    F.seg(h, (2.4, 2.7), 2.6)
    arc(F, c, R + 0.25, 150, 205, 'marker-end="url(#ar)"', wd=1.4)
    dot(F, (0, 0), 5)
    F.lab((0, 0), r"\text{출발점}", "ct", 0, 6); F.lab((2.6, 0), r"\text{지면}", "ct", 0, 6)
    return F.render()


def k61():
    R = math.sqrt(13)
    A, B, C, D = (3, 2), (-3, -2), (0, R), (0, -R)
    F = F_box((-4.6, 5.2), (-4.4, 5.0), 52)
    F.axes(); O_(F, "lt", 6, 6)
    circle(F, (0, 0), R)
    F.seg((-4.4, -4.4 * 2 / 3), (4.5, 3.0))
    lines(F, C, A, D, B, C)
    for p in (A, B, C, D):
        dot(F, p, R_END)
    ang(F, B, A, C, r"\alpha", r=46, far=22); ang(F, C, A, D, r"\beta", r=40)
    names(F, (0, 0), (A, "A"), (B, "B"), (D, "D")); F.pt(C, "C", "rb", -8, -4)
    F.lab((4.5, 3.0), r"y=\dfrac{2}{3}x", "lc", 6, 0)
    return F.render()


def k62():
    O, R, t = (0, 0), 1, 22.5
    F = F_box((-1.45, 1.55), (-0.35, 1.35), 210)
    F.axes(); O_(F)
    arc(F, O, R, 0, 180)
    P = {k: polar(O, R, t * k) for k in range(9)}
    for k in (1, 2, 7):
        lines(F, O, P[k])
    for k, s in ((1, "1"), (2, "2"), (7, "2n-1")):
        dot(F, P[k], 4.5); name(F, P[k], "P", O, 8, sub=s)
    dot(F, P[0], 4.5); F.lab(P[0], sub("P", "0"), "lb", 6, -4)
    dot(F, P[8], 4.5); F.lab(P[8], sub("P", "2n"), "rb", -6, -4)
    for a, b, rr in ((0, 1, 120), (1, 2, 120), (7, 8, 120)):
        arcpx(F, O, t * a, t * b, rr); labpx(F, O, t * (a + b) / 2, rr + 22, r"\theta")
    arc(F, O, 1.13, 60, 145, 'stroke-dasharray="2,6" stroke-linecap="round"', wd=2.2)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((-1, 0), "-1", "ct", 0, 8)
    return F.render()


def k63():
    O, R = (0, 0), 1
    A, B = (-1, 0), (1, 0)
    aP, aQ = 125, -30
    P, Q = polar(O, R, aP), polar(O, R, aQ)
    F = F_box((-1.2, 1.2), (-1.15, 1.25), 170)
    sector(F, O, R, aP, 180, SKY); sector(F, O, R, aQ, 0, SKY)
    circle(F, O, R); lines(F, A, B); lines(F, O, P); lines(F, O, Q)
    dot(F, O, R_END); dot(F, P, R_END); dot(F, Q, R_END)
    arc(F, O, 1.12, aP + 22, aP + 6, 'marker-end="url(#ar)"', wd=1.4)
    arc(F, O, 1.12, aQ + 16, aQ + 0, 'marker-end="url(#ar)"', wd=1.4)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(O, "O", "cb", 6, -6)
    F.pt(P, "P", "rb", -4, -4); F.pt(Q, "Q", "lt", 6, 4)
    return F.render()


def k64():
    th = 1.0
    P, B = (0, 1), (0, 2)
    A = (math.sin(th), 1 - math.cos(th))
    c2 = (th, 1)
    B2 = (th + math.sin(th), 1 + math.cos(th))
    F = F_box((-1.3, 2.5), (-0.4, 2.8), 130)
    F.axes(); O_(F)
    circle(F, P, 1); circle(F, c2, 1, wd=2.2, extra='stroke-dasharray="7,5"')
    lines(F, P, A); dot(F, P, R_END); dot(F, B, R_END); dot(F, B2, R_END); dot(F, (th, 0), R_END)
    ang(F, P, (0, 0), A, r"\theta", r=26)
    (x0, y0), (x1, y1) = F.P(0.45, 2.3), F.P(1.95, 2.25)
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6" marker-end="url(#ar)"/>'
                 % (x0, y0, (x0 + x1) / 2, y0 - 40, x1, y1))
    F.pt(B, "B", "rb", -6, -4); F.pt(P, "P", "lb", 6, -4); F.lab(P, "1", "rc", -10, 0)
    F.pt(A, "A", "lt", 6, 4); F.lab(B2, r"\mathrm{B}'", "lb", 6, -4)
    return F.render()


def k65():
    th = 28
    A, B = (-1, 0), (1, 0)
    C, D = polar((0, 0), 1, 180 + 2 * th), polar((0, 0), 1, -2 * th)
    E = (0, C[1] * 1 / (1 - C[0]))
    F = F_box((-1.2, 1.2), (-1.15, 1.15), 170)
    circle(F, (0, 0), 1)
    lines(F, A, B); lines(F, B, C); lines(F, A, D); lines(F, C, D)
    dot(F, (0, 0), R_END)
    ang(F, B, A, C, r"\theta", r=50, far=26)
    names(F, (0, 0), (A, "A"), (B, "B"), (C, "C"), (D, "D")); F.pt(E, "E", "cb", 0, -10)
    return F.render()


def k69():
    s3 = math.sqrt(3)
    F = Frame((-0.45, 5.2), (-2.7, 3.4), 70, 52, (20, 16, 20, 12))
    F.axes(); O_(F, "lt", 6, 6)
    graph(F, math.tan, -0.4, math.atan(3.3)); graph(F, math.tan, PI - math.atan(2.6), PI + math.atan(3.3))
    graph(F, lambda x: 2 * math.sin(2 * x), -0.4, 5.05)
    F.dashed((PI / 2, 3.3), (PI / 2, -2.6)); F.dashed((1.5 * PI, 3.3), (1.5 * PI, -2.6))
    F.dashed((0, s3), (PI / 3, s3)); F.dashed((PI / 3, s3), (PI / 3, 0))
    F.lab((0, s3), "c", "rc", -8, 0)
    F.lab((PI / 3, 0), r"\dfrac{\pi}{3}", "ct", 0, 8)
    F.lab((PI / 2, 0), r"\dfrac{\pi}{2}", "lb", 6, -6)
    F.lab((PI, 0), r"\pi", "lt", 6, 6)
    F.lab((1.5 * PI, 0), r"\dfrac{3}{2}\pi", "rt", -6, 8)
    F.lab((math.atan(3.3), 3.3), r"y=\tan x", "lb", 6, 0)
    F.lab((2.45, 2.9), r"y=a\sin bx", "cc", 0, 0)
    return F.render()


PROB = {"sky5_00.png": k00, "sky5_11.png": k11, "sky5_13.png": k13, "sky5_14.png": k14, "sky5_15.png": k15,
        "sky5_15b.png": k15b, "sky5_17.png": k17, "sky5_18.png": k18, "sky5_22.png": k22, "sky5_25.png": k25,
        "sky5_35.png": k35, "sky5_38.png": k38, "sky5_40.png": k40, "sky5_41.png": k41, "sky5_42.png": k42,
        "sky5_43.png": k43, "sky5_46.png": k46, "sky5_57.png": k57, "sky5_58.png": k58, "sky5_61.png": k61,
        "sky5_62.png": k62, "sky5_63.png": k63, "sky5_64.png": k64, "sky5_65.png": k65, "sky5_69.png": k69}
FIGS = {k: bold(v) for k, v in PROB.items()}
# 문서 폭: 원래 그림 폭(글자처럼 놓인 큰 그림은 16000까지)
TW = {"sky5_00.png": 9500, "sky5_11.png": 10300, "sky5_13.png": 9300, "sky5_14.png": 10600, "sky5_15.png": 9400,
      "sky5_15b.png": 9400, "sky5_17.png": 11700, "sky5_18.png": 10000, "sky5_22.png": 11400, "sky5_25.png": 13500,
      "sky5_35.png": 16000, "sky5_38.png": 13000, "sky5_40.png": 13000, "sky5_41.png": 14600, "sky5_42.png": 14500,
      "sky5_43.png": 12800, "sky5_46.png": 13000, "sky5_57.png": 11000, "sky5_58.png": 14000, "sky5_61.png": 14900,
      "sky5_62.png": 12300, "sky5_63.png": 10500, "sky5_64.png": 13200, "sky5_65.png": 10500, "sky5_69.png": 15200}

if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        W[n] = skyfit.fit(n, FIGS[n], TW.get(n), HERE)
        print(n, W[n])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
