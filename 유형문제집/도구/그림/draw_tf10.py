# -*- coding: utf-8 -*-
"""TF 대수 실전 10단원 '삼각형과 삼각함수' 문제·개념 그림 (2026-12-24).
python 도구/그림/draw_tf10.py [이름 …] → 도구/그림/tf10_*.png, 문서 폭은 tf10_widths.json
원본의 스캔 그림을 그림 규칙대로 다시 그림(번호는 원본 번호). 해설 그림은 원본 그대로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold
from draw_tf6 import shoot
from mathfig import dot, right_mark, DASH, STROKE, LN
from extras import R_END
from draw_alg7 import polar, lerp, dist, apex, foot, circle, disk, lines, name, names, ang, dims, dall, frame, circum, ck
from draw_sky5 import arcpx, labpx, ray, ell, sub
from draw2_1 import tick
SKY, LAND = "#d6ecfb", "#e9e4d8"
s3 = math.sqrt(3)


def fr(pts, dl=(), L=420): return frame(pts, L=L, m=(70, 56, 70, 56), dl=dl)
def cen(*P): return (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
def poly(F, *P): lines(F, *P, P[0], wd=STROKE)


def q05():
    B, C, A = (0, 0), (2, 0), (1, s3); D = lerp(C, A, .42); G = cen(A, B, C); dl = [(B, C, "2", A)]
    F = fr([A, B, C], dl, 360); poly(F, A, B, C); lines(F, B, D); ang(F, A, B, C, r"60^{\circ}", r=24, far=46); names(F, G, (A, "A"), (B, "B"), (C, "C"), (D, "D")); dall(F, dl); return F.render()


def q06():
    A, B, C, D, E, X = (0, 12), (0, 0), (12, 0), (12, 12), (4, 0), (12, 8); dl = [(A, D, "12", B)]
    F = fr([A, B, C, D], dl, 370); poly(F, A, B, C, D); lines(F, A, E, X, A); ang(F, A, E, X, r"\theta", r=26, far=18)
    tick(F, B, E, 2, 6); tick(F, D, X, 2, 6); names(F, (6, 6), (A, "A"), (B, "B"), (C, "C"), (D, "D")); F.pt(E, "E", "ct", 0, 7); F.pt(X, "F", "lc", 8, 0); dall(F, dl); return F.render()


def q07():
    O = (0, 0); A, B, P = (-1, 0), (1, 0), polar(O, 1, 56)
    F = frame([(-1, -1), (1, 1)], L=360, m=(56, 40, 80, 40)); circle(F, O, 1); lines(F, B, A, P); dot(F, O, R_END)
    F.pt(O, "O", "ct", 4, 8); F.pt(A, "A", "rc", -7, 0); F.pt(B, "B", "lc", 7, 4); F.pt(P, "P", "lb", 3, -5); dims(F, A, O, "1", P, .25); M.dim_circ(F, O, 1, B, P, r"\theta", A); return F.render()


def q08():
    A = (0, 0); B, C = polar(A, 6, 112), polar(A, 4, 52); O, R = circum(A, B, C)
    F = frame([(O[0] - R, O[1] - R), (O[0] + R, O[1] + R)], L=340, m=(50, 50, 50, 50)); disk(F, O, R, SKY); circle(F, O, R); lines(F, B, A, C); ang(F, A, B, C, r"60^{\circ}", r=22, far=46)
    names(F, O, (A, "A"), (B, "B"), (C, "C")); return F.render()


def q09():
    C, D, A = (0, 0), (100, 0), (0, 100 * s3); B = (150, 50 * s3); dl = [(C, D, r"100\,\mathrm{m}", A)]
    F = fr([A, B, C, D], dl, 380); m = lerp(A, B, .5); t = math.radians(-30)
    for a, b, col in ((58, 30, "#eee8da"), (39, 19, "#e0d6c0"), (20, 9, "#cfc2a4")):
        P = [(m[0] + a * math.cos(u) * math.cos(t) - b * math.sin(u) * math.sin(t), m[1] + a * math.cos(u) * math.sin(t) + b * math.sin(u) * math.cos(t)) for u in (2 * math.pi * i / 90 for i in range(91))]
        F.svg.append('<polygon points="%s" fill="%s" stroke="#000" stroke-width="1.3"/>' % (" ".join("%.1f,%.1f" % F.P(*p) for p in P), col))
    F.seg((-32, 0), (178, 0), STROKE); lines(F, B, C, A, D, B); u = 58 / dist(A, B); F.seg(A, lerp(A, B, .5 - u)); F.seg(lerp(A, B, .5 + u), B); F.dashed(lerp(A, B, .5 - u), lerp(A, B, .5 + u))
    right_mark(F, C, A, D, 8); ang(F, C, D, B, r"30^{\circ}", r=44, far=62); ang(F, D, C, A, r"60^{\circ}", r=22, far=22)
    for p in (A, B, C, D): dot(F, p, R_END)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(C, "C", "rt", -6, 5); F.pt(D, "D", "lt", 6, 5); dall(F, dl); return F.render()


def q12():
    h = math.sqrt(16 - .25); A, B, C, D = (-.5, h), (0, 0), (8, 0), (3.5, h); G = cen(A, B, C, D); dl = [(A, D, "4", G), (B, C, "8", G), (A, B, "4", G), (C, D, "6", G)]
    F = fr([(-2, 0), (9, h)], dl, 480); F.poly([A, B, C, D], LAND); F.seg((-2, h), (9, h), LN); F.seg((-2, 0), (9, 0), LN); poly(F, A, B, C, D)
    F.pt(A, "A", "rb", -3, -5); F.pt(D, "D", "lb", 5, -5); F.pt(B, "B", "rt", -4, 5); F.pt(C, "C", "lt", 4, 5); dall(F, dl); return F.render()


def q13():
    B, C, A, D, E = (0, 0), (5, 0), (1.6, 1.2), (-1.2, 1.6), (0, -5); D2 = (-7.8, .4); E2 = (-6.6, -6.2)
    F = fr([D2, E2, C, (5, -5), (.4, 2.8)], (), 460); poly(F, B, C, (5, -5), E); poly(F, B, A, (.4, 2.8), D); poly(F, D, E, E2, D2); poly(F, A, B, C)
    F.pt(A, "A", "lb", 5, -4); F.pt(B, "B", "lt", 7, 6); F.pt(C, "C", "lb", 5, -3); F.pt(D, "D", "rb", -4, -4); F.pt(E, "E", "ct", 4, 8)
    dims(F, A, B, "2", C, .2); F.lab(lerp(B, C, .5), "5", "ct", 0, 7); return F.render()


def q14():
    O = (0, 0); f = 9; X, Y, P = polar(O, 5.4, 35), polar(O, 5.4, -25), polar(O, 4, f); S_, T = polar(O, 3.35, 35), polar(O, 2.95, -25)
    F = Frame((-1.4, 5.6), (-2.75, 3.4), 62, 62, (20, 24, 40, 24)); F.poly([O, polar(O, 5.9, 35), (-1.4, polar(O, 5.9, 35)[1]), (-1.4, -2.5), polar(O, 5.9, -25)], LAND)
    F.seg(O, polar(O, 5.9, 35), STROKE); F.seg(O, polar(O, 5.9, -25), STROKE); lines(F, S_, T, P, S_); dims(F, O, P, r"4\,\mathrm{km}", (2, -3), .2); F.dashed(O, P)
    for p in (O, P, X, Y): dot(F, p, 4)
    F.pt(O, "O", "rc", -8, 0); F.pt(X, "X", "rb", -5, -5); F.pt(Y, "Y", "rt", -5, 6); F.lab(P, r"\text{섬}", "lc", 8, 0); ang(F, O, X, Y, None, r=28); labpx(F, O, -9, 82, r"60^{\circ}")
    for x, y in ((4.9, 1.5), (4.6, -.4), (5.0, -1.1), (3.7, 1.9), (3.6, -.8)):
        a, b = F.P(x, y); F.svg.append('<path d="M%.1f,%.1f q8,-9 16,0 t16,0" fill="none" stroke="#4a7fa5" stroke-width="1.5"/>' % (a, b))
    return F.render()


def q16():
    A, C, B = (0, 0), (5, 0), (1.8, -2.4); P, Q = (-2.4, -1.8), (-.6, -4.2); R_, S_ = (4.2, -5.6), (7.4, -3.2)
    F = fr([(0, 5), P, R_, S_], (), 450); F.poly([A, (0, 5), P], SKY); poly(F, A, C, (5, 5), (0, 5)); poly(F, A, B, Q, P); poly(F, B, C, S_, R_); lines(F, (0, 5), P); right_mark(F, B, A, C, .32)
    F.pt(A, "A", "rb", -5, -4); F.pt(C, "C", "lb", 5, -4); F.pt(B, "B", "ct", 0, 12); dims(F, A, C, "5", B, .16); F.lab(lerp(A, B, .5), "3", "lb", 7, -1); F.lab(lerp(B, C, .5), "4", "rb", -4, -6); return F.render()


def q17():
    B, C = (0, 0), (10, 0); A = apex(B, C, 4, 8); H = (A[0], 0); G = cen(A, B, C); dl = [(A, B, "4", G), (A, C, "8", G), (B, C, "10", G)]
    F = fr([A, B, C], dl, 470); poly(F, A, B, C); lines(F, A, H); right_mark(F, H, A, C, .4); names(F, G, (A, "A"), (B, "B"), (C, "C")); F.pt(H, "H", "rb", -5, -4); dall(F, dl); return F.render()


def q18():
    A, B, C, D = (0, 0), (8, 0), (0, 6), (3.2, 3.6); dl = [(A, B, "8", C), (A, C, "6", B)]
    F = fr([A, B, C], dl, 430); poly(F, A, B, C); lines(F, A, D); right_mark(F, A, B, C, .4); ang(F, A, B, D, r"\theta", r=36, far=18); F.pt(A, "A", "rt", -4, 4); F.pt(B, "B", "lc", 7, 0); F.pt(C, "C", "cb", 0, -6); F.pt(D, "D", "lb", 5, -4); dall(F, dl); return F.render()


def q21():
    A, B, C = (0, 0), (2, 0), polar((0, 0), 3, 30); P = lerp(B, C, .55); Mm = (P[0], 0); N = foot(P, A, C); dl = [(A, B, "2", C), (A, C, "3", B, .3)]
    F = fr([A, (3, 0), C], dl, 470); F.seg(B, (3, 0), LN); poly(F, A, B, C); lines(F, Mm, P, N); right_mark(F, Mm, P, (3, 0), .1); right_mark(F, N, P, A, .1); ang(F, A, B, C, r"30^{\circ}", r=44, far=58)
    F.pt(A, "A", "rc", -7, 0); F.pt(B, "B", "ct", -2, 7); F.pt(Mm, "M", "ct", 4, 7); F.pt(C, "C", "lb", 5, -3); F.pt(P, "P", "lc", 8, 2); F.pt(N, "N", "rb", 2, -7); dall(F, dl); return F.render()


def q23():
    s = math.sqrt(100 + 48 * s3); B, C, A = (0, 0), (s, 0), (s / 2, s * s3 / 2); P = apex(B, C, 8, 10)
    F = fr([A, B, C], (), 390); poly(F, A, B, C); lines(F, A, P, B); lines(F, P, C); dot(F, P, R_END); names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(P, "P", "ct", 0, 9)
    F.lab(lerp(A, P, .5), "6", "lc", 7, 0); F.lab(lerp(B, P, .5), "8", "lt", 5, 3); F.lab(lerp(P, C, .5), "10", "lb", 3, -4); return F.render()


def q24():
    A, B, C = (0, 0), (-1.25, -1.1), (1.05, -1.35); ex = lambda p, q: (2 * q[0] - p[0], 2 * q[1] - p[1]); A1, B1, C1 = ex(B, C), ex(C, A), ex(A, B)
    F = fr([A1, B1, C1], (), 470); poly(F, A1, B1, C1); poly(F, A, B, C); F.dashed(C, A1); F.dashed(A, B1); F.dashed(B, C1)
    for n, L in ((1, ((A, B), (B, C1))), (2, ((B, C), (C, A1))), (3, ((C, A), (A, B1)))):
        for p, q in L: tick(F, p, q, n, 6)
    F.pt(A, "A", "lb", 7, -3); F.pt(B, "B", "rb", -5, -4); F.pt(C, "C", "ct", -4, 9); G = cen(A1, B1, C1)
    for p, n in ((A1, "A"), (B1, "B"), (C1, "C")): name(F, p, n, G, 5, 1)
    return F.render()


def q28():
    r2 = math.sqrt(2); B, C = (0, 0), (r2, 0); A = apex(B, C, 1, r2); G = cen(A, B, C); dl = [(A, B, "1", G), (A, C, r"\sqrt{2}", G)]
    F = fr([A, B, C], dl, 370); poly(F, A, B, C); names(F, G, (A, "A"), (B, "B"), (C, "C")); dall(F, dl); return F.render()


def q29():
    d = (.85, .72); up = lambda p: (p[0] + d[0], p[1] + d[1]); A, B, E, X = (0, 2), (2, 2), (0, 0), (2, 0); D, C, H, G = up(A), up(B), up(E), up(X); I = (1, 0)
    F = fr([E, C], (), 350); F.poly([A, I, G], SKY); poly(F, A, B, X, E); lines(F, A, D, C, G, X, wd=STROKE); lines(F, B, C, wd=STROKE)
    for p in (D, E, G): F.dashed(H, p)
    lines(F, A, I, G, A); F.pt(A, "A", "rc", -7, 0); F.pt(B, "B", "rb", -5, -3); F.pt(C, "C", "lb", 4, -4); F.pt(D, "D", "rb", -4, -4); F.pt(E, "E", "rt", -4, 4); F.pt(X, "F", "lt", 4, 5); F.pt(G, "G", "lc", 7, 0); F.pt(H, "H", "lb", 5, -5); F.pt(I, "I", "ct", 0, 8)
    return F.render()


def q33():
    B, A, H, C = (0, 0), (2, 2 * s3), (2, 0), (2 + 2 * math.sqrt(6), 0); dl = [(A, B, "4", C)]
    F = fr([A, B, C], dl, 420); poly(F, A, B, C); lines(F, A, H); right_mark(F, H, A, C, .28); ang(F, B, A, C, r"\dfrac{\pi}{3}", r=26, far=38); F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rt", -4, 3); F.pt(C, "C", "lt", 4, 3); F.pt(H, "H", "ct", 0, 8); dall(F, dl); return F.render()


def q36():
    O, D, C = (0, 0), (6, 0), (4.1, 3.3); A, B = lerp(O, C, .75), lerp(O, D, 2 / 3)
    F = fr([O, D, C], (), 420); F.poly([A, B, D, C], SKY); poly(F, O, D, C); lines(F, A, B); F.pt(O, "O", "rc", -7, 0); F.pt(D, "D", "lc", 7, 0); F.pt(C, "C", "cb", 0, -6); F.pt(A, "A", "rb", -4, -5); F.pt(B, "B", "ct", 0, 8); return F.render()


def q37():
    h = 1.5 * s3; A, B, C, D = (1.5, h), (0, 0), (5, 0), (6.5, h); r = s3 / 2; I = (4.5, r); G = cen(A, B, C, D); dl = [(A, B, "3", G), (A, D, "5", G)]
    F = fr([A, B, C, D], dl, 470); disk(F, I, r, SKY); poly(F, A, B, C, D); lines(F, B, D); circle(F, I, r); ang(F, A, B, D, r"120^{\circ}", r=20, far=24); names(F, G, (A, "A"), (B, "B"), (C, "C"), (D, "D")); dall(F, dl); return F.render()


def q38():
    B, C = (-3, 0), (3, 0); b, c = math.radians(78), math.radians(72); AB = 6 * math.sin(c) / .5; A = (B[0] + AB * math.cos(b), AB * math.sin(b)); D, E = foot(B, A, C), foot(C, A, B)
    F = frame([(-3, -3), A, (3, 3)], L=560, m=(60, 44, 60, 30)); circle(F, (0, 0), 3); poly(F, A, B, C); lines(F, B, D, E); dot(F, (0, 0), R_END); right_mark(F, D, B, A, .4); ang(F, A, B, C, r"30^{\circ}", r=40, far=92)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(D, "D", "lc", 8, 0); F.pt(E, "E", "rc", -8, 0); dims(F, B, C, "6", A, .22); return F.render()


def q39():
    y = 2.4 + math.sqrt(5.76 - 5); x, z = 1.2, 4.8 - y; B, C = (0, 0), (y + z, 0); A = apex(B, C, x + y, x + z); I = (y, 1); D, E, X = lerp(B, A, y / (x + y)), (y, 0), lerp(C, A, z / (x + z))
    F = fr([A, B, C], (), 470); poly(F, A, B, C); circle(F, I, 1); lines(F, D, E, X, D); names(F, I, (A, "A"), (B, "B"), (C, "C")); F.pt(D, "D", "rb", -5, -4); F.pt(E, "E", "ct", 0, 8); F.pt(X, "F", "lb", 5, -3)
    F.lab(lerp(E, X, .5), "d", "rb", -5, 0); F.lab(lerp(D, X, .5), "e", "ct", 0, 6); F.lab(lerp(D, E, .5), "f", "lc", 7, 2); return F.render()


def q40():
    B, C, A = (0, 0), (4, 0), (2, 2 / s3); P = lerp(C, A, .5); dl = [(B, C, "4", A)]
    F = fr([A, B, C], dl, 450); poly(F, A, B, C); lines(F, B, P); ang(F, A, B, C, r"120^{\circ}", r=20, far=20); names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C")); F.pt(P, "P", "lb", 5, -4); dall(F, dl); return F.render()


# ---------------------------------------------------------------- 개념
T = (polar((0, 0), 1, 68), polar((0, 0), 1, 213), polar((0, 0), 1, -33))


def c1():
    A, B, C = T; O = (0, 0); F = frame([(-1, -1), (1, 1)], L=330, m=(50, 44, 50, 44)); circle(F, O, 1); poly(F, A, B, C); lines(F, O, C); dot(F, O, R_END); names(F, O, (A, "A"), (B, "B"), (C, "C")); F.pt(O, "O", "rb", -4, -5)
    F.lab(lerp(O, C, .5), "R", "lb", 2, -5); F.lab(lerp(B, C, .5), "a", "ct", 0, 7); F.lab(lerp(A, C, .5), "b", "lc", 7, 0); F.lab(lerp(A, B, .5), "c", "rb", -5, -3); return F.render()


def c2():
    O = (0, 0); A, B, C = T; A2 = (-B[0], -B[1]); F = frame([(-1, -1), (1, 1)], L=330, m=(50, 44, 60, 44)); circle(F, O, 1); F.poly([A, B, C], SKY); poly(F, A, B, C); lines(F, B, A2, C); dot(F, O, R_END); right_mark(F, C, B, A2, .1)
    names(F, O, (A, "A"), (B, "B"), (C, "C")); F.lab(A2, r"\mathrm{A}'", "lb", 6, -3); F.pt(O, "O", "rb", -4, -5); ang(F, A, B, C, None, r=20); ang(F, A2, B, C, None, r=20); F.lab(lerp(B, C, .5), "a", "ct", 0, 7); F.lab(lerp(B, O, .5), "2R", "lt", 4, 3); return F.render()


def c3():
    B, C, A = (0, 0), (5, 0), (3.4, 3.3); F = fr([A, B, C], (), 330); poly(F, A, B, C); G = cen(A, B, C); names(F, G, (A, "A"), (B, "B"), (C, "C")); ang(F, A, B, C, None, r=20)
    F.lab(lerp(B, C, .5), "a", "ct", 0, 7); F.lab(lerp(A, C, .5), "b", "lc", 8, -2); F.lab(lerp(A, B, .5), "c", "rb", -5, -3); return F.render()


def c4():
    B, C = (0, 0), (5, 0); A = apex(B, C, 5, 4.1); a, b, c = 5, 4.1, 5; s = (a + b + c) / 2; I = ((a * A[0] + b * B[0] + c * C[0]) / (2 * s), a * A[1] / (2 * s)); r = I[1]
    F = fr([A, B, C], (), 330); poly(F, A, B, C); circle(F, I, r); lines(F, I, (I[0], 0)); right_mark(F, (I[0], 0), I, C, .25); dot(F, I, R_END); names(F, I, (A, "A"), (B, "B"), (C, "C")); F.pt(I, "I", "cb", 0, -6); F.lab((I[0], r / 2), "r", "rc", -6, 0)
    F.lab(lerp(B, C, .5), "a", "ct", 0, 7); F.lab(lerp(A, C, .5), "b", "lc", 8, -2); F.lab(lerp(A, B, .5), "c", "rb", -5, -3); return F.render()


def c5():
    A, B, C, D = (1.3, 2.2), (0, 0), (4, 0), (5.3, 2.2); F = fr([A, B, C, D], (), 360); F.poly([A, B, C, D], SKY); poly(F, A, B, C, D); ang(F, B, A, C, r"\theta", r=26, far=16); names(F, cen(A, C), (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    F.lab(lerp(B, C, .5), "a", "ct", 0, 7); F.lab(lerp(A, B, .5), "b", "rb", -5, -2); return F.render()


def c6():
    A, B, C, D = (1.2, 2.9), (0, 0), (4.4, .2), (4.0, 2.5); t = lambda: None
    d1, d2 = (C[0] - A[0], C[1] - A[1]), (D[0] - B[0], D[1] - B[1]); k = ((B[0] - A[0]) * d2[1] - (B[1] - A[1]) * d2[0]) / (d1[0] * d2[1] - d1[1] * d2[0]); X = lerp(A, C, k)
    F = fr([A, B, C, D], (), 340); F.poly([A, B, C, D], SKY); poly(F, A, B, C, D); lines(F, A, C); lines(F, B, D); ang(F, X, C, D, r"\theta", r=20, far=16); names(F, X, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    F.lab(lerp(A, X, .45), "p", "lb", 5, -2); F.lab(lerp(B, X, .5), "q", "rb", -4, -3); return F.render()


FIGS = {}
for n, w in dict(q05=12000, q06=12500, q07=13500, q08=11000, q09=14500, q12=19000, q13=18500, q14=18000, q16=15000, q17=18500, q18=14500, q21=17000, q23=13500, q24=17500, q28=13500, q29=13500, q33=15000, q36=15500, q37=17500, q38=9500, q39=18500, q40=16000,
                 c1=10500, c2=11000, c3=10500, c4=10500, c5=12000, c6=11500).items():
    FIGS["tf10_%s.png" % n] = (bold(globals()[n]), w, True)

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf10_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = shoot(n, fn, w, chk, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
