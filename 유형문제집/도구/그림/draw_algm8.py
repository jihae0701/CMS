# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 8단원 '등차수열과 등비수열' 그림 (2026-12-13).
46번 문제: 직각이등변삼각형 ABC(AB=BC=16, ∠B=90°)에서 중점을 이어 만든 직각삼각형(색칠)을 되풀이 — [그림 1]~[그림 3]을 가로로 한 그림에.
python 도구/그림/draw_algm8.py → 도구/그림/algm8_*.png, 문서 폭은 algm8_widths.json
- 스캔 그림(image14.bmp)과 같은 모양: [그림 k]는 k번째 시행까지 색칠, [그림 2]·[그림 3]에 A₁(AB의 중점)·C₁(AC의 중점)·B₁(BC의 중점).
- 세 그림을 가로로 늘어놓은 그림이라 폭 21000(그림 규칙 5의 예외), 문제 그림이므로 bold.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, right_mark
from extras import bold
from draw_alg7 import lines, name, lerp

SKY = "#d6ecfb"
L, GAP = 16.0, 9.0


def mid(p, q):
    return lerp(p, q, 0.5)


def tri(P, R, Q, k, sh, ln):
    """직각(R)인 직각이등변삼각형 PRQ에서 k번 시행: 색칠할 삼각형(sh)과 그을 선(ln)을 모음"""
    if k == 0:
        return
    a, b, c = mid(P, R), mid(R, Q), mid(P, Q)
    sh.append((a, c, b)); ln.append((a, c, b, a))
    tri(P, a, c, k - 1, sh, ln); tri(a, R, b, k - 1, sh, ln); tri(c, b, Q, k - 1, sh, ln)


def k46():
    F = Frame((-1.5, 3 * L + 2 * GAP + 1.5), (-1.2, L + 1.2), 20, 20, (40, 30, 40, 120))
    for i in range(3):
        ox = i * (L + GAP)
        A, B, C = (ox, L), (ox, 0), (ox + L, 0)
        sh, ln = [], []
        tri(A, B, C, i + 1, sh, ln)
        for t in sh:
            F.poly(list(t), SKY)
        for pts in ln:
            lines(F, *pts)
        lines(F, A, B, C, A)
        if i < 2:
            right_mark(F, B, A, C, 0.9)
        G = (ox + L / 3, L / 3)
        name(F, A, "A", G); name(F, B, "B", G); name(F, C, "C", G)
        if i:
            A1, B1, C1 = (ox, L / 2), (ox + L / 2, 0), (ox + L / 2, L / 2)
            F.lab(A1, r"\mathrm{A}_1", "rc", -8, 0)
            F.lab(B1, r"\mathrm{B}_1", "ct", 0, 8)
            F.lab(C1, r"\mathrm{C}_1", "lb", 4, -2)
        F.lab((ox + L / 2, 0), r"\text{[그림 %d]}" % (i + 1), "ct", 0, 64)
    return F.render()


FIGS = {"algm8_k46.png": (bold(k46), 21000, "image14")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "algm8_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        fn, w, _ = FIGS[name_]
        W[name_] = M.fit_shoot(name_, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
