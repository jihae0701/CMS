# -*- coding: utf-8 -*-
"""CLIMATH(m) 공통수학1 본책 3단원 114번 직육면체 그림 (2026-12-24).
원본 그리기 개체는 길이 글자(초안의 √30)가 지워져 점선 호만 끊겨 있었음 → 대각선 √29를 넣어 다시 그림.
CHROME=<chromium> KATEX_DIR=<katex/dist> python3 도구/그림/draw_m1u3.py <출력 폴더>
모서리는 답(2, 3, 4)과 다른 개형이고 원본과 거의 같은 모양: 앞면 2.55×2.55, 깊이 (1.1, 1.25). 문서 폭 7000(원본 개체 7530).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
from mathfig import Frame, fit_shoot, DASH
from extras import bold


def f114():
    w, h, dx, dy = 2.55, 2.55, 1.1, 1.25; F = Frame((-.05, w + dx + .05), (-.05, h + dy + .05), 80, 80, (6, 6, 6, 6))
    a, b, c, d = (0, 0), (w, 0), (w, h), (0, h); A, B, C, D = [(x + dx, y + dy) for x, y in (a, b, c, d)]
    for p, q in ((A, a), (A, B), (A, D)): F.dashed(p, q)                      # 보이지 않는 모서리
    F.seg(D, b)                                                               # 대각선(뒤 왼쪽 위 → 앞 오른쪽 아래)
    for p, q in ((a, b), (b, c), (c, d), (d, a), (b, B), (B, C), (C, c), (C, D), (D, d)): F.seg(p, q, 3.2)
    K = (2.50, 3.35)                                                          # 길이 호: D → b, 윗면에서 끊고 글자
    q = lambda t: tuple((1 - t) ** 2 * D[i] + 2 * t * (1 - t) * K[i] + t * t * b[i] for i in (0, 1))
    for s, e in ((0, .24), (.50, 1)): F.polyline([q(s + (e - s) * i / 40) for i in range(41)], DASH); F.svg[-1] = F.svg[-1].replace('stroke-width="3.2"', 'stroke-width="1.5"')
    F.lab((2.17, 3.12), r"\sqrt{29}", "cc", 0, 0)
    return F.render()


if __name__ == "__main__": print(fit_shoot("m1u3_114.png", bold(f114, 1.6, 1.1), 7000, sys.argv[1]))
