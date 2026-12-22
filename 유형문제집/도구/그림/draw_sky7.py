# -*- coding: utf-8 -*-
"""SKYMATH 대수 7단원(사인법칙과 코사인법칙) 문제·개념 그림 (2026-12-22). 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_sky7.py [파일 …] → 도구/그림/sky7_*.png, 폭 sky_widths.json
값은 문제의 값. 바꾼 것:
- 7-2 AB 길이: 원래 그림의 4√6 km를 문제의 5√6 km로 바로잡음
- 7-21 P, Q는 PQ∥AB인 한 위치(개형)  - 7-27 D는 BD:DC=5:8이 드러나지 않게(개형)
- 7-31 AB, BC는 답(3, 6)이 드러나지 않게(개형)  - 7-42·53 원 위의 점은 개형
- 색이 있던 그림(7-2 강, 7-26 개념, 7-43 색칠한 부분, 7-50, 7-52)은 연한 색, 빨간 선은 검은 선
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, dot, right_mark, DASH, STROKE, LN
from extras import bold, pointer, R_END
from draw_alg7 import polar, lerp, dist, apex, circum, foot, solve, circle, lines, name, names, ang, dims, ck, frame, deg
from draw2_1 import angle_arc, tick
from draw_sky5 import arcpx, labpx, ray, ell, arc

PI = math.pi
D2R = PI / 180
PINK, GREEN, SKY, PURPLE, YEL = "#ffd9e6", "#dcf3d2", "#d6ecfb", "#e8defa", "#fff3bf"
MG = (20, 16, 20, 12)


def fr(pts, L=420):
    return frame(pts, L, MG, pad=0.0)


def inter(p, u, q, v):
    """직선 p+su, q+tv의 교점"""
    d = u[0] * (-v[1]) - u[1] * (-v[0])
    s = ((q[0] - p[0]) * (-v[1]) - (q[1] - p[1]) * (-v[0])) / d
    return (p[0] + s * u[0], p[1] + s * u[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cen(*P):
    return (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))


def cc(F, O, R, *pts):
    """원 O 위의 점들 이름(바깥쪽)"""
    for p, n in pts:
        name(F, p, n, O)


# ---------------------------------------------------------------- 개념 그림
def k00():                      # 사인법칙(개념)
    O, R = (0, 0), 2
    A, B, C = polar(O, R, 100), polar(O, R, 210), polar(O, R, 330)
    F = fr([(-2.4, -2.4), (2.4, 2.4)])
    circle(F, O, R); lines(F, A, B, C, A, wd=STROKE); lines(F, O, B)
    dot(F, O, R_END)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C")); F.pt(O, "O", "lc", 8, 0)
    F.lab(lerp(O, B, 0.5), "R", "cb", 4, -6)
    dims(F, B, C, "a", A, -2 * PI / 3); dims(F, C, A, "b", B, -2 * PI / 3); dims(F, A, B, "c", C, -2 * PI / 3)
    return F.render()


def k15c():                     # 코사인법칙(개념)
    B, C, A = (0, 0), (5, 0), (1.8, 3.9)
    F = fr([B, C, A, (-0.6, -0.6), (5.6, 4.3)])
    lines(F, A, B, C, A, wd=STROKE)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    dims(F, B, C, "a", A); dims(F, C, A, "b", B); dims(F, A, B, "c", C)
    return F.render()


def k26a():                     # 삼각형의 넓이(개념)
    B, C, A = (0, 0), (4.4, 0), (1.3, 3.3)
    F = fr([B, C, A, (-0.6, -0.6), (5.0, 3.7)])
    F.poly([A, B, C], GREEN)
    lines(F, A, B, C, A, wd=STROKE)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    dims(F, B, C, "a", A); dims(F, C, A, "b", B); dims(F, A, B, "c", C)
    return F.render()


def k26b():                     # 사각형의 넓이(개념)
    P = [(0, 0), (5.0, 0), (4.4, 4.4), (0.7, 4.0)]
    X = inter(P[0], sub(P[2], P[0]), P[1], sub(P[3], P[1]))
    F = fr(P + [(-0.5, -0.4), (5.4, 4.8)])
    F.poly(P, PURPLE)
    lines(F, *P, P[0], wd=STROKE); lines(F, P[0], P[2]); lines(F, P[1], P[3])
    dims(F, P[1], P[3], "p", P[0], 0.15); dims(F, P[0], P[2], "q", P[1], 0.15)
    ang(F, X, P[2], P[3], r"\theta", r=24, far=14)
    return F.render()


def k31c():                     # 내접원(개념)
    B, C, A = (0, 0), (5, 0), (2.0, 3.8)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    I = ((a * A[0] + b * B[0] + c * C[0]) / (a + b + c), (a * A[1] + b * B[1] + c * C[1]) / (a + b + c))
    r = I[1]
    F = fr([B, C, A, (-0.6, -0.7), (5.6, 4.2)])
    lines(F, A, B, C, A, wd=STROKE); circle(F, I, r, wd=LN)
    for p in (A, B, C):
        lines(F, I, p)
    for p, q in ((B, C), (C, A), (A, B)):
        H = foot(I, p, q); lines(F, I, H); right_mark(F, H, I, q, 0.18)
    dot(F, I, R_END)
    names(F, I, (A, "A"), (B, "B"), (C, "C")); F.pt(I, "I", "lb", 6, -2)
    F.lab(lerp(I, (I[0], 0), 0.5), "r", "rc", -6, 0)
    dims(F, B, C, "a", A); dims(F, C, A, "b", B); dims(F, A, B, "c", C)
    return F.render()


# ---------------------------------------------------------------- 문제 그림
def p02():
    A, B = (0, 0), (5, 0)
    C = inter(A, polar((0, 0), 1, 60), B, polar((0, 0), 1, 105))
    F = fr([A, B, C, (-0.9, -0.9), (6.0, 7.2)])
    w = lambda x, y0: y0 + 0.16 * math.sin(2.2 * x)
    xs = [-0.8 + 6.6 * i / 120 for i in range(121)]
    F.poly([(x, w(x, 2.1)) for x in xs] + [(x, w(x, 3.9)) for x in reversed(xs)], SKY)
    lines(F, A, B, C, A, wd=STROKE)
    for p in (B, C):
        (X, Y) = F.P(*p)
        F.svg.append('<rect x="%.1f" y="%.1f" width="22" height="22" fill="%s" stroke="#000" stroke-width="1.6"/>' % (X - 11, Y - 11, YEL))
    ang(F, A, B, C, deg(60), r=28, far=22); ang(F, B, A, C, deg(75), r=28, far=24)
    F.pt(A, "A", "rc", -10, 0); F.pt(B, "B", "lc", 16, 0); F.pt(C, "C", "lc", 16, 0)
    dims(F, A, B, r"5\sqrt{6}\,\mathrm{km}", C)
    return F.render()


def p03():
    O, R = (0, 0), 1
    A, B, C, D = (polar(O, R, t) for t in (80, 160, 270, 10))
    X = inter(A, sub(C, A), B, sub(D, B))
    F = fr([(-1.15, -1.15), (1.15, 1.15)])
    circle(F, O, R); lines(F, A, B, C, D, A); lines(F, A, C); lines(F, B, D); lines(F, O, B)
    right_mark(F, X, A, D, 0.07); dot(F, O, R_END)
    ang(F, C, A, B, deg(40), r=34, far=24)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (D, "D")); F.pt(O, "O", "rt", -4, 6)
    dims(F, B, O, "1", A, 0.25)
    return F.render()


def p04():
    A = (0, 0); L = 2 * math.sqrt(2)
    C = polar(A, L, 155); D = polar(A, L * math.cos(25 * D2R), 180); B = polar(A, L * math.cos(20 * D2R), 135)
    F = fr([A, B, C, D, (-2.9, -0.5), (0.4, 2.4)])
    lines(F, A, B, C, D, A, wd=STROKE); lines(F, A, C)
    right_mark(F, B, A, C, 0.14); right_mark(F, D, A, C, 0.14)
    ang(F, A, B, D, deg(45), r=40, far=26)
    names(F, cen(A, B, C, D), (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dims(F, A, C, r"2\sqrt{2}", B, 0.15)
    return F.render()


def p05():
    Q, A, B, P = (0, 0), (1.3, -1.7), (3.8, -0.5), (0, 2.2)
    F = fr([Q, A, B, P, (-0.6, -2.4), (4.4, 2.6)])
    lines(F, P, Q, wd=2.6); lines(F, P, A); lines(F, Q, A); lines(F, Q, B); lines(F, A, B)
    right_mark(F, Q, P, B, 0.16)
    ang(F, A, P, Q, deg(30), r=72, far=14); ang(F, A, Q, B, deg(75), r=24, far=20); ang(F, B, A, Q, deg(45), r=30, far=22)
    F.pt(P, "P", "cb", 0, -8); F.pt(Q, "Q", "rc", -8, 0); F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "lc", 8, 0)
    dims(F, A, B, r"30\,\mathrm{m}", Q)
    return F.render()


def p06():
    O, R = (0, 0), 4
    B, C = (-4, 0), (4, 0)
    E, D = polar(O, R, 120), polar(O, R, 30)
    A = inter(B, sub(E, B), C, sub(D, C))
    F = fr([B, C, A, (0, -4.3), (-4.4, 0), (4.6, 0)])
    circle(F, O, R); lines(F, B, C); lines(F, B, A, C, wd=STROKE); lines(F, E, D); lines(F, B, D)
    dot(F, O, R_END)
    right_mark(F, D, B, C, 0.35)
    ang(F, E, D, B, deg(105), r=24, far=30)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0)
    F.pt(E, "E", "rb", -6, -4); F.pt(D, "D", "lc", 8, 0); F.pt(O, "O", "cb", 0, -6)
    dims(F, B, C, "8", A, 0.12); dims(F, E, D, r"4\sqrt{2}", B, 0.25)
    return F.render()


def p07():
    G, R = (0, 0), 2
    A, B, C = polar(G, R, 90), polar(G, R, 210), polar(G, R, 330)
    P = (3 * math.sqrt(3) / 7, 13 / 7)
    Q1 = (P[0] + (C[0] - P[0]) * 0.5 - (C[1] - P[1]) * math.sqrt(3) / 2, P[1] + (C[0] - P[0]) * math.sqrt(3) / 2 + (C[1] - P[1]) * 0.5)
    Q2 = (P[0] + (C[0] - P[0]) * 0.5 + (C[1] - P[1]) * math.sqrt(3) / 2, P[1] - (C[0] - P[0]) * math.sqrt(3) / 2 + (C[1] - P[1]) * 0.5)
    Q = Q1 if Q1[0] > Q2[0] else Q2
    Mm = lerp(A, G, 0.5)
    F = fr([(-2.2, -2.2), (2.2, 2.2), Q])
    circle(F, G, R); lines(F, A, B, C, A, wd=STROKE); lines(F, B, P); lines(F, A, G); lines(F, A, P)
    lines(F, P, C, Q, P, wd=STROKE)
    tick(F, A, Mm); tick(F, Mm, G)
    dot(F, G, R_END)
    cc(F, G, R, (A, "A"), (B, "B"), (C, "C"), (P, "P")); F.pt(G, "G", "ct", 0, 8); F.pt(Q, "Q", "lc", 8, 0)
    dims(F, B, C, r"2\sqrt{3}", A, 0.12)
    return F.render()


def p14():
    B, C = (0, 0), (9, 0)
    A = apex(B, C, 5, 7)
    Dd = (2 * 5 * 57 / 90, 0)
    F = fr([A, B, C, (0, -1.3), (9.6, 0), (-0.6, 0)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, A, Dd)
    tick(F, A, B, 1); tick(F, A, Dd, 1)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(Dd, "D", "ct", 0, 8)
    dims(F, A, B, "5", C); dims(F, A, C, "7", B); dims(F, B, C, "9", A, 0.12)
    return F.render()


def p16():
    B = (0, 0); A = polar(B, 4, 30); C = (A[0] + A[1], 0)
    F = fr([A, B, C, (-0.4, -0.5), (C[0] + 0.4, 3.0)])
    lines(F, A, B, C, A, wd=STROKE)
    ang(F, B, C, A, deg(30), r=40, far=24); ang(F, C, A, B, deg(45), r=34, far=24)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    dims(F, B, A, "4", C)
    return F.render()


def p17():
    O = (0, 0); R = math.sqrt(19 / 3)
    B = polar(O, R, -100); A = polar(O, R, -146.8); C = polar(O, R, -26.8); P = polar(O, R, 140)
    F = fr([(-R - 0.3, -R - 0.3), (R + 0.3, R + 0.3)])
    circle(F, O, R); lines(F, P, A, B, C, P, wd=LN); lines(F, A, C)
    ang(F, B, A, C, deg(120), r=22, far=26)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (P, "P"))
    dims(F, P, A, "x", C, -73.2 * D2R); dims(F, P, C, "y", A, 0.15)
    dims(F, A, B, "2", P, -46.8 * D2R); dims(F, B, C, "3", P, -73.2 * D2R)
    return F.render()


def p19():
    B, C = (0, 0), (4, 0)
    A = apex(B, C, 3.6, (3.6 + math.sqrt(3.6 ** 2 + 4 * 3.04)) / 2)
    F = fr([A, B, C, (-0.6, -0.6), (4.6, A[1] + 0.3)])
    lines(F, A, B, C, A, wd=STROKE)
    ang(F, A, B, C, deg(60), r=30, far=22)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    dims(F, B, C, "a", A); dims(F, C, A, "b", B); dims(F, A, B, "c", C)
    return F.render()


def p20():
    A, B, C, Dd = (0, 0), (2.2, -1.3), (3.7, 0.2), (3.7, 1.8)
    u = sub(B, A)
    F = fr([A, B, C, Dd, (-0.8, 0.45), (2.9, -1.95)])
    F.seg(lerp(A, B, -0.32), lerp(A, B, 1.32))
    lines(F, A, C); lines(F, A, Dd, wd=STROKE); lines(F, B, C); lines(F, B, Dd, wd=STROKE); lines(F, C, Dd, wd=STROKE)
    right_mark(F, C, Dd, A, 0.16)
    ang(F, A, C, Dd, deg(30), r=74, far=18); ang(F, C, A, B, deg(30), r=34, far=22); ang(F, B, C, Dd, deg(45), r=46, far=18)
    F.pt(A, "A", "rc", -8, 6); F.pt(B, "B", "ct", 0, 8); F.pt(C, "C", "lc", 8, 0); F.pt(Dd, "D", "cb", 0, -8)
    dims(F, A, B, "10", C, 0.25)
    return F.render()


def p21():
    O, B = (0, 0), (4, 0)
    A = polar(O, 3, 60)
    P, Q = lerp(O, A, 0.5), lerp(O, B, 0.5)
    F = fr([O, A, B, (-0.4, -1.0), (4.4, 2.9)])
    lines(F, O, A, B, O, wd=STROKE); lines(F, P, Q)
    ray(F, polar(O, 0.45, 60), polar(O, 1.05, 60), 1.8)
    ray(F, (3.55, 0.18), (2.85, 0.18), 1.8)
    ang(F, O, B, A, deg(60), r=26, far=22)
    F.pt(O, "O", "rc", -8, 0); F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "lc", 8, 0)
    F.pt(P, "P", "rc", -8, 0); F.pt(Q, "Q", "lb", 6, -4)
    dims(F, O, A, r"30\,\mathrm{m}", B); dims(F, O, B, r"40\,\mathrm{m}", A, 0.2, 18)
    return F.render()


def p25():
    A, B, C, Dd = (0, 0), (2.6, -0.5), (3.9, 1.0), (1.3, 1.5)
    Oc = cen(A, B, C, Dd); O = (Oc[0], 3.9)
    P = lerp(O, C, 0.42)
    F = fr([A, B, C, Dd, O, (-0.5, -0.8), (4.3, 4.2)])
    F.poly([A, B, C, O], "#fbf6ea")
    lines(F, O, A, B, C, O, wd=STROKE); lines(F, O, B, wd=STROKE)
    for p, q in ((O, Dd), (A, Dd), (Dd, C), (Dd, P)):
        F.dashed(p, q)
    lines(F, B, P)
    ang(F, P, B, Dd, r"\theta", r=26, far=20)
    F.pt(O, "O", "cb", 0, -8); F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "ct", 0, 8); F.pt(C, "C", "lc", 8, 0)
    F.pt(Dd, "D", "rb", -6, -4); F.pt(P, "P", "lb", 6, -4)
    return F.render()


def p27():
    B, C = (0, 0), (9, 0)
    A = apex(B, C, 10, 8)
    Dd = (4.2, 0)
    F = fr([A, B, C, (-0.6, -0.9), (9.6, A[1] + 0.4)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, A, Dd)
    ang(F, A, B, Dd, r"\alpha", r=62, far=14); ang(F, A, Dd, C, r"\beta", r=62, far=14)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(Dd, "D", "ct", 0, 8)
    dims(F, A, B, "10", C); dims(F, A, C, "8", B)
    return F.render()


def p28():
    O, R = (0, 0), 3
    B, C, A = polar(O, R, 235), polar(O, R, 295), polar(O, R, 62)
    F = fr([(-R - 0.3, -R - 0.3), (R + 0.3, R + 0.3)])
    circle(F, O, R); lines(F, A, B, C, A, wd=LN); lines(F, O, B); lines(F, O, C)
    dot(F, O, R_END)
    ang(F, O, B, C, deg(60), r=24, far=24)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C")); F.pt(O, "O", "lc", 8, -4)
    dims(F, A, B, "5", C, 0.12); dims(F, A, C, "4", B, 0.15)
    return F.render()


def p30():
    th = math.asin(0.75)
    B, C = (0, 0), (4, 0)
    A = polar(B, 2, math.degrees(th))
    u = (-A[1], A[0])
    Dd = (B[0] + u[0], B[1] + u[1]); A2 = (A[0] + u[0], A[1] + u[1])
    E = (0, -4); C2 = (4, -4)
    v = sub(E, Dd); w = (v[1], -v[0])
    if w[0] * (B[0] - Dd[0]) + w[1] * (B[1] - Dd[1]) > 0:
        w = (-w[0], -w[1])
    S3, S4 = (E[0] + w[0], E[1] + w[1]), (Dd[0] + w[0], Dd[1] + w[1])
    F = fr([A, B, C, Dd, A2, E, C2, S3, S4])
    F.poly([Dd, E, S3, S4], SKY)
    lines(F, Dd, E, S3, S4, Dd)
    lines(F, B, A, A2, Dd, B); lines(F, B, C, C2, E, B); lines(F, A, C, wd=STROKE); lines(F, A, B, C, wd=STROKE)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "lc", 8, 0)
    F.pt(Dd, "D", "rb", -6, -4); F.pt(E, "E", "ct", 4, 8)
    dims(F, B, A, "2", C, 0.25); dims(F, B, C, "4", A, 0.25)
    return F.render()


def p31():
    B = (0, 0); A = polar(B, 3.4, 60); C = (5.4, 0); Dd = (A[0] + 5.4, A[1])
    F = fr([A, B, C, Dd, (-0.5, -0.6), (Dd[0] + 0.5, 3.4)])
    lines(F, A, B, C, Dd, A, wd=STROKE); lines(F, A, C); lines(F, B, Dd)
    angle_arc(F, B, C, A, 30); labpx(F, B, 44, 62, deg(60))
    names(F, cen(A, B, C, Dd), (A, "A"), (B, "B"), (C, "C"), (Dd, "D"))
    dims(F, A, C, r"3\sqrt{3}", Dd, 0.15)
    return F.render()


def p38():
    O1, R1, O2, R2 = (0, 0), 3, (4.3, 0), 2.25
    x = (4.3 ** 2 + R1 ** 2 - R2 ** 2) / (2 * 4.3); y = math.sqrt(R1 ** 2 - x * x)
    A, C = (x, y), (x, -y)
    B, Dd = (-3, 0), (4.3 + R2, 0)
    F = fr([(-3.3, -3.3), (6.85, 3.3)], 520)
    circle(F, O1, R1, wd=LN); circle(F, O2, R2, wd=LN)
    lines(F, A, B, C); lines(F, A, Dd, C); lines(F, A, C)
    dot(F, O1, R_END); dot(F, O2, R_END)
    ang(F, B, A, C, r"\alpha", r=34, far=14); ang(F, Dd, A, C, r"\beta", r=34, far=14)
    F.pt(O1, "O", "ct", 0, 8); F.lab(O2, r"\mathrm{O}'", "ct", 0, 8)
    F.pt(A, "A", "cb", 0, -8); F.pt(C, "C", "ct", 0, 8); F.pt(B, "B", "rc", -8, 0); F.pt(Dd, "D", "lc", 8, 0)
    return F.render()


def p39():
    x = PI / 3 - math.asin(1 / math.sqrt(3))
    A = (0, 0); B = (4 * math.cos(x), 0); C = (B[0], B[0] * math.tan(x + PI / 6)); Dd = (B[0], 4 * math.sin(x))
    E = lerp(C, A, 4 * math.sin(x) / dist(A, C))
    F = fr([A, B, C, (-0.6, -0.5), (B[0] + 0.6, C[1] + 0.3)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, A, Dd); lines(F, Dd, E)
    right_mark(F, B, A, C, 0.18); right_mark(F, Dd, A, E, 0.18)
    tick(F, B, Dd); tick(F, C, E)
    ang(F, A, Dd, E, deg(30), r=40, far=22)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(Dd, "D", "lc", 8, 0)
    F.pt(E, "E", "rb", -6, -4)
    dims(F, A, Dd, "4", C, 0.2)
    return F.render()


def p40():
    B, C = (0, 0), (4, 0)
    A = apex(B, C, 6, 5); Dd = (3, 0)
    F = fr([A, B, C, (-0.8, -1.0), (4.8, A[1] + 0.3)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, A, Dd)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(Dd, "D", "ct", 0, 8)
    dims(F, A, B, "6", C); dims(F, A, C, "5", B); dims(F, B, Dd, "3", A); dims(F, Dd, C, "1", A, 0.3)
    return F.render()


def p41():
    E, Dd, C = (0, 0), (3, 0), (6, 0)
    B = polar(E, 2, 60); A = polar(E, 9, 60)
    (O, R) = circum(A, B, C)
    F = fr([E, (O[0] - R, O[1] - R), (O[0] + R, O[1] + R)])
    circle(F, O, R, wd=LN); lines(F, E, A, C, B); lines(F, E, C)
    ang(F, E, C, A, deg(60), r=26, far=22)
    dot(F, Dd, R_END); F.pt(E, "E", "rc", -8, 0); cc(F, O, R, (A, "A"), (B, "B"), (C, "C")); F.pt(Dd, "D", "ct", 0, 8)
    return F.render()


def p42():
    O, R = (0, 0), 1
    A, B, C, Dd = (polar(O, R, t) for t in (100, 215, 280, 10))
    F = fr([(-1.15, -1.15), (1.15, 1.15)])
    circle(F, O, R); lines(F, A, B, C, Dd, A, wd=STROKE); lines(F, A, C); lines(F, B, Dd)
    for p, q in ((A, Dd), (Dd, C)):
        a1 = math.degrees(math.atan2(p[1] - B[1], p[0] - B[0])); a2 = math.degrees(math.atan2(q[1] - B[1], q[0] - B[0]))
        X, Y = F.P(*B); t = (a1 + a2) / 2 * D2R
        F.svg.append('<circle cx="%.1f" cy="%.1f" r="3.2" fill="#000"/>' % (X + 30 * math.cos(t), Y - 30 * math.sin(t)))
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (Dd, "D"))
    return F.render()


def p43():
    B, C = (0, 0), (13, 0)
    A = apex(B, C, 7, 8)
    (O, R) = circum(A, B, C)
    a, b, c = 13, 8, 7
    I = ((a * A[0] + b * B[0] + c * C[0]) / 28, (a * A[1] + b * B[1] + c * C[1]) / 28)
    F = fr([(O[0] - R, O[1] - R), (O[0] + R, O[1] + R)])
    F.poly([polar(I, math.sqrt(3), i * 3) for i in range(121)], PINK)    # poly는 맨 아래 층에 끼우므로 나중 것이 아래
    F.poly([A, B, C], "#ffffff")
    F.poly([polar(O, R, i * 3) for i in range(121)], PINK)
    circle(F, O, R); circle(F, I, math.sqrt(3), wd=LN)
    lines(F, A, B, C, A, wd=STROKE)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"))
    dims(F, A, B, "7", C, 0.25); dims(F, A, C, "8", B, 0.25); dims(F, B, C, "13", A, 0.1)
    return F.render()


def p46():
    B, C = (0, 0), (6, 0)
    A = apex(B, C, 5, 4); H = (A[0], 0); Mm = lerp(A, H, 0.4)
    c0 = lerp(A, Mm, 0.5); r = dist(A, Mm) / 2
    P = foot(Mm, A, C)
    F = fr([A, B, C, (-0.5, -0.6), (6.5, A[1] + 0.4)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, A, H); circle(F, c0, r, wd=LN)
    right_mark(F, H, A, C, 0.25)
    dot(F, P, 4); dot(F, Mm, 4)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(H, "H", "ct", 0, 8)
    F.pt(Mm, "M", "lc", 8, 2); F.pt(P, "P", "lc", 8, 0)
    return F.render()


def p47():
    B, C = (0, 0), (4, 0)
    A = apex(B, C, 6, 5)
    s7 = math.sqrt(7)

    def dCA(x):
        p = (x, s7); f = foot(p, C, A)
        return dist(p, f) - s7 / 2
    P = (solve(dCA, 0.5, 3.6), s7)
    Dd, E, Fp = (P[0], 0), foot(P, C, A), foot(P, A, B)
    F = fr([A, B, C, (-0.5, -0.6), (4.6, A[1] + 0.3)])
    lines(F, A, B, C, A, wd=STROKE); lines(F, P, Dd); lines(F, P, E); lines(F, P, Fp); lines(F, E, Fp)
    right_mark(F, Dd, P, C, 0.22); right_mark(F, E, P, A, 0.22); right_mark(F, Fp, P, A, 0.22)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    F.pt(Dd, "D", "ct", 0, 8); F.pt(E, "E", "lc", 8, 0); F.pt(Fp, "F", "rc", -8, 0); F.pt(P, "P", "ct", 2, 10)
    return F.render()


def p48():
    P, Q = (0, 0), (0, 2.5)
    A = (-0.915, 3.415); B = (2.165, 3.75)
    F = fr([P, A, B, (0, 4.6), (-1.4, -0.4), (2.6, 4.6)])
    F.seg(P, (0, 4.5)); lines(F, P, A, Q, B, P, wd=STROKE)
    angle_arc(F, Q, A, (0, 4), 26); angle_arc(F, Q, (0, 4), B, 20); labpx(F, Q, 58, 60, deg(60))
    angle_arc(F, P, A, Q, 56); angle_arc(F, P, Q, B, 40); labpx(F, P, 72, 96, deg(30))
    X, Y = F.P(*Q); pointer(F, (X - 70, Y - 52), polar(Q, 26 / F.sx, 112)); F.labels.append((X - 74, Y - 52, deg(45), M.FONT, "rc"))
    X, Y = F.P(*P); pointer(F, (X - 66, Y - 58), polar(P, 56 / F.sx, 97)); F.labels.append((X - 70, Y - 58, deg(15), M.FONT, "rc"))
    F.pt(P, "P", "ct", 0, 8); F.pt(Q, "Q", "lt", 6, 6); F.pt(A, "A", "cb", -4, -8); F.pt(B, "B", "cb", 4, -8)
    return F.render()


def p50():
    A, Dd, B, C = (1.2, 4.3), (3.7, 3.7), (0, 3.2), (3.8, 0)
    O = inter(A, sub(C, A), B, sub(Dd, B))
    F = fr([A, B, C, Dd, (-0.5, -0.5), (4.3, 4.8)])
    F.poly([A, Dd, C, B], GREEN)
    lines(F, A, Dd, C, B, A, wd=STROKE); lines(F, A, C); lines(F, B, Dd)
    names(F, cen(A, B, C, Dd), (A, "A"), (B, "B"), (C, "C"), (Dd, "D")); F.pt(O, "O", "ct", 0, 10)
    return F.render()


def p51():
    O = (0, 0); R = math.sqrt(19 / 3)
    A, B, C, Dd = (polar(O, R, t) for t in (156.8, 230, 36.8, 83.6))
    F = fr([(-R - 0.3, -R - 0.3), (R + 0.3, R + 0.3)])
    circle(F, O, R); lines(F, A, B, C, Dd, A, wd=LN)
    ang(F, B, A, C, r"\dfrac{\pi}{3}", r=30, far=30)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (Dd, "D"))
    dims(F, A, B, "3", C, -73.2 * D2R); dims(F, A, Dd, "3", C, -73.2 * D2R); dims(F, B, C, "5", A, 0.12)
    return F.render()


def p52():
    V = (0, 3 * math.sqrt(3))
    pr = lambda r, t, h=0: (r * math.cos(t * D2R), 0.3 * r * math.sin(t * D2R) + h)
    O = (0, 0)
    A1, B1 = pr(1, 205), pr(2, 295)
    A, B = (A1[0], A1[1] + V[1] * 2 / 3), (B1[0], B1[1] + V[1] / 3)
    F = fr([V, (-3.4, -1.2), (3.6, 5.4)])
    F.poly([V, (3, 0)] + [pr(3, t) for t in range(360, 179, -3)] + [(-3, 0)], "#fdf8e4")
    ell(F, O, 3, 0.9, 180, 360); ell(F, O, 3, 0.9, 0, 180, DASH, wd=1.5)
    lines(F, (-3, 0), V, (3, 0), wd=STROKE)
    F.dashed(A, A1); F.dashed(B, B1); lines(F, O, A1, wd=1.6); lines(F, O, B1, wd=1.6)
    F.dashed(O, pr(3, 340))
    (x0, y0), (x1, y1) = F.P(*A), F.P(*B)
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="2.4"/>' % (x0, y0, x0 - 4, y1 - 6, x1, y1))
    for p in (A, B, A1, B1, O):
        dot(F, p, R_END)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "lc", 8, 0); F.lab(A1, r"\mathrm{A}'", "rt", -6, 4); F.lab(B1, r"\mathrm{B}'", "lt", 6, 4)
    F.pt(O, "O", "cb", 6, -10)
    F.lab(lerp(O, A1, 0.5), "1", "cb", 0, -6); F.lab(lerp(O, B1, 0.5), "2", "lc", 6, 0); F.lab(lerp(O, pr(3, 340), 0.6), "3", "cb", 0, -6)
    dims(F, V, (3, 0), "6", (-3, 0), 0.15)
    return F.render()


def p53():
    O, R = (0, 0), 1
    A, C, P = polar(O, R, 185), polar(O, R, 355), polar(O, R, 270)
    b = solve(lambda t: math.sin((185 - t) / 2 * D2R) - 4 * math.sin((t + 5) / 2 * D2R), 0, 60)
    B = polar(O, R, b)
    u = sub(C, A)

    def g(t):
        Dd = lerp(A, C, t)
        a1 = math.atan2(C[1] - Dd[1], C[0] - Dd[0]); a2 = math.atan2(B[1] - Dd[1], B[0] - Dd[0])
        return (a2 - a1) - 30 * D2R
    Dd = lerp(A, C, solve(g, 0.05, 0.97))
    F = fr([(-1.15, -1.15), (1.15, 1.15)])
    circle(F, O, R); lines(F, A, B, C, A, wd=STROKE); lines(F, B, Dd); lines(F, A, P, C)
    ang(F, Dd, C, B, deg(30), r=64, far=12)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (P, "P")); F.pt(Dd, "D", "ct", 0, 8)
    dims(F, A, P, "4", C, -PI / 2)
    return F.render()


def p54():
    A = (0, 0)
    B = polar(A, 3, 190); C = polar(A, 1, 310)
    (O, R) = circum(A, B, C)
    u = polar((0, 0), 1, 250)
    t = -2 * (u[0] * (A[0] - O[0]) + u[1] * (A[1] - O[1]))
    Dd = (A[0] + t * u[0], A[1] + t * u[1]); E = (2 * O[0] - Dd[0], 2 * O[1] - Dd[1])
    F = fr([(O[0] - R - 0.2, O[1] - R - 0.2), (O[0] + R + 0.2, O[1] + R + 0.2)])
    circle(F, O, R); lines(F, B, A, C, B, wd=STROKE); lines(F, A, Dd); lines(F, Dd, E)
    dot(F, O, R_END)
    angle_arc(F, A, B, C, 22)
    X, Y = F.P(*A); pointer(F, (X + 62, Y - 54), polar(A, 22 / F.sx, 250)); F.labels.append((X + 66, Y - 54, r"\dfrac{2}{3}\pi", M.FONT, "lc"))
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (Dd, "D"), (E, "E")); F.pt(O, "O", "rc", -8, 0)
    dims(F, B, A, "3", O, -2 * math.asin(1.5 / R)); dims(F, A, C, "1", O, -2 * math.asin(0.5 / R))
    return F.render()


def p55():
    O, R = (0, 0), 1
    B, Dd, A, C = polar(O, R, 180), polar(O, R, 0), polar(O, R, 68), polar(O, R, -42)
    P = inter(B, sub(A, B), C, sub(Dd, C))
    F = fr([(-1.15, -1.15), (1.15, 1.15), P])
    circle(F, O, R, wd=LN); lines(F, B, P); lines(F, C, P); lines(F, B, Dd); lines(F, B, C); lines(F, A, C); lines(F, A, Dd)
    cc(F, O, R, (A, "A"), (B, "B"), (C, "C"), (Dd, "D")); F.pt(P, "P", "lc", 8, 0)
    return F.render()


def p56():
    O, R = (0, 0), 3
    ts = [60, 50, 30, 0, -40, -90, -150, 140]
    F = fr([(-3.3, -3.3), (3.3, 3.3)])
    circle(F, O, R)
    for i, t in enumerate(ts):
        p = polar(O, R, t); lines(F, O, p); name(F, p, "A", O, 8, sub=str(i + 1))
    dot(F, O, R_END); F.pt(O, "O", "cb", -4, -10)
    return F.render()


PROB = {"sky7_00.png": k00, "sky7_02.png": p02, "sky7_03.png": p03, "sky7_04.png": p04, "sky7_05.png": p05,
        "sky7_06.png": p06, "sky7_07.png": p07, "sky7_14.png": p14, "sky7_15c.png": k15c, "sky7_16.png": p16,
        "sky7_17.png": p17, "sky7_19.png": p19, "sky7_20.png": p20, "sky7_21.png": p21, "sky7_25.png": p25,
        "sky7_26a.png": k26a, "sky7_26b.png": k26b, "sky7_27.png": p27, "sky7_28.png": p28, "sky7_30.png": p30,
        "sky7_31.png": p31, "sky7_31c.png": k31c, "sky7_38.png": p38, "sky7_39.png": p39, "sky7_40.png": p40,
        "sky7_41.png": p41, "sky7_42.png": p42, "sky7_43.png": p43, "sky7_46.png": p46, "sky7_47.png": p47,
        "sky7_48.png": p48, "sky7_50.png": p50, "sky7_51.png": p51, "sky7_52.png": p52, "sky7_53.png": p53,
        "sky7_54.png": p54, "sky7_55.png": p55, "sky7_56.png": p56}
# 문서 속 원래 그림(image) → 새 그림
SWAP = {"image2": "sky7_00.png", "image7": "sky7_02.png", "image8": "sky7_03.png", "image9": "sky7_04.png",
        "image11": "sky7_05.png", "image13": "sky7_06.png", "image15": "sky7_07.png", "image18": "sky7_14.png",
        "image21": "sky7_15c.png", "image23": "sky7_16.png", "image24": "sky7_17.png", "image25": "sky7_19.png",
        "image26": "sky7_20.png", "image28": "sky7_21.png", "image32": "sky7_25.png", "image35": "sky7_26a.png",
        "image36": "sky7_26b.png", "image37": "sky7_27.png", "image38": "sky7_28.png", "image40": "sky7_30.png",
        "image41": "sky7_31.png", "image42": "sky7_31c.png", "image45": "sky7_38.png", "image47": "sky7_39.png",
        "image49": "sky7_40.png", "image50": "sky7_41.png", "image52": "sky7_42.png", "image54": "sky7_43.png",
        "image55": "sky7_46.png", "image56": "sky7_47.png", "image57": "sky7_48.png", "image60": "sky7_50.png",
        "image62": "sky7_51.png", "image65": "sky7_52.png", "image66": "sky7_53.png", "image68": "sky7_54.png",
        "image69": "sky7_55.png", "image70": "sky7_56.png"}
FIGS = {k: bold(v) for k, v in PROB.items()}
_OW = {"image2": 8999, "image7": 11595, "image8": 10448, "image9": 11375, "image11": 13080, "image13": 9696,
       "image15": 15360, "image18": 11241, "image21": 9224, "image23": 11561, "image24": 10055, "image25": 10601,
       "image26": 11449, "image28": 13193, "image32": 13537, "image35": 9259, "image36": 7979, "image37": 11501,
       "image38": 9560, "image40": 12381, "image41": 11401, "image42": 10601, "image45": 23026, "image47": 11430,
       "image49": 12750, "image50": 12197, "image52": 13872, "image54": 11932, "image55": 12000, "image56": 12600,
       "image57": 9331, "image60": 9691, "image62": 10542, "image65": 10983, "image66": 11067, "image68": 10310,
       "image69": 15190, "image70": 12502}
TW = {SWAP[k]: max(10000, min(v, 17000)) for k, v in _OW.items()}

if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        w = skyfit.fit(n, FIGS[n], TW.get(n), HERE)
        W = json.load(open(wf)) if os.path.exists(wf) else {}
        W[n] = w
        json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
        print(n, w)
