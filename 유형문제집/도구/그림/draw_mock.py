# -*- coding: utf-8 -*-
"""방학특강 '대수 모의고사' 문제 그림 다시 그리기 (그림규칙/math-figure-rules, 문제 그림 bold).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_mock.py → 도구/그림/mock_076.png
76번: y=-log_3 x+4, y=3^{-x+4}(서로 역함수), 직선 y=-x+k. 답은 k=17/4+2log_3 2≈5.51 이라 답과 다른 k=5.65 로 그린 개형.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame, dot, roots
from extras import bold, O

K = 5.65


def q76():
    g = lambda x: 4 - math.log(x, 3); h = lambda x: 3 ** (4 - x); d = lambda x: g(x) - (K - x)
    a, b = roots(d, .02, .9, 0)[0], roots(d, .95, 2.95, 0)[0]
    top = 6.9; F = Frame((-1.3, 8.3), (-1.5, 7.6), 40, 40, (14, 12, 120, 14)); F.axes(); O(F)
    F.curve(g, 3 ** (4 - top), 7.3); F.curve(h, 4 - math.log(top, 3), 7.3)
    F.seg((-1.05, K + 1.05), (6.75, K - 6.75))
    for p, n, an, dx, dy in (((a, K - a), "A", "lb", 8, -4), ((b, K - b), "B", "rt", -6, 6), ((K - b, b), "C", "rt", -8, 6), ((K - a, a), "D", "lb", 4, -8)):
        dot(F, p); F.pt(p, n, an, dx, dy)
    F.lab((4.75, g(4.75)), r"y=-\log_3 x+4", "lb", 0, -10)
    F.lab((6.6, .35), r"y=3^{-x+4}", "lb", 0, -8)
    F.lab((6.3, K - 6.75), r"y=-x+k", "rc", -14, 0)
    return F.render()


if __name__ == "__main__":
    print(M.fit_shoot("mock_076.png", bold(q76), 12600, HERE))
