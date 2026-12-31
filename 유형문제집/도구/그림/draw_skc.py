# -*- coding: utf-8 -*-
"""SKYMATH 공통수학1 바꾼 문제의 그림 (2026-12-29). 내신 시험지 그림을 그림 약속대로 다시 그림.
python3 도구/그림/draw_skc.py [파일 …] → 도구/그림/skc*.png, 폭 sky_widths.json"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
import skyfit
from mathfig import Frame, dot, right_mark, DASH, STROKE, LN
from extras import bold, graph, R_END
from draw_alg7 import polar, circle, lines, foot
from draw2_1 import angle_arc, tick

PINK, SKY = "#ffd9e6", "#d6ecfb"
MG = (20, 16, 20, 12)


def O_(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def k1_37():
    A, B, C = (0, 5), (0, 0), (4.1, 0); D = foot(B, A, C)
    F = Frame((-0.5, 4.6), (-0.5, 5.4), 60, 60, MG)
    lines(F, A, B, wd=STROKE); lines(F, B, C, wd=STROKE); lines(F, A, C, wd=STROKE); lines(F, B, D)
    right_mark(F, B, A, C, 0.32); right_mark(F, D, B, C, 0.32)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -4, 4); F.pt(C, "C", "lt", 4, 4); F.pt(D, "D", "lb", 6, -4)
    return F.render()


def k1_44():
    F = Frame((-0.1, 3.1), (-0.1, 3.1), 90, 90, (12, 10, 12, 10))
    for x, y, t in ((0, 0, "A"), (1, 0, "x^2-1"), (2, 0, "B"), (.5, 1, "C"), (1.5, 1, "D"), (1, 2, "E")):
        lines(F, (x, y), (x + 1, y)); lines(F, (x, y + 1), (x + 1, y + 1)); lines(F, (x, y), (x, y + 1)); lines(F, (x + 1, y), (x + 1, y + 1))
        F.lab((x + .5, y + .5), t, "cc")
    return F.render()


def cuboid(extra):
    a, h, d = 4.2, 2.8, (1.15, 1.15)
    V = dict(F=(0, 0), G=(a, 0), B=(0, h), C=(a, h))
    for p, q in (("E", "F"), ("H", "G"), ("A", "B"), ("D", "C")):
        V[p] = (V[q][0] + d[0], V[q][1] + d[1])
    F = Frame((-0.4, a + d[0] + .4), (-0.4, h + d[1] + .4), 62, 62, MG)
    for s in ("BC", "CG", "GF", "FB", "BA", "AD", "DC", "DH", "HG"):
        lines(F, V[s[0]], V[s[1]], wd=STROKE)
    for s in ("AE", "EF", "EH"):
        F.dashed(V[s[0]], V[s[1]])
    extra(F, V)
    for n, anc, dx, dy in (("A", "rb", -4, -6), ("D", "lb", 4, -6), ("B", "rc", -8, 0), ("C", "lt", 7, 5), ("E", "rb", -7, -5),
                           ("F", "rt", -4, 5), ("G", "ct", 2, 8), ("H", "lc", 8, 0)):
        F.pt(V[n], n, anc, dx, dy)
    return F.render()


def k1_58():
    return cuboid(lambda F, V: [lines(F, V[p], V[q]) for p, q in ("BD", "DG", "GB")])


def k1_59():
    return cuboid(lambda F, V: [F.dashed(V[p], V[q]) for p, q in ("EG", "AG")])


def k2_61():
    """조립제법: 빈칸은 네모"""
    F = Frame((-0.1, 6.0), (-0.2, 5.1), 58, 46, (10, 8, 10, 8))
    X = [0.45, 1.5, 2.5, 3.5, 4.5, 5.5]
    R = {4.6: ["2", "1", "a", "b", "c", "d"], 3.7: [0, 0, "q", "q", "q", "q"], 2.6: ["1", "1", "q", "q", "q", "1"], 1.7: [0, 0, "q", "q", "q"], 0.6: [0, "1", "-2", "8", "3"]}
    for y, L in R.items():
        for x, t in zip(X, L):
            if t == "q":
                k = 0.24; b = k * 58 / 46
                for p, q in (((x - k, y - b), (x + k, y - b)), ((x + k, y - b), (x + k, y + b)), ((x + k, y + b), (x - k, y + b)), ((x - k, y + b), (x - k, y - b))):
                    F.seg(p, q, 1.5)
            elif t:
                F.lab((x, y), t, "cc")
    lines(F, (0.95, 5.0), (0.95, 3.15)); lines(F, (0.95, 3.15), (5.9, 3.15))
    lines(F, (0.95, 3.0), (0.95, 1.15)); lines(F, (0.95, 1.15), (4.95, 1.15))
    lines(F, (4.98, 3.05), (4.98, 2.15)); lines(F, (4.98, 2.15), (5.9, 2.15))
    lines(F, (3.98, 1.05), (3.98, 0.12)); lines(F, (3.98, 0.12), (4.95, 0.12))
    return F.render()


def k4_36():
    r = 1.0; a = 4 + 17 ** .5; t = 2 * math.degrees(math.asin((a - 1) / 2 / a))
    A, B, C, D = (-1, 0), (1, 0), polar((0, 0), 1, 180 - t), polar((0, 0), 1, 180 - 2 * t)
    F = Frame((-1.08, 1.08), (-0.08, 1.1), 170, 170, MG)
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % F.P(*polar((0, 0), r, i)) for i in range(181)), STROKE))
    lines(F, A, B, wd=STROKE); lines(F, A, C); lines(F, C, D); lines(F, D, B)
    F.pt(A, "A", "rt", -3, 4); F.pt(B, "B", "lt", 3, 4); F.pt(C, "C", "rb", -6, -5); F.pt(D, "D", "lb", 4, -6)
    return F.render()


def k5_36():
    a = .5; s = (17 - 4 * a) ** .5; xa, xb = (-1 + s) / 2, (-1 - s) / 2
    F = Frame((-3.6, 3.7), (-3.2, 5.1), 46, 34, MG)
    A, B, C, D, E = (xa, xa + a), (xb, xb + a), (-a, 0), (xa, 0), (xb, 0)
    F.poly([A, C, D], PINK); F.poly([B, C, E], PINK)
    F.axes(); O_(F, "lt", 6, 5)
    graph(F, lambda x: 4 - x * x, -2.66, 2.66); F.seg((-3.55, -3.05), (3.5, 4.0)); lines(F, A, D); lines(F, B, E)
    F.pt(A, "A", "lc", 9, 6); F.pt(B, "B", "rb", -9, 2); F.pt(C, "C", "rb", -3, -8); F.pt(D, "D", "rt", -2, 6); F.pt(E, "E", "cb", 0, -7)
    F.lab((3.5, 4.0), "y=x+a", "cb", -4, -6); F.lab((-1.15, 2.7), "y=-x^2+4", "rb", -6, -2)
    return F.render()


def k5_44():
    F = Frame((-3.4, 9.9), (-17.6, 13), 24, 11, MG)
    F.axes(); O_(F, "lt", 7, 5)
    f = lambda x: x * x - 6 * x - 7
    graph(F, f, 3 - 27.6 ** .5, 3 + 27.6 ** .5); F.seg((-3.2, -2.2), (9.6, 10.6))
    A, B, C = (-1, 0), (7, 0), (8, 9)
    lines(F, B, C)
    F.pt(A, "A", "rb", -9, -7); F.pt(B, "B", "rt", -10, 5); F.pt(C, "C", "lt", 8, 6)
    F.lab((6.0, f(6.0)), "y=x^2-6x+p", "lt", 10, 6); F.lab((9.6, 10.6), "y=x+q", "cb", -6, -5)
    return F.render()


def k5_49():
    p = .9; f = lambda x: -p * x * (x - 4); g = lambda x: p * x * x
    F = Frame((-3.0, 6.0), (-3.4, 6.1), 42, 36, MG)
    F.axes(); O_(F, "lt", 7, 5)
    graph(F, f, -.72, 4.72); graph(F, g, -2.45, 2.45)
    F.pt((2, f(2)), "A", "lb", 8, -4); F.pt((4, 0), "B", "lb", 6, -6)
    F.lab((2.45, g(2.45)), "y=g(x)", "lc", 8, 0); F.lab((4.72, f(4.72)), "y=f(x)", "lc", 8, 0)
    return F.render()


def k6_9():
    a, d = 4.0, (1.8, 1.8)
    V = dict(F=(0, 0), G=(a, 0), B=(0, a), C=(a, a)); 
    for p, q in (("E", "F"), ("H", "G"), ("A", "B"), ("D", "C")):
        V[p] = (V[q][0] + d[0], V[q][1] + d[1])
    F = Frame((-0.3, 6.4), (-0.3, 6.1), 56, 56, MG)
    cx, cy = a / 2 + d[0] / 2, d[1] / 2; rx, ry = 1.45, .72
    el = lambda y, t0, t1: [(cx + rx * math.cos(math.radians(t)), y + ry * math.sin(math.radians(t))) for t in range(t0, t1 + 1, 3)]
    F.poly(el(a + cy, 0, 360), "#c1e1f7")
    for s in ("BC", "CG", "GF", "FB", "BA", "AD", "DC", "DH", "HG"):
        lines(F, V[s[0]], V[s[1]], wd=STROKE)
    for s in ("AE", "EF", "EH"):
        F.dashed(V[s[0]], V[s[1]])
    F.polyline(el(a + cy, 0, 360))
    for y in (cy,):
        L = el(y, 0, 360)
        for p, q in zip(L[::4], L[2::4]):
            F.seg(p, q, 1.5)
    F.dashed((cx - rx, a + cy), (cx - rx, cy)); F.dashed((cx + rx, a + cy), (cx + rx, cy))
    lines(F, (cx, a + cy), (cx + rx, a + cy)); dot(F, (cx, a + cy), R_END)
    M.dim_arc(F, (cx + rx, a + cy), (cx, a + cy), "b", 1)
    M.dim_arc(F, V["H"], V["D"], "a", 1); M.dim_arc(F, V["G"], V["H"], "a", 1); M.dim_arc(F, V["F"], V["G"], "a", 1)
    return F.render()


def k9_60():
    F = Frame((-1.15, 1.15), (-1.15, 1.15), 130, 130, MG)
    circle(F, (0, 0), 1)
    ang = dict(E=0, F=45, G=90, H=135, A=180, B=225, C=270, D=315); V = {n: polar((0, 0), 1, t) for n, t in ang.items()}
    lines(F, V["A"], V["E"]); lines(F, V["B"], V["H"])
    I = (V["B"][0], 0)
    for p in list(V.values()) + [I]:
        dot(F, p, 5)
    anc = dict(E=("lc", 9, 0), F=("lb", 6, -5), G=("cb", 0, -9), H=("rb", -6, -5), A=("rc", -9, 0), B=("rt", -6, 5), C=("ct", 0, 9), D=("lt", 6, 5))
    for n, v in anc.items():
        F.pt(V[n], n, *v)
    F.pt(I, "I", "lt", 9, 8)
    return F.render()


def k9_70():
    F = Frame((-0.05, 3.05), (-0.05, 2.05), 100, 90, (10, 8, 10, 8))
    for p, q in (((0, 0), (3, 0)), ((3, 0), (3, 2)), ((3, 2), (0, 2)), ((0, 2), (0, 0)), ((0, 1), (3, 1)), ((1, 0), (1, 1)), ((2, 0), (2, 1))):
        lines(F, p, q)
    F.pt((1.5, 1.5), "A", "cc", 0, 0); F.pt((.5, .5), "B", "cc", 0, 0); F.pt((1.5, .5), "C", "cc", 0, 0); F.pt((2.5, .5), "D", "cc", 0, 0)
    return F.render()


def box_abcd(solid, dash, B=("rt", -7, 5)):
    """앞면 ABFE, 뒷면 DCGH인 직육면체. solid·dash: 그을 대각선"""
    a, h, d = 4.2, 2.8, (1.5, 1.1)
    V = dict(E=(0, 0), F=(a, 0), A=(0, h), B=(a, h))
    for p, q in (("H", "E"), ("G", "F"), ("D", "A"), ("C", "B")):
        V[p] = (V[q][0] + d[0], V[q][1] + d[1])
    F = Frame((-0.4, a + d[0] + .4), (-0.4, h + d[1] + .4), 62, 62, MG)
    for s in ("AB", "BF", "FE", "EA", "AD", "DC", "CB", "CG", "GF"):
        lines(F, V[s[0]], V[s[1]], wd=STROKE)
    for s in ("DH", "HE", "HG"):
        F.dashed(V[s[0]], V[s[1]])
    for s in solid:
        lines(F, V[s[0]], V[s[1]])
    for s in dash:
        F.dashed(V[s[0]], V[s[1]])
    for n, anc, dx, dy in (("A", "rb", -4, 0), ("D", "rb", -2, -6), ("B",) + B, ("C", "lb", 4, -4), ("E", "rt", -4, 4),
                           ("F", "ct", 2, 7), ("G", "lc", 8, 2), ("H", "lb", 6, -5)):
        F.pt(V[n], n, anc, dx, dy)
    return F.render()


def k1_46():
    return box_abcd(["AG"], [])


def k1_58b():
    return box_abcd(["BD", "BG"], ["DG"], ("cb", 0, -9))


def k9_70b():
    """구역 9개: 동그라미와 이은 선"""
    F = Frame((-2.25, 2.25), (-2.25, 2.25), 62, 62, (8, 8, 8, 8))
    P = {"A": (0, 0), "B_1": (0, 1), "B_2": (1, 0), "B_3": (0, -1), "B_4": (-1, 0),
         "C_1": (1.75, 1.75), "C_2": (1.75, -1.75), "C_3": (-1.75, -1.75), "C_4": (-1.75, 1.75)}
    r = 0.36
    def link(p, q):
        (x, y), (u, v) = P[p], P[q]; L = math.hypot(u - x, v - y); e = r / L
        lines(F, (x + (u - x) * e, y + (v - y) * e), (u - (u - x) * e, v - (v - y) * e))
    for i in range(1, 5):
        link("A", f"B_{i}"); link(f"C_{i}", f"B_{i}"); link(f"C_{i}", f"B_{i % 4 + 1}")
    for n, p in P.items():
        circle(F, p, r); F.pt(p, n, "cc", 0, 0)
    return F.render()


def k4_34():
    """반원 위의 점 P에서 지름 AB에 내린 수선의 발 H (AB=5, PH=12/5 → AP=3, BP=4)"""
    A, B, H, P = (-2.5, 0), (2.5, 0), (-0.7, 0), (-0.7, 2.4)
    F = Frame((-2.7, 2.7), (-0.2, 2.7), 68, 68, MG)
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % F.P(*polar((0, 0), 2.5, i)) for i in range(181)), STROKE))
    lines(F, A, B, wd=STROKE); lines(F, A, P); lines(F, P, B); lines(F, P, H); right_mark(F, H, P, B, 0.22)
    F.pt(A, "A", "rt", -3, 4); F.pt(B, "B", "lt", 3, 4); F.pt(H, "H", "ct", 0, 7); F.pt(P, "P", "rb", -2, -7)
    return F.render()


def k1_34():
    """직각삼각형 ABC에 내접한 정사각형 PQRS (BC=√10, AB=2√2, AC=√2)"""
    w = 10 ** .5; B, C, A = (0, 0), (w, 0), (8 / w, 4 / w); t = 2 * w / 7
    P, Q, R, S = (2 * t, t), (2 * t, 0), (3 * t, 0), (3 * t, t)
    F = Frame((-0.2, w + .3), (-0.2, 1.5), 170, 170, MG)
    lines(F, A, B, wd=STROKE); lines(F, B, C, wd=STROKE); lines(F, A, C, wd=STROKE)
    lines(F, P, Q); lines(F, P, S); lines(F, S, R); right_mark(F, A, B, C, 0.1)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -3, 4); F.pt(C, "C", "lt", 3, 4)
    F.pt(P, "P", "rb", -1, -9); F.pt(Q, "Q", "ct", 0, 8); F.pt(R, "R", "ct", 0, 8); F.pt(S, "S", "lb", 7, -3)
    M.dim_arc(F, A, B, "x", 1, 84); M.dim_arc(F, C, A, "y", 1)
    return F.render()


def quarter(F, r):
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % F.P(*polar((0, 0), r, i)) for i in range(91)), STROKE))


def k1_35():
    """부채꼴 OAB(반지름 4) 위의 점 P, 삼각형 PIH의 내접원 (개형: 각 28도)"""
    O, A, B, P = (0, 0), (4, 0), (0, 4), polar((0, 0), 4, 28); H, I = (P[0], 0), (0, P[1]); r = (P[0] + P[1] - 4) / 2
    F = Frame((-0.3, 4.3), (-0.3, 4.3), 72, 72, MG)
    quarter(F, 4); lines(F, O, A, wd=STROKE); lines(F, O, B, wd=STROKE); lines(F, P, H); lines(F, P, I); lines(F, I, H)
    circle(F, (P[0] - r, P[1] - r), r, LN)
    right_mark(F, O, A, B, 0.22); right_mark(F, H, A, P, 0.22); right_mark(F, I, B, P, 0.22)
    F.pt(O, "O", "rt", -4, 4); F.pt(A, "A", "lt", 4, 6); F.pt(B, "B", "rc", -8, 0); F.pt(P, "P", "lb", 8, -2); F.pt(H, "H", "ct", 0, 8); F.pt(I, "I", "rc", -9, 0)
    return F.render()


def k1_36():
    """한 변의 길이가 1인 정오각형 ABCDE, 두 대각선 AC, BE의 교점 P"""
    R = .5 / math.sin(math.pi / 5); V = {n: polar((0, 0), R, 90 + 72 * i) for i, n in enumerate("ABCDE")}
    A, B, C, D, E = (V[n] for n in "ABCDE"); t = (A[1] - B[1]) / (A[1] - C[1]); P = (A[0] + (C[0] - A[0]) * t, B[1])
    F = Frame((-1, 1), (-.85, 1), 150, 150, MG)
    lines(F, A, B, C, D, E, A, wd=STROKE); lines(F, B, E); lines(F, A, C)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -9, 2); F.pt(C, "C", "rt", -2, 6); F.pt(D, "D", "lt", 2, 6); F.pt(E, "E", "lc", 9, 2); F.pt(P, "P", "rb", -7, -5)
    M.dim_arc(F, A, B, "1", 1); M.dim_arc(F, E, B, "x", -1)
    return F.render()


def k1_37b():
    """2023년 6월 고1 19번: 직각삼각형 ABC, CH=1, BH=(4-√7)/3"""
    x = (4 - 7 ** .5) / 3; A, B, H, C = (0, 0), (8 / 3, 0), (8 / 3 - x, 0), (8 / 3 - x, 1)
    F = Frame((-0.2, 2.9), (-0.2, 1.2), 130, 130, MG)
    lines(F, A, B, wd=STROKE); lines(F, B, C, wd=STROKE); lines(F, A, C, wd=STROKE); lines(F, C, H)
    right_mark(F, C, A, B, 0.12); right_mark(F, H, B, C, 0.12)
    F.pt(A, "A", "rt", -3, 4); F.pt(B, "B", "lt", 3, 4); F.pt(H, "H", "ct", 0, 8); F.pt(C, "C", "cb", 0, -8)
    return F.render()


def k1_60():
    """사분원(반지름 10)에 내접하는 직사각형 OPQR (개형: 각 35도)"""
    O, A, B, Q = (0, 0), (10, 0), (0, 10), polar((0, 0), 10, 35); P, R = (Q[0], 0), (0, Q[1])
    F = Frame((-0.6, 10.6), (-0.6, 10.6), 26, 26, MG)
    F.poly([O, P, Q, R], "#e8defa")
    quarter(F, 10); lines(F, P, A, wd=STROKE); lines(F, R, B, wd=STROKE); lines(F, P, R, wd=STROKE); lines(F, P, O, R, Q, P)
    F.pt(O, "O", "ct", -2, 8); F.pt(P, "P", "ct", 0, 8); F.pt(A, "A", "ct", 4, 8); F.pt(Q, "Q", "lb", 8, -2); F.pt(R, "R", "lb", 7, -6); F.pt(B, "B", "cb", -2, -8)
    M.dim_arc(F, O, B, "10", -1, 46)
    return F.render()


def k1_61():
    """반지름 30인 반원 모양의 땅 안의 직사각형 ABCD (개형: 각 47도)"""
    C = polar((0, 0), 3, 47); D, A, B, S = (C[0], 0), (-C[0], 0), (-C[0], C[1]), (-3, 0)
    F = Frame((-3.2, 3.2), (-0.2, 3.2), 60, 60, MG)
    F.poly([A, B, C, D], "#dcf3d2")
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % F.P(*polar((0, 0), 3, i)) for i in range(181)), STROKE))
    lines(F, S, (3, 0), wd=STROKE); lines(F, A, B); lines(F, B, C); lines(F, C, D); dot(F, S, R_END)
    F.pt(S, "S", "rc", -9, 0); F.pt(A, "A", "ct", 0, 8); F.pt(D, "D", "ct", 0, 8); F.pt(B, "B", "rb", -5, -5); F.pt(C, "C", "lb", 5, -5)
    return F.render()


def k1_62():
    """세 모서리 OA, OB, OC가 서로 수직인 사면체 OABC"""
    O, A, B, C = (0, 0), (-2.0, -1.25), (2.75, 0), (0, 1.8)
    F = Frame((-2.2, 3.0), (-1.4, 2.0), 72, 72, MG)
    lines(F, A, B, wd=STROKE); lines(F, B, C, wd=STROKE); lines(F, C, A, wd=STROKE)
    F.dashed(O, A); F.dashed(O, B); F.dashed(O, C)
    right_mark(F, O, B, C, 0.22); right_mark(F, O, A, B, 0.22); right_mark(F, O, A, C, 0.22)
    F.pt(A, "A", "rt", -3, 3); F.pt(B, "B", "lc", 9, 0); F.pt(C, "C", "cb", 0, -8); F.pt(O, "O", "lt", 6, 7)
    return F.render()


def k1_69():
    """BC=4, AD=√2, BD=2+√2, 선분 AD를 지름으로 하는 원"""
    r = 2 ** .5; B, C, D, A = (0, 0), (4, 0), (2 + r, 0), (2 + r, r); E, Q = foot(D, A, B), foot(D, A, C)
    F = Frame((-0.2, 4.3), (-0.2, 1.6), 150, 150, MG)
    circle(F, (D[0], r / 2), r / 2)
    lines(F, A, B, wd=STROKE); lines(F, B, C, wd=STROKE); lines(F, A, C, wd=STROKE); lines(F, A, D); lines(F, E, D); lines(F, E, Q)
    right_mark(F, E, A, D, 0.1); right_mark(F, D, C, A, 0.1)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 2); F.pt(C, "C", "lt", 5, 0); F.pt(D, "D", "ct", 0, 8); F.pt(E, "E", "rb", -6, -5); F.pt(Q, "F", "lc", 9, -3)
    M.dim_arc(F, D, B, "x", -1)
    return F.render()


# ---------------------------------------------------------------- 3~10단원 '먼저 다시 그릴 그림' 31문제 (2026-12-31)
T1, T2, T3 = M.CUBE_TOP, M.CUBE_LEFT, M.CUBE_RIGHT


def path(F, pts, close=False, fill="none", wd=LN, extra=""):
    F.svg.append('<path d="M%s%s" fill="%s" stroke="#000" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" %s/>'
                 % (" L".join("%.1f,%.1f" % F.P(*p) for p in pts), " Z" if close else "", fill, wd, extra))


def bez(F, a, c, b, wd=LN, c2=None, fill="none"):
    q = [F.P(*a), F.P(*c)] + ([F.P(*c2)] if c2 else []) + [F.P(*b)]
    F.svg.append('<path d="M%.1f,%.1f %s%s" fill="%s" stroke="#000" stroke-width="%s"/>' % (q[0] + ("C" if c2 else "Q", " ".join("%.1f,%.1f" % p for p in q[1:]), fill, wd)))


def rrect(F, x0, y0, x1, y1, r, fill="none", wd=LN):
    (a, b), (c, d) = F.P(x0, y1), F.P(x1, y0)
    F.svg.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s" stroke="#000" stroke-width="%s"/>' % (a, b, c - a, d - b, r * F.sx, fill, wd))


def ball(F, c, r, fill="#fff", wd=LN):
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#000" stroke-width="%s"/>' % (F.P(*c) + (r * F.sx, fill, wd)))


def ell(F, c, a, b, t0, t1, wd=LN, extra=""):
    path(F, [(c[0] + a * math.cos(math.radians(t)), c[1] + b * math.sin(math.radians(t))) for t in range(t0, t1 + 1, 3)], wd=wd, extra=extra)


def box3(F, o, w, h, d, wd=LN):
    """앞면 왼쪽 아래 o, 가로 w, 세로 h, 뒤쪽 어긋남 d인 직육면체"""
    x, y = o; dx, dy = d
    A, B, C, D = (x, y), (x + w, y), (x + w, y + h), (x, y + h); s = lambda p: (p[0] + dx, p[1] + dy)
    path(F, [A, B, C, D], True, T2, wd); path(F, [D, C, s(C), s(D)], True, T1, wd); path(F, [B, s(B), s(C), C], True, T3, wd)
    for p, q in ((A, s(A)), (s(A), s(B)), (s(A), s(D))):
        F.dashed(p, q)
    return B, s(B), s(C)


def k3_2():
    F = Frame((4, 556), (-442, -86), 2.3, 2.3, (6, 4, 6, 6)); L = []
    for n, o, w, h, d, t in (("P", (16, -260), 107, 97, (53, 67), "aaa"), ("Q", (222, -254), 56, 51, (28, 35), "bbb"), ("R", (362, -252), 107, 51, (53, 63), ("a", "a", "b")),
                             ("S", (17, -418), 107, 51, (29, 36), ("a", "b", "b")), ("T", (297, -418), 148, 40, (76, 95), ("a{+}b", "a{+}b", "2"))):
        B, C, D = box3(F, o, w, h, d); F.lab((o[0] + w * .62, o[1] + h / 2), r"\mathrm{%s}" % n, "cc"); L.append((o, B, C, D, t))
    for o, B, C, D, t in L:
        M.dim_arc(F, o, B, t[0], 1, 34 if len(t[0]) > 1 else 28); M.dim_arc(F, B, C, t[1], 1, 62 if len(t[1]) > 1 else 28); M.dim_arc(F, C, D, t[2], 1, 26)
    return F.render()


def k3_109():
    A, B, C = (0, 0), (4.85, 0), (3.44, 2.56); a, e = 1.26 / 4.85, 3.55 / 4.85; w = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    D, E, I, H, G, Q = w(A, B, a), w(A, B, e), w(A, C, a), w(A, C, e), w(B, C, 1 - a), w(B, C, 1 - e); J = (D[0] + (C[0] - A[0]) * (e - a), C[1] * (e - a))
    F = Frame((-0.15, 5.0), (-0.1, 2.65), 140, 140, MG)
    for t in ((A, D, I), (D, E, J), (E, B, Q)):
        F.poly(t, SKY)
    lines(F, A, B, C, A, wd=STROKE); lines(F, I, D); lines(F, H, E); lines(F, D, G); lines(F, E, Q)
    for p, n, an, dx, dy in ((A, "A", "rc", -9, 0), (B, "B", "lc", 9, 0), (C, "C", "cb", 0, -8), (D, "D", "ct", 0, 9), (E, "E", "ct", 0, 9), (I, "I", "rb", -5, -6), (H, "H", "rb", -5, -6), (J, "J", "cb", 0, -12), (G, "G", "lb", 8, -2), (Q, "F", "lb", 8, -2)):
        F.pt(p, n, an, dx, dy)
    return F.render()


def k5_74():
    F = Frame((-2.05, 2.05), (-.7, 6.05), 86, 86, (8, 6, 8, 8)); k = .33; c = .85; h = 6 - 3 * c
    path(F, [(0, 6), (-2, 0)] + [(2 * math.cos(math.radians(t)), 2 * k * math.sin(math.radians(t))) for t in range(180, 361, 3)], True, "#ebf6fd", STROKE)
    F.svg.append('<path d="M%s Z" fill="#c1e1f7" stroke="none"/>' % " L".join("%.1f,%.1f" % F.P(*p) for p in
                 [(c * math.cos(math.radians(t)), c * k * math.sin(math.radians(t))) for t in range(180, 361, 3)] + [(c * math.cos(math.radians(t)), h + c * k * math.sin(math.radians(t))) for t in range(0, 181, 3)]))
    ell(F, (0, 0), 2, 2 * k, 0, 180, 1.5, DASH); ell(F, (0, 0), c, c * k, 0, 360, 1.5, DASH)
    ell(F, (0, h), c, c * k, 0, 180, 1.5, DASH); ell(F, (0, h), c, c * k, 180, 360)
    F.dashed((-c, 0), (-c, h)); F.dashed((c, 0), (c, h)); lines(F, (0, 6), (0, 0)); lines(F, (0, 0), (2, 0)); right_mark(F, (0, 0), (2, 0), (0, 6), .17)
    M.dim_arc(F, (0, 0), (2, 0), "2", 1, 20); M.dim_arc(F, (0, 0), (0, 6), "6", -1, 34)
    return F.render()


def k5_81():
    al, be = -1.07, 3.07; k = -al * be; F = Frame((-3.45, 5.5), (-1.5, 10.6), 58, 47, (8, 8, 8, 8)); F.axes(); O_(F, "lt", 6, 5)
    F.curve(lambda x: x * x, -3.2, 3.2); F.seg((-2.3, k - 4.6), (3.55, k + 7.1)); F.dashed((al, 0), (al, al * al)); F.dashed((be, 0), (be, be * be))
    F.lab((al, 0), r"\alpha", "ct", 0, 9); F.lab((be, 0), r"\beta", "ct", 0, 6); F.lab((3.55, k + 7.1), "y=2x+k", "lt", 4, 8); F.lab((-2.86, 8.2), "y=x^2", "lc", 10, 0)
    return F.render()


def k5_101():
    f, g = (lambda x: x * x - 10 * x + 16), (lambda x: -(x - 2) ** 2); a = 3.5
    F = Frame((-3.6, 12.6), (-18, 23.5), 50, 15.3, (8, 8, 8, 8)); F.axes(); O_(F)
    graph(F, f, -.1, 10.1); graph(F, g, -2.0, 6.0); F.seg((a, -17), (a, 17.3)); F.lab((a, 17.3), "x=a", "cb", 0, -6)
    F.pt((2, 0), "P", "cb", 4, -10); F.pt((5, -9), "Q", "ct", 10, 12); F.pt((a, f(a)), "R", "rt", -10, 2); F.pt((a, g(a)), "S", "lc", 10, 0)
    F.lab((10.1, f(10.1)), "y=x^2-10x+16", "cb", -30, -8); F.lab((6.0, g(6.0)), "y=-x^2+4x-4", "lc", 8, 0)
    return F.render()


def k5_103():
    k = .55; s = (k * k + 8) ** .5; al, be = (k - s) / 2, (k + s) / 2; f = lambda x: x * x - 2; C = (k / 2, al * be - 2); tan = lambda t, x: 2 * t * (x - t) + f(t)
    F = Frame((-3.0, 4.4), (-6.0, 4.2), 88, 70, (8, 8, 8, 8)); F.axes(); O_(F, "lt", 8, 8)
    F.curve(f, -2.33, 2.33); F.seg((-2.6, -2.6 * k), (4.0, 4.0 * k)); F.seg((-2.35, tan(al, -2.35)), (1.05, tan(al, 1.05))); F.seg((-.23, tan(be, -.23)), (2.52, tan(be, 2.52)))
    F.pt((al, k * al), "A", "rt", -8, 2); F.pt((be, k * be), "B", "lt", 8, 6); F.pt(C, "C", "lc", 13, 0)
    F.lab((-2.33, f(2.33)), "y=x^2-2", "cb", 6, -6); F.lab((4.0, 4 * k), "y=kx", "rb", -6, -8)
    return F.render()


def tri2(P, one):
    F = Frame((-.55 if one else -.4, 6.55 if one else 5.4), (-.55, 2.1), 113, 113, (10, 6, 10, 4)); A, B, O, Q, R = (4, 0), (0, 2), (0, 0), (P + 2, 0), (P + 2, 2)
    if not one:
        x = (P + 2) * 2 / 3; x = (2 + P) / 1.5; F.poly([(P, 0), A, (x, x - P)], PINK)
    F.seg((F.xr[0], 0), (F.xr[1], 0)); lines(F, O, B); lines(F, B, A); lines(F, (P, 0), R); lines(F, Q, R); right_mark(F, O, A, B, .16); right_mark(F, Q, (P, 0), R, .16)
    F.pt(B, "B", "cb", 0, -6); F.pt(R, "R", "cb", 0, -6)
    F.pt(O, "O", "ct" if not one else "ct", 0 if not one else -6, 9); F.pt(A, "A", "ct", 0, 9); F.pt(Q, "Q", "ct", 0 if not one else 6, 9)
    F.pt((P, 0), "P", "cb" if one else "ct", 0, -14 if one else 9)
    if one:
        M.dim_arc(F, O, A, "4", 1); M.dim_arc(F, A, Q, "2", 1); M.dim_arc(F, O, B, "2", -1); M.dim_arc(F, Q, R, "2", 1)
    return F.render()


def k5_105():
    return tri2(4, True)


def k5_105b():
    return tri2(3, False)


def k6_33():
    A, B, C, D = (0, 3), (0, 0), (3, 0), (3 + 7 ** .5, 3); F = Frame((-.1, 5.75), (-.1, 3.1), 104, 104, MG)
    lines(F, A, B, C, D, A, wd=STROKE); right_mark(F, A, B, D, .22); right_mark(F, B, A, C, .22); tick(F, A, B); tick(F, B, C)
    F.pt(A, "A", "rb", -4, -3); F.pt(D, "D", "lb", 4, -3); F.pt(B, "B", "rt", -4, 4); F.pt(C, "C", "ct", 3, 8); M.dim_arc(F, C, D, "4", 1)
    return F.render()


def k6_105():
    A, B, C, D = (0, 2), (0, 0), (3, 0), (3, 2); F = Frame((-.05, 3.05), (-.05, 2.05), 225, 225, MG); lines(F, A, B, C, D, A, wd=STROKE)
    X = [A, (1, 2), (2, 2), D]; Y = [D, (3, 4 / 3), (3, 2 / 3), C]
    for i in range(3):
        tick(F, X[i], X[i + 1]); tick(F, Y[i], Y[i + 1], 1)
    for p, n, an, dx, dy in ((X[1], "P_1", "cb", 0, -12), (X[2], "P_2", "cb", 0, -12), (Y[1], "Q_1", "lc", 14, 0), (Y[2], "Q_2", "lc", 14, 0)):
        dot(F, p, 7); F.lab(p, r"\mathrm{%s}_%s" % (n[0], n[2]), an, dx, dy)
    F.pt(A, "A", "rb", -4, -3); F.pt(B, "B", "rt", -4, 4); F.pt(C, "C", "lt", 4, 4); F.pt(D, "D", "lb", 4, -3)
    return F.render()


def k6_107():
    A, B, O, a, b = (-2, 0), (1, 0), (0, 0), (-2, 4 / 3 ** .5), (1, 5 / 3 ** .5); F = Frame((-2.1, 1.1), (-.42, 2.95), 158, 158, (24, 14, 24, 4))
    lines(F, A, B, wd=STROKE); lines(F, A, a, wd=STROKE); lines(F, B, b, wd=STROKE); lines(F, O, a, wd=STROKE); lines(F, O, b, wd=STROKE)
    right_mark(F, A, B, a, .17); right_mark(F, B, A, b, .17); tick(F, O, a); tick(F, O, b); angle_arc(F, O, b, a, 34); F.lab(O, r"60\degree", "cb", -4, -44)
    M.dim_arc(F, A, O, r"200\,\mathrm{m}", 1, 48); M.dim_arc(F, O, B, r"100\,\mathrm{m}", 1, 48)
    F.pt(a, "A'", "cb", 0, -8); F.pt(b, "B'", "cb", 0, -8); F.pt(A, "A", "rt", -4, 2); F.pt(B, "B", "lt", 4, 2); F.pt(O, "O", "ct", 0, 9)
    return F.render()


def k7_37():
    F = Frame((-3.0, 1.75), (-.75, 3.55), 172, 160, (8, 8, 8, 8)); F.axes(); O_(F); f = lambda x: x * x + 2 * x + 2
    F.curve(f, -2.42, .42); F.seg((-2.65, -.65), (1.3, 3.3)); F.pt((-1, 1), "A", "cb", -6, -12); F.pt((0, 2), "B", "lt", 9, 4)
    F.lab((-2.42, f(-2.42)), "f(x)=x^2+px+p", "cb", 60, -8); F.lab((1.3, 3.3), "l", "lc", 8, 0)
    return F.render()


def k9_4():
    h = 3.55; F = Frame((-.05, 5.05), (-.05, h + .05), 130, 130, (52, 8, 52, 10)); lines(F, (0, 0), (5, 0), (5, h), (0, h), (0, 0), wd=STROKE)
    for x in range(1, 5):
        lines(F, (x, 0), (x, h), wd=STROKE)
    for c, L in enumerate(((.545,), (.81, .11), (), (.593, .244), (.444,))):
        for t in L:
            lines(F, (c, t * h), (c + 1, t * h), wd=STROKE)
    for p, n, an, dx in (((0, 0), "A", "rc", -13), ((5, 0), "B", "lc", 13)):
        dot(F, p, 7); F.pt(p, n, an, dx, -4)
    return F.render()


def k9_5():
    d = (.48, .46); V = dict(A=(0, 1), B=(1, 1), I=(2, 1), E=(0, 0), F=(1, 0), J=(2, 0), M=(1, -1), N=(2, -1))
    for p, q in zip("DCLHGKPO", "ABIEFJMN"):
        V[p] = (V[q][0] + d[0], V[q][1] + d[1])
    F = Frame((-.05, 2.53), (-1.05, 1.5), 158, 158, (40, 32, 40, 36))
    for s, c in (("AEFB", T2), ("BFJI", T2), ("FMNJ", T2), ("ABCD", T1), ("BILC", T1), ("IJKL", T3), ("JNOK", T3)):
        path(F, [V[k] for k in s], True, c, STROKE)
    for s in ("DH", "HG", "GK", "EH", "CG", "FG", "GP", "MP", "PO"):
        F.dashed(V[s[0]], V[s[1]])
    for k in "ABGO":
        dot(F, V[k], 7)
    for k, an, dx, dy in (("A", "rc", -12, 0), ("B", "rb", -4, -8), ("C", "cb", 0, -8), ("D", "cb", 0, -8), ("L", "lb", 3, -3), ("E", "rt", -5, 0), ("F", "rt", -7, 5), ("G", "rb", -8, -6), ("H", "rb", -8, -5),
                          ("I", "lt", 8, 6), ("J", "lt", 8, 5), ("K", "lc", 8, 0), ("M", "rt", -4, 3), ("N", "lt", 4, 5), ("O", "lc", 13, 0), ("P", "rb", -8, -4)):
        F.pt(V[k], k, an, dx, dy)
    return F.render()


def k9_8():
    F = Frame((0, 10.9), (-.62, 2.35), 100, 100, (6, 4, 6, 4)); w, h, d = 2.0, 1.65, (.45, .5)
    for x0, n, L in ((.1, "A", "1"), (4.2, "B", "23"), (8.3, "C", "4")):
        o = (x0, 0); s = lambda p: (p[0] + d[0], p[1] + d[1]); A, B, C, D = o, (x0 + w, 0), (x0 + w, h), (x0, h)
        path(F, [s(A), s(B), s(C), s(D)], True, T1, 1.5); path(F, [A, B, s(B), s(A)], True, T3, 1.5); path(F, [B, s(B), s(C), C], True, T3); path(F, [A, s(A), s(D), D], True, T1, 1.5)
        path(F, [A, B, C, D], True, "#d6ecfb"); path(F, [D, C, s(C), s(D)], True, "#f7fbfe"); 
        for i, t in enumerate(L):
            c = (x0 + w / 2 + (i - (len(L) - 1) / 2) * .92, .62); ball(F, c, .42); F.lab(c, t, "cc")
        F.pt((x0 + w / 2, 0), n, "ct", 0, 9)
    for x in (2.75, 6.85):
        for a, b, y in ((x, x + 1.25, 1.25), (x + 1.25, x, .95)):
            F.seg((a, y), (b, y), 1.6, 'marker-end="url(#ar)"')
    return F.render()


def node(F, V, r, fill):
    for n, p in V.items():
        ball(F, p, r, fill, STROKE); F.pt(p, n, "cc", 0, 0)


def k9_9():
    V = dict(A=(1.73, 3.05), B=(3.46, 0), C=(0, 0)); F = Frame((-.45, 3.91), (-.6, 3.5), 112, 112, (6, 4, 6, 4)); A, B, C = V["A"], V["B"], V["C"]
    bez(F, A, (.15, 2.35), C); lines(F, A, C); bez(F, A, (3.31, 2.35), B); lines(F, A, B); bez(F, A, (1.95, .95), B)
    bez(F, C, (1.73, .95), B); lines(F, C, B); bez(F, C, (1.73, -.95), B); node(F, V, .41, M.YELLOW)
    return F.render()


def k9_10():
    V = dict(A=(1.47, 3.28), B=(3.22, 1.9), C=(1.77, 0), D=(0, 1.4)); F = Frame((-.45, 3.67), (-.45, 3.73), 112, 112, (6, 4, 6, 4))
    for p, q in ("AB", "AD", "DB", "BC", "DC"):
        lines(F, V[p], V[q])
    node(F, V, .41, "#fff"); return F.render()


def k9_16():
    F = Frame((-.03, 2.89), (-.03, 4.17), 128, 128, (5, 3, 5, 5))
    for i in range(9):
        x, y = i % 3 * 1.02, (2 - i // 3) * 1.42; rrect(F, x, y, x + .82, y + 1.24, .09, SKY); F.lab((x + .41, y + .62), str(i + 1), "cc", 0, 0, 27)
    return F.render()


def chair(F, x, y, col="#fff3bf", arms=(True, True), sh=1.0):
    """앞에서 본 의자: 폭 1"""
    rrect(F, x + .14, y + .42, x + .86, y + .42 + .78 * sh, .12, col); rrect(F, x + .1, y + .22, x + .9, y + .5, .08, col)
    for a, on in ((x + .2, 1), (x + .8, 1)):
        lines(F, (a, y + .22), (a, y))
    for a, on in ((x, arms[0]), (x + .9, arms[1])):
        if on:
            rrect(F, a, y + .22, a + .1, y + .72, .04, "#fff")


def k9_23():
    F = Frame((-.05, 7.75), (-.03, 1.25), 112, 112, (4, 2, 4, 3))
    for i in range(6):
        chair(F, i * 1.34, 0)
    return F.render()


def k9_77():
    F = Frame((-.05, 6.55), (-.03, 1.75), 140, 140, (6, 4, 6, 4))
    for x0, n in ((0, 2), (2.85, 4)):
        for i in range(n):
            chair(F, x0 + i * .9, 0, SKY, (True, True), 1.55)
    return F.render()


def k9_38():
    F = Frame((-2, 182), (-2, 102), 4.0, 4.0, (74, 66, 20, 34)); lines(F, (0, 0), (180, 0), (180, 100), (0, 100), (0, 0), wd=STROKE)
    for x in range(30, 180, 30):
        lines(F, (x, 0), (x, 100), wd=STROKE)
    for p, n, an, dx, dy in (((0, 100), "A", "rb", -8, 0), ((75, 0), "B", "ct", 0, 11), ((180, 0), "C", "lt", 3, 6)):
        dot(F, p, 7); F.pt(p, n, an, dx, dy)
    M.dim_arc(F, (0, 100), (180, 100), r"180\,\mathrm{m}", -1); M.dim_arc(F, (0, 0), (0, 100), r"100\,\mathrm{m}", -1); M.dim_arc(F, (0, 100), (30, 100), r"30\,\mathrm{m}", 1, 44)
    return F.render()


def k9_40():
    F = Frame((-.36, 6.36), (-.34, 2.5), 86, 86, (4, 3, 4, 3)); a, b, c = 1.0, 1.7, 2.45
    for p in ([(0, 0), (0, a), (1, a), (1, 0)], [(3, 0), (3, a), (4, a), (4, 0)], [(5, 0), (5, a), (6, a), (6, 0)], [(.5, a), (.5, b), (2, b), (2, 0)], [(3.5, a), (3.5, b), (5.5, b), (5.5, a)], [(1.25, b), (1.25, c), (4.5, c), (4.5, b)]):
        path(F, p)
    for i in range(7):
        ball(F, (i, 0), .31)
        for s in (-1, 1):
            bez(F, (i + s * .2, .23), (i + s * .02, 0), (i + s * .2, -.23), 1.2)
    return F.render()


def dots(n, m, s, sy, w):
    F = Frame((0, n - 1), (0, m - 1), s, sy, (w,) * 4)
    for i in range(n):
        for j in range(m):
            dot(F, (i, j), 6.5)
    return F.render()


def k9_41():
    return dots(4, 3, 160, 150, 14)


def k9_112():
    return dots(5, 3, 90, 90, 14)


def k9_69():
    F = Frame((-1.42, 1.42), (-1.32, 2.32), 150, 150, (4, 2, 4, 4)); P, Q = (0, 1.0), (0, 0)
    for c, L in ((P, ((99, 1.25), (18, 1.34), (184, 1.34))), (Q, ((279, 1.25), (2, 1.34), (196, 1.34)))):
        for t, l in L:
            R = l / .75 / math.cos(math.radians(32)); bez(F, c, polar(c, R, t - 32), c, STROKE, polar(c, R, t + 32))
    lines(F, P, Q, wd=STROKE); dot(F, P, 7); F.pt(P, "A", "lt", 9, 12)
    return F.render()


def k9_71():
    F = Frame((-.01, 1.01), (-.01, 1.01), 430, 430, (5, 3, 5, 5)); k = .35; lines(F, (0, 0), (1, 0), (1, 1), (0, 1), (0, 0), wd=STROKE)
    lines(F, (.5, .5 + k), (.5 - k, .5), (.5, .5 - k), (.5 + k, .5), (.5, .5 + k), wd=STROKE); lines(F, (.5, .5 + k), (.5, .5 - k), wd=STROKE)
    q = .5 + k / 2; lines(F, (1, 1), (q, q), wd=STROKE); lines(F, (1, 0), (q, 1 - q), wd=STROKE)
    return F.render()


def k9_96():
    V = {n: polar((0, 0), 1, 150 - 60 * i) for i, n in enumerate("ABCDEF")}; F = Frame((-.9, .9), (-1.03, 1.03), 205, 205, (46, 38, 46, 44))
    for i, p in enumerate("ABCDEF"):
        for q in "ABCDEF"[i + 1:]:
            if p + q != "DF":
                lines(F, V[p], V[q], wd=STROKE if p + q in ("AB", "BC", "CD", "DE", "EF", "AF") else LN)
    for n, an, dx, dy in (("A", "rc", -12, -4), ("B", "cb", 0, -12), ("C", "lc", 12, -4), ("D", "lc", 12, 4), ("E", "ct", 0, 12), ("F", "rc", -12, 4)):
        dot(F, V[n], 7); F.pt(V[n], n, an, dx, dy)
    return F.render()


def k9_113():
    F = Frame((-.05, 2.45), (-.05, 3.67), 124, 124, (42, 14, 42, 16)); lines(F, (0, 0), (2.4, 0), (2.4, 3.62), (0, 3.62), (0, 0), wd=STROKE)
    for x in (0, 2.4):
        for j in range(6):
            dot(F, (x, 3.62 * (j + 1) / 7), 7)
    F.pt((0, 3.62), "A", "rc", -10, 0); F.pt((2.4, 3.62), "D", "lc", 10, 0); F.pt((0, 0), "B", "rc", -10, 0); F.pt((2.4, 0), "C", "lc", 10, 0)
    return F.render()


def k9_114():
    F = Frame((-1.04, 1.04), (-1.04, 1.04), 240, 240, (5, 3, 5, 5)); circle(F, (0, 0), 1)
    for i in range(8):
        dot(F, polar((0, 0), 1, 45 * i), 9)
    return F.render()


def k9_120():
    F = Frame((-.02, 3.22), (-.02, 4.02), 97, 97, (4, 2, 4, 4)); P = (1.58, 3.22); lines(F, (0, 0), (3.2, 0), (3.2, 4), (0, 4), (0, 0), wd=STROKE)
    for q in ((0, 4), (3.2, 4), (0, 2.86), (0, 0), (1.6, 0), (3.2, 0)):
        lines(F, P, q, wd=STROKE)
    return F.render()


def k9_121():
    F = Frame((-.02, 1.02), (-.02, 1.02), 385, 385, (46, 10, 46, 14)); lines(F, (0, 0), (1, 0), (1, 1), (0, 1), (0, 0), wd=STROKE)
    F.pt((0, 1), "A", "rc", -10, 0); F.pt((0, 0), "B", "rc", -10, 0); F.pt((1, 0), "C", "lc", 10, 0); F.pt((1, 1), "D", "lc", 10, 0)
    return F.render()


def k10_35():
    h = 3 ** .5; A, B, C = (1, h), (0, 0), (2, 0); F = Frame((-.03, 2.03), (-.03, h + .03), 185, 185, (54, 40, 54, 48)); lines(F, A, B, C, A, wd=STROKE)
    for p, n, an, dx, dy in ((A, 1, "cb", 6, -12), (B, 2, "rc", -11, 6), (C, 3, "lc", 11, 6)):
        dot(F, p, 7); F.lab(p, r"\mathrm{A}_%d" % n, an, dx, dy)
    F.lab((1, 0), "a_1", "ct", 0, 10); F.lab((1.5, h / 2), "a_2", "lb", 9, -3); F.lab((.5, h / 2), "a_3", "rb", -7, -3)
    return F.render()


FIX = {"3_2": (25257, 17598), "3_109": (16037, 9622), "5_74": (7529, 12133), "5_81": (11040, 12115), "5_101": (16934, 13759), "5_103": (15299, 16899), "5_105": (16035, 7329), "5_105b": (12876, 7329),
       "6_33": (13545, 9409), "6_105": (16530, 11436), "6_107": (11448, 12386), "7_37": (16768, 14635), "9_4": (15945, 11085), "9_5": (10594, 10421), "9_8": (21510, 6912), "9_9": (9998, 9441),
       "9_10": (9469, 9575), "9_16": (7538, 10469), "9_23": (18675, 3495), "9_38": (18432, 11736), "9_40": (11580, 5460), "9_41": (11880, 8580), "9_69": (8771, 11611), "9_71": (8694, 8820),
       "9_77": (18763, 6478), "9_96": (9075, 10276), "9_112": (8042, 5302), "9_113": (8064, 10248), "9_114": (9968, 10022), "9_120": (6276, 7800), "9_121": (9765, 8865), "10_35": (10114, 8693)}   # 원래 그림 크기(이보다 크지 않게)


def k5_77n():
    """새 유형 06 (풍문고 11): 포물선과 직선, 수선의 발. 넓이가 같은 때가 아닌 개형"""
    k = .7; s = (1 + 4 * (2 - k)) ** .5; xa, xb = (-1 + s) / 2, (-1 - s) / 2
    F = Frame((-3.0, 2.9), (-2.1, 2.9), 54, 44, MG)
    A, B, C, A1, B1 = (xa, xa + k), (xb, xb + k), (-k, 0), (xa, 0), (xb, 0)
    F.poly([A, C, A1], PINK); F.poly([B, C, B1], SKY)
    F.axes(); O_(F, "lt", 5, 5)
    graph(F, lambda x: 2 - x * x, -2.0, 2.0); F.seg((-2.65, -2.65 + k), (2.0, 2.0 + k)); lines(F, A, A1); lines(F, B, B1)
    right_mark(F, A1, A, C, .17); right_mark(F, B1, B, C, .17)
    F.pt(A, "A", "lc", 9, 4); F.pt(B, "B", "lt", 7, 4); F.pt(C, "C", "rb", -5, -7); F.pt(A1, "A_1", "ct", 2, 6); F.pt(B1, "B_1", "cb", -4, -7)
    F.lab((2.0, 2.0 + k), "y=x+k", "rb", -6, -2); F.lab((1.72, 2 - 1.72 ** 2), "y=-x^2+2", "lc", 8, 0)
    return F.render()


PROB = {f"skc{k}.png": globals()[f"k{k}"] for k in ("1_37", "1_44", "1_58", "1_59", "2_61", "4_36", "5_36", "5_44", "5_49", "6_9", "9_60", "9_70", "1_46", "1_58b", "9_70b", "4_34", "1_34", "1_35", "1_36", "1_37b", "1_60", "1_61", "1_62", "1_69", "5_77n")}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"skc1_37.png": 9000, "skc1_44.png": 10000, "skc1_58.png": 12500, "skc1_59.png": 12500, "skc2_61.png": 13000, "skc4_36.png": 13000, "skc5_36.png": 14000,
      "skc5_44.png": 14000, "skc5_49.png": 14000, "skc6_9.png": 13000, "skc9_60.png": 11500, "skc9_70.png": 11000,
      "skc1_46.png": 12500, "skc1_58b.png": 12500, "skc9_70b.png": 13500, "skc4_34.png": 11000,
      "skc1_34.png": 17000, "skc1_35.png": 11500, "skc1_36.png": 10100, "skc1_37b.png": 12650, "skc1_60.png": 8750, "skc1_61.png": 11050, "skc1_62.png": 13500, "skc1_69.png": 20000, "skc5_77n.png": 14500}
for k_ in FIX:
    FIGS[f"skc{k_}.png"] = bold(globals()["k" + k_]); TW[f"skc{k_}.png"] = FIX[k_][0]
if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json"); W = json.load(open(wf))
    for n in sys.argv[1:] or FIGS:
        W[n] = skyfit.fit(n, FIGS[n], TW[n], HERE)
        if n[3:-4] in FIX:      # 원래 그림보다 높으면 폭을 줄여 다시
            for _ in range(3):
                h = W[n] * (lambda b: int.from_bytes(b[20:24], "big") / int.from_bytes(b[16:20], "big"))(open(os.path.join(HERE, n), "rb").read(24))
                if h <= FIX[n[3:-4]][1]:
                    break
                TW[n] = int(TW[n] * FIX[n[3:-4]][1] / h) - 30; W[n] = skyfit.fit(n, FIGS[n], TW[n], HERE)
        print(n, W[n])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
