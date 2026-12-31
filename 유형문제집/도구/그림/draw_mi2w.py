# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 워크북 문제 그림.  . env; python3 도구/그림/draw_mi2w.py [이름 …] → 도구/그림/mi2w_<이름>.png, 폭 mi2w_widths.json"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import draw_mi2m as D
from draw_mi2m_nb import *
M = D.M
S3 = math.sqrt(3); PI = math.pi


def arc(F, c, r, a, b, dashed=False, n=120):
    F.polyline([(c[0] + r * math.cos(a + (b - a) * i / n), c[1] + r * math.sin(a + (b - a) * i / n)) for i in range(n + 1)], M.DASH if dashed else "")


def u1a():                          # 정삼각형 OA_nB_n과 x축·y축·변에 접하는 원
    a = 4.0; r = (S3 - 1) * a / 2
    F = M.Frame((-0.6, 5.1), (-0.6, 4.3), 84, 84, (40, 20, 30, 40)); F.axes()
    lines(F, (0, 0), (a / 2, a * S3 / 2), (a, 0))
    arc(F, (r, r), r, 0, 2 * PI); dot(F, (r, r), 3.4)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((a, 0), "A_{\\mathit{n}}", "ct", 4, 8); F.pt((a / 2, a * S3 / 2), "B_{\\mathit{n}}", "lb", 8, -4); F.pt((r, r), "C_{\\mathit{n}}", "lc", 8, 0)
    return F.render()


def u1b():                          # 곡선 T_n과 원 C_n
    m = 2.0; P = (S3 * m, m); T = lambda x: x * x / (3 * m)
    F = M.Frame((-0.7, 6.3), (-0.6, 4.9), 74, 74, (40, 24, 30, 40))
    g = lambda x: (x - P[0]) ** 2 + (T(x) - P[1]) ** 2 - m * m
    lo, hi = 0.0, P[0]
    for _ in range(60):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if g(c) > 0 else (lo, c)
    Q = (lo, T(lo)); R = (S3 * m * math.cos(PI / 3), S3 * m * math.sin(PI / 3))
    aH, aQ, aR = -PI / 2, math.atan2(Q[1] - P[1], Q[0] - P[0]), math.atan2(R[1] - P[1], R[0] - P[0])
    aQ = aQ - 2 * PI if aQ > 0 else aQ; aR = aR - 2 * PI if aR > 0 else aR
    pa = lambda a, b: [(P[0] + m * math.cos(a + (b - a) * i / 60), P[1] + m * math.sin(a + (b - a) * i / 60)) for i in range(61)]
    cv = lambda a, b: [(a + (b - a) * i / 60, T(a + (b - a) * i / 60)) for i in range(61)]
    F.poly(pa(aH, aQ) + cv(Q[0], P[0]) + [P], "#dcdcdc")
    F.poly(pa(aQ, aR) + [(0, 0)] + cv(0, Q[0]), "#dcdcdc")
    F.axes()
    graph(F, T, 0, 5.3); arc(F, P, m, 0, 2 * PI)
    lines(F, (0, 0), R); lines(F, P, (P[0], 0))
    dot(F, P, 3.4); dot(F, Q, 3.4); dot(F, R, 3.4)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((P[0], 0), "H_{\\mathit{n}}", "ct", 0, 8); F.pt(P, "P_{\\mathit{n}}", "lt", 8, 2); F.pt(Q, "Q_{\\mathit{n}}", "cb", 14, -42); F.pt(R, "R_{\\mathit{n}}", "rb", -8, -4)
    F.leader((Q[0]+.03,Q[1]+.05),(Q[0]+.09,Q[1]+.5)); F.lab((5.2, T(5.2)), "T_{n}", "lc", 10, 0); F.lab((P[0] + m * math.cos(-0.5), P[1] + m * math.sin(-0.5)), "C_{n}", "lt", 8, 2)
    F.lab((2.86, 0.62), "f(n)", "cc"); F.lab((0.93, 0.62), "g(n)", "cc", 6, 0)
    return F.render()



def u2a():                          # 지그재그 점 P_n
    F = M.Frame((-0.5, 4.3), (-0.5, 2.75), 100, 100, (40, 20, 30, 40)); F.axes()
    p = [(0.0, 0.0)]; L = 3.0; s = 1
    for _ in range(5):
        x, y = p[-1]; p.append((x + L * S3 / S3 * math.sqrt(.5), y + s * L * math.sqrt(.5))); L /= 3; s = -s
    lines(F, *p)
    ang(F, (0, 0), (3, 0), p[1], r"45^\circ", r=34, far=30)
    M.right_mark(F, p[1], p[0], p[2], 0.06)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(p[1], "P_{1}", "cb", 0, -8); F.pt(p[2], "P_{2}", "ct", 0, 10); F.pt(p[3], "P_{3}", "lb", 2, -6)
    dot(F, (3.3, 0), 3.4); F.pt((3.3, 0), "A", "ct", 0, 8)
    dims(F, (0, 0), p[1], "3", (2, 0), 0.2, extra=0)
    return F.render()


def u2b():                          # 원점 중심 원 C_n과 평행한 직선 l_n
    F = M.Frame((-3.5, 5.0), (-3.5, 5.5), 66, 66, (40, 20, 40, 30)); F.axes()
    r = 3.0
    for k in (1, 2, 3):
        arc(F, (0, 0), r, 0, 2 * PI)
        c = 5 * r; X = lambda y: (c - 3 * y) / 4
        y1 = (4.2, 4.2, 3.4)[k - 1]; y0 = -1.0
        F.seg((X(y1), y1), (X(y0), y0))
        F.lab((X(y1), y1), "l_{%d}" % k, "lb" if k == 1 else "rb", 0, -2)
        r *= 0.6
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((0, 3), "P_{1}", "lb", 12, -2); F.pt((0, 1.8), "P_{2}", "rt", -8, 4)
    dot(F, (0, 3), 3.4); dot(F, (0, 1.8), 3.4)
    for k, r in ((1, 3.4), (2, 2.18), (3, 1.42)):
        a = -2.35; F.lab((r * math.cos(a), r * math.sin(a)), "C_{%d}" % k, "cc")
    return F.render()


def u3a():                          # y=e^{2x^2}-1, y=t, y=9t
    t = 0.12; f = lambda x: math.exp(2 * x * x) - 1; g = lambda y: math.sqrt(math.log(1 + y) / 2)
    F = M.Frame((-0.14, 1.0), (-0.22, 1.95), 420, 190, (50, 20, 40, 40)); F.axes()
    graph(F, f, 0, 0.73)
    A, B = (g(t), t), (g(9 * t), 9 * t); C = (B[0], 0)
    for y, n in ((t, "y=t"), (9 * t, "y=9t")):
        F.seg((-0.08, y), (0.86, y)); F.lab((0.86, y), n, "lc", 6, 0)
    lines(F, A, B, C, A)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(A, "A", "rb", -4, -6); F.pt(B, "B", "rb", -6, -6); F.pt(C, "C", "ct", 0, 8)
    F.lab((0.73, f(0.73)), "y=e^{2x^2}-1", "cb", 0, -6)
    return F.render()


def u3b():                          # y=e^{x/3}, y=e^{x/3+2t}, x=k (답 k=3ln3이 보이지 않는 값)
    c = 0.62; k = 1.7; f = lambda x: math.exp(x / 3); g = lambda x: math.exp(x / 3 + c)
    F = M.Frame((-2.6, 5.4), (-0.8, 4.9), 66, 66, (40, 20, 60, 30)); F.axes()
    graph(F, f, -2.4, 4.2); graph(F, g, -2.4, 2.75)
    P, Q = (k, f(k)), (k, g(k)); R = (k + 3 * c, g(k))
    F.seg((k, -0.5), (k, 4.6)); F.seg((-0.4, Q[1]), (4.9, Q[1]))
    for p in (P, Q, R): dot(F, p, 3.6)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(P, "P", "lt", 8, 6); F.pt(Q, "Q", "rb", -8, -8); F.pt(R, "R", "lt", 6, 8)
    F.lab((k, -0.5), "x=k", "ct", 0, 4); F.lab((4.2, f(4.2)), r"y=e^{\frac{x}{3}}", "lc", 8, -8); F.lab((2.75, g(2.75)), r"y=e^{\frac{x}{3}+2t}", "lb", -30, -8)
    return F.render()


def u3c():                          # y=2ln(x+4)
    f = lambda x: 2 * math.log(x + 4); b = 1.6
    F = M.Frame((-4.2, 3.6), (-1.9, 4.6), 70, 70, (30, 20, 40, 30)); F.axes()
    graph(F, f, -3.62, 3.0)
    B = (b, f(b)); P = (b, 0); lines(F, B, P); M.right_mark(F, P, (0, 0), B, 0.25)
    dot(F, (-3, 0), 3.4); dot(F, B, 3.4)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((-3, 0), "A", "rb", -4, -6); F.lab((-3, 0), "-3", "lt", 2, 8); F.pt(B, "B", "rb", -4, -6); F.pt(P, "P", "ct", 0, 8)
    F.lab((3.0, f(3.0)), r"y=2\ln(x+4)", "lt", -30, 14)
    return F.render()


def u4a():                          # y=1-x^2 위의 점 P, H, A(0,1)
    x = 0.52; f = lambda x: 1 - x * x
    F = M.Frame((-0.25, 1.25), (-0.22, 1.25), 300, 300, (40, 20, 30, 40)); F.axes()
    graph(F, f, 0, 1)
    P, H, A = (x, f(x)), (0, f(x)), (0, 1)
    lines(F, A, P, H); lines(F, P, (0, 0)); M.right_mark(F, H, P, (0, 0), 0.035)
    ang(F, P, A, H, r"\theta_1", r=60, far=24); ang(F, P, H, (0, 0), r"\theta_2", r=42, far=26)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(P, "P", "lb", 8, -2); F.pt(H, "H", "rc", -8, 4); F.pt(A, "A", "rb", -8, 0)
    F.lab((0.86, f(0.86)), "y=1-x^2", "lb", 8, 0)
    return F.render()


def _fr(P, L=400):
    return frame(P, L=L, m=(50, 50, 50, 50))


def u4b():                          # AD=3, BD=4, DC=3, E: AD를 2:1로 내분
    A, B, C, D, E = (0, 3), (-4, 0), (3, 0), (0, 0), (0, 1)
    F = _fr([A, B, C, D]); lines(F, A, B, C, A); lines(F, A, D); lines(F, E, C); M.right_mark(F, D, A, C, 0.22)
    ang(F, B, C, A, r"\alpha", r=34, far=22); ang(F, C, E, B, r"\beta", r=78, far=36)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rt", -6, 0); F.pt(C, "C", "lt", 6, 0); F.pt(D, "D", "ct", 0, 8); F.pt(E, "E", "rc", -8, 0)
    dims(F, A, B, "5", (0, 0), 0.2); dims(F, A, C, r"3\sqrt{2}", (0, 0), 0.2)
    return F.render()


def u4c():                          # 반원, 각 ABP 삼등분
    th = 0.42; A, B = (-1, 0), (1, 0); P = (-1 + 2 * math.cos(th) ** 2, 2 * math.cos(th) * math.sin(th))
    phi = (PI / 2 - th) / 3; bp = 2 * math.sin(th); u = ((A[0] - P[0]), (A[1] - P[1])); n = math.hypot(*u); u = (u[0] / n, u[1] / n)
    R = (P[0] + u[0] * bp * math.tan(phi), P[1] + u[1] * bp * math.tan(phi)); Q = (P[0] + u[0] * bp * math.tan(2 * phi), P[1] + u[1] * bp * math.tan(2 * phi))
    F = _fr([(-1, 0), (1, 1)], 460); F.poly([B, R, Q], "#dcdcdc"); arc(F, (0, 0), 1, 0, PI)
    lines(F, B, A, P, B); lines(F, B, Q); lines(F, B, R); ang(F, A, B, P, r"\theta", r=46, far=22)
    F.pt(A, "A", "rt", -4, 4); F.pt(B, "B", "lt", 4, 4); F.pt(P, "P", "lb", 4, -6); F.pt(Q, "Q", "rb", -2, -8); F.pt(R, "R", "rb", -2, -8)
    return F.render()


def u4d():                          # 한 변의 길이가 1인 정사각형 6개
    F = _fr([(0, 0), (2, 3)], 330)
    for x in range(3): F.seg((x, 0), (x, 3))
    for y in range(4): F.seg((0, y), (2, y))
    A, B, C = (0, 0), (1, 3), (2, 1); lines(F, A, B); lines(F, A, C)
    ang(F, A, (2, 0), B, None, r=44); ang(F, A, (2, 0), C, None, r=92)
    F.lab((0.62 * math.cos(0.8), 0.62 * math.sin(0.8)), r"\alpha", "cc"); F.lab((1.02 * math.cos(0.215), 1.02 * math.sin(0.215)), r"\beta", "cc")
    F.pt(A, "A", "rt", -4, 2); F.pt(B, "B", "cb", 0, -6); F.pt(C, "C", "lc", 8, 0); F.pt((2, 0), "D", "lt", 4, 2)
    return F.render()


def u4e():                          # 원 x^2+y^2=36, 접선 PQ
    th = 0.62; r = 6; C = (r * math.sin(th), r * math.cos(th)); P, Q = (0, r / math.cos(th)), (r / math.sin(th), 0)
    F = M.Frame((-7.6, 13.2), (-7.4, 10.2), 24, 24, (40, 20, 30, 30)); F.axes(); arc(F, (0, 0), r, 0, 2 * PI)
    d = (Q[0] - P[0], Q[1] - P[1]); F.seg((P[0] - .22 * d[0], P[1] - .22 * d[1]), (Q[0] + .14 * d[0], Q[1] + .14 * d[1])); lines(F, (0, 0), C)
    ang(F, (0, 0), C, P, r"\theta", r=44, far=20); M.right_mark(F, C, (0, 0), Q, 0.7)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(P, "P", "lb", 8, -2); F.pt(Q, "Q", "rt", -4, 8); F.pt(C, "C", "lb", 6, -4)
    return F.render()


def u4f():                          # 각 B=90°, AB=6, BC=2, BD=5
    a = math.radians(47); A, B, C, D = (0, 6), (0, 0), (2, 0), (5 * math.cos(a), 5 * math.sin(a))
    F = _fr([A, B, C, D]); lines(F, A, B, C, D, A); lines(F, B, D); M.right_mark(F, B, A, C, 0.35)
    F.pt(A, "A", "rb", -4, 0); F.pt(B, "B", "rt", -4, 2); F.pt(C, "C", "lt", 4, 2); F.pt(D, "D", "lb", 6, 0)
    dims(F, A, B, "6", (3, 3), 0.2); dims(F, B, C, "2", (1, 3), 0.25); dims(F, B, D, "5", (4, 0), 0.2)
    return F.render()


def u4g():                          # 부채꼴 OAB에 내접하는 원 C
    t = math.radians(56); s = math.sin(t / 2); r = s / (1 + s); O = (0, 0); A, B = (1, 0), (math.cos(t), math.sin(t)); c = ((1 - r) * math.cos(t / 2), (1 - r) * math.sin(t / 2))
    F = _fr([O, A, B], 360); lines(F, B, O, A); arc(F, O, 1, 0, t); arc(F, c, r, 0, 2 * PI); dot(F, c, 3)
    ang(F, O, A, B, r"\theta", r=36, far=22)
    F.pt(O, "O", "rt", -4, 2); F.pt(A, "A", "lt", 4, 2); F.pt(B, "B", "cb", 0, -6); F.lab((c[0] - .1 * r, c[1] - .55 * r), "C", "cc")
    return F.render()


def u4h():                          # ∠ABC=∠BAC=θ, BC=6, ∠CAD=2θ
    t = math.radians(24); B, C = (0, 0), (6, 0); A = (6 + 6 * math.cos(2 * t), 6 * math.sin(2 * t)); D = (6 + 3 / math.cos(2 * t), 0)
    F = _fr([A, B, C, D], 470); lines(F, A, B, D, A); lines(F, A, C)
    ang(F, B, D, A, r"\theta", r=46, far=24); ang(F, A, B, C, r"\theta", r=52, far=22); ang(F, A, C, D, r"2\theta", r=36, far=26)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "ct", 0, 8); F.pt(D, "D", "lc", 8, 0); dims(F, B, C, "6", (6, 3), 0.18)
    return F.render()


def u5a():                          # y=f(x), y=x, f(β)=α, f(γ)=β
    f = lambda x: 0.28 * math.exp(0.62 * x); a = 1.05
    g = lambda y: math.log(y / 0.28) / 0.62
    b = g(a); c = g(b); al = f(a)
    F = M.Frame((-1.1, 5.1), (-0.8, 5.1), 78, 78, (40, 20, 40, 30)); F.axes()
    graph(F, f, -0.9, 4.62); F.seg((-0.6, -0.6), (4.7, 4.7))
    for x in (a, b, c):
        F.dashed((x, 0), (x, max(x, f(x)) if x != c else f(c))); F.dashed((0, f(x)), (x, f(x)))
    F.pt((0, 0), "O", "lt", 4, 8)
    for x, n in ((a, r"\alpha"), (b, r"\beta"), (c, r"\gamma")):
        F.lab((x, 0), n, "ct", 0, 8); F.lab((0, f(x)), "f(" + n + ")", "rc", -8, 8 if x == a else (-8 if x == b else 0))
    F.lab((4.7, 4.7), "y=x", "lc", 8, 4); F.lab((4.62, f(4.62)), "y=f(x)", "rc", -10, 0)
    return F.render()


def u7a():                          # 사분원, OP와 AB의 교점 Q
    t = 0.95; P = (math.cos(t), math.sin(t)); k = P[0] + P[1]; Q = (P[0] / k, P[1] / k)
    F = M.Frame((-0.2, 1.25), (-0.2, 1.25), 290, 290, (40, 20, 30, 40)); F.axes()
    arc(F, (0, 0), 1, 0, PI / 2); lines(F, (1, 0), (0, 1)); lines(F, (0, 0), P); dot(F, P, 3.4); dot(F, Q, 3.4)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((1, 0), "A", "lt", 2, 8); F.pt((0, 1), "B", "rc", -8, 0); F.pt(P, "P", "lb", 6, -4); F.pt(Q, "Q", "lc", 16, -6)
    return F.render()


def u7b():                          # 중심 A(2,0), 반지름 2인 원, PQ=1
    t = 0.52; d = (math.cos(t), math.sin(t)); q = 4 * d[0]; Q = (q * d[0], q * d[1]); P = ((q - 1) * d[0], (q - 1) * d[1])
    F = M.Frame((-0.7, 4.9), (-2.4, 2.7), 82, 82, (40, 20, 30, 30)); F.axes(); arc(F, (2, 0), 2, 0, 2 * PI)
    lines(F, (0, 0), Q); dot(F, P, 3.6); dot(F, Q, 3.6); dot(F, (2, 0), 3.6)
    ang(F, (0, 0), (2, 0), Q, r"\theta", r=46, far=22)
    F.pt((0, 0), "O", "rt", -8, 6); F.pt((2, 0), "A", "ct", 0, 8); F.pt(P, "P", "rb", -4, -6); F.pt(Q, "Q", "lb", 8, -2); F.lab(((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2), "1", "lt", 6, 4)
    return F.render()


def u7c():                          # y=ln 2x, y=2
    f = lambda x: math.log(2 * x); a = 1.05
    F = M.Frame((-0.6, 4.8), (-0.9, 2.9), 92, 92, (40, 20, 30, 30)); A, B = (a, f(a)), (a, 2); F.poly([(0, 0), A, B], "#dcdcdc"); F.axes()
    graph(F, f, 0.22, 4.5); F.seg((-0.4, 2), (4.5, 2)); lines(F, (0, 0), A, B, (0, 0)); F.seg((a, -0.5), (a, 2.6))
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(A, "A", "lt", 8, 2); F.pt(B, "B", "lb", 8, -4); F.lab((4.5, 2), "y=2", "lc", 8, 6); F.lab((4.5, f(4.5)), r"y=\ln 2x", "lb", 6, 0)
    return F.render()


def u9a():                          # 반지름 4인 원, ∠PAB=θ, Q(0,4cosθ), R=Q에서 BP에 내린 수선의 발 (모눈 단위 = 반지름)
    th = 1.02; q = math.cos(th); A, B = (1, 0), (0, -1); a = -PI / 2 - 2 * th; P = (math.cos(a), math.sin(a)); Q = (0, q)
    d = (P[0] - B[0], P[1] - B[1]); n = d[0] ** 2 + d[1] ** 2; k = ((Q[0] - B[0]) * d[0] + (Q[1] - B[1]) * d[1]) / n; R = (B[0] + k * d[0], B[1] + k * d[1])
    F = M.Frame((-1.45, 1.55), (-1.4, 1.45), 200, 200, (30, 20, 30, 30)); F.axes(); arc(F, (0, 0), 1, 0, 2 * PI)
    lines(F, A, B, P, A); lines(F, Q, R); M.right_mark(F, R, Q, B, 0.09)
    for x in (A, B, P, Q, R): dot(F, x, 3.2)
    ang(F, A, P, B, r"\theta", r=32, far=20); F.pt((0, 0), "O", "lt", 6, 6)
    F.pt(A, "A", "lb", 6, -4); F.pt(B, "B", "rt", -6, 6); F.pt(P, "P", "rb", -6, -4); F.pt(Q, "Q", "lb", 8, -2); F.pt(R, "R", "rc", -8, -10)
    return F.render()


def u10a():                         # x절편 0, 4, 9 — A, B
    f = lambda x: 0.115 * x * (x - 4) * (x - 9) * (1 if x < 4 else .62)
    F = M.Frame((-1.4, 11.2), (-3.0, 4.2), 52, 52, (40, 20, 30, 30))
    F.poly([(i * .05, f(i * .05)) for i in range(81)], "#dcdcdc"); F.poly([(4 + i * .05, f(4 + i * .05)) for i in range(101)], "#dcdcdc"); F.axes()
    graph(F, f, -0.45, 10.0)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((4, 0), "4", "rt", -4, 8); F.pt((9, 0), "9", "lt", 8, 8); F.lab((1.7, 1.1), "A", "cc"); F.lab((6.8, -0.9), "B", "cc"); F.lab((10.0, f(10.0)), "y=f(x)", "rc", -12, 0)
    return F.render()


def u10b():                         # y=2 sin(πx/4), y=k
    f = lambda x: 2 * math.sin(PI * x / 4); k = 4 / PI; a = 4 / PI * math.asin(k / 2)
    F = M.Frame((-0.9, 5.4), (-0.8, 2.9), 90, 90, (40, 20, 30, 30))
    F.poly([(0, 0)] + [(a * i / 40, f(a * i / 40)) for i in range(41)] + [(0, k)], "#dcdcdc"); F.poly([(a + (4 - 2 * a) * i / 60, f(a + (4 - 2 * a) * i / 60)) for i in range(61)], "#dcdcdc"); F.axes()
    graph(F, f, 0, 4); F.seg((-0.35, k), (4.7, k)); F.lab((4.7, k), "y=k", "lc", 8, 0)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt((4, 0), "4", "ct", 0, 8); F.lab((0.27, 0.93), "S_1", "cc"); F.lab((2, 1.6), "S_2", "cc"); F.lab((2.75, 1.95), r"y=2\sin\frac{\pi}{4}x", "lb", 4, 0)
    return F.render()


def u10c():                         # 지름 6인 반원을 n등분
    n = 9; P = lambda k: (-3 * math.cos(k * PI / n), 3 * math.sin(k * PI / n))
    F = M.Frame((-3.6, 3.9), (-0.9, 3.6), 78, 78, (40, 20, 40, 40)); F.poly([(-3, 0), P(6), (3, 0)], "#dcdcdc")
    arc(F, (0, 0), 3, 0, PI); lines(F, (-3, 0), P(6), (3, 0), (-3, 0))
    for k in (1, 2, 6, 8): dot(F, P(k), 3.6)
    F.pt((-3, 0), "A", "rt", -4, 4); F.pt((3, 0), "B", "lt", 4, 4); F.lab(P(1), r"\mathrm{P}_1", "rc", -8, 0); F.lab(P(2), r"\mathrm{P}_2", "rb", -6, -2); F.lab(P(6), r"\mathrm{P}_k", "lb", 2, -6); F.lab(P(8), r"\mathrm{P}_{n-1}", "lc", 8, 0)
    F.lab((-1.45, 3.05), r"\cdots", "cc"); F.lab((2.72, 2.1), r"\cdots", "cc"); dims(F, (-3, 0), (3, 0), "6", (0, 1), 0.14)
    return F.render()


def u10d():                         # y=e^{2x} 위의 점 A_k 에서의 접선과 수직인 직선(축척은 개형)
    f = lambda x: math.exp(0.9 * x); a = 0.55; m = 0.9 * f(a); p = a + f(a) * m
    F = M.Frame((-1.7, p + 0.95), (-1.0, 3.9), 88, 88, (40, 20, 30, 30)); F.axes(); A = (a, f(a))
    graph(F, f, -1.4, 1.35); F.seg((-0.95, f(a) + m * (-0.95 - a)), (1.35, f(a) + m * (1.35 - a))); F.seg((-0.6, f(a) + (0.6 + a) / m), (p + 0.45, -0.45 / m)); F.dashed((a, 0), A); dot(F, A, 3.6); M.right_mark(F, A, (1.35, f(a) + m * (1.35 - a)), (p, 0), 0.14)
    F.pt((0, 0), "O", "rt", -6, 6); F.lab(A, r"\mathrm{A}_k", "lc", 26, 2); F.lab((p, 0), r"\mathrm{P}_k", "rt", -6, 8); F.lab((a, 0), r"\frac{k}{n}", "ct", 0, 8); F.lab((1.35, f(1.35)), "y=e^{2x}", "lc", 8, -2); F.lab((1.35, f(a) + m * (1.35 - a)), "l_k", "lc", 8, 0)
    return F.render()


FIG = {k: v for k, v in list(globals().items()) if k[0] == "u" and k[1:2].isdigit() and callable(v)}
SCALE = {"u2b": 1.3, "u1b": 1.15, "u4e": 1.1}
_init = M.Frame.__init__


def _wide(self, xr, yr, sx, sy, m):
    _init(self, xr, yr, sx, sy, tuple(v + 170 for v in m))     # 글자가 잘리지 않게 넉넉히 두고 뒤에 흰 가장자리를 잘라 냄


def shoot(n, side):
    from PIL import Image, ImageChops
    f = "mi2w_%s.png" % n; r = 1.0
    for _ in range(3):
        M.LONG_SIDE = int(side * r); w = M.fit_shoot(f, D.bold(FIG[n]), None, HERE, fix=False)
        im = Image.open(os.path.join(HERE, f)).convert("RGB"); b = ImageChops.difference(im, Image.new("RGB", im.size, "white")).getbbox()
        p = 6; b = (max(0, b[0] - p), max(0, b[1] - p), min(im.width, b[2] + p), min(im.height, b[3] + p)); k = w / im.width
        got = max(b[2] - b[0], b[3] - b[1]) * k
        if abs(got / side - 1) < 0.02: break
        r *= side / got
    im.crop(b).save(os.path.join(HERE, f), optimize=True)
    return int((b[2] - b[0]) * k)


if __name__ == "__main__":
    import io, contextlib
    M.Frame.__init__ = _wide
    M.AX_PAST = 22 + D.AX_MORE; BASE = int(M.LONG_SIDE * 1.2)
    wf = os.path.join(HERE, "mi2w_widths.json"); W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIG:
        with contextlib.redirect_stdout(io.StringIO()): W[n] = shoot(n, int(BASE * SCALE.get(n, 1)))
        print(n, W[n])
    import fcntl                                   # 여러 개를 나눠 그려도 폭 표가 섞이지 않게
    with open(wf + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX); X = json.load(open(wf)) if os.path.exists(wf) else {}
        X.update({n: W[n] for n in sys.argv[1:] or FIG}); json.dump(X, open(wf, "w"), indent=1, sort_keys=True)
