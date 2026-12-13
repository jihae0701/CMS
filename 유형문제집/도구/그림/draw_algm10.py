# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 10단원 '수학적 귀납법' 그림 (2026-12-13).
31번 문제: 흰·검은 바둑돌 나열 예시(스캔 BMP image3) → 바둑돌만 다시 그림.
python 도구/그림/draw_algm10.py → 도구/그림/algm10_*.png, 문서 폭은 algm10_widths.json
- 그림 아래 문단의 수식 'a_1=2 (빈칸 11) a_2=3'(가운데 정렬)에 맞춰, 그림 가운데에서 ∓4400 HWPUNIT 자리에 두 묶음의 가운데를 둠.
  좌표 1 = 100 HWPUNIT(폭 21400 = 좌표 −107~107). 바둑돌 지름 1200.
- 흰 돌은 흰 바탕 + 검은 테두리, 검은 돌은 검은색(원본의 그림자·광택은 뺌). 문제 그림이므로 bold.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame
from extras import bold

R, PAIR, COMMA = 6.0, 0.75, 8.0          # 반지름, 붙은 두 돌 사이 반 간격, 쉼표 칸


def stone(F, x, black):
    X, Y = F.P(x, 0)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#000" stroke-width="2"/>' % (X, Y, R * F.sx, "#222" if black else "#fff"))


def comma(F, x):
    F.lab((x, -R), ",", "cb", 0, 8)


def k31():
    F = Frame((-107, 107), (-8, 8), 1, 1, (0, 4, 0, 4))
    c1 = -44                                     # [○, ●]
    a, b = c1 - (R + COMMA / 2), c1 + (R + COMMA / 2)
    stone(F, a, False); comma(F, c1); stone(F, b, True)
    c2, step = 44, 4 * R + 2 * PAIR + COMMA      # [○●, ●○, ●●], 묶음 가운데 사이
    for k, (p, q) in zip((-1, 0, 1), ((False, True), (True, False), (True, True))):
        c = c2 + k * step
        stone(F, c - (R + PAIR), p); stone(F, c + (R + PAIR), q)
        if k < 1:
            comma(F, c + 2 * R + PAIR + COMMA / 2)
    return F.render()


FIGS = {"algm10_k31.png": (bold(k31), 21400, "image3")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "algm10_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        fn, w, _ = FIGS[name_]
        W[name_] = M.fit_shoot(name_, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
