# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 4단원 '집합' — 사용자 파일에 붙어 있던 스캔(BMP) 그림 3개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c04.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c04_*.png, 문서 폭은 c2c04_widths.json
- c2c04_venn.png (image4): A={x|x는 10보다 작은 3의 배수} = {3, 6, 9} 벤 다이어그램(문서의 PNG 그림 image3 'D'와 같은 꼴·같은 폭)
- c2c04_tab.png  (image5): a∈{−1, 0, 2}, 1+b∈{2, 4, 6}일 때 a(1+b)의 값 표(머리 행·열 연한 회색, 첫 칸 대각선)
- c2c04_line.png (image8): A⊂B⊂C가 되도록 A={x|−1<x≤0}, B={x|a<x≤b}, C={x|−3≤x<1}을 수직선 위에
문서의 PNG 그림(image3·6·7)은 이미 같은 기준이라 그대로 두고, image2(보기 아이콘)·image9(문서에서 안 씀)도 그대로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame, dot, LN, STROKE, venn_set

GRAY = "#E6E6E6"


def venn():
    F = Frame((-1.25, 1.25), (-1.2, 1.3), 100, 100, (10, 10, 10, 10))
    venn_set(F, 0, 0, 1, 1, "A", size=M.FONT)
    for p, t in (((-0.38, 0.32), "3"), ((0.38, 0.32), "6"), ((0, -0.38), "9")):
        F.lab(p, t, "cc")
    return F.render()


def tab():
    c0, cw, r0, rh = 2.6, 2.0, 1.25, 0.9
    hd = ["-1", "0", "2"]
    rows = [("2", ["-2", "0", "4"]), ("4", ["-4", "0", "8"]), ("6", ["-6", "0", "12"])]
    W, H = c0 + cw * 3, r0 + rh * 3
    xs = [0, c0] + [c0 + cw * k for k in (1, 2, 3)]
    ys = [H, H - r0] + [H - r0 - rh * k for k in (1, 2, 3)]
    F = Frame((0, W), (0, H), 60, 60, (6, 6, 6, 6))
    F.poly([(0, H), (W, H), (W, H - r0), (0, H - r0)], GRAY)
    F.poly([(0, 0), (c0, 0), (c0, H), (0, H)], GRAY)
    for y in ys:
        F.seg((0, y), (W, y), LN)
    for x in xs:
        F.seg((x, 0), (x, H), LN)
    F.seg((0, H), (c0, H - r0), 1.5)
    F.lab((c0 * 0.8, H - r0 * 0.27), "a", "cc")
    F.lab((c0 * 0.27, H - r0 * 0.73), "1+b", "cc")
    for c, t in enumerate(hd):
        F.lab((c0 + cw * (c + 0.5), H - r0 / 2), t, "cc")
    for r, (h, vals) in enumerate(rows):
        y = H - r0 - rh * (r + 0.5)
        F.lab((c0 / 2, y), h, "cc")
        for c, t in enumerate(vals):
            F.lab((c0 + cw * (c + 0.5), y), t, "cc")
    return F.render()


def odot(F, p, r=4.2):
    X, Y = F.P(*p)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (X, Y, r))


def bracket(F, x0, x1, h, name):
    """x0~x1 위에 높이 h의 ㄷ자 선, 위 변 가운데를 끊고 이름"""
    X0, Y = F.P(x0, h); X1, _ = F.P(x1, h)
    _, Yb = F.P(x0, 0)
    xm, g = (X0 + X1) / 2, 17
    F.svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (X0, Yb, X0, Y, xm - g, Y, LN))
    F.svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (xm + g, Y, X1, Y, X1, Yb, LN))
    F.labels.append((xm, Y, name, M.FONT, "cc", "cut"))


def line():
    a, b = -2.45, 0.5
    F = Frame((-3.7, 1.85), (-0.55, 1.45), 110, 110, (14, 16, 16, 12))
    F.xaxis(-3.7, 1.85)
    bracket(F, -3, 1, 1.2, "C")
    bracket(F, a, b, 0.8, "B")
    bracket(F, -1, 0, 0.4, "A")
    for x in (-3, 0, b):
        dot(F, (x, 0), 4.2)
    for x in (a, -1, 1):
        odot(F, (x, 0))
    for x, t in ((-3, "-3"), (a, "a"), (-1, "-1"), (0, "0"), (b, "b"), (1, "1")):
        F.lab((x, 0), t, "ct", 0, 10)
    return F.render()


FIGS = {"c2c04_venn.png": (venn, 7400), "c2c04_tab.png": (tab, 10000), "c2c04_line.png": (line, 10000)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c04_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
