# -*- coding: utf-8 -*-
"""TF 대수 실전 5단원 '로그' 49번 로그자 그림 (2026-12-27). python 도구/그림/draw_tf5.py → tf5_*.png, tf5_widths.json
눈금 자리는 실제 log 값대로 잡음."""
import os, sys, json
from math import log10
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_tf1 import M, Frame, bold, dim_arc, shape, SKY

H = .055      # 자 두께(한 자리 = 1)


def ruler(F, x, y, w):
    shape(F, [(x, y), (x + w, y), (x + w, y + H), (x, y + H)], SKY, 2.0)
    F.lab((x, y), r"\mathrm{O}", "ct", 0, 8)


def q49a():
    F = Frame((0, 1), (0, H), 480, 480, (24, 62, 24, 66)); x = .4
    ruler(F, 0, 0, 1)
    F.dashed((x, 0), (x, H)); F.lab((x, 0), "x", "ct", 0, 8)
    dim_arc(F, (0, H), (x, H), r"\;\log x\;", -1, 26)
    return F.render()


def q49b():
    F = Frame((0, 1.3), (-.16, H), 560, 560, (24, 58, 24, 66)); s = log10(2)      # 아래 자의 O는 위 자의 2 자리
    ruler(F, 0, 0, 1); ruler(F, s, -.16, 1)
    for a, u, d in ((4, "4", "y"), (6, "x", "3"), (8, "8", "4")):
        x = log10(a)
        F.dashed((x, H), (x, -.16)); F.lab((x, H), u, "cb", 0, -8); F.lab((x, -.16), d, "ct", 0, 8)
    return F.render()


FIGS = {"tf5_q49a.png": (bold(q49a), 17000, True), "tf5_q49b.png": (bold(q49b), 24000, True)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "tf5_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        fn, w, chk = FIGS[n]
        W[n] = M.fit_shoot(n, fn, w, HERE, fix=chk)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
