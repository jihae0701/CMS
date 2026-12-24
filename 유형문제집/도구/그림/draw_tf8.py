# -*- coding: utf-8 -*-
"""TF 대수 실전 8단원 '삼각함수' 문제·개념 그림 (2026-12-24).
python 도구/그림/draw_tf8.py [이름 …] → 도구/그림/tf8_*.png, 문서 폭은 tf8_widths.json
원본의 스캔 그림을 그림 규칙대로 다시 그림(번호는 원본 번호). 해설 그림은 원본 그대로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold
from draw_tf6 import shoot
from mathfig import dot, right_mark, DASH, STROKE, LN
from extras import pointer, R_END
from draw_alg7 import polar, lerp, dist, apex, foot, circle, disk, lines, name, names, ang, dims
from draw_sky5 import arcpx, labpx, ray, ell, arc, sector
from draw2_1 import tick
SKY = "#d6ecfb"
MG = (70, 50, 70, 50)
s36 = math.sin(math.radians(36))


def box(xr, yr, s, m=MG): return Frame(xr, yr, s, s, m)


def bez(F, p0, p1, p2, p3, extra="", wd=None):
    P = [F.P(*p) for p in (p0, p1, p2, p3)]
    F.svg.append('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="%s" %s/>' % (sum(P, ()) + (wd or STROKE, extra)))


def cone(F, r, h, ry):
    t = math.degrees(math.asin(ry / h))
    a = (r * math.cos(math.radians(t)), ry * math.sin(math.radians(t)))
    ell(F, (0, 0), r, ry, 180 - t, 360 + t); ell(F, (0, 0), r, ry, t, 180 - t, DASH, wd=1.5)
    F.seg((0, h), a, STROKE); F.seg((0, h), (-a[0], a[1]), STROKE)


def q06():
    F = box((-1.2, 1.2), (-.4, 2.95), 110)
    O, A, B, C = (0, 2.83), (-1, 0), (1, 0), (.5, 1.415)
    cone(F, 1, 2.83, .26)
    bez(F, A, (-.55, -.02), (.5, .72), C); bez(F, A, (-.74, .62), (.12, 1.62), C, DASH, 1.5)
    F.pt(O, "O", "cb", 0, -6); F.pt(A, "A", "rc", -8, 2); F.pt(B, "B", "lc", 8, 2); F.pt(C, "C", "lc", 8, -2); dot(F, C, R_END)
    dims(F, O, A, "20", (1, 1.4))
    return F.render()


def q09():
    t = 66.8; r = 1
    C, A, E, B = (0, 0), (0, -1), (0, 1), (-math.tan(math.radians(t)), -1)
    F_, D = polar(C, 1, 270 - t), polar(C, 1, 90 - t)
    F = box((-2.4, 1.1), (-1.1, 1.1), 105)
    sector(F, C, 1, 90 - t, 90, SKY)
    F.poly([B, A] + [polar(C, 1, 270 - t * i / 40) for i in range(41)], SKY)
    circle(F, C, 1); lines(F, B, A, E, F_); lines(F, B, D); dot(F, C, R_END)
    F.pt(A, "A", "ct", 0, 7); F.pt(B, "B", "rc", -7, 0); F.pt(E, "E", "cb", 0, -6); F.pt(D, "D", "lb", 6, -2); F.pt(F_, "F", "rb", -5, -4); F.pt(C, "C", "lt", 7, 5)
    ang(F, E, F_, A, r"\dfrac{\theta}{2}", r=34, far=70)
    return F.render()


def q12():
    O = (0, 0); A, B = polar(O, 4, 18), polar(O, 4, 138)
    F = box((-3.1, 4), (-.2, 4.1), 48)
    F.poly([polar(O, 4, 18 + 120 * i / 100) for i in range(101)], SKY)
    arc(F, O, 4, 18, 138); lines(F, O, A, B, O)
    F.pt(O, "O", "ct", 0, 7); F.pt(A, "A", "lc", 7, 0); F.pt(B, "B", "rc", -7, 0)
    return F.render()


def q13():
    r, h = 17.3, 10
    F = box((-19, 19), (-9, 14.5), 11, (40, 30, 40, 50))
    ell(F, (0, 0), r, 3.4, 180, 360); ell(F, (0, 0), r, 3.4, 0, 180, DASH, wd=1.5)
    lines(F, (-r, 0), (0, h), (r, 0)); F.seg((0, 14), (0, h)); F.seg((0, h), (0, -8.5), LN)
    dims(F, (-r, 0), (0, h), r"20\,\mathrm{m}", (0, 0))
    ang(F, (0, h), (-r, 0), (0, 0), r"60^{\circ}", r=26, far=42)
    dot(F, (-r, 0), R_END)
    P = [(1.12 * r * math.cos(math.radians(a)), 1.5 * 3.4 * math.sin(math.radians(a))) for a in range(196, 226, 2)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="1.6" marker-end="url(#ar)"/>' % " ".join("%.1f,%.1f" % F.P(*p) for p in P))
    F.lab((0, -8.5), r"\text{회전축}", "ct", 0, 6)
    return F.render()


def q14():
    F = box((-3.2, 3.2), (-1, 9.7), 26)
    cone(F, 3, 9.54, .8); dims(F, (0, 9.54), (3, 0), "10", (-2, 3))
    return F.render()


def q15():
    R = 2.828; O, A, B, H = (0, 0), (R, 0), polar((0, 0), R, 60), (R / 2, 0)
    F = box((-.2, 3), (-.2, 2.7), 85)
    lines(F, O, A); lines(F, B, O); lines(F, B, H); arc(F, O, R, 0, 60); right_mark(F, H, O, B, .16)
    ang(F, O, A, B, r"\dfrac{\pi}{3}", r=26, far=48)
    F.pt(O, "O", "rt", -4, 4); F.pt(A, "A", "lt", 4, 4); F.pt(B, "B", "cb", 0, -6); F.pt(H, "H", "ct", 0, 8)
    dims(F, B, H, r"\sqrt{6}", (2.6, .8), .13)
    return F.render()


def q24():
    A, B, C, D, P, Q = (0, 2), (0, 0), (2, 0), (2, 2), (1, 0), (2, 1)
    F = box((-.1, 2.1), (-.1, 2.1), 115)
    lines(F, A, B, C, D, A); lines(F, P, A, Q)
    for p, q in ((B, P), (P, C)): tick(F, p, q, 2, 6)
    for p, q in ((C, Q), (Q, D)): tick(F, p, q, 1, 6)
    ang(F, A, P, Q, r"2\theta", r=30, far=62)
    for p, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): name(F, p, n, (1, 1))
    F.pt(P, "P", "ct", 0, 8); F.pt(Q, "Q", "lc", 8, 0)
    return F.render()


def q25():
    O = (0, 0); A, B, C = (-1, 0), polar(O, 1, 48), polar(O, 1, -48)
    F = box((-1.1, 1.1), (-1.1, 1.1), 125)
    circle(F, O, 1); lines(F, A, B, C, A); lines(F, O, B); dot(F, O, R_END)
    tick(F, A, B, 2, 6); tick(F, A, C, 2, 6); names(F, O, (A, "A"), (B, "B"), (C, "C"))
    F.lab(lerp(O, B, .5), "r", "lt", 4, 3)
    return F.render()


def q26():
    r = 2 * s36 / (1 - s36); d = r + 2
    F = box((-7.8, 7.8), (-7.8, 7.8), 21)
    circle(F, (0, 0), 2)
    for k in range(5): circle(F, polar((0, 0), d, 54 + 72 * k), r)
    c = polar((0, 0), d, 54); e = polar(c, r, 54)
    dot(F, (0, 0), R_END); dot(F, c, R_END); F.seg((0, 0), (2, 0)); F.seg(c, e)
    F.lab((1, 0), "2", "cb", 0, -4); F.lab(lerp(c, e, .5), "r", "lt", 4, 2)
    return F.render()


def q27():
    a = 24; B, C, A, D = (0, 0), (2, 0), (2, 2), (2, 2 * math.tan(math.radians(a)))
    F = box((-.2, 2.3), (-.3, 2.1), 105)
    lines(F, A, B, C, A); lines(F, B, D); right_mark(F, C, B, A, .13)
    ang(F, B, C, D, r"\alpha", r=48, far=64); arcpx(F, B, a, 45, 40)
    X, Y = F.P(*B); F.labels.append((X + 6, Y - 78, r"\dfrac{\pi}{4}-\alpha", M.FONT, "rc")); q = polar(B, 40 / F.sx, 36); pointer(F, (X + 10, Y - 72), q, -.2)
    F.pt(A, "A", "lb", 4, -4); F.pt(B, "B", "rt", -4, 4); F.pt(C, "C", "lt", 5, 4); F.pt(D, "D", "rb", -5, -4)
    dims(F, B, C, "2", A); dims(F, C, A, "2", B)
    return F.render()


def q28():
    ab, ad = 4 * math.sqrt(3), 4 * math.sqrt(2)
    A, B, C, D, E, X = (0, ab), (0, 0), (4, 0), (0, ab - ad), (ad, ab - ad), (ad / math.sqrt(3), ab - ad)
    F = box((-.2, 5.9), (-.2, 7.1), 42)
    F.poly([A, D, X], SKY); lines(F, A, B, C, A); lines(F, D, E, A); right_mark(F, B, A, C, .3); right_mark(F, D, A, E, .3)
    ang(F, C, A, B, r"60^{\circ}", r=20, far=36); ang(F, E, A, D, r"45^{\circ}", r=26, far=46)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rt", -3, 4); F.pt(C, "C", "lt", 4, 4); F.pt(D, "D", "rc", -7, 0); F.pt(E, "E", "lc", 7, 0); F.pt(X, "F", "lb", 7, -4)
    return F.render()


def q29():
    A, B, C = (.5, .866), (0, 0), (2, 0)
    F = box((-.1, 2.1), (-.2, 1), 150)
    lines(F, A, B, C, A); right_mark(F, A, B, C, .09); ang(F, C, A, B, r"30^{\circ}", r=40, far=62)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rc", -7, 0); F.pt(C, "C", "lc", 7, 0); dims(F, B, C, "2", A, .12)
    return F.render()


def q33():
    F = box((-1.35, 2.15), (-1.4, 1.45), 100)
    O = (0, 0); t = 23
    sector(F, O, 1, 180 + t, 270 - t, SKY); F.axes(); circle(F, O, 1)
    P = [polar(O, 1, a) for a in (t, 180 + t, 90 + t, 270 - t)]
    for i, p in enumerate(P): lines(F, O, p); name(F, p, "P", O, 5, i + 1)
    right_mark(F, O, P[0], P[2], .11); F.pt(O, "O", "lt", 6, 5)
    F.lab((1, 0), r"\mathrm{A}(1,\;0)", "lt", 5, 6); F.lab((-1, 0), "-1", "rb", -5, -4); F.lab((0, 1), "1", "lb", 5, -4); F.lab((0, -1), "-1", "lt", 5, 4)
    return F.render()


def c1():
    F = box((-.5, 5.4), (-.9, 4.2), 40); O, X, P = (0, 0), (5.2, 0), polar((0, 0), 5.2, 43)
    ray(F, O, X); ray(F, O, P); arcpx(F, O, 0, 43, 50)
    F.pt(O, "O", "rt", -8, 6); F.pt(X, "X", "lc", 6, 0); F.pt(P, "P", "lb", 4, -2); labpx(F, O, 21, 64, r"\alpha", "lc")
    F.lab(polar(O, 3.4, 43), r"\text{동경}", "rb", -8, -4); F.lab((3.6, 0), r"\text{시초선}", "ct", 0, 10)
    return F.render()


def c2():
    O = (0, 0); A, B = (3, 0), polar(O, 3, 62)
    F = box((-.2, 3.2), (-.3, 2.9), 62); F.poly([O] + [polar(O, 3, 62 * i / 60) for i in range(61)], SKY)
    lines(F, B, O, A); arc(F, O, 3, 0, 62); ang(F, O, A, B, r"\theta", r=24, far=38)
    F.lab(polar(O, 2.0, 33), "S", "cc"); F.lab(polar(O, 3, 31), "l", "lb", 6, -2); F.lab((1.5, 0), "r", "ct", 0, 7); F.lab(lerp(O, B, .5), "r", "rb", -5, -3)
    F.pt(O, "O", "rt", -5, 4); F.pt(A, "A", "lt", 4, 4); F.pt(B, "B", "cb", 0, -6)
    return F.render()


def c3():
    F = box((-1.4, 1.75), (-1.35, 1.6), 72); F.axes(); O = (0, 0); P = polar(O, 1, 52)
    circle(F, O, 1); lines(F, O, P); F.dashed(P, (P[0], 0)); F.dashed(P, (0, P[1])); arcpx(F, O, 0, 52, 20); labpx(F, O, 24, 36, r"\theta")
    dot(F, P, R_END); F.lab(P, r"\mathrm{P}(x,\;y)", "lb", 6, -4); F.lab((P[0], 0), "x", "ct", 0, 6); F.lab((0, P[1]), "y", "rc", -7, 0); F.pt(O, "O", "rt", -5, 5)
    F.lab((1, 0), "r", "lt", 5, 5); F.lab((-1, 0), "-r", "rt", -4, 5); F.lab((0, 1), "r", "rb", -6, -4); F.lab((0, -1), "-r", "rt", -5, 4)
    return F.render()


def c4():
    F = box((-1.5, 1.7), (-1.35, 1.55), 72); F.axes(); F.pt((0, 0), "O", "rt", -5, 5)
    for x, y, a, b in ((.85, .8, r"\text{모두}", "+"), (-.8, .8, r"\sin\theta", r"\text{만 }+"), (-.8, -.7, r"\tan\theta", r"\text{만 }+"), (.85, -.7, r"\cos\theta", r"\text{만 }+")):
        F.lab((x, y), a + (r"\;" if x > 0 and y > 0 else "") + b, "cc")
    return F.render()


FIGS = {}
for n, w in dict(q06=11500, q09=17000, q12=13500, q13=16500, q14=9500, q15=12500, q24=13000, q25=12500, q26=15500, q27=14500, q28=13500, q29=15500, q33=15500, c1=13000, c2=11000, c3=13000, c4=13000).items():
    FIGS["tf8_%s.png" % n] = (bold(globals()[n]), w, True)

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf8_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = shoot(n, fn, w, chk, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
