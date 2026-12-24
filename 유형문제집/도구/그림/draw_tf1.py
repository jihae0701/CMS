# -*- coding: utf-8 -*-
"""TF 대수 실전 1단원 '등차수열과 등비수열' 문제 그림 (2026-12-24).
python 도구/그림/draw_tf1.py [이름 …] → 도구/그림/tf1_*.png, 문서 폭은 tf1_widths.json
원본의 스캔 그림(image3~7, 9, 11~14)을 그림 규칙대로 다시 그림. 해설 그림은 원본 그대로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dim_arc
from extras import bold
from draw_alg7 import lines, name, lerp

SKY, PINK, GREEN = "#d6ecfb", "#ffd9e6", "#dcf3d2"


def circle(F, c, r, fill="none", wd=2.0):
    x, y = F.P(*c)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#000" stroke-width="%s"/>' % (x, y, r * F.sx, fill, wd))


def shape(F, pts, fill, wd=1.6):
    F.svg.append('<polygon points="%s" fill="%s" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), fill, wd))


def vdots(F, c, g):
    for k in (-1, 0, 1):
        M.dot(F, (c[0], c[1] + k * g), 2.6)


def hdots(F, c, g):
    for k in (-1, 0, 1):
        M.dot(F, (c[0] + k * g, c[1]), 2.6)


def q09():      # 가로수
    F = Frame((-1.6, 29.6), (-3.2, 6.6), 20, 20, (50, 10, 62, 34))

    def tree(x):
        shape(F, [(x - .28, 0), (x + .28, 0), (x + .2, 2.4), (x - .2, 2.4)], "#e9d9c3")
        for dx, dy, r in ((-1.0, 2.7, 1.05), (1.0, 2.7, 1.05), (0, 4.0, 1.35)):
            circle(F, (x + dx, dy), r, GREEN, 1.6)
        for dx, dy, r in ((-1.0, 2.7, .97), (1.0, 2.7, .97), (0, 4.0, 1.27), (0, 3.0, 0.9)):
            a, b = F.P(x + dx, dy)
            F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (a, b, r * F.sx, GREEN))

    def man(x):
        circle(F, (x, 2.25), .42, "#fff", 1.6)
        shape(F, [(x - .42, 1.75), (x + .42, 1.75), (x + .32, .85), (x - .32, .85)], SKY)
        F.seg((x - .18, .85), (x - .18, 0), 2.0); F.seg((x + .18, .85), (x + .18, 0), 2.0)
    T = [4, 11, 18, 25.6]
    for t in T:
        tree(t)
    man(0); man(28.4)
    F.seg((-1.6, 0), (29.6, 0), 2.0)
    hdots(F, (21.8, 2.2), .6)
    dim_arc(F, (0, 0), (4, 0), r"4\,\mathrm{m}\,", 1, 20, lab_scale=1.0)
    dim_arc(F, (4, 0), (11, 0), r"9\,\mathrm{m}\,", 1, 20, lab_scale=1.0)
    dim_arc(F, (11, 0), (18, 0), r"9\,\mathrm{m}\,", 1, 20, lab_scale=1.0)
    dim_arc(F, (25.6, 0), (28.4, 0), "d", 1)
    F.lab((0, 0), r"\text{우태}", "rt", -4, 12)
    F.lab((28.4, 0), r"\text{형준}", "lt", 4, 12)
    return F.render()


def q16():      # 리본
    F = Frame((0, 33), (-3.4, 6.2), 20, 20, (10, 10, 10, 10))

    def ribbon(ox):
        p = lambda x, y: "%.1f,%.1f" % F.P(ox + x, y)
        d = "M%s C%s %s %s C%s %s %s C%s %s %s C%s %s %s C%s %s %s" % (
            p(.6, 4.6), p(3, 4.1), p(4.5, 4.4), p(6.2, 4.6), p(8.8, 4.8), p(8.8, 3.0), p(6.2, 2.9),
            p(4.8, 2.8), p(3.6, 2.9), p(2.4, 2.6), p(-.2, 2.2), p(-.2, .7), p(2.4, .8),
            p(4.5, .9), p(6, 1.3), p(8.4, 1.0))
        w = .62 * F.sx
        F.svg.append('<path d="%s" fill="none" stroke="#000" style="stroke-width:%.1f"/>' % (d, w + 4))
        F.svg.append('<path d="%s" fill="none" stroke="%s" style="stroke-width:%.1f"/>' % (d, PINK, w))
        for (x0, y0), (x1, y1) in (((.6, 4.6), (3, 4.1)), ((8.4, 1.0), (6, 1.3))):   # 양 끝 마감 선
            (a, b), (c, e) = F.P(ox + x0, y0), F.P(ox + x1, y1)
            n = math.hypot(c - a, e - b); ux, uy = (e - b) / n, -(c - a) / n
            h = w / 2 + 2
            F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" style="stroke-width:2"/>'
                         % (a - ux * h, b - uy * h, a + ux * h, b + uy * h))

    def cut(x):
        F.dashed((x, 5.7), (x, -.6))
        F.seg((x - .28, -.8), (x + .3, -2.3), 2.0); F.seg((x + .28, -.8), (x - .3, -2.3), 2.0)
        for s in (-1, 1):
            circle(F, (x + s * .36, -2.6), .3, "#fff", 2.0)
    for i in range(3):
        ox = i * 10.4
        ribbon(ox)
        for x in ([4.4], [3.4, 5.4], [2.4, 4.4, 6.4])[i]:
            cut(ox + x)
    hdots(F, (31.4, 2.7), .6)
    return F.render()


def q26():      # 두 직선과 선분
    a = 2.0
    F = Frame((-1.6, 7.4), (-1.9, 8.6), 34, 28, (30, 20, 180, 20))
    F.axes()
    F.seg((-1.5, -1.5), (6.6, 6.6)); F.seg((.86, a * (.86 - 1)), (5.2, a * 4.2))
    for x in (2.5, 2.9, 3.3, 5.0):
        F.seg((x, x), (x, a * (x - 1)), 1.6)
    c = (4.15, (4.15 + a * 3.15) / 2)
    hdots(F, c, .24)
    F.lab((6.6, 6.6), "y=x", "lt", 2, 6)
    F.lab((5.2, 8.4), "y=a(x-1)", "lc", 8, 0)
    F.pt((0, 0), "O", "lt", 6, 6)
    return F.render()


def q27():      # 성냥개비
    h = math.sqrt(3) / 2
    F = Frame((-2.3, 2.3), (-4.55, .1), 60, 60, (10, 10, 10, 10))

    def stick(p, q):        # p 쪽이 성냥 머리
        a, b = lerp(p, q, .07), lerp(p, q, .95)
        (x0, y0), (x1, y1) = F.P(*a), F.P(*b)
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" style="stroke-width:7"/>' % (x0, y0, x1, y1))
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#fff3bf" style="stroke-width:4"/>' % (x0, y0, x1, y1))
        hx, hy = F.P(*lerp(p, q, .12))
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        F.svg.append('<ellipse cx="%.1f" cy="%.1f" rx="8.5" ry="6" transform="rotate(%.1f %.1f %.1f)" fill="#444"/>' % (hx, hy, ang, hx, hy))
    for k in range(4):
        L0, L1 = (-k / 2, -k * h), (-(k + 1) / 2, -(k + 1) * h)
        R0, R1 = (k / 2, -k * h), ((k + 1) / 2, -(k + 1) * h)
        stick(L0, L1); stick(R1, R0)
        if k < 3:
            for j in range(k + 1):
                stick((L1[0] + j, L1[1]), (L1[0] + j + 1, L1[1]))
    vdots(F, (0, -3 * h - .75), .2)
    return F.render()


def q57():      # 막대 삼등분
    F = Frame((-3.0, 18), (-1.6, 8.6), 20, 20, (20, 20, 14, 10))
    H = 1.5
    F_ = lambda x0, x1, y: shape(F, [(x0, y), (x1, y), (x1, y + H), (x0, y + H)], SKY, 2.0)
    F_(0, 18, 5.6)
    for x in (0, 12):
        F_(x, x + 6, 3.0)
        F_(x, x + 2, .4); F_(x + 4, x + 6, .4)
    dim_arc(F, (0, 5.6 + H), (18, 5.6 + H), "1", -1)
    F.lab((0, 3.0 + H / 2), r"1\text{회}", "rc", -12, 0)
    F.lab((0, .4 + H / 2), r"2\text{회}", "rc", -12, 0)
    vdots(F, (9, -1.0), .5)
    return F.render()


def q58():      # 정삼각형 속 정삼각형(각 변을 2:1로 내분)
    A, B, C = (0, 9 * math.sqrt(3) / 2), (-4.5, 0), (4.5, 0)
    A1, B1, C1 = lerp(A, B, 2 / 3), lerp(B, C, 2 / 3), lerp(C, A, 2 / 3)
    A2, B2, C2 = lerp(A1, B1, 2 / 3), lerp(B1, C1, 2 / 3), lerp(C1, A1, 2 / 3)
    G = (0, A[1] / 3)
    F = Frame((-4.5, 4.5), (0, A[1]), 40, 40, (92, 48, 44, 60))
    F.poly([A2, B2, C2], SKY)
    lines(F, A, B, C, A); lines(F, A1, B1, C1, A1); lines(F, A2, B2, C2, A2)
    name(F, A, "A", G); name(F, B, "B", G); name(F, C, "C", G)
    F.lab(A1, r"\mathrm{A}_1", "rc", -8, -4)
    F.lab(B1, r"\mathrm{B}_1", "ct", 0, 8)
    F.lab(C1, r"\mathrm{C}_1", "lb", 7, 2)
    F.lab(A2, r"\mathrm{A}_2", "rt", -4, 6)
    F.lab(B2, r"\mathrm{B}_2", "lt", 8, -2)
    F.lab(C2, r"\mathrm{C}_2", "cb", 11, -17)
    dim_arc(F, B, A, "1", -1, 84)
    return F.render()


def q59():      # 원 속의 원
    F = Frame((-4, 13.5), (-4, 4), 22, 22, (8, 8, 8, 72))
    for i, ox in enumerate((0, 9.5)):
        circle(F, (ox, 0), 4)
        for x in (-2, 2):
            circle(F, (ox + x, 0), 2)
            if i:
                circle(F, (ox + x - 1, 0), 1); circle(F, (ox + x + 1, 0), 1)
        F.lab((ox, -4), r"[%d\text{회}]" % (i + 1), "ct", 0, 14)
    return F.render()


def q60():      # 사분원
    R = 6.0
    F = Frame((-1.3, 7.8), (-1.3, 7.8), 34, 34, (20, 14, 20, 20))
    F.axes()
    pt = lambda d: (R * math.cos(math.radians(d)), R * math.sin(math.radians(d)))
    F.polyline([pt(d) for d in range(0, 91, 2)])
    for d, n in ((30, r"\mathrm{A}_1"), (60, r"\mathrm{B}_1"), (40, r"\mathrm{A}_2"), (50, r"\mathrm{B}_2")):
        F.seg((0, 0), pt(d), 1.6)
        F.lab(pt(d), n, "lb" if d > 30 else "lc", 5 if d > 30 else 8, -2 if d > 30 else -6)
    F.lab((R, 0), r"\mathrm{A}", "ct", 0, 9)
    F.lab((0, R), r"\mathrm{B}", "rc", -9, 0)
    F.pt((0, 0), "O", "rt", -5, 5)
    return F.render()


def q61():      # 정육면체 나누기
    F = Frame((-.4, 27.5), (-2.2, 7.6), 20, 20, (10, 10, 10, 30))
    kx, ky = .42, .42

    def cubes(ox, n, gap):
        s = 4.0 / n
        for z in range(n - 1, -1, -1):
            for y in range(n):
                for x in range(n):
                    X, Y, Z = x * (s + gap), y * (s + gap), z * (s + gap)
                    f = lambda a, b, c: (ox + a + c * kx, b + c * ky)
                    w = 2.0 if n == 1 else 1.4 if n == 2 else 1.0
                    if x == n - 1 or gap:
                        shape(F, [f(X + s, Y, Z), f(X + s, Y, Z + s), f(X + s, Y + s, Z + s), f(X + s, Y + s, Z)], "#c1e1f7", w)
                    shape(F, [f(X, Y + s, Z), f(X + s, Y + s, Z), f(X + s, Y + s, Z + s), f(X, Y + s, Z + s)], "#ebf6fd", w)
                    shape(F, [f(X, Y, Z), f(X + s, Y, Z), f(X + s, Y + s, Z), f(X, Y + s, Z)], "#d6ecfb", w)

    def arrow(x):
        shape(F, [(x, 2.6), (x + .9, 2.6), (x + .9, 3.0), (x + 1.6, 2.3), (x + .9, 1.6), (x + .9, 2.0), (x, 2.0)], "#777", 1.0)
    cubes(0, 1, 0); arrow(6.6); cubes(9.0, 2, .5); arrow(16.3); cubes(18.6, 4, .2); hdots(F, (26.6, 2.3), .45)
    dim_arc(F, (0, 0), (4, 0), "4", 1)
    F.lab((9 + 3.1, 0), r"\text{[그림 1]}", "ct", 0, 22)
    F.lab((18.6 + 3.2, 0), r"\text{[그림 2]}", "ct", 0, 22)
    return F.render()


def q63():      # 피아노 건반
    F = Frame((0, 10), (0, 3.4), 60, 60, (6, 6, 6, 6))
    white = [("a_1", "도"), ("a_3", "레"), ("a_5", "미"), ("a_6", "파"), ("a_8", "솔"), ("a_{10}", "라"), ("a_{12}", "시"), ("a_{13}", "도"), None, None]
    for i, w in enumerate(white):
        shape(F, [(i, 0), (i + 1, 0), (i + 1, 3.4), (i, 3.4)], "#fff", 2.0)
        if w:
            if w[1] in "도미솔" and i < 5:
                x, y = F.P(i + .5, .42)
                F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, .33 * F.sx, PINK))
            F.lab((i + .5, 1.0), w[0], "cc", 0, 0)
            F.lab((i + .5, .42), r"\text{%s}" % w[1], "cc", 0, 0)
    for x, n in ((1, "a_2"), (2, "a_4"), (4, "a_7"), (5, "a_9"), (6, "a_{11}"), (8, None), (9, None)):
        shape(F, [(x - .3, 1.45), (x + .3, 1.45), (x + .3, 3.4), (x - .3, 3.4)], "#222", 1.6)
        if n:
            F.lab((x, 1.85), r"\textcolor{white}{%s}" % n, "cc", 0, 0)
    return F.render()


# 이름: (함수, 폭, 원본 그림, 글자 간격 검사)
FIGS = {"tf1_q09.png": (bold(q09), 27000, "image3", True), "tf1_q16.png": (bold(q16), 27000, "image4", True),
        "tf1_q26.png": (bold(q26), 12500, "image5", True), "tf1_q27.png": (bold(q27), None, "image6", True),
        "tf1_q57.png": (bold(q57), 15000, "image7", True), "tf1_q58.png": (bold(q58), 14000, "image9", True),
        "tf1_q59.png": (bold(q59), 18000, "image11", True), "tf1_q60.png": (bold(q60), 11000, "image12", True),
        "tf1_q61.png": (bold(q61), 27000, "image13", True), "tf1_q63.png": (bold(q63), 25000, "image14", False)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf1_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, _, chk = FIGS[n]
        W[n] = M.fit_shoot(n, fn, w, HERE, fix=chk)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
