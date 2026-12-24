# -*- coding: utf-8 -*-
"""TF 대수 실전 3단원 '수학적 귀납법' 문제 그림 (2026-12-24).
python 도구/그림/draw_tf3.py [이름 …] → 도구/그림/tf3_*.png, 문서 폭은 tf3_widths.json
원본의 스캔 그림(image2, 3, 4)을 그림 규칙대로 다시 그림(정육면체 세 면은 하늘색 명도 차).
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold, shape, hdots, vdots
DASH = M.DASH
TOP, FRONT, SIDE = "#ebf6fd", "#d6ecfb", "#b5d9f3"


def cube(F, q, x, y, z, s=1, wd=1.6):      # 빗투영 정육면체(앞면·윗면·오른쪽 면)
    a = lambda i, j, k: q(x + i * s, y + j * s, z + k * s)
    shape(F, [a(0, 0, 0), a(1, 0, 0), a(1, 0, 1), a(0, 0, 1)], FRONT, wd)
    shape(F, [a(0, 0, 1), a(1, 0, 1), a(1, 1, 1), a(0, 1, 1)], TOP, wd)
    shape(F, [a(1, 0, 0), a(1, 1, 0), a(1, 1, 1), a(1, 0, 1)], SIDE, wd)


def q35():      # 정육면체 쌓기
    F = Frame((-.1, 14.6), (-1.3, 4.0), 40, 40, (8, 8, 8, 40))

    def arrow(x):
        F.svg.append('<polygon points="%s" fill="#777"/>' % " ".join("%.1f,%.1f" % F.P(x + a, .7 + b) for a, b in ((0, .13), (.3, .13), (.3, .3), (.65, 0), (.3, -.3), (.3, -.13), (0, -.13))))
    for n, ox in ((1, 0.0), (2, 3.45), (3, 9.1)):
        q = lambda X, Y, Z: (ox + X + .42 * Y, Z + .42 * Y)
        for y in range(n - 1, -n, -1):
            for z in range(n):
                for x in range(-n, n + 1):
                    if z < n - abs(x) - abs(y):
                        cube(F, q, x, y, z)
    arrow(1.65); arrow(6.25); arrow(12.95)
    hdots(F, (14.1, .7), .2)
    return F.render()


def q39():      # M, F의 갈라짐
    F = Frame((-5.6, 3.6), (-4.9, .4), 42, 42, (10, 8, 8, 8))
    N = {"a": (0, 0, "M"), "b": (0, -1, "F"), "c": (-1.3, -2, "M"), "d": (1.4, -2, "F"), "e": (-1.3, -3, "F"), "f": (.55, -3, "M"), "g": (2.35, -3, "F"),
         "h": (-1.9, -4, "M"), "i": (-.7, -4, "F"), "j": (.55, -4, "F"), "k": (1.75, -4, "M"), "l": (2.95, -4, "F")}
    for a, b in ("ab", "bc", "bd", "ce", "df", "dg", "eh", "ei", "fj", "gk", "gl"):
        F.seg(N[a][:2], N[b][:2], 1.8)
    for t, k in ((1, "b"), (2, "c"), (3, "e"), (4, "h")):
        x, y, _ = N[k]
        F.lab((-5.5, y), r"%d\text{시간 후}" % t, "lc", 0, 0)
        F.seg((-3.55, y), (x - .36, y), 1.4, DASH)
    for x, y, c in N.values():
        X, Y = F.P(x, y)
        F.svg.append('<circle cx="%.1f" cy="%.1f" r="21" fill="%s" stroke="none"/>' % (X, Y, "#ffd9e6" if c == "M" else "#d6ecfb"))
        F.lab((x, y), r"\mathrm{%s}" % c, "cc", 0, 0)
    vdots(F, (0, -4.6), .14)
    return F.render()


def q40():      # 상자 속 나무 블록
    q = lambda X, Y, Z: (X + .44 * Y, Z + .44 * Y)
    F = Frame((0, 7 + 7 * .44), (0, 7 + 7 * .44), 34, 34, (8, 8, 8, 8))
    for a, b in (((0, 7, 0), (7, 7, 0)), ((0, 7, 0), (0, 7, 7)), ((0, 0, 0), (0, 7, 0))):
        F.seg(q(*a), q(*b), 1.6, DASH)
    for y in range(6, -1, -1):
        cube(F, q, 0, y, 0)
        if y >= 4:
            cube(F, q, 1, y, 0)
    E = [((0, 0, 0), (7, 0, 0)), ((7, 0, 0), (7, 0, 7)), ((7, 0, 7), (0, 0, 7)), ((0, 0, 7), (0, 0, 0)), ((7, 0, 0), (7, 7, 0)), ((7, 7, 0), (7, 7, 7)),
         ((7, 7, 7), (7, 0, 7)), ((0, 0, 7), (0, 7, 7)), ((0, 7, 7), (7, 7, 7))]
    for a, b in E:
        F.seg(q(*a), q(*b), 2.0)
    return F.render()


FIGS = {"tf3_q35.png": (bold(q35), 27000, True), "tf3_q39.png": (bold(q39), 22000, False), "tf3_q40.png": (bold(q40), 14000, True)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf3_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = M.fit_shoot(n, fn, w, HERE, fix=chk)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
