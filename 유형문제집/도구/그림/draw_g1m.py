# -*- coding: utf-8 -*-
"""방학특강 '고1 모의고사' 문제 그림 (2026-12-28). python 도구/그림/draw_g1m.py [이름 …] → 도구/그림/g1m_*.png, 폭은 g1m_widths.json"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules")); sys.path.insert(0, HERE)
os.environ.setdefault("KATEX_DIR", os.path.join(HERE, "../npmk/node_modules/katex/dist")); os.environ.setdefault("CHROME", "/opt/pw-browsers/chromium")
import mathfig as M
from mathfig import Frame, dim_arc, dot
from extras import bold, O, R_END, POINT_ARROW
from draw_alg7 import lines, circle


def q01():      # 직각삼각형 안의 정사각형: BC=√10, xy=4, 정사각형 한 변 2√10/7
    c = math.sqrt(10); A = (8 / c, 4 / c); s = 2 * c / 7
    B, C, P, Q, R, S = (0, 0), (c, 0), (2 * s, s), (2 * s, 0), (3 * s, 0), (3 * s, s)
    F = Frame((0, c), (0, A[1]), 150, 150, (44, 48, 60, 52))
    lines(F, A, B, C, A); lines(F, Q, P, S, R); M.right_mark(F, A, B, C, .1)
    F.pt(A, "A", "cb", 4, -8); F.pt(B, "B", "rc", -8, 2); F.pt(C, "C", "lc", 8, 2)
    F.pt(P, "P", "rb", 0, -7); F.pt(S, "S", "lb", 9, 6); F.pt(Q, "Q", "ct", 0, 8); F.pt(R, "R", "ct", 0, 8)
    dim_arc(F, B, A, "x", -1, 62); dim_arc(F, A, C, "y", -1, 58)
    return F.render()


def rk(F, v, p, q, r=13):      # 직각 표시(화면 px 크기로 같게)
    (vx, vy), P, Q = F.P(*v), F.P(*p), F.P(*q)
    u = [((a - vx) / math.hypot(a - vx, b - vy) * r, (b - vy) / math.hypot(a - vx, b - vy) * r) for a, b in (P, Q)]
    F.svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (
        vx + u[0][0], vy + u[0][1], vx + u[0][0] + u[1][0], vy + u[0][1] + u[1][1], vx + u[1][0], vy + u[1][1]))


def ln(F, m, n, x0, x1): F.seg((x0, m * x0 + n), (x1, m * x1 + n))      # 직선 y=mx+n
def ds(F, *p): [F.dashed(a, b) for a, b in zip(p, p[1:])]
def nm(F, /, **k): [F.pt(p, n.replace("_", ""), a, dx, dy) for n, (p, a, dx, dy) in k.items()]


def q21():      # 두 정사각형, √2k=(1+√3)/2
    e = (1 + math.sqrt(3)) / 2; A, B, C, D = (-1, 1), (1, 1), (1, -1), (-1, -1); E, G_, H, Fp = (-e, 0), (e, 0), (0, -e), (0, e)
    F = Frame((-e, e), (-e, e), 150, 150, (36, 32, 36, 44)); lines(F, A, B, C, D, A); lines(F, E, Fp, G_, H, E); ds(F, E, G_); ds(F, Fp, H)
    nm(F, A=(A, "rb", -4, -4), B=(B, "lb", 4, -4), C=(C, "lt", 4, 4), D=(D, "rt", -4, 4), E=(E, "rc", -8, 0), F=(Fp, "cb", 0, -7), G=(G_, "lc", 8, 0), H=(H, "ct", 0, 8),
       O=((0, 0), "lt", 7, 7), J=((-1, e - 1), "rb", -8, -8), I=((-1, 1 - e), "rt", -8, 8), K=((1 - e, 1), "rb", -8, -8))
    return F.render()


def q27():      # 부채꼴과 BC를 지름으로 하는 원
    t = math.radians(40); B, C, O_, A = (0, 1), (math.sin(t), math.cos(t)), (0, 0), (1, 0); m = (C[0] / 2, (1 + C[1]) / 2); r = math.sin(t / 2); P = (m[0], m[1] + r)
    F = Frame((m[0] - r, 1), (0, P[1]), 300, 300, (34, 30, 30, 46)); F.poly([O_, A, P], M.GREEN); lines(F, B, O_, A, P, O_); lines(F, B, C); lines(F, P, (m[0], 0)); circle(F, m, r)
    F.polyline([(math.sin(i * math.pi / 180), math.cos(i * math.pi / 180)) for i in range(91)]); rk(F, O_, A, B)
    nm(F, O=(O_, "rt", -3, 7), A=(A, "lt", 0, 7), B=(B, "rb", -8, -4), C=(C, "lb", 8, -2), P=(P, "cb", 0, -7)); return F.render()


def q28(k=1.35, c=4):
    f = lambda x: k * (x + c); P, Q, R = (-k, f(-k)), (-2, 0), (0, 1); top = f(.5) + .3
    F = Frame((-c - .9, 1.9), (-1.2, top), 60, 60, (14, 12, 92, 14)); F.poly([P, Q, (0, 0), R], M.GREEN); F.axes(); ln(F, k, f(0), -c - .75, .5); lines(F, Q, P, R)
    O(F); nm(F, P=(P, "rb", -7, -5), Q=(Q, "ct", 0, 8), R=(R, "lb", 9, 2)); F.lab((.5, f(.5)), "y=k(x+%d)" % c, "lc", 8, 6); return F.render()


def q30():      # a=2: A(-1.5, 4.5), B(2, 8)
    A, B, C, H = (-1.5, 4.5), (2, 8), (2, 4.5), (2, 0); F = Frame((-2.9, 4.1), (-1, 10.4), 62, 38, (14, 12, 24, 14)); F.axes(); F.curve(lambda x: 2 * x * x, -2.2, 2.2); ln(F, 1, 6, -2.8, 3.6)
    ds(F, A, C); ds(F, B, H); rk(F, C, B, A); rk(F, H, B, (0, 0)); O(F)
    nm(F, A=(A, "rb", -9, -4), B=(B, "rb", -14, -6), C=(C, "lc", 9, 0), H=(H, "ct", 0, 8)); F.lab((-2.2, 9.68), "y=ax^2", "lc", 10, -2); F.lab((3.6, 9.6), "y=x+6", "rb", 0, -8); return F.render()


def q31(a=2.75):
    f, g = lambda x: a * x * x, lambda x: -a * (x - a) ** 2 + a * a; A, B, C, D = (-2, 4 * a), (2, 4 * a), (a - 1, a * a - a), (a, a * a)
    F = Frame((-3.1, 6.2), (-1.4, 13.6), 58, 34, (14, 12, 54, 48)); F.poly([A, C, D, B], M.GREEN); F.axes(); F.curve(f, -2.13, 2.13); F.curve(g, .98, 4.52); ln(F, a, 0, -.4, 4.55); ln(F, 0, 4 * a, -2.9, 5)
    lines(F, A, C, D, B); O(F, "lt", 10, 5); nm(F, A=(A, "rb", -8, -5), B=(B, "lb", 10, -5), C=(C, "lt", 8, 4), D=(D, "ct", 4, 14))
    F.lab((2.13, 12.5), "y=f(x)", "cb", -6, -5); F.lab((4.55, 12.5), "y=ax", "lb", 8, 6); F.lab((5, 4 * a), "y=4a", "lc", 7, 0); F.lab((4.5, -.9), "y=g(x)", "ct", 14, 8); return F.render()


def q45(k=1.6):
    f = lambda x: -x * x + 2 * k * x + k * k + 4; h = f(0); r = math.sqrt(2 * k * k + 4)
    F = Frame((-2.2, 6.4), (-2, 10.6), 52, 36, (14, 12, 24, 8)); F.axes(); F.curve(f, k - r - .25, k + r + .25); ln(F, 0, h, -2, 5.6); lines(F, (2 * k, h), (2 * k, 0)); rk(F, (2 * k, 0), (2 * k, h), (0, 0)); O(F)
    nm(F, A=((0, h), "rb", -12, -6), B=((2 * k, h), "lb", 11, -6), C=((2 * k, 0), "ct", 0, 8)); F.lab((k + 1.3, f(k + 1.3)), "y=f(x)", "lc", 14, -8); return F.render()


def q49():      # 둥근 의자·사각 의자 3개씩
    F = Frame((0, 6), (0, 1.05), 100, 100, (6, 0, 6, 6)); S = F.svg
    leg = lambda x, y0, y1: ['<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fff" stroke="#000" stroke-width="1.4"/>' % (F.P(x, 0)[0] - 3, F.P(0, y0)[1], 6, F.P(0, y1)[1] - F.P(0, y0)[1])]
    poly_ = lambda P, c: ['<polygon points="%s" fill="%s" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % F.P(*p) for p in P), c)]
    for i in range(6):
        x = i + .5
        if i % 2 == 0:
            for d, y in ((-.2, .2), (.2, .2), (-.32, .04), (.32, .04)): S += leg(x + d, .55, y)
            (cx, y1), (_, y2) = F.P(x, .78), F.P(x, .62); rx, ry = .42 * F.sx, .13 * F.sy
            S.append('<path d="M%.1f,%.1f V%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f V%.1f Z" fill="%s" stroke="#000" stroke-width="1.6"/>' % (cx - rx, y1, y2, rx, ry, cx + rx, y2, y1, M.GREEN))
            S.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (cx, y1, rx, ry))
        else:
            for d, y, z in ((-.16, .2, .6), (.36, .2, .74), (-.36, .04, .55), (.16, .04, .55)): S += leg(x + d, z, y)
            a, b, c, d = (x - .42, .68), (x + .22, .68), (x + .42, .9), (x - .22, .9); lo = lambda p: (p[0], p[1] - .15)
            S += poly_([a, b, lo(b), lo(a)], M.GREEN) + poly_([b, c, lo(c), lo(b)], "#c3e6b5") + poly_([a, b, c, d], "#fff")
    return F.render()


def q51():
    F = Frame((0, 3), (0, 1.9), 150, 150, (6, 0, 6, 6)); lines(F, (0, 0), (3, 0), (3, 1), (0, 1), (0, 0)); lines(F, (1, 0), (1, 1)); lines(F, (2, 0), (2, 1)); lines(F, (1, 1), (1.5, 1 + math.sqrt(3) / 2), (2, 1)); return F.render()


def q52(n=4, m=3):      # A에서 BC로 n개, BC와 평행한 선분 m개
    A, B, C = (2.1, 2.5), (0, 0), (3.1, 0); at = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); F = Frame((0, 3.1), (0, 2.5), 140, 140, (36, 32, 36, 12)); lines(F, A, B, C, A)
    for i in range(1, n + 1): lines(F, A, at(B, C, i / (n + 1)))
    for i in range(1, m + 1): lines(F, at(A, B, i / (m + 1)), at(A, C, i / (m + 1)))
    nm(F, A=(A, "cb", 0, -7), B=(B, "rc", -8, 0), C=(C, "lc", 8, 0)); return F.render()


def q53():
    F = Frame((0, 3), (0, 2), 120, 120, (6, 0, 6, 6)); lines(F, (0, 0), (3, 0), (3, 2), (0, 2), (0, 0)); lines(F, (0, 1), (3, 1)); lines(F, (1, 0), (1, 2)); lines(F, (2, 0), (2, 2))
    for i in range(6): F.lab((i % 3 + .5, 1.5 - i // 3), str(i + 1), "cc")
    return F.render()


def q66():
    A, B, C, D, P, Q = (0, 4), (0, 0), (8, 0), (3, 4), (2, 4), (1.6, 3.2); F = Frame((0, 8), (0, 4), 66, 66, (34, 34, 36, 44)); F.poly([A, Q, D], M.GREEN); lines(F, A, B, C, D, A); lines(F, A, C); lines(F, B, P); lines(F, Q, D)
    rk(F, A, B, D); rk(F, B, A, C); rk(F, Q, A, B); nm(F, A=(A, "rb", -4, -4), B=(B, "rt", -4, 4), C=(C, "lt", 2, 6), D=(D, "lb", 2, -6), P=(P, "cb", 0, -7), Q=(Q, "lt", 8, 10)); return F.render()


def q68(k=4):
    d = math.sqrt(25 + 4 * k); p, q = (5 - d) / 2, (5 + d) / 2; f = lambda x: x * x - 2 * x; F = Frame((-4.4, 9.4), (-3.5, 29), 36, 13, (14, 12, 60, 12)); F.axes(); F.curve(f, 1 - math.sqrt(28), 1 + math.sqrt(28)); ln(F, 3, k, -2.6, 7.6); O(F)
    nm(F, P=((p, 3 * p + k), "rb", -10, -4), Q=((q, 3 * q + k), "lt", 10, 6)); F.lab((7.6, 26.8), "y=3x+k", "lt", -14, 18); F.lab((4.3, f(4.3)), "y=x^2-2x", "lc", 14, 4); return F.render()


def q68b(k=5):      # 버전 2: y=x²-3x, y=x+k (k=5, P(-1, 4), Q(5, 10))
    d = math.sqrt(16 + 4 * k); p, q = (4 - d) / 2, (4 + d) / 2; f = lambda x: x * x - 3 * x; F = Frame((-4.1, 8), (-3.6, 16), 41, 21.5, (14, 12, 96, 12)); F.axes(); F.curve(f, 1.5 - math.sqrt(16.5), 1.5 + math.sqrt(16.5)); ln(F, 1, k, -3.6, 6.9); O(F, "rt", -8, 8)
    nm(F, P=((p, p + k), "rb", -10, -4), Q=((q, q + k), "lt", 10, 6)); F.lab((6.9, 6.9 + k), "y=x+k", "lc", 8, 0); F.lab((4.1, f(4.1)), "y=x^2-3x", "lc", 14, 4); return F.render()


def q69():      # a=1/2, m=√3
    s, r7 = math.sqrt(3), math.sqrt(7); f = lambda x: x * x / 2; A, B, P = [(x, f(x)) for x in (s - r7, s + r7, -2 * s)]; R = math.sqrt(28)
    F = Frame((-5.4, 8.2), (-1.4, 12.2), 42, 42, (14, 14, 30, 12)); F.axes(); F.curve(f, -4.72, 4.75); ln(F, s, 2, -1.85, 5.35); circle(F, (s, 5), R); lines(F, O_ := (0, 0), A, P, B, O_); O(F, "lt", 4, 7)
    nm(F, A=(A, "rc", -36, -4), B=(B, "lc", 12, 2), P=(P, "rc", -9, 0)); F.lab((-4.72, 11.1), "y=f(x)", "cb", -2, -5); F.lab((5.35, 11.27), "y=g(x)", "cb", 10, -5); F.lab((s + R * math.cos(.45), 5 + R * math.sin(.45)), "C", "lb", 6, -4); return F.render()


def q70():
    A, B, C = (0, 6), (18, 0), (11, 9); P, Q = (2.75, 6.75), (16.25, 2.25); G_ = (10, 6); F = Frame((-2, 22), (-2, 12), 24, 24, (14, 12, 14, 14)); F.axes(); lines(F, A, C, B); lines(F, P, Q); lines(F, C, G_); dot(F, G_, R_END); O(F)
    nm(F, A=(A, "rc", -8, 0), B=(B, "ct", 0, 8), C=(C, "cb", 0, -7), P=(P, "cb", 0, -8), Q=(Q, "lb", 9, 0), G=(G_, "rc", -9, 0)); return F.render()


def q71():
    s = math.sqrt(3); A, B, C, D, E = (3, s), (0, 0), (2, 0), (1, 0), (1.5, s / 2); P = (5 / 3, s / 3); e = s / (1 + 2 * math.sqrt(7)); R = (1.5 + e * s / 2, s / 2 + e / 2); Q = (2 - 2 / (2 + math.sqrt(7)), 0)
    F = Frame((0, 3), (0, s), 180, 180, (34, 26, 34, 48)); lines(F, A, B, C, A); lines(F, A, D); lines(F, C, E); lines(F, R, Q)
    nm(F, A=(A, "lb", 4, -2), B=(B, "rc", -8, 0), C=(C, "lt", 6, 6), D=(D, "ct", 0, 8), E=(E, "rb", -4, -6), R=(R, "rb", 0, -8), P=(P, "lt", 10, 2), Q=(Q, "ct", 0, 8)); return F.render()


def q72():
    A, B, G_ = (8, 4), (7, 11), (5, 5); F = Frame((-1.5, 10.6), (-1.5, 13), 36, 36, (14, 12, 14, 14)); F.axes(); lines(F, (0, 0), A, B, (0, 0)); dot(F, G_, R_END); O(F); nm(F, A=(A, "lc", 8, 0), B=(B, "cb", 0, -7), G=(G_, "cb", 0, -9)); return F.render()


def q75():
    F = Frame((-2, 8.4), (-2, 10.6), 48, 48, (14, 12, 20, 14)); F.axes(); circle(F, (4, 2), 2); ln(F, 4 / 3, 0, -1.4, 6.6); ln(F, -2, 8, -.9, 4.9); O(F, "lt", 12, 6)
    nm(F, P=((4, 0), "rt", -8, 7), Q=((2.4, 3.2), "rb", -8, -4), R=((0, 8), "rc", -10, 6)); F.lab((6.6, 8.8), "y=mx", "cb", 0, -7); return F.render()


def q77():
    r = math.sqrt(10); F = Frame((-5.6, 5), (-4.6, 6.6), 50, 50, (14, 12, 14, 8)); F.axes(); circle(F, (0, 0), r); ln(F, 2, 5, -4.7, .6); ln(F, -3, 0, -2.05, 1.45); ln(F, 0, -3, -5.4, 4.6); O(F)
    nm(F, A=((-1, 3), "rb", -11, -4), B=((-3, -1), "rb", -10, -2), C=((1, -3), "lt", 10, 7), D=((-4, -3), "lt", 8, 7)); F.lab((.6, 6.2), "l", "lc", 8, 2); return F.render()


def q78():
    h = math.sqrt(5); S = (1 + 4 / h, 8 / h); F = Frame((-1.9, 4.2), (-1, 5.6), 70, 70, (14, 12, 14, 14)); F.axes(); circle(F, (1, h), h); ln(F, 2, -2, .62, 3.65); O(F)
    nm(F, P=((1, 0), "lt", 9, 7), Q=((0, h - 2), "lb", 9, -6), R=((0, h + 2), "rb", -8, -5), S=(S, "lc", 10, 2)); return F.render()


def q79(c=(2, 1.6), r=1):
    A, B = (1, -1), (4, 3); F = Frame((-1, 5.4), (-1.9, max(4.2, c[1] + r + .5)), 62, 62, (14, 12, 14, 8)); F.axes(); circle(F, c, r); lines(F, A, B); dot(F, c, R_END); ds(F, (0, 3), B, (4, 0)); ds(F, (0, -1), A, (1, 0)); O(F)
    nm(F, A=(A, "lt", 6, 5), B=(B, "lb", 6, -4), P=(c, "lb", 7, -4)); F.lab((1, 0), "1", "cb", 0, -8); F.lab((4, 0), "4", "ct", 0, 8); F.lab((0, 3), "3", "rc", -8, 0); F.lab((0, -1), "-1", "rc", -8, 0); return F.render()


def q80():
    F = Frame((-6.6, 6.8), (-6, 8.8), 38, 38, (14, 12, 14, 8)); F.axes(); circle(F, (0, 0), 5); ln(F, .75, 6.25, -6.2, 2.6); P = (-3, 4); ds(F, P, (0, 0)); rk(F, P, (0, 0), (1, 7)); O(F, "lt", 8, 7)
    nm(F, P=(P, "rb", -6, -7)); F.lab((2.6, 8.2), "y=f(x)", "lt", 0, 12); return F.render()


def q81():
    A, B, C, D = (2, 3), (-3, 1), (-2, 0), (2.25, 2.25); F = Frame((-3.9, 4.3), (-2.3, 4), 62, 62, (14, 12, 14, 8)); F.axes(); ln(F, 1, 0, -2.1, 3.2); lines(F, A, D, C, B); O(F, "lt", 10, 7)
    nm(F, A=(A, "cb", 0, -7), B=(B, "cb", -4, -7), C=(C, "ct", 0, 8), D=(D, "lt", 7, 6)); F.lab((3.2, 3.2), "y=x", "cb", 6, -7); return F.render()


def q82(r=2):
    c, s = .5, math.sqrt(3) / 2; A, P, Q, B = (8 + r * c, 2 + r * s), (5.5, 0), (-1.5, -1.5), (3 + r * c, -4 - r * s); F = Frame((-4.4, 12.4), (-7.2, 6.8), 34, 34, (14, 12, 14, 8)); F.axes(); circle(F, (8, 2), r); circle(F, (3, -4), r); ln(F, 1, 0, -4.2, 6); lines(F, A, P, Q, B); O(F, "lt", 10, 7)
    nm(F, A=(A, "lb", 4, -6), B=(B, "lt", 2, 8), P=(P, "ct", 0, 8), Q=(Q, "rb", -9, -4)); F.lab((8 + r, 2), "C_1", "lc", 8, 0); F.lab((3 + r, -4), "C_2", "lc", 8, 0); F.lab((6, 6), "y=x", "lc", 8, 0); return F.render()


def q84():
    A, B, C, D, E = (4, 2), (0, 4), (2, 4), (8 / 3, 8 / 3), (1.6, 3.2); F = Frame((-1.2, 5.8), (-1.4, 6.4), 66, 66, (14, 12, 14, 8)); F.axes(); ln(F, 1, 0, -1, 4.6); ln(F, 2, 0, -.6, 2.7); lines(F, (0, 0), A, B, (0, 0)); ds(F, A, C); rk(F, (3, 3), C, (4, 4)); O(F, "lt", 10, 7)
    nm(F, A=(A, "lc", 8, 2), B=(B, "rc", -8, 0), C=(C, "rb", -10, -3), D=(D, "ct", 0, 12), E=(E, "rt", -9, 5)); F.lab((2.7, 5.4), "y=2x", "cb", 6, -7); F.lab((4.6, 4.6), "y=x", "cb", 4, -7); return F.render()


def q85():
    F = Frame((-.8, 3.6), (-.7, 4.9), 88, 88, (14, 12, 14, 8)); F.axes(); A, B, C, P, Q = (0, 1), (0, 2), (0, 4), (.8, .8), (1.7, 1.7); ln(F, 1, 0, -.5, 3.1); lines(F, A, P, B, Q, C); O(F, "lt", 12, 6)
    nm(F, A=(A, "rc", -8, 0), B=(B, "rc", -8, 0), C=(C, "rc", -8, 0), P=(P, "lt", 7, 5), Q=(Q, "lt", 7, 5)); F.lab((3.1, 3.1), "y=x", "cb", 0, -8); return F.render()


def q86(a=12):      # 한 변 12: O'(6,12), P(0,7.5), Q(12,1.5), F'(9,8)
    O1, P, Q, Fp, F1, A1 = (6, 12), (0, 7.5), (12, 1.5), (5, 0), (9, 8), (13.2, 2.4); A, B, C, D, E = (12, 0), (12, 12), (0, 12), (0, 8), (12, 8)
    F = Frame((-2, 15.4), (-2.6, 14.6), 34, 34, (14, 12, 14, 8)); F.axes(); lines(F, C, B, (12, 4)); ds(F, (12, 4), A); lines(F, F1, E); ds(F, D, F1); lines(F, P, O1, A1, Q); ln(F, -.5, 7.5, -1.6, 14); dot(F, Fp, R_END); dot(F, F1, R_END); O(F)
    nm(F, A=(A, "ct", 0, 8), B=(B, "lb", 4, -2), C=(C, "rc", -8, 0), D=(D, "rb", -8, 1), E=(E, "lc", 8, 0), P=(P, "rt", -8, 6), Q=(Q, "rt", -6, 10), F=(Fp, "ct", 4, 8)); F.lab(O1, r"\mathrm{O}'", "cb", 0, -7); F.lab(F1, r"\mathrm{F}'", "lb", 6, -5)
    M.dim_arc(F, (0, 0), Fp, str(a * 5 // 12), 1, 26); (x0, y0), (x1, y1) = F.P(4.6, 3.2), F.P(5.6, 5.9)
    if not any('id="ap"' in e for e in F.svg): F.svg.append("<defs>%s</defs>" % POINT_ARROW)
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.8" marker-end="url(#ap)"/>' % (x0, y0, x1 + 14, y0 - 12, x1, y1)); return F.render()


def q87():
    A, B, C, D, E, Fp = (3, 3), (0, 0), (4, 0), (1.45, 1.45), (2.2, 0), (3.45, 1.65); F = Frame((0, 4), (0, 3), 120, 120, (34, 30, 36, 46)); lines(F, A, B, C, A); lines(F, D, E, Fp, D)
    nm(F, A=(A, "cb", 0, -7), B=(B, "rc", -8, 2), C=(C, "lc", 8, 2), D=(D, "rb", -7, -4), E=(E, "ct", 0, 8), F=(Fp, "lb", 8, 0)); return F.render()


def q88():
    A, B, P, Q, R = (-4, 4), (5, 3), (-2.3, 0), (2, 0), (-.9, 1); F = Frame((-5, 6.4), (-1.1, 5.1), 48, 48, (14, 12, 34, 8)); F.axes(); ln(F, 0, 1, -4.8, 5.4); lines(F, A, P, R, Q, B); O(F)
    nm(F, A=(A, "cb", 0, -7), B=(B, "cb", 0, -7), P=(P, "ct", 0, 8), Q=(Q, "ct", 0, 8), R=(R, "cb", 0, -8)); F.lab((5.4, 1), "y=1", "lc", 7, 0); return F.render()


def q109():
    F = Frame((-.35, 2.7), (-.35, 2.6), 150, 130, (14, 12, 14, 8)); F.axes(); F.polyline([(0, 0), (1, 2), (2, 1)]); ds(F, (0, 2), (1, 2), (1, 0)); ds(F, (0, 1), (2, 1), (2, 0)); O(F)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "ct", 0, 8); F.lab((0, 1), "1", "rc", -8, 0); F.lab((0, 2), "2", "rc", -8, 0); F.lab((1.45, 1.55), "y=f(x)", "lb", 7, -4); return F.render()


def q117(c=6, k=32 / 9):
    d = math.sqrt(c * c / 4 - k); P, Q = (c / 2 + d, c / 2 - d), (c / 2 - d, c / 2 + d); s = 7 / c
    F = Frame((-1.2, c + 2.9), (-1.3, c + 2.3), 48 * s, 48 * s, (14, 12, 14, 8)); F.poly([(0, 0), P, Q], M.GREEN); F.axes(); F.curve(lambda x: k / x, k / (c + 1.6), c + 2.3); ln(F, -1, c, -1, c + 1); lines(F, P, (0, 0), Q); O(F)
    nm(F, P=(P, "lb", 7, -5), Q=(Q, "lb", 9, -4)); F.lab((k / (c + 1.6), c + 1.6), r"y=\dfrac{k}{x}", "lc", 12, 4); F.lab((c * .62, c * .38), "y=-x+%d" % c, "lb", 9, -6); return F.render()


def q118():
    k = math.sqrt(2); f = lambda x: k / (x - 1) + k; P, A, B, C, m = (1, k), (2, 2 * k), (3, 1.5 * k), (-3, 0), k / 4
    F = Frame((-4.6, 6.2), (-2, 5.4), 52, 52, (14, 12, 14, 8)); F.poly([P, B, A], M.GREEN); F.poly([P, C, (0, 0)], M.GREEN); F.axes(); F.curve(f, 1 + k / (4.7 - k), 5.8); F.curve(f, -4.3, 1 - k / (k + 1.9)); ln(F, k, 0, -1.25, 3.35); ln(F, m, k - m, -4.3, 5.2); lines(F, A, B)
    ds(F, (-4.3, k), (5.8, k)); ds(F, (1, -1.9), (1, 5.1)); O(F, "rt", -33, 8)
    nm(F, A=(A, "rc", -10, -2), B=(B, "cb", 6, -20), C=(C, "ct", 4, 9), P=(P, "lt", 9, 9)); F.lab((0, k), "k", "rb", -8, -6); F.lab((1, 0), "1", "lt", 7, 8); F.lab((5.2, m * 4.2 + k), "l", "lc", 8, 0); F.lab((1.43, 4.7), "y=f(x)", "lc", 12, 0); return F.render()


def q119():
    a, b = 1 + math.sqrt(3), math.sqrt(3) - 1; A, B, C = (-2, 2), (a, b), (b, a); F = Frame((-3.1, 5.2), (-1.3, 5.5), 60, 60, (14, 12, 20, 8)); F.poly([A, B, C], M.GREEN); F.axes(); F.curve(lambda x: 2 / x, .41, 4.8); ln(F, 1, 0, -1.1, 4.5); lines(F, A, B, C, A); ds(F, (-2, 0), A, (0, 2)); O(F, "lt", 12, 7)
    nm(F, A=(A, "rc", -8, 0), B=(B, "lb", 8, -4), C=(C, "lb", 9, -4)); F.lab((-2, 0), "-2", "ct", 0, 8); F.lab((0, 2), "2", "lc", 7, 0); F.lab((.41, 4.9), r"y=\dfrac{2}{x}", "lc", 12, 0); F.lab((4.5, 4.5), "y=x", "cb", 0, -7); return F.render()


FS, KW = 1.12, 1.2      # 글씨 배율: 처음 1.4의 80%(사용자, 2026-12-28)
PT = .3033              # 화면 1px = 0.3033pt(1번 그림 521px → 158pt). 모든 그림의 글씨가 7.5pt로 같음. 50·54·94번은 원래 그림을 그대로 둠(사용자)
T = {"01": (q01, 158), "21": (q21, 158), "27": (q27, 140), "28": (q28, 158), "28b": (lambda: q28(1.2, 5), 158), "30": (q30, 145), "31": (q31, 172), "45": (q45, 150), "49": (q49, 205), "51": (q51, 140), "52": (q52, 140),
     "52b": (lambda: q52(5, 4), 140), "53": (q53, 112), "66": (q66, 175), "68": (q68, 150), "68b": (q68b, 158), "69": (q69, 178), "70": (q70, 182), "71": (q71, 178), "72": (q72, 135), "75": (q75, 160), "77": (q77, 165), "78": (q78, 145), "79": (q79, 150),
     "79b": (lambda: q79((1.6, 2.2), 2), 150), "80": (q80, 155), "81": (q81, 175), "82": (q82, 178), "82b": (lambda: q82(1), 178), "84": (q84, 155), "85": (q85, 130), "86": (q86, 178), "86b": (lambda: q86(24), 178), "87": (q87, 165), "88": (q88, 192),
     "109": (q109, 150), "117": (q117, 158), "117b": (lambda: q117(8, 12), 158), "118": (q118, 192), "119": (q119, 172)}
FIGS = {"g1m_%s.png" % k: (bold(f, FS, KW), 10000 if k == "01" else round(w / PT * 19.2)) for k, (f, w) in T.items()}
if __name__ == "__main__":
    wf = os.path.join(HERE, "g1m_widths.json"); W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS: W[n] = M.fit_shoot(n, FIGS[n][0], FIGS[n][1], HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True); print(W)
