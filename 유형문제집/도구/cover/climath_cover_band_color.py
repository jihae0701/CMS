# -*- coding: utf-8 -*-
"""책등·뒤표지 띠 색을 앞표지 왼쪽 세로 색과 같게(이음매 없애기, C 확률과 통계용). 글자는 그대로.
python climath_cover_band_color.py <앞표지> <들어갈 책등·뒤표지> <나갈 그림>"""
import sys
import numpy as np
from PIL import Image
f = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); im = Image.open(sys.argv[2]); a = np.asarray(im.convert("RGB")).astype(float); T, B = 264, 1666; INK = np.array((14., 16., 16.))
new = np.median(f[T:B, 5:40], 1)[:, None]; old = np.median(a[T:B, 1330:1345], 1)[:, None]; col = np.abs(a[700:900] - a[700:900, 1330:1345].mean(1)[:, None]).max(2).min(0) < 8
p = a[T:B][:, col]; v = old - INK; k = (1 - ((p - INK) * v).sum(2) / (v * v).sum(2)).clip(0, 1); k[k < .06] = 0; q = p + (1 - k)[..., None] * (new - old); q[k == 0] = np.broadcast_to(new, q.shape)[k == 0]; o = a.copy(); t = o[T:B]; t[:, col] = q
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(sys.argv[3], **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print("띠 칸", np.nonzero(col)[0][[0, -1]], "가장 큰 색 차이", np.abs(new - old).max())
