# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 3단원 '지수함수' 사용자 편집수정안(2026-12-03)에 새로 들어온 스캔(BMP) 그림 5개를 그림 규칙대로 다시 그림.
python 도구/그림/draw_alg3e.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/alg3e_*.png, 그림 폭(긴 변 기준)은 alg3e_widths.json
문서에 넣는 폭: 해설 그림은 그대로, 문제 그림은 이 파일의 다른 문제 그림처럼 ×1.8769(사용자가 10000 → 18769로 키운 비율).
- alg3e_q21 : 21번 문제 — f(x)=(x-2)(x-4) (f(1)=f(5)=3), g(x)=3/2(x-3)
- alg3e_q55 : 55번 문제 — y=|9^x-3| (y절편 2)
- alg3e_s55 : 55번 해설 — y=|9^x-3|, y=2^(x+k)의 개형(78, 2^(2+k), 2^k, 2, x1, x2, 2). 78은 실제 비율로 그릴 수 없어 개형
- alg3e_q59 : 59번 문제 — y=3^-x, y=-4·3^x+8, y=k·3^x (k=4/7, 실제 값), P, Q
- alg3e_s59 : 59번 해설 — 위 그림 + P, Q의 x좌표 a, 2a
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot
from draw_alg3 import cv, O, hdash, vdash


def root(fn, a, b):
    for _ in range(100):
        c = (a + b) / 2
        if fn(a) * fn(c) <= 0:
            b = c
        else:
            a = c
    return (a + b) / 2


# ---------------------------------------------------------------- 21번 문제
def q21():
    f = lambda x: (x - 2) * (x - 4); g = lambda x: 1.5 * (x - 3)
    F = Frame((-0.6, 6.6), (-1.6, 5.6), 70, 52, (20, 16, 110, 12)); F.axes(); O(F)
    x0 = 3 - math.sqrt(1 + 5.0); x1 = 3 + math.sqrt(1 + 5.0)          # f = 5 인 곳
    cv(F, f, x0, x1); F.seg((3 - 1.55 / 1.5, -1.55), (3 + 5.3 / 1.5, 5.3), M.LN)
    hdash(F, 3, 0, 5); vdash(F, 1, 0, 3); vdash(F, 5, 0, 3)
    F.lab((0, 3), "3", "rc", -8, 0)
    for v in (1, 2, 4, 5):
        F.lab((v, 0), str(v), "ct", 0 if v in (1, 5) else (-7 if v == 2 else 7), 8)
    F.lab((3, 0), "3", "cb", -12, -6)
    F.lab((x0, 5), "y=f(x)", "lc", 10, 4)
    F.lab((3 + 5.3 / 1.5, 5.3), "y=g(x)", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 55번: y=|9^x-3|, y=2^(x+k) 개형
A55 = lambda x: abs(9 ** x - 3)
B55 = lambda x: 2.8 * 1.5 ** x           # y절편 2^k(2보다 조금 큼)를 나타내는 개형
T55 = 1.12                                # x=2 자리(개형)


def q55():
    F = Frame((-1.5, 1.2), (-0.5, 6.0), 150, 52, (20, 16, 170, 12)); F.axes(); O(F)
    xe = math.log(9.0, 9)                 # |9^x-3| = 6 인 곳
    cv(F, A55, -1.5, xe)
    F.lab((0, 2), "2", "rc", -8, 0)
    F.lab((xe, 6), "y=\\left|9^x-3\\right|", "lc", 8, 8)
    return F.render()


def s55():
    top = A55(T55)
    F = Frame((-1.2, 1.45), (-0.5, top + 1.5), 200, 50, (70, 16, 170, 34)); F.axes(); F.pt((0, 0), "O", "lt", 5, 5)
    xe = math.log(top + 3 + 1.2, 9)
    cv(F, A55, -1.2, xe); cv(F, B55, -1.2, 1.3)
    x1 = root(lambda x: A55(x) - B55(x), -1.0, -0.05); x2 = root(lambda x: A55(x) - B55(x), 0.4, 1.0)
    P1, P2 = (x1, B55(x1)), (x2, B55(x2))
    vdash(F, x1, 0, P1[1]); vdash(F, x2, 0, P2[1]); vdash(F, T55, 0, top)
    hdash(F, top, 0, T55); hdash(F, B55(T55), 0, T55)

    def fix(p, tex, anc, dx, dy):          # 자리를 정해 둔 글자(자동으로 옮기지 않음)
        X, Y = F.P(*p)
        F.labels.append((X + dx, Y + dy, tex, M.FONT, anc, "dim"))
    fix((x1, 0), "x_1", "ct", 0, 6); fix((x2, 0), "x_2", "ct", -4, 6); fix((T55, 0), "2", "ct", 4, 8)
    fix((0, top), "78", "rc", -8, 0); fix((0, B55(T55)), "2^{2+k}", "rc", -8, 0)
    fix((0, B55(0)), "2^k", "lb", 6, -7); fix((0, 2), "2", "rt", -8, -5)
    F.lab((xe, top + 1.2), "y=\\left|9^x-3\\right|", "lc", 8, 6)
    F.lab((1.3, B55(1.3)), "y=2^{x+k}", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 59번: y=3^-x, y=-4·3^x+8, y=k·3^x (k=4/7)
K59 = 4 / 7
a59 = 0.5 * math.log(7 / 4, 3)


def _59(sol):
    f = lambda x: 3 ** -x; g = lambda x: -4 * 3 ** x + 8; h = lambda x: K59 * 3 ** x
    F = Frame((-1.15, 1.35), (-0.45, 3.2), 200, 105, (20, 16, 110, 12)); F.axes(); O(F)
    cv(F, f, -1.05, 1.35); cv(F, g, -1.15, 0.72); cv(F, h, -1.15, 1.32)
    P, Q = (a59, f(a59)), (2 * a59, h(2 * a59))
    dot(F, P); dot(F, Q)
    F.pt(P, "P", "rb", -6, -6); F.pt(Q, "Q", "lb", 8, -2)
    if sol:
        vdash(F, P[0], 0, P[1]); vdash(F, Q[0], 0, Q[1])
        F.lab((P[0], 0), "a", "ct", 0, 6); F.lab((Q[0], 0), "2a", "ct", 4, 6)
    F.lab((-0.72, f(-0.72)), "y=3^{-x}", "lc", 10, -4)
    xg = math.log(2 - 3.2 / 4 + 0.0, 3)                         # g = 3.2 인 곳
    F.lab((xg, 3.2), "y=-4\\cdot3^x+8", "lc", 10, 6)
    F.lab((1.32, h(1.32)), "y=k\\cdot3^x", "lc", 6, 0)
    return F.render()


def q59(): return _59(False)
def s59(): return _59(True)


FIGS = {"alg3e_q21.png": (q21, None), "alg3e_q55.png": (q55, None), "alg3e_s55.png": (s55, None),
        "alg3e_q59.png": (q59, None), "alg3e_s59.png": (s59, None)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "alg3e_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
