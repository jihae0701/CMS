# -*- coding: utf-8 -*-
"""책 이름 끝 로마자 'Ⅰ'에 위아래 가로선 붙이기 (2026-12-20 사용자 '로마자를 위아래 가로선이 있게 돼?').
Pretendard의 'Ⅰ'(U+2160)는 가로선 없는 막대라, 막대(세로획) 위·아래 끝에 가로선을 그려 넣음.
- 가로선 길이 = 세로획 폭 × 3.0(가운데 맞춤), 굵기 = 세로획 폭 × 0.64(처음 0.8에서 사용자 요청으로 0.8배 더 얇게), 글자 높이는 그대로.
- 도구(cmstory_front_move.py·cmstory_back.py·cmstory_spine.py)에 '로마자가로선'을 주면 씀.
"""
import numpy as np

FLAG = "로마자가로선"
WK, TK = 3.0, 0.64   # 굵기: 처음 0.8 → 사용자 "0.8배로 좀 더 얇게" → 0.8 × 0.8 = 0.64


def take_flag(argv):
    on = FLAG in argv
    return on, [a for a in argv if a != FLAG]


def span(a, b, n):
    t = np.arange(n)
    return np.clip(np.minimum(t + 1, b) - np.maximum(t, a), 0, 1)


def serif_I(reg, color, rot=0, gap=6):
    """reg: 흰 바탕에 책 이름이 있는 부분(float RGB, 제자리 고침). rot: 글자를 바로 세우려면 몇 번 시계 반대로 90° 돌릴지(책등 1).
    맨 끝(오른쪽) 덩어리를 'Ⅰ' 막대로 보고 가로선을 그림. 돌려준 값: (세로획 폭, 가로선 길이, 늘어난 오른쪽 px)."""
    v = np.rot90(reg, rot) if rot else reg
    if color is None:                             # 책 이름 색: 가장 진한 색 화소들의 가운데 값
        px = v.reshape(-1, 3); sat = px.max(1) - px.min(1)
        color = np.median(px[sat > 0.85 * sat.max()], axis=0)
    col = np.asarray(color, float); d = 255 - col
    c = np.clip(((255 - v) * d).sum(2) / (d * d).sum(), 0, 1)
    cols = np.nonzero((c > 0.5).any(0))[0]
    g = [[cols[0], cols[0]]]
    for x in cols[1:]:
        if x - g[-1][1] > gap: g.append([x, x])
        else: g[-1][1] = x
    x0, x1 = g[-1]
    rows = np.nonzero((c[:, x0:x1 + 1] > 0.5).any(1))[0]
    r0, r1 = rows.min(), rows.max()
    mid = c[r0 + (r1 - r0) // 4:r1 - (r1 - r0) // 4, x0 - 3:x1 + 4]
    p = mid.mean(0); sw = p.sum(); cx = (p * np.arange(x0 - 3, x1 + 4)).sum() / sw + 0.5
    q = c[r0 - 3:r1 + 4, x0 + 2:x1 - 1].mean(1); h = q.sum(); cy = (q * np.arange(r0 - 3, r1 + 4)).sum() / h + 0.5
    top, bot = cy - h / 2, cy + h / 2
    W, T = WK * sw, TK * sw
    sx = span(cx - W / 2, cx + W / 2, v.shape[1])
    bar = np.maximum(span(top, top + T, v.shape[0]), span(bot - T, bot, v.shape[0]))
    A = np.maximum(c, bar[:, None] * sx[None, :])
    lo, hi = int(np.floor(cx - W / 2)) - 1, int(np.ceil(cx + W / 2)) + 2
    v[:, lo:hi] = 255 - A[:, lo:hi, None] * d
    return sw, W, (W - sw) / 2
