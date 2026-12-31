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


PROB = {f"skc{k}.png": globals()[f"k{k}"] for k in ("1_37", "1_44", "1_58", "1_59", "2_61", "4_36", "5_36", "5_44", "5_49", "6_9", "9_60", "9_70", "1_46", "1_58b", "9_70b", "4_34", "1_34", "1_35", "1_36", "1_37b", "1_60", "1_61", "1_62", "1_69")}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"skc1_37.png": 9000, "skc1_44.png": 10000, "skc1_58.png": 12500, "skc1_59.png": 12500, "skc2_61.png": 13000, "skc4_36.png": 13000, "skc5_36.png": 14000,
      "skc5_44.png": 14000, "skc5_49.png": 14000, "skc6_9.png": 13000, "skc9_60.png": 11500, "skc9_70.png": 11000,
      "skc1_46.png": 12500, "skc1_58b.png": 12500, "skc9_70b.png": 13500, "skc4_34.png": 11000,
      "skc1_34.png": 17000, "skc1_35.png": 11500, "skc1_36.png": 10100, "skc1_37b.png": 12650, "skc1_60.png": 8750, "skc1_61.png": 11050, "skc1_62.png": 13500, "skc1_69.png": 20000}
if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json"); W = json.load(open(wf))
    for n in sys.argv[1:] or FIGS:
        W[n] = skyfit.fit(n, FIGS[n], TW[n], HERE); print(n, W[n])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
