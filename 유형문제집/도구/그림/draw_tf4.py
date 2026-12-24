# -*- coding: utf-8 -*-
"""TF 대수 실전 4단원 '지수' 문제 그림 (2026-12-24). python 도구/그림/draw_tf4.py → tf4_*.png, tf4_widths.json"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold, dim_arc


def q45():
    F = Frame((0, 9), (0, 9), 40, 40, (76, 60, 12, 12))
    for a, b in (((0, 0), (9, 0)), ((9, 0), (9, 9)), ((9, 9), (0, 9)), ((0, 9), (0, 0)), ((3.6, 0), (3.6, 9)), ((0, 7.2), (9, 7.2))):
        F.seg(a, b, 2.0)
    for p, t in (((1.8, 8.1), "A"), ((6.3, 8.1), "B"), ((1.8, 3.6), "C"), ((6.3, 3.6), "D")):
        F.lab(p, r"\mathrm{%s}" % t, "cc")
    dim_arc(F, (0, 9), (9, 9), "90", -1, 26); dim_arc(F, (0, 9), (0, 0), "90", 1, 26)
    return F.render()


FIGS = {"tf4_q45.png": (bold(q45), 12000, True)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf4_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = M.fit_shoot(n, fn, w, HERE, fix=chk)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
