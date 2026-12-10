# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 9단원 '수열의 합' 그림 (2026-12-10).
올림포스 고난도 대수 06의 스캔 그림(해설 23·31·36)을 그림 규칙(그림규칙/math-figure-rules)대로 다시 그림.
python 도구/그림/draw_alg9.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/alg9_*.png, 문서 폭은 alg9_widths.json
- 모두 해설 그림이라 기본 크기. 값은 해설을 따르되 n은 보기 좋은 값으로 잡음(23: n=1, 31: n=2, 36: n=1).
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, DASH
from draw_alg3 import cv, O, hdash, vdash
from draw_alg7 import lines

SKY, GREEN = "#d6ecfb", "#dcf3d2"


# ---------------------------------------------------------------- 23번 해설: f(x)=-x+k, g(x)=√x, 교점의 x좌표가 n² 이상 4n² 이하
def k23s():
    k = 4.2
    f = lambda x: -x + k
    g = lambda x: x ** 0.5
    F = Frame((-0.5, 6.4), (-0.5, 4.9), 64, 64, (20, 16, 96, 12)); F.axes(); O(F)
    F.seg((-0.3, f(-0.3)), (4.9, f(4.9)))
    cv(F, g, 0, 6.0)
    vdash(F, 1, 0, f(1)); vdash(F, 4, 0, g(4))
    F.lab((1, 0), "n^2", "ct", 0, 6)
    F.lab((4, 0), "4n^2", "ct", 0, 6)
    F.lab((0.25, f(0.25)), "y=f(x)", "lb", 8, -2)
    F.lab((6.0, g(6.0)), "y=g(x)", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 31번 해설: y=x²+3x-2 (x≥0), y=k, x=1, n, n+1 (n=2로 그림)
def k31s():
    f = lambda x: x * x + 3 * x - 2
    F = Frame((-1.25, 4.35), (-5.0, 23.5), 56, 17.3, (88, 16, 162, 12)); F.axes(); O(F)
    cv(F, f, -1.2, 0, DASH)
    cv(F, f, 0, 3.4)
    for x in (1, 2, 3):
        vdash(F, x, 0, f(x)); hdash(F, f(x), 0, x); dot(F, (x, f(x)))
    F.seg((-1.0, 12), (3.9, 12)); F.lab((3.9, 12), "y=k", "lc", 6, 0)
    F.lab((0, 2), "2", "rc", -6, 0)
    F.lab((0, 8), "n^2+3n-2", "rc", -6, 0)
    F.lab((0, 16), "n^2+5n+2", "rc", -6, 0)
    F.lab((0, -2), "-2", "lt", 8, 4)
    F.lab((1, 0), "1", "ct", 0, 6)
    F.lab((2, 0), "n", "ct", 0, 6)
    F.lab((3, 0), "n+1", "ct", 2, 6)
    F.lab((3.4, f(3.4)), "y=x^2+3x-2", "lc", 8, 0)
    F.lab((3.4, f(3.4)), r"(x\ge 0)", "lt", 14, 18)
    return F.render()


# ---------------------------------------------------------------- 36번 해설: A(2n-1, 2n), B(6n-3, 6n), P(2n, 0), Q(0, 4n²) (n=1로 그림)
def k36s():
    A, B, P, Q = (1, 2), (3, 6), (2, 0), (0, 4)
    F = Frame((-0.6, 4.0), (-0.6, 7.0), 80, 80, (20, 16, 20, 12))
    F.poly([(0, 0), A, Q], SKY)
    F.poly([A, P, B], GREEN)
    F.axes(); O(F)
    lines(F, (0, 0), B, P, Q)
    F.leader((1.04, 2.12), (1.3, 3.2))
    F.lab((1.3, 3.2), r"\mathrm{A}_n", "lb", 2, -2)
    F.lab(B, r"\mathrm{B}_n", "lb", 6, -4)
    F.lab(P, r"\mathrm{P}_n", "ct", 0, 6)
    F.lab(Q, r"\mathrm{Q}_n", "rc", -6, 0)
    return F.render()


SOLS = {"alg9_k23s.png": k23s, "alg9_k31s.png": k31s, "alg9_k36s.png": k36s}
FIGS = dict(SOLS)

if __name__ == "__main__":
    wf = os.path.join(HERE, "alg9_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        W[name_] = M.fit_shoot(name_, FIGS[name_], None, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
