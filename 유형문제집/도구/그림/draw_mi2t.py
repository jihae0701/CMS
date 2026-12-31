# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 본책에 더한 교과서 유형 문제 그림(숫자를 바꾼 새 문제, 2026-12-31).
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_mi2t.py [이름 …] → 도구/그림/mi2t_<이름>.png, 폭 mi2t_widths.json
값(개형): a15 n=0.95(y는 0.5배) / a16 n=1(원 √13) 꼴로 P(3,2) / a31 k=1.6 / a43 AB=4, BC=5√2, 각 ABC=45° / a44 α=127°, β=67° / a54 x:y=5:12는 너무 가팔라 7:10 개형
a73 θ=115°(답 120°와 다르게) / a78 5:12 / a101 θ_k=52°
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import draw_mi2m as D
from draw_mi2m import *
M = D.M


def rn(n): return "%s_{\\mathit{n}}" % n
def rk(n): return "%s_{\\mathit{k}}" % n


def a15():
    n = 0.95; f = lambda x: 4 ** x; g = lambda x: 2 ** x
    F = Frame((-1.3, 2.3), (-0.7, 5.6), 105, 66, (30, 20, 120, 40))
    P, Q = (n, f(n)), (n, g(n)); F.poly([(0, 0), P, Q], SKY); F.axes()
    graph(F, f, -1.3, 1.2); graph(F, g, -1.3, 2.0); lines(F, (0, 0), P); lines(F, (0, 0), Q); F.seg((n, -0.5), (n, 5.5))
    dot(F, P); dot(F, Q)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(P, rn("P"), "rb", -8, -2); F.pt(Q, rn("Q"), "lt", 8, 4)
    F.lab((1.2, f(1.2)), "y=4^{x}", "lc", 8, 0); F.lab((2.0, g(2.0)), "y=2^{x}", "lc", 6, 0); F.lab((n, -0.5), "x=n", "ct", 0, 4)
    return F.render()


def a16():
    P = (3.0, 2.0); r = math.hypot(*P); q = r * r / P[0]
    F = Frame((-4.6, 6.0), (-4.5, 5.6), 46, 46, (30, 20, 130, 30)); F.poly([(0, 0), P, (q, 0)], SKY); F.axes()
    circle(F, (0, 0), r); y = lambda x: (r * r - P[0] * x) / P[1]
    F.seg((0.75, y(0.75)), (5.4, y(5.4))); lines(F, (0, 0), P); dot(F, P); dot(F, (q, 0))
    F.pt((0, 0), "O", "rt", -6, 6); F.lab(P, r"\mathrm{P}_{n}(3^{n},\ 2)", "lb", 8, -2); F.pt((q, 0), rn("Q"), "lb", 12, -4)
    F.lab((0.9, -3.5), "x^{2}+y^{2}=9^{n}+4", "lt", 0, 4)
    return F.render()


def a28():
    r = 1.0; g = 0.75; L = 2 * r + g
    F = Frame((-1.05, 3 * L - 0.1), (-1.05, 1.05), 100, 100, (16, 16, 16, 16))
    def put(cx, lev):
        cs = [(cx, 0.0, r)]; allc = list(cs)
        for _ in range(lev):
            cs = [(c + s * q / 2, 0.0, q / 2) for c, _, q in cs for s in (-1, 1)]; allc += cs
        from draw_alg7 import disk
        for c, y, q in cs: disk(F, (c, y), q, SKY)
        for c, y, q in allc: circle(F, (c, y), q)
    for i in range(3): put(i * L, i)
    lines(F, (0, 0), (r, 0)); dot(F, (0, 0)); dims(F, (0, 0), (r, 0), "8", (0.5, -1), 0.3)
    for i in range(2): arrow(F, (i * L + r + 0.14, 0), (i * L + r + g - 0.14, 0))
    arrow(F, (2 * L + r + 0.14, 0), (2 * L + r + g - 0.14, 0)); hdots(F, (2 * L + r + g + 0.05, 0), 0.13)
    return F.render()


def a31():
    k = 1.6; f = lambda x: 5 ** (-x) - 1; g = lambda x: 5 ** x - 1; b = math.log(k + 1, 5)
    F = Frame((-1.75, 1.75), (-1.35, 3.6), 130, 66, (200, 90, 130, 30)); F.axes()
    graph(F, f, -0.88, 1.5); graph(F, g, -1.5, 0.88); F.seg((-1.45, k), (1.45, k)); F.seg((b, -1.25), (b, 3.3))
    A, B, C = (-b, k), (b, k), (b, f(b)); [dot(F, p) for p in (A, B, C)]
    F.pt((0, 0), "O", "rt", -5, 22); F.pt(A, "A", "rt", -12, 6); F.pt(B, "B", "lt", 8, 6); F.pt(C, "C", "lt", 8, 6)
    F.lab((-0.88, f(-0.88)), r"y=\left(\frac{1}{5}\right)^{x}-1", "rb", 8, -8); F.lab((0.88, g(0.88)), "y=5^{x}-1", "lb", -4, -8); F.lab((1.45, k), "y=k", "lc", 6, 0)
    return F.render()


def a43():
    s = math.sqrt(.5); B, C, A = (0, 0), (5 / s, 0), (4 * s, 4 * s)
    C = (5 * math.sqrt(2), 0); t = 3 / 5.0; x = (4 * s + (4 * s) * 0) ; k = (A[1]) / (A[0] - C[0]); xd = -k * C[0] / (t - k); Dp = (xd, t * xd)
    F = frame([A, B, C], L=440, m=(60, 60, 60, 100)); F.poly([A, B, C], SKY); tri(F, A, B, C); lines(F, B, Dp); dot(F, Dp)
    dims(F, A, B, "4", C, 0.2); dims(F, B, C, r"5\sqrt{2}", A, 0.2)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -4, 2); F.pt(C, "C", "lt", 4, 2); F.pt(Dp, "D", "lb", 6, -4)
    return F.render()


def a44():
    P = lambda d: (math.cos(math.radians(d)), math.sin(math.radians(d)))
    al = 126.9; be = 67.4; c0 = 212.0                      # C에서 시계 반대로 D: 호 CD=2·∠DAC, 호 DA=2β, 호 ABC=360-2α
    C = P(c0); Dd = c0 + 2 * (al - be); Dq = P(Dd); A = P(Dd + 2 * be); B = P(Dd + 2 * be + (360 - 2 * al) * 0.45)
    F = frame([(-1, -1), (1, 1)], L=400, m=(50, 50, 50, 50)); circle(F, (0, 0), 1); lines(F, A, B, C, Dq, A); lines(F, A, C)
    ang(F, B, A, C, r"\alpha", r=26, far=22); ang(F, C, A, Dq, r"\beta", r=34, far=22)
    for p, n in ((A, "A"), (B, "B"), (C, "C"), (Dq, "D")): D7(F, p, n)
    return F.render()


def D7(F, p, n):
    from draw_alg7 import name
    name(F, p, n, (0, 0), 8)


def a54():
    x, y = 7.0, 9.6; O_, A, B = (0, 0), (-x, 0), (0, y)
    F = Frame((-9.6, 2.2), (-1.6, 11.4), 38, 38, (20, 20, 30, 20)); w = 1.1
    F.poly([(0, -w), (w, -w), (w, 11), (0, 11)], "#ececec"); F.poly([(-9.2, -w), (w, -w), (w, 0), (-9.2, 0)], "#ececec")
    F.seg((-9.2, 0), (0, 0)); F.seg((0, 0), (0, 11)); F.seg(A, B, STROKE * 1.6); right_mark(F, O_, A, B, 0.6)
    dims(F, A, B, r"13\,\mathrm{m}", (0, 0), 0.2); dims(F, A, O_, r"x\,\mathrm{m}", (-3, -9), 0.2); dims(F, O_, B, r"y\,\mathrm{m}", (9, 5), 0.2)
    return F.render()


def a73():
    th = math.radians(115); d = (2 * math.cos(PI - th), 2 * math.sin(PI - th)); A, B = (-1, 0), (1, 0); C, E = (1 + d[0], d[1]), (-1 - d[0], d[1])
    F = Frame((-3.3, 3.3), (-0.95, 2.1), 80, 80, (20, 30, 20, 20)); g = 3.1
    F.poly([(-g, d[1]), E, A, B, C, (g, d[1]), (g, -0.85), (-g, -0.85)], "#ececec"); F.poly([E, A, B, C], SKY)
    lines(F, (-g, d[1]), E); lines(F, C, (g, d[1])); lines(F, E, A, B, C, wd=STROKE); F.dashed(E, C)
    ang(F, A, E, B, r"\theta", r=22, far=22); ang(F, B, A, C, r"\theta", r=22, far=22)
    dims(F, A, B, r"2\,\mathrm{m}", (0, 3), 0.2); dims(F, E, A, r"2\,\mathrm{m}", (0, 1), 0.25); dims(F, B, C, r"2\,\mathrm{m}", (0, 1), 0.25)
    return F.render()


def a78():
    h = 5.0; P, O_, S = (0, h), (0, 0), (12, 0)
    F = Frame((-3.6, 14.6), (-1.7, 6.6), 38, 38, (20, 20, 20, 20))
    F.poly([(-3.2, -1.5), (0, -1.5), (0, h), (-3.2, h)], "#ececec"); F.poly([(0, -1.5), (14.3, -1.5), (14.3, 0), (0, 0)], SKY)
    F.seg((-3.2, h), P); F.seg(P, (0, -1.5)); F.seg((0, 0), (14.3, 0))
    F.poly([(11.9, 0.42), (14.1, 0.42), (13.6, -0.42), (12.4, -0.42)], "#ffffff"); lines(F, (11.9, 0.42), (14.1, 0.42), (13.6, -0.42), (12.4, -0.42), (11.9, 0.42), wd=STROKE)
    lines(F, P, (11.9, 0.42)); dot(F, P); dims(F, O_, P, r"5\,\mathrm{m}", (6, 2), 0.2); arrow(F, (10.9, -0.75), (8.3, -0.75))
    F.lab((6.3, 2.75), r"줄", "lb", 6, -2) if 0 else None
    return F.render()


def a101():
    th = math.radians(52); r = 4.0; O_, A, B = (0, 0), (r, 0), (0, r); P = (r * math.cos(th), r * math.sin(th)); q = r * math.cos(th); Q = (q * math.cos(th), q * math.sin(th))
    F = frame([O_, A, B], L=420, m=(56, 56, 56, 70)); F.poly([O_, A, Q], SKY); D.arc(F, O_, r, 0, 90); lines(F, B, O_, A); lines(F, O_, P); lines(F, Q, A)
    right_mark(F, O_, A, B, 0.22); right_mark(F, Q, O_, A, 0.22); dims(F, O_, A, "4", (2, 3), 0.2)
    F.pt(O_, "O", "rt", -4, 2); F.pt(A, "A", "lt", 4, 2); F.pt(B, "B", "rb", -4, -2); F.pt(P, rk("P"), "lb", 4, -4); F.pt(Q, rk("Q"), "rb", -8, -4)
    return F.render()


FIG = {k: v for k, v in list(globals().items()) if k[0] == "a" and k[1:].isdigit() and callable(v)}
SCALE = {"a28": 1.55, "a78": 1.25, "a73": 1.1, "a54": .9, "a44": .85, "a101": .85}

if __name__ == "__main__":
    M.AX_PAST = 22 + D.AX_MORE; BASE = int(M.LONG_SIDE * 1.15)
    wf = os.path.join(HERE, "mi2t_widths.json"); W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIG:
        M.LONG_SIDE = int(BASE * SCALE.get(n, 1)); W[n] = M.fit_shoot("mi2t_%s.png" % n, D.bold(FIG[n]), None, HERE); print(n, W[n])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
