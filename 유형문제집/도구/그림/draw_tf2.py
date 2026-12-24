# -*- coding: utf-8 -*-
"""TF 대수 실전 2단원 '수열의 합' 문제 그림 (2026-12-24).
python 도구/그림/draw_tf2.py [이름 …] → 도구/그림/tf2_*.png, 문서 폭은 tf2_widths.json
원본의 스캔 그림(image4, 5, 6, 9)을 그림 규칙대로 다시 그림(48번 표는 한글 표로). 해설 그림은 원본 그대로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold, shape, hdots


def q15():      # 정사각형 안의 격자점
    F = Frame((0, 12.7), (0, 3), 32, 32, (14, 10, 10, 84))

    def arrow(x):
        F.svg.append('<polygon points="%s" fill="#777"/>' % " ".join("%.1f,%.1f" % F.P(x + a, 1.5 + b) for a, b in ((0, .13), (.45, .13), (.45, .33), (.85, 0), (.45, -.33), (.45, -.13), (0, -.13))))
    for n, ox, v in ((1, 0, 0), (2, 2.9, 1), (3, 6.8, 4)):
        y0 = 1.5 - n / 2
        for i in range(n + 1):
            F.seg((ox + i, y0), (ox + i, y0 + n), 2.0); F.seg((ox, y0 + i), (ox + n, y0 + i), 2.0)
        for i in range(1, n):
            for j in range(1, n):
                M.dot(F, (ox + i, y0 + j), 5)
        F.lab((ox + n / 2, 0), "a_%d=%d" % (n, v), "ct", 0, 12)
    arrow(1.5); arrow(5.4); arrow(10.3); hdots(F, (12.2, 1.5), .3)
    return F.render()


def q31():      # y = 1/x(x+1)과 세로 선분
    f = lambda x: 6.4 / (x + .55) - .75          # 원본처럼 모양만 나타냄(실제 비로 그리면 x = 2, 3의 선분이 거의 보이지 않음)
    F = Frame((-.9, 6.6), (-.8, 6.2), 38, 38, (20, 14, 20, 20))
    F.axes()
    F.curve(f, .42, 6.1)
    for x in (1, 2, 3):
        F.seg((x, 0), (x, f(x)), 1.8)
        F.lab((x, 0), str(x), "ct", 0, 8)
        F.lab((x, f(x) * (.42 if x < 3 else .5)), "C_%d" % x, "rc", -6, 0)
    hdots(F, (3.75, .3), .26)
    F.lab((1.75, f(1.55)), r"y=\dfrac{1}{x(x+1)}", "lb", 8, 0)
    F.pt((0, 0), "O", "rt", -5, 5)
    return F.render()


def q42():      # 삼각수
    h = math.sqrt(3) / 2
    F = Frame((-.3, 13.4), (0, 3 * h), 40, 40, (44, 10, 10, 84))
    for n, ox, v in ((1, 0, 1), (2, 1.5, 3), (3, 4.0, 6), (4, 7.5, 10)):
        m = n - 1
        for k in range(m):               # 아래에서 k번째 줄의 세모들
            for j in range(m - k):
                a, b, c = (ox + k / 2 + j, k * h), (ox + k / 2 + j + 1, k * h), (ox + k / 2 + j + .5, (k + 1) * h)
                F.seg(a, b, 2.0); F.seg(b, c, 2.0); F.seg(c, a, 2.0)
        for k in range(n):
            for j in range(n - k):
                M.dot(F, (ox + k / 2 + j, k * h), 5)
        F.lab((ox + m / 2, 0), "a_%d=%d" % (n, v), "ct", 0, 14)
    hdots(F, (11.6, 1.3), .25)
    return F.render()


def q47():      # 소용돌이 이동
    F = Frame((-3.0, 4.4), (-2.9, 4.4), 38, 38, (20, 14, 24, 20))
    F.axes()
    P = [(0, 0), (1, 0), (1, 1), (-1, 1), (-1, -1), (2, -1), (2, 2), (-2, 2), (-2, -2), (3, -2), (3, 3)]
    F.polyline(P)
    head = lambda a, b: F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="2.4" marker-end="url(#ar)"/>' % (F.P(*a) + F.P(*b)))
    head((3, 3), (.7, 3)); head((0, 0), (.75, 0))
    M.dot(F, (0, 0), 5)
    for x, a, dx in ((-2, "rt", -4), (-1, "rt", -4), (1, "lt", 5), (2, "lt", 5), (3, "lt", 5)):
        F.lab((x, 0), str(x), a, dx, 7)
    for y, a, dy in ((1, "rb", -5), (2, "rb", -5), (-1, "rt", 6), (-2, "rt", 6)):
        F.lab((0, y), str(y), a, -7, dy)
    F.lab((0, 0), r"\mathrm{P}", "lt", 7, 7)
    F.lab((0, 0), r"\mathrm{O}", "rt", -6, 7)
    return F.render()


FIGS = {"tf2_q15.png": (bold(q15), 23000, "image4", True), "tf2_q31.png": (bold(q31), 12500, "image5", True),
        "tf2_q42.png": (bold(q42), 24000, "image6", True), "tf2_q47.png": (bold(q47), 12000, "image9", True)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf2_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, _, chk = FIGS[n]
        W[n] = M.fit_shoot(n, fn, w, HERE, fix=chk)
        if n != "tf2_q31.png":
            W[n] = round(W[n] * 1.172)      # 사용자 2단원 완성본: 문제 그림을 원래 크기(100%)로 넣음
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
