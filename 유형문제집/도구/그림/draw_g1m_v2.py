# -*- coding: utf-8 -*-
"""고1 모의고사 특강 버전 2 변형 문제 그림 (식이 바뀐 것만): python 도구/그림/draw_g1m_v2.py [이름 …] → g1m_NNb·c.png. 그리는 방법·글씨 크기는 draw_g1m.py와 같음"""
from draw_g1m import *

s2, s3, s5 = math.sqrt(2), math.sqrt(3), math.sqrt(5)


def v01():      # BC=√14, xy=6, 정사각형 한 변 3√14/10
    c = math.sqrt(14); X = (math.sqrt(26) + s2) / 2; A = (X * X / c, 6 / c); s = .3 * c; B, C = (0, 0), (c, 0); u = s * A[0] / A[1]; P, Q, R, S = (u, s), (u, 0), (u + s, 0), (u + s, s)
    F = Frame((0, c), (0, A[1]), 127, 127, (44, 48, 60, 52)); lines(F, A, B, C, A); lines(F, Q, P, S, R); M.right_mark(F, A, B, C, .118)
    F.pt(A, "A", "cb", 4, -8); F.pt(B, "B", "rc", -8, 2); F.pt(C, "C", "lc", 8, 2); F.pt(P, "P", "rb", 0, -7); F.pt(S, "S", "lb", 9, 6); F.pt(Q, "Q", "ct", 0, 8); F.pt(R, "R", "ct", 0, 8)
    dim_arc(F, B, A, "x", -1, 62); dim_arc(F, A, C, "y", -1, 58); return F.render()


def v21():      # √2k=(3+√5)/4
    e = (3 + s5) / 4; A, B, C, D = (-1, 1), (1, 1), (1, -1), (-1, -1); E, G_, H, Fp = (-e, 0), (e, 0), (0, -e), (0, e)
    F = Frame((-e, e), (-e, e), 156, 156, (36, 32, 36, 44)); lines(F, A, B, C, D, A); lines(F, E, Fp, G_, H, E); ds(F, E, G_); ds(F, Fp, H)
    nm(F, A=(A, "rb", -4, -4), B=(B, "lb", 4, -4), C=(C, "lt", 4, 4), D=(D, "rt", -4, 4), E=(E, "rc", -8, 0), F=(Fp, "cb", 0, -7), G=(G_, "lc", 8, 0), H=(H, "ct", 0, 8),
       O=((0, 0), "lt", 7, 7), J=((-1, e - 1), "rb", -8, -8), I=((-1, 1 - e), "rt", -8, 8), K=((1 - e, 1), "rb", -8, -8)); return F.render()


def v28(k=1.3, c=5):
    f = lambda x: k * (x + c); P, Q, R = (-k, f(-k)), (-2, 0), (0, 3); F = Frame((-c - .9, 2.3), (-1.2, f(.5) + .3), 50, 50, (14, 12, 92, 14)); F.poly([P, Q, (0, 0), R], M.GREEN); F.axes(); ln(F, k, f(0), -c - .75, .5); lines(F, Q, P, R)
    O(F); nm(F, P=(P, "rb", -7, -5), Q=(Q, "ct", 0, 8), R=(R, "lb", 9, 2)); F.lab((.5, f(.5)), "y=k(x+%d)" % c, "lc", 8, 6); return F.render()


def v30():      # y=2x², y=2x+4: A(-1, 2), B(2, 8)
    A, B, C, H = (-1, 2), (2, 8), (2, 2), (2, 0); F = Frame((-3.1, 4.1), (-1.6, 10.4), 60, 37, (62, 12, 66, 14)); F.axes(); F.curve(lambda x: 2 * x * x, -2.2, 2.2); ln(F, 2, 4, -2.6, 2.9)
    ds(F, A, C); ds(F, B, H); rk(F, C, B, A); rk(F, H, B, (0, 0)); O(F, "lt", 8, 7)
    nm(F, A=(A, "rt", -12, 6), B=(B, "rb", -14, -4), C=(C, "lc", 9, 0), H=(H, "ct", 0, 8)); F.lab((-2.2, 9.68), "y=ax^2", "rc", -10, 0); F.lab((2.9, 9.8), "y=2x+4", "lc", 9, 0); return F.render()


def v31(a=5):
    f, g = lambda x: a * x * x, lambda x: -a * (x - a) ** 2 + a * a; A, B, C, D = (-3, 9 * a), (3, 9 * a), (a - 1, a * a - a), (a, a * a)
    F = Frame((-4.7, 10.8), (-6, 58), 34, 7.6, (14, 12, 70, 14)); F.poly([A, C, D, B], M.GREEN); F.axes(); F.curve(f, -3.25, 3.25); F.curve(g, a - 2.42, a + 2.42); ln(F, a, 0, -.6, 9.9); ln(F, 0, 9 * a, -4.3, 10.4)
    lines(F, A, C, D, B); O(F, "lt", 9, 7); nm(F, A=(A, "rb", -8, -5), B=(B, "lb", 10, -5), C=(C, "rt", -8, 6), D=(D, "lb", 8, 14))
    F.lab((3.25, 52.8), "y=f(x)", "cb", 0, -6); F.lab((9.9, 49.5), "y=ax", "cb", 0, -6); F.lab((10.4, 9 * a), "y=9a", "lc", 7, 0); F.lab((6.6, g(6.6)), "y=g(x)", "lc", 12, -4); return F.render()


def v45(k=.9):
    f = lambda x: -x * x + 4 * k * x + k * k + 3; h = f(0); r = math.sqrt(5 * k * k + 4.4); F = Frame((-2.2, 6.4), (-1.9, 8.6), 52, 42, (14, 12, 24, 8)); F.axes(); F.curve(f, 2 * k - r - .2, 2 * k + r + .2); ln(F, 0, h, -2, 5.6); lines(F, (4 * k, h), (4 * k, 0)); rk(F, (4 * k, 0), (4 * k, h), (0, 0)); O(F)
    nm(F, A=((0, h), "rb", -12, -6), B=((4 * k, h), "lb", 11, -6), C=((4 * k, 0), "rt", -2, 8)); F.lab((2 * k + 1.2, f(2 * k + 1.2)), "y=f(x)", "lc", 14, -8); return F.render()


def v66():
    A, B, C, D, P, Q = (0, 6), (0, 0), (12, 0), (5, 6), (3, 6), (2.4, 4.8); F = Frame((0, 12), (0, 6), 44, 44, (34, 34, 36, 44)); F.poly([A, Q, D], M.GREEN); lines(F, A, B, C, D, A); lines(F, A, C); lines(F, B, P); lines(F, Q, D)
    rk(F, A, B, D); rk(F, B, A, C); rk(F, Q, A, B); nm(F, A=(A, "rb", -4, -4), B=(B, "rt", -4, 4), C=(C, "lt", 2, 6), D=(D, "lb", 2, -6), P=(P, "cb", 0, -7), Q=(Q, "lt", 8, 10)); return F.render()


def v69():      # a=1/3, m=√2
    f = lambda x: x * x / 3; r = math.sqrt(54); A, B, P = [(x, f(x)) for x in ((3 * s2 - r) / 2, (3 * s2 + r) / 2, -3 * s2)]; c = (1.5 * s2, 6); R = math.hypot(*c)
    F = Frame((-6.4, 9.9), (-1.7, 14.6), 35, 35, (50, 14, 30, 12)); F.axes(); F.curve(f, -6.1, 6.1); ln(F, s2, 3, -3, 7.2); circle(F, c, R); lines(F, (0, 0), A, P, B, (0, 0)); O(F, "lt", 4, 7)
    nm(F, A=(A, "rt", -20, 4), B=(B, "lc", 12, 2), P=(P, "rc", -9, 0)); F.lab((-6.1, 12.4), "y=f(x)", "cb", 0, -5); F.lab((7.2, 7.2 * s2 + 3), "y=g(x)", "cb", 10, -5); F.lab((c[0] + R * math.cos(.45), 6 + R * math.sin(.45)), "C", "lb", 6, -4); return F.render()


def v70():
    A, B, C, P, Q, G_ = (0, 8), (16, 0), (12, 12), (3, 9), (15, 3), (10, 8); F = Frame((-2, 19), (-2, 15), 25, 25, (14, 12, 14, 14)); F.axes(); lines(F, A, C, B); lines(F, P, Q); lines(F, C, G_); dot(F, G_, R_END); O(F)
    nm(F, A=(A, "rc", -8, 0), B=(B, "ct", 0, 8), C=(C, "cb", 0, -7), P=(P, "cb", 0, -8), Q=(Q, "lb", 9, 0), G=(G_, "rc", -9, 0)); return F.render()


def v71():      # B(0, 0), C(2√2, 0), A(2√2, 2√2)
    c = 2 * s2; A, B, C, D, E, P = (c, c), (0, 0), (c, 0), (s2, 0), (s2, s2), (2 * c / 3, c / 3); e, f = math.dist(P, E), math.dist(P, A); R = tuple((e * A[i] + f * E[i]) / (e + f) for i in (0, 1)); t = P[1] / (R[1] - P[1]); Q = (P[0] - t * (R[0] - P[0]), 0)
    F = Frame((0, c), (0, c), 128, 128, (34, 26, 34, 48)); lines(F, A, B, C, A); lines(F, A, D); lines(F, C, E); lines(F, R, Q)
    nm(F, A=(A, "lb", 4, -2), B=(B, "rc", -8, 0), C=(C, "lt", 4, 6), D=(D, "ct", 0, 8), E=(E, "rb", -4, -6), R=(R, "rb", -2, -8), P=(P, "lc", 14, -2), Q=(Q, "ct", 0, 8)); return F.render()


def v72():
    A, B, G_ = (9, 3), (6, 12), (5, 5); F = Frame((-1.5, 11.4), (-1.5, 14), 34, 34, (14, 12, 14, 14)); F.axes(); lines(F, (0, 0), A, B, (0, 0)); dot(F, G_, R_END); O(F); nm(F, A=(A, "lc", 8, 0), B=(B, "cb", 0, -7), G=(G_, "cb", 0, -9)); return F.render()


def v75():      # 반지름 4, P(6, 0), m=12/5
    F = Frame((-2.2, 12.2), (-2.2, 12.4), 40, 40, (14, 12, 20, 14)); F.axes(); circle(F, (6, 4), 4); ln(F, 2.4, 0, -.8, 4.7); ln(F, -1.5, 9, -1.4, 7.2); O(F, "lt", 12, 6)
    nm(F, P=((6, 0), "rt", -8, 7), Q=((6 / 2.6, 14.4 / 2.6), "rc", -12, 4), R=((0, 9), "rc", -10, 6)); F.lab((4.7, 11.28), "y=mx", "lb", 6, -2); return F.render()


def v77():      # y=3x+5: A(-1, 2), B(-2, -1), C(1, -2), D(-7/3, -2)
    F = Frame((-3.7, 3.4), (-3.2, 4.4), 72, 72, (14, 12, 14, 8)); F.axes(); circle(F, (0, 0), s5); ln(F, 3, 5, -2.65, -.55); ln(F, -2, 0, -1.5, 1.45); ln(F, 0, -2, -3.4, 3); O(F)
    nm(F, A=((-1, 2), "rb", -13, -2), B=((-2, -1), "rb", -10, -2), C=((1, -2), "lt", 10, 7), D=((-7 / 3, -2), "lt", 8, 7)); F.lab((-.55, 3.35), "l", "rc", -8, 2); return F.render()


def v78():      # 중심 (3, 5), 반지름 5, 기울기 4/3
    F = Frame((-3, 9.8), (-2, 11.6), 34, 34, (14, 12, 14, 14)); F.axes(); circle(F, (3, 5), 5); ln(F, 4 / 3, -4, 2, 9); O(F)
    nm(F, P=((3, 0), "lt", 9, 7), Q=((0, 1), "lb", 9, -4), R=((0, 9), "rb", -8, -5), S=((7.8, 6.4), "lt", 9, 4)); return F.render()


def v79(c=(2.1, 1.2), r=1):
    A, B = (1, 3), (5, 0); F = Frame((-1, 6.4), (-.9, 4.3), 62, 62, (14, 12, 14, 8)); F.axes(); circle(F, c, r); lines(F, A, B); dot(F, c, R_END); ds(F, (0, 3), A, (1, 0)); O(F)
    nm(F, A=(A, "lb", 6, -4), B=(B, "lb", 4, -8), P=(c, "lb", 7, -4)); F.lab((1, 0), "1", "ct", 0, 8); F.lab((5, 0), "5", "ct", 0, 8); F.lab((0, 3), "3", "rc", -8, 0); return F.render()


def v81():
    A, B, C, D = (3, 4), (-4, 1), (-2.7, 0), (2.8, 2.8); F = Frame((-4.9, 5.2), (-2.4, 5.1), 54, 54, (14, 12, 14, 8)); F.axes(); ln(F, 1, 0, -2.2, 4.2); lines(F, A, D, C, B); O(F, "lt", 10, 7)
    nm(F, A=(A, "cb", 0, -7), B=(B, "cb", -4, -7), C=(C, "ct", 0, 8), D=(D, "lt", 7, 6)); F.lab((4.2, 4.2), "y=x", "cb", 6, -7); return F.render()


def v82():
    c, s = .5, s3 / 2; A, P, Q, B = (7 + c, 2 + s), (4.8, 0), (-1.5, -1.5), (3 + 2 * c, -5 - 2 * s); F = Frame((-4.4, 11.2), (-8.1, 6.6), 35, 35, (14, 12, 14, 8)); F.axes(); circle(F, (7, 2), 1); circle(F, (3, -5), 2); ln(F, 1, 0, -4.2, 5.6); lines(F, A, P, Q, B); O(F, "lt", 10, 7)
    nm(F, A=(A, "lb", 4, -6), B=(B, "lt", 2, 8), P=(P, "ct", 0, 8), Q=(Q, "rb", -9, -4)); F.lab((8, 2), "C_1", "lc", 8, 0); F.lab((5, -5), "C_2", "lc", 8, 0); F.lab((5.6, 5.6), "y=x", "lc", 8, 0); return F.render()


def v84():
    A, B, C, D, E = (6, 2), (0, 4), (2, 6), (3, 3), (1.2, 3.6); F = Frame((-1.6, 8), (-1.7, 8.4), 50, 50, (14, 12, 14, 8)); F.axes(); ln(F, 1, 0, -1.3, 6); ln(F, 3, 0, -.45, 2.4); lines(F, (0, 0), A, B, (0, 0)); ds(F, A, C); rk(F, (4, 4), C, (5, 5)); O(F, "lt", 10, 7)
    nm(F, A=(A, "lc", 8, 2), B=(B, "rc", -8, 0), C=(C, "rb", -10, -3), D=(D, "ct", 0, 12), E=(E, "rt", -10, 7)); F.lab((2.4, 7.2), "y=3x", "lb", 5, -2); F.lab((6, 6), "y=x", "cb", 4, -7); return F.render()


def v85():
    F = Frame((-1, 5), (-.9, 7.1), 60, 60, (14, 12, 14, 8)); F.axes(); A, B, C, P, Q = (0, 1), (0, 3), (0, 6), (1.1, 1.1), (2.5, 2.5); ln(F, 1, 0, -.7, 4.3); lines(F, A, P, B, Q, C); O(F, "lt", 12, 6)
    nm(F, A=(A, "rc", -8, 0), B=(B, "rc", -8, 0), C=(C, "rc", -8, 0), P=(P, "lt", 7, 5), Q=(Q, "lt", 7, 5)); F.lab((4.3, 4.3), "y=x", "cb", 0, -8); return F.render()


def v86():      # 한 변 9: O'(3, 9), P(0, 5), Q(9, 2), F'(7, 6), A'(10.2, 3.6)
    O1, P, Q, Fp, F1, A1, A, B, C, D, E = (3, 9), (0, 5), (9, 2), (5, 0), (7, 6), (10.2, 3.6), (9, 0), (9, 9), (0, 9), (0, 6), (9, 6)
    F = Frame((-1.5, 11.8), (-2, 11), 44, 44, (14, 12, 14, 8)); F.axes(); lines(F, C, B, (9, 4.5)); ds(F, (9, 4.5), A); lines(F, F1, E); ds(F, D, F1); lines(F, P, O1, A1, Q); ln(F, -1 / 3, 5, -1.2, 10.8); dot(F, Fp, R_END); dot(F, F1, R_END); O(F)
    nm(F, A=(A, "ct", 0, 8), B=(B, "lb", 4, -2), C=(C, "rc", -8, 0), D=(D, "rb", -8, 1), E=(E, "lc", 8, 0), P=(P, "rt", -8, 6), Q=(Q, "rt", -6, 10), F=(Fp, "ct", 4, 8)); F.lab(O1, r"\mathrm{O}'", "cb", 0, -7); F.lab(F1, r"\mathrm{F}'", "lb", 6, -5)
    M.dim_arc(F, (0, 0), Fp, "5", 1, 26); (x0, y0), (x1, y1) = F.P(3.4, 2.5), F.P(4.1, 4.7)
    if not any('id="ap"' in e for e in F.svg): F.svg.append("<defs>%s</defs>" % POINT_ARROW)
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.8" marker-end="url(#ap)"/>' % (x0, y0, x1 + 14, y0 - 12, x1, y1)); return F.render()


def v87():
    A, B, C, D, E, Fp = (2, 3), (0, 0), (5, 0), (1.05, 1.575), (2.2, 0), (3.35, 1.65); F = Frame((0, 5), (0, 3), 98, 98, (34, 30, 36, 46)); lines(F, A, B, C, A); lines(F, D, E, Fp, D)
    nm(F, A=(A, "cb", 0, -7), B=(B, "rc", -8, 2), C=(C, "lc", 8, 2), D=(D, "rb", -7, -4), E=(E, "ct", 0, 8), F=(Fp, "lb", 8, 0)); return F.render()


def v88():
    A, B, P, Q, R = (-4, 5), (8, 2), (-2.2, 0), (4.6, 0), (1.3, 1); F = Frame((-5, 9.6), (-1.3, 6.2), 40, 40, (14, 12, 60, 8)); F.axes(); ln(F, 0, 1, -4.8, 8.8); lines(F, A, P, R, Q, B); O(F)
    nm(F, A=(A, "cb", 0, -7), B=(B, "cb", 0, -7), P=(P, "ct", 0, 8), Q=(Q, "ct", 0, 8), R=(R, "cb", 0, -8)); F.lab((8.8, 1), "y=1", "lc", 7, 0); return F.render()


def v109():
    F = Frame((-.35, 2.7), (-.35, 2.6), 150, 130, (14, 12, 14, 8)); F.axes(); F.polyline([(0, 1), (1, 2), (2, 0)]); ds(F, (0, 2), (1, 2), (1, 0)); O(F)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "ct", 0, 8); F.lab((0, 1), "1", "rc", -8, 0); F.lab((0, 2), "2", "rc", -8, 0); F.lab((1.4, 1.2), "y=f(x)", "lb", 7, -4); return F.render()


def v117():      # y=-2x+8, k=6: Q(1, 6), P(3, 2)
    P, Q = (3, 2), (1, 6); F = Frame((-1.1, 7.6), (-1.6, 10.6), 48, 33, (14, 12, 14, 8)); F.poly([(0, 0), P, Q], M.GREEN); F.axes(); F.curve(lambda x: 6 / x, .62, 7); ln(F, -2, 8, -.7, 4.6); lines(F, P, (0, 0), Q); O(F, "rt", -9, 8)
    nm(F, P=(P, "lb", 7, -5), Q=(Q, "lb", 9, -4)); F.lab((.62, 9.7), r"y=\dfrac{k}{x}", "lc", 12, 4); F.lab((2, 4), "y=-2x+8", "lb", 9, -4); return F.render()


def v118():      # k=√3, l의 기울기 1/√3
    k = s3; f = lambda x: k / (x - 1) + k; P, A, B, C, m = (1, k), (2, 2 * k), (1 + s3, 1 + s3), (-2, 0), 1 / s3
    F = Frame((-3.9, 6.6), (-2, 6.4), 54, 54, (14, 12, 14, 8)); F.poly([P, B, A], M.GREEN); F.poly([P, C, (0, 0)], M.GREEN); F.axes(); F.curve(f, 1 + k / (5.7 - k), 6.2); F.curve(f, -3.6, 1 - k / (k + 1.9)); ln(F, k, 0, -1.05, 3.35); ln(F, m, k - m, -3.4, 5.6); lines(F, A, B)
    ds(F, (-3.6, k), (6.2, k)); ds(F, (1, -1.9), (1, 6.1)); O(F, "rt", -20, 8)
    nm(F, A=(A, "rc", -10, -2), B=(B, "cb", 10, -14), C=(C, "rb", -6, -5), P=(P, "lt", 9, 9)); F.lab((0, k), "k", "rb", -8, -6); F.lab((1, 0), "1", "lt", 7, 8); F.lab((5.6, m * 4.6 + k), "l", "lc", 8, 0); F.lab((6.2, f(6.2)), "y=f(x)", "rb", 0, -8); return F.render()


def v119():      # y=3/x, 넓이 3√3
    a = math.sqrt(6 + 3 * s3); b = 3 / a; A, B, C = (-3, 3), (a, b), (b, a); F = Frame((-4.2, 6.3), (-1.5, 6.7), 50, 50, (14, 12, 20, 8)); F.poly([A, B, C], M.GREEN); F.axes(); F.curve(lambda x: 3 / x, .5, 5.8); ln(F, 1, 0, -1.3, 5.4); lines(F, A, B, C, A); ds(F, (-3, 0), A, (0, 3)); O(F, "lt", 12, 7)
    nm(F, A=(A, "rc", -8, 0), B=(B, "lb", 8, -4), C=(C, "lb", 9, -4)); F.lab((-3, 0), "-3", "ct", 0, 8); F.lab((0, 3), "3", "lc", 7, 0); F.lab((.5, 6), r"y=\dfrac{3}{x}", "lc", 12, 0); F.lab((5.4, 5.4), "y=x", "cb", 0, -7); return F.render()


T2 = {"01b": (v01, 158), "21b": (v21, 158), "28c": (v28, 162), "30b": (v30, 178), "31b": (v31, 184), "45b": (v45, 150), "66b": (v66, 175), "69b": (v69, 190), "70b": (v70, 170), "71b": (v71, 135), "72b": (v72, 138), "75b": (v75, 170),
      "77b": (v77, 160), "78b": (v78, 140), "79c": (v79, 150), "81b": (v81, 172), "82c": (v82, 172), "84b": (v84, 155), "85b": (v85, 122), "86c": (v86, 186), "87b": (v87, 170), "88b": (v88, 206), "109b": (v109, 150), "117c": (v117, 140), "118b": (v118, 180), "119b": (v119, 172)}
if __name__ == "__main__":
    wf = os.path.join(HERE, "g1m_widths.json"); W = json.load(open(wf))
    for k in sys.argv[1:] or T2: f, w = T2[k]; W["g1m_%s.png" % k] = M.fit_shoot("g1m_%s.png" % k, bold(f, FS, KW), 10000 if k == "01b" else round(w / PT * 19.2), HERE); json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
