# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 워크북 문제 그림(숫자를 바꾼 새 문제, 2027-01-01).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_mi2cw.py [이름 …] → 도구/그림/mi2cw_<이름>.png, 폭 mi2cw_widths.json"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import draw_mi2w as W0
from draw_mi2w import *
from draw_mi2m import SKY, ellipse, hdots, arrow, pts
M, D = W0.M, W0.D
C30, S30 = math.cos(PI / 6), math.sin(PI / 6)


def u2a():                          # ∠B=90°, AB=2, BC=3 안의 정사각형 A1, A2, A3, …
    A, B, C = (0, 2), (0, 0), (3, 0); F = frame([A, B, C], L=440, m=(50, 50, 50, 50))
    x, s = 0.0, 1.2; L = []
    for _ in range(3): L.append((x, s)); x += s; s *= 0.6
    for x0, a in L: F.poly([(x0, 0), (x0 + a, 0), (x0 + a, a), (x0, a)], SKY)
    lines(F, A, B, C, A)
    for k, (x0, a) in enumerate(L, 1):
        lines(F, (x0, a), (x0 + a, a), (x0 + a, 0)); F.lab((x0 + a / 2, a / 2), "A_{%d}" % k, "cc")
    hdots(F, (x + 0.07, 0.09), 0.06, 1.8)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rt", -4, 2); F.pt(C, "C", "lt", 4, 2)
    dims(F, A, B, "2", C, 0.2); dims(F, B, C, "3", A, 0.14)
    return F.render()


def u2b():                          # ∠XOY=30°, OY 위에 중심이 있고 OX에 접하는 원 셋
    u = (C30, S30); d = [12, 8, 16 / 3]; e = 20.5
    F = frame([(0, 0), (e, 0), (e * u[0], e * u[1]), (16, 12)], L=640, m=(50, 50, 50, 50))
    lines(F, (0, 0), (e, 0)); lines(F, (0, 0), (e * u[0], e * u[1]))
    for k, v in enumerate(d, 1):
        c = (v * u[0], v * u[1]); arc(F, c, v / 2, 0, 2 * PI); dot(F, c, 3.4)
        F.pt(c, "O_{%d}" % k, *(("lt", 12, 2) if k < 3 else ("rb", 4, -6)))
    ang(F, (0, 0), (1, 0), u, None, r=40); F.lab((2.1, -1.1), r"30^\circ", "ct"); F.leader((1.95, -1.0), (1.45, 0.3))
    F.pt((0, 0), "O", "rc", -8, 0); F.pt((e, 0), "X", "lc", 8, 0); F.pt((e * u[0], e * u[1]), "Y", "lc", 8, 0)
    return F.render()


def u4a():                          # 건물: 거리 6 m, 눈높이 1.5 m, 내려본각 θ, 올려본각 θ+π/4 (개형)
    E, H, B, T, G = (0, 1.9), (6, 1.9), (6, 0), (6, 7.6), (0, 0)
    F = frame([G, B, T, (7.6, 0), (-1, 0)], L=430, m=(50, 40, 50, 50))
    F.poly([B, (7.5, 0), (7.5, 7.6), T], "#e4e4e4"); lines(F, B, (7.5, 0), (7.5, 7.6), T, B)
    for y in (1.3, 2.8, 4.3, 5.8):
        for x in (6.3, 6.95): F.poly([(x, y), (x + .3, y), (x + .3, y + .7), (x, y + .7)], "#ffffff"); lines(F, (x, y), (x + .3, y), (x + .3, y + .7), (x, y + .7), (x, y))
    lines(F, (-0.9, 0), B); lines(F, E, T); lines(F, E, B); F.dashed(E, H)
    lines(F, (0, 1.62), (0, .78), (-.22, 0)); lines(F, (0, .78), (.22, 0)); lines(F, (-.28, 1.0), (0, 1.42), (.28, 1.0)); dot(F, (0, 1.86), 9)
    M.right_mark(F, H, E, T, 0.3)
    ang(F, E, H, B, None, r=62); F.lab((2.3, 1.56), r"\theta", "cc"); ang(F, E, H, T, None, r=44); F.lab((1.5, 2.72), r"\theta+\dfrac{\pi}{4}", "lc", 4, -4)
    dims(F, G, B, r"6\ \mathrm{m}", (3, 5), 0.1)
    dims(F, G, (0, 1.9), r"1.5\ \mathrm{m}", (6, 1), 0.5, extra=34)
    return F.render()


def u4b():                          # 반지름 2인 사분원, A에서 OB에 내린 수선의 발 H, ∠AOB=θ
    t = 0.72; A, H, B, O = (2 * math.cos(t), 2 * math.sin(t)), (2 * math.cos(t), 0), (2, 0), (0, 0)
    F = frame([O, B, (0, 2)], L=340, m=(50, 50, 50, 50)); arc(F, O, 2, 0, PI / 2); lines(F, (0, 2), O, B); lines(F, O, A, H)
    M.right_mark(F, H, O, A, 0.1); ang(F, O, B, A, r"\theta", r=36, far=22)
    F.pt(O, "O", "rt", -4, 2); F.pt(B, "B", "lt", 4, 2); F.pt(A, "A", "lb", 4, -4); F.pt(H, "H", "ct", 0, 8); dims(F, O, (0, 2), "2", (2, 1), 0.2)
    return F.render()


def u4c():                          # 원 x²+y²=4, A(2,0), B, C, 사각형 OABC
    t = 0.72; B, C, A, O = (2 * math.cos(t), 2 * math.sin(t)), (-2 * math.cos(t), 2 * math.sin(t)), (2, 0), (0, 0)
    F = M.Frame((-2.6, 3.2), (-2.5, 2.7), 80, 80, (30, 20, 30, 30)); F.poly([O, A, B, C], SKY); F.axes(); arc(F, O, 2, 0, 2 * PI)
    lines(F, O, A, B, C, O); lines(F, O, B); ang(F, O, A, B, r"\theta", r=36, far=22)
    F.pt(O, "O", "rt", -6, 6); F.pt(A, "A", "lt", 6, 6); F.pt(B, "B", "lb", 4, -2); F.pt(C, "C", "rb", -4, -2); F.lab((1.5, -1.62), "x^2+y^2=4", "lt", 0, 4)
    return F.render()


def u5a():                          # BC=2, ∠B=θ, ∠C=π/4, 높이 f(θ)
    t = 1.13; h = 2 * math.tan(t) / (1 + math.tan(t)); A, B, C, H = (2 - h, h), (0, 0), (2, 0), (2 - h, 0)
    F = frame([A, B, C], L=400, m=(50, 50, 50, 50)); lines(F, A, B, C, A); F.dashed(A, H); M.right_mark(F, H, C, A, 0.09)
    ang(F, B, C, A, r"\theta", r=34, far=22); ang(F, C, A, B, None, r=40); F.lab((1.47, 0.0), r"\dfrac{\pi}{4}", "rb", 0, -5); F.leader((1.49, 0.13), (1.78, 0.09))
    F.lab((2 - h, h * .5), r"f(\theta)", "lc", 8, 0); F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rt", -4, 2); F.pt(C, "C", "lt", 4, 2); dims(F, B, C, "2", (1, 2), 0.16)
    return F.render()


def u5b():                          # y=√(3x), A(t, √(3t)), B
    f = lambda x: math.sqrt(max(3 * x, 0)); t = 2.5; A, B, O = (t, f(t)), (t, 0), (0, 0)
    F = M.Frame((-0.6, 5.0), (-0.6, 4.2), 78, 78, (30, 20, 30, 30)); F.poly([O, A, B], SKY); F.axes(); graph(F, f, 0, 4.5); lines(F, O, A, B); M.right_mark(F, B, O, A, 0.2); dot(F, A, 3.4)
    F.pt(O, "O", "rt", -6, 6); F.pt(A, "A", "rb", -4, -4); F.pt(B, "B", "ct", 0, 8); F.lab((4.0, f(4.0)), r"y=\sqrt{3x}", "rb", -2, -8)
    return F.render()


def u7a():                          # y=2e^x, y=4x, x=k
    f = lambda x: 2 * math.exp(x); k = 1.18
    F = M.Frame((-1.5, 2.4), (-1.0, 8.2), 105, 50, (30, 20, 40, 30)); F.axes(); graph(F, f, -1.4, 1.4); F.seg((-0.2, -0.8), (1.95, 7.8)); F.seg((k, -0.45), (k, 7.9))
    P, Q = (k, f(k)), (k, 4 * k); dot(F, P, 3.4); dot(F, Q, 3.4)
    F.pt((0, 0), "O", "lt", 6, 6); F.pt(P, "P", "rb", -6, 0); F.pt(Q, "Q", "lt", 6, 2); F.lab((k, -0.45), "x=k", "ct", 0, 4); F.lab((-1.0, f(-1.0)), "y=2e^x", "cb", -4, -8); F.lab((1.95, 7.8), "y=4x", "lc", 6, 0)
    return F.render()


def u10a():                         # y=e^x, y=e^{3x}, x=k
    f, g = math.exp, lambda x: math.exp(3 * x); k = 0.62
    F = M.Frame((-1.3, 1.9), (-0.8, 7.9), 125, 50, (30, 20, 40, 30)); F.poly(pts(g, 0, k) + pts(f, k, 0), SKY); F.axes()
    graph(F, f, -1.25, 1.75); graph(F, g, -1.25, 0.675); F.seg((k, -0.45), (k, 7.6))
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((0, 1), "1", "rb", -6, -3); F.lab((k, -0.45), "x=k", "ct", 0, 4); F.lab((1.3, f(1.3)), "y=e^x", "lt", 8, 2)
    F.lab((-0.3, 4.9), "y=e^{3x}", "rc", -4, 0); F.leader((-0.28, 4.9), (0.475, g(0.475)))
    return F.render()


def u10b():                         # y=sin x, y=a cos x, x=π/3 (개형 a=0.66)
    a = 0.66; f, g = math.sin, lambda x: a * math.cos(x); c = math.atan(a); b = PI / 3
    F = M.Frame((-0.75, 3.5), (-0.85, 1.25), 112, 150, (30, 20, 40, 30))
    F.poly([(0, 0)] + pts(g, 0, c) + pts(f, c, 0), SKY); F.poly(pts(f, c, b) + pts(g, b, c), M.PINK if hasattr(M, "PINK") else "#f6dcdc"); F.axes()
    graph(F, f, -0.6, 3.05); graph(F, g, -0.6, 3.05); F.seg((b, f(b)), (b, 0))
    F.pt((0, 0), "O", "lt", 4, 6); F.lab((0, a), "a", "rb", -8, -3); F.lab((b, 0), r"\dfrac{\pi}{3}", "ct", 0, 8); F.lab((1.75, f(1.75)), r"y=\sin x", "lb", 4, -6); F.lab((2.6, g(2.6)), r"y=a\cos x", "rt", -6, 8)
    return F.render()


def u10c():                         # y=ae^x, y=e^{-x}+2, x=1 (개형 a=1.45)
    a = 1.45; f, g = lambda x: a * math.exp(x), lambda x: math.exp(-x) + 2; lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < g(m) else (lo, m)
    c = lo; F = M.Frame((-0.95, 2.0), (-0.6, 4.9), 140, 76, (30, 20, 40, 30)); F.poly(pts(g, 0, c) + pts(f, c, 0), SKY); F.poly(pts(f, c, 1) + pts(g, 1, c), M.PINK if hasattr(M, "PINK") else "#f6dcdc"); F.axes()
    graph(F, f, -0.85, 1.14); graph(F, g, -0.85, 1.85); F.seg((1, 0), (1, f(1)))
    F.pt((0, 0), "O", "rt", -6, 6); F.lab((0, 3), "3", "rt", -8, 2); F.lab((1, 0), "1", "ct", 0, 8); F.lab((0.17, 2.35), "A", "cc"); F.lab((0.85, 2.78), "B", "cc")
    F.lab((1.14, f(1.14)), "y=ae^x", "lc", 6, 0); F.lab((1.3, g(1.3)), "y=e^{-x}+2", "lb", 0, -8)
    return F.render()


def u10d():                         # 반지름 6 cm 반구, 물의 깊이 x cm (개형 깊이 3.6)
    R, x = 6.0, 3.6; r = math.sqrt(R * R - (R - x) ** 2); k = 0.2; h = -(R - x)
    F = frame([(-R, 1.3), (R, -R), (R + 2.2, 0)], L=430, m=(50, 50, 50, 50)); a = math.asin(h / R)
    F.poly([(R * math.cos(q), R * math.sin(q)) for q in [-PI - a + (2 * a + PI) * i / 60 for i in range(61)]] + [(r * math.cos(q), h + k * r * math.sin(q)) for q in [PI * i / 40 for i in range(41)]], SKY)
    ellipse(F, (0, 0), R, k * R); arc(F, (0, 0), R, -PI, 0); ellipse(F, (0, h), r, k * r, 180, 360); ellipse(F, (0, h), r, k * r, 0, 180, dashed=True)
    F.dashed((0, 0), (R, 0)); F.dashed((0, 0), (0, -R)); F.dashed((0, h), (r, h)); dot(F, (0, 0), 3.4); M.right_mark(F, (0, h), (r, h), (0, 0), 0.5); M.right_mark(F, (0, 0), (R, 0), (0, h), 0.5)
    F.lab((R / 2, k * R), r"6\ \mathrm{cm}", "cb", 0, -6); F.leader((R / 2, k * R + .25), (R / 2, 0.1)) ; F.lab((-r * .48, h - .1), "S(x)", "cc")
    e = R + 1.0; F.dashed((r, h), (e + .35, h)); F.dashed((0, -R), (e + .35, -R)); arrow(F, (e, (h - R) / 2), (e, h)); arrow(F, (e, (h - R) / 2), (e, -R)); F.lab((e, (h - R) / 2), r"x\ \mathrm{cm}", "lc", 10, 0)
    return F.render()


def _solid(f, a, b, top, xe, ye, lab, name, k=1.0, up=0.35):
    """밑면이 곡선 y=f(x)와 x축 사이, x축에 수직인 단면이 top('sq'|'tri')인 입체를 비스듬히 본 그림"""
    ex, ey, ez = (1.0, -0.20), (0.46, 0.62), (0.0, 1.0)
    P = lambda x, y, z=0.0: (x * ex[0] * k + y * ey[0], x * ex[1] * k + y * ey[1] + z * ez[1])
    H = (lambda x: f(x)) if top == "sq" else (lambda x: f(x) * S3 / 2)
    Y = (lambda x: f(x)) if top == "sq" else (lambda x: f(x) / 2)          # 꼭대기 점의 y좌표(정사각형은 안쪽 위, 정삼각형은 꼭대기)
    n = 60; X = [a + (b - a) * i / n for i in range(n + 1)]
    F = frame([P(0, 0), P(xe, 0), P(0, ye), P(b, Y(b), H(b)), P(a, 0, H(a))], L=470, m=(50, 90, 90, 50))
    m = a + (b - a) * 0.52
    sec = lambda x: [P(x, 0), P(x, f(x)), P(x, f(x), f(x)), P(x, 0, f(x))] if top == "sq" else [P(x, 0), P(x, f(x)), P(x, f(x) / 2, H(x))]
    F.poly(sec(m), "#b9dcf2")
    F.poly([P(a, 0), P(b, 0)] + [P(b, 0, H(b))] * (top == "sq") + [P(b, Y(b), H(b))] + [P(x, Y(x), H(x)) for x in X[::-1]] + ([P(a, 0, H(a))] if top == "sq" else []), "#eef6fb")
    F.poly(sec(b), "#eef6fb")
    arrow(F, P(-0.25 / k, 0), P(xe, 0)); hid = 2.45 if top == "tri" else 0; F.seg(P(0, -0.35), P(0, 0)); arrow(F, P(0, hid), P(0, ye)); F.dashed(P(0, 0), P(0, hid)) if hid else None
    cu = lambda g, d=False: F.polyline([g(x) for x in X], M.DASH if d else "")
    lines(F, *(sec(b) + [sec(b)[0]])); cu(lambda x: P(x, f(x)), True); cu(lambda x: P(x, Y(x), H(x)))
    if top == "sq": cu(lambda x: P(x, 0, H(x)))
    if f(a) > 0.01: lines(F, sec(a)[0], sec(a)[2]); F.dashed(sec(a)[1], sec(a)[2])
    s = sec(m); lines(F, s[0], *s[:1:-1]); F.dashed(s[0], s[1]); F.dashed(s[1], s[2])
    F.polyline([P(b + (xe - b) * .62 * i / 30, f(b + (xe - b) * .62 * i / 30)) for i in range(31)], "")
    q = b + (xe - b) * .62; v, t = P(q, f(q)), P(b, Y(b), H(b))[1] + up; F.lab((v[0], t), name, "rb", 30, -2); F.leader((v[0], t), (v[0], v[1] + .03))
    F.pt((0, 0), "O", "rt", -4, 4); F.lab(P(b, 0), lab, "ct", -4, 8); F.lab(P(xe, 0), "x", "ct", -2, 8); F.lab(P(0, ye), "y", "rc", -10, 0)
    if a > 0: F.lab(P(a, 0), "1", "ct", -2, 8)
    return F


def u10e():                         # y=√(cos x+sec²x), 0≤x≤π/4, 단면 정삼각형(개형)
    f = lambda x: math.sqrt(math.cos(x) + 1 / math.cos(x) ** 2)
    return _solid(f, 0, PI / 4, "tri", 1.25, 3.35, r"\dfrac{\pi}{4}", r"y=\sqrt{\cos x+\sec^2 x}", k=3.0, up=0.95).render()


def u10f():                         # y=√(ln x), 1≤x≤e², 단면 정사각형
    f = lambda x: math.sqrt(max(math.log(x), 0))
    return _solid(f, 1, math.e ** 2, "sq", 10.2, 2.4, "e^2", r"y=\sqrt{\ln x}", k=0.62).render()


FIG = {k: v for k, v in list(globals().items()) if k in "u2a u2b u4a u4b u4c u5a u5b u7a u10a u10b u10c u10d u10e u10f".split()}
SCALE = {"u2a": 1.3, "u2b": 1.3, "u4b": .95, "u4c": .95, "u5a": .95, "u10e": 1.15, "u10f": 1.15, "u10b": 1.1}


def shoot(n, side):
    from PIL import Image, ImageChops
    f = "mi2cw_%s.png" % n; r = 1.0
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
    import io, contextlib, fcntl
    M.Frame.__init__ = W0._wide
    M.AX_PAST = 22 + D.AX_MORE; BASE = int(M.LONG_SIDE * 1.15)
    wf = os.path.join(HERE, "mi2cw_widths.json"); W = {}
    for n in sys.argv[1:] or FIG:
        with contextlib.redirect_stdout(io.StringIO()): W[n] = shoot(n, int(BASE * SCALE.get(n, 1)))
        print(n, W[n])
    with open("/tmp/mi2cw.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX); X = json.load(open(wf)) if os.path.exists(wf) else {}
        X.update(W); json.dump(X, open(wf, "w"), indent=1, sort_keys=True)
