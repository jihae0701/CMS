# -*- coding: utf-8 -*-
"""방학특강 '고1 모의고사' 문제 그림 (2026-12-28). python 도구/그림/draw_g1m.py [이름 …] → 도구/그림/g1m_*.png, 폭은 g1m_widths.json"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules")); sys.path.insert(0, HERE)
os.environ.setdefault("KATEX_DIR", os.path.join(HERE, "../npmk/node_modules/katex/dist")); os.environ.setdefault("CHROME", "/opt/pw-browsers/chromium")
import mathfig as M
from mathfig import Frame, dim_arc
from extras import bold
from draw_alg7 import lines


def q01():      # 직각삼각형 안의 정사각형: BC=√10, xy=4, 정사각형 한 변 2√10/7
    c = math.sqrt(10); A = (8 / c, 4 / c); s = 2 * c / 7
    B, C, P, Q, R, S = (0, 0), (c, 0), (2 * s, s), (2 * s, 0), (3 * s, 0), (3 * s, s)
    F = Frame((0, c), (0, A[1]), 150, 150, (44, 48, 60, 52))
    lines(F, A, B, C, A); lines(F, Q, P, S, R); M.right_mark(F, A, B, C, .1)
    F.pt(A, "A", "cb", 4, -8); F.pt(B, "B", "rc", -8, 2); F.pt(C, "C", "lc", 8, 2)
    F.pt(P, "P", "rb", 0, -7); F.pt(S, "S", "lb", 9, 6); F.pt(Q, "Q", "ct", 0, 8); F.pt(R, "R", "ct", 0, 8)
    dim_arc(F, B, A, "x", -1, 62); dim_arc(F, A, C, "y", -1, 58)
    return F.render()


FS, KW = 1.12, 1.2      # 글씨 배율: 처음 1.4의 80%(사용자, 2026-12-28)
FIGS = {"g1m_01.png": (bold(q01, FS, KW), None)}
if __name__ == "__main__":
    wf = os.path.join(HERE, "g1m_widths.json"); W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS: W[n] = M.fit_shoot(n, FIGS[n][0], FIGS[n][1], HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True); print(W)
