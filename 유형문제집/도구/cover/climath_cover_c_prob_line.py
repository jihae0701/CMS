# -*- coding: utf-8 -*-
"""CLIMATH(C) 확률과 통계 앞표지: 과목 이름 위아래 선을 지우고 다른 과목과 같은 자리·굵기·끝(둥근 네모)으로 다시 그림 (사용자 'C도 과목명 위아래선 M처럼 통일').
python climath_cover_c_prob_line.py <들어갈 그림> <나갈 그림> <본보기: 끝을 굴리기 전 미적분Ⅱ 앞표지>"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from climath_cover_line_round import find
im = Image.open(sys.argv[1]); a = np.asarray(im.convert("RGB")).astype(float); m = np.asarray(Image.open(sys.argv[3]).convert("RGB")).astype(float); R, N = 2.4, 10
LN = find(m); ink = min((np.median(m[y, 480:1000], 0) for l in LN for y in range(int(l[2]) - 1, int(np.ceil(l[3])) + 1)), key=lambda v: v.sum()); o = a.copy()
Z = ((1434, 1456), (1560, 1592)); X0, X1 = 430, 1045
fr = [y for y in range(1456, 1560) if y < 1473 or y > 1548]                                # 좌우 경계의 섞임은 선·글자가 없는 줄에서 잼
L = lambda y: np.median(a[y, 380:430], 0); G = lambda y: np.median(a[y, 1400:1470], 0)
w = np.median([((a[y, X0:X1] - L(y)) * (G(y) - L(y))).sum(1) / ((G(y) - L(y)) ** 2).sum() for y in fr], 0).clip(0, 1); w[w < .05] = 0; w[w > .95] = 1
res = np.median([a[y, X0:X1] - (L(y) * (1 - w[:, None]) + G(y) * w[:, None]) for y in fr], 0); res[(w == 0) | (w == 1)] = 0
for (ya, yb), (x0, x1, y0, y1, sw) in zip(Z, LN):
    for y in range(ya, yb): o[y, X0:X1] = L(y) * (1 - w[:, None]) + G(y) * w[:, None] + res
    h, W = yb - ya, X1 - X0; Y, X = np.mgrid[0:h * N, 0:W * N]; Y = ya + (Y + .5) / N; X = X0 + (X + .5) / N
    def sd(k, r): dx = np.abs(X - (x0 + x1) / 2) - ((x1 - x0) / 2 - k - r); dy = np.abs(Y - (y0 + y1) / 2) - ((y1 - y0) / 2 - k - r); return np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) + np.minimum(np.maximum(dx, dy), 0) - r
    f = lambda v: (v <= 0).astype(float).reshape(h, N, W, N).mean((1, 3))[..., None]; out, inn = f(sd(0, R)), f(sd(sw, max(R - sw, .3)))
    o[ya:yb, X0:X1] = o[ya:yb, X0:X1] * (1 - out) + ink * (out - inn) + 255 * inn
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(sys.argv[2], **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print([tuple(round(float(v), 2) for v in l) for l in LN])
