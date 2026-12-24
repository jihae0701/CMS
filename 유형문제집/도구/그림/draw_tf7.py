# -*- coding: utf-8 -*-
"""TF 대수 실전 7단원 '지수·로그 방정식과 부등식' 문제 그림 (2026-12-24).
python 도구/그림/draw_tf7.py [이름 …] → 도구/그림/tf7_*.png, 문서 폭은 tf7_widths.json
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold
from draw_alg3 import cv, O
from draw_tf6 import shoot, xl


def q64():
    F = Frame((-8.5, 18), (-4.2, 9.4), 17, 25, (30, 70, 90, 70)); F.axes(); F.pt((0, 0), "O", "rb", -6, -5)
    f = lambda x: 2.7 * (x * x / 16 - 1)
    # g: 꼭짓점이 아니라 x=8에서 f와 만나고 x=14에서 0, x=0에서 f와 만남
    h = f(8)
    # g(x)=p(x-14)(x-r), g(0)=-2.7, g(8)=h → 14pr=-2.7, -6p(8-r)=h
    p = -(h + 6 * 2.7 / 14) / 48; r = -2.7 / (14 * p)
    g = lambda x: p * (x - 14) * (x - r)
    cv(F, f, -7.6, 8.35); cv(F, g, -0.4, 15.45)
    F.dashed((8, 0), (8, h)); F.lab((-4, 0), "-4", "rt", -4, 6); F.lab((4, 0), "4", "lt", 5, 6); F.lab((8, 0), "8", "ct", 0, 8); F.lab((14, 0), "14", "rt", -4, 6)
    F.lab((8.35, f(8.35)), "y=f(x)", "lb", 4, 0); F.lab((15.45, g(15.45)), "y=g(x)", "ct", 0, 6)
    return F.render()


FIGS = {"tf7_q64.png": (bold(q64), 15500, True)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf7_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = shoot(n, fn, w, chk, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
