# -*- coding: utf-8 -*-
"""CLIMATH(C) 미적분Ⅱ 앞표지 오각형 크기 바꾸기 (사용자 'C오각형 크기 아주 조금 줄이기'): 가운데(737, 870)·기울기(-80도)는 그대로, 반지름 575 → 558(3%).
python climath_cover_c_penta.py <들어갈 그림(반지름 575)> <나갈 그림> [새 반지름=558]   글자·선은 그대로 두고 바탕만 다시 칠함."""
import sys
import numpy as np
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]); a = np.asarray(im.convert("RGB")).astype(float); R1 = float(sys.argv[3]) if len(sys.argv) > 3 else 558; H, W = a.shape[:2]; INK = np.array((14., 16., 16.)); N = 4
def mask(r):
    m = Image.new("L", (W * N, H * N), 0); t = np.radians(np.arange(5) * 72 - 80); ImageDraw.Draw(m).polygon([((737 + r * c) * N, (870 + r * s) * N) for c, s in zip(np.cos(t), np.sin(t))], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS)).astype(float)[..., None] / 255
bg = np.where((np.arange(W) < 737)[None, :, None], a[:, 20:21], a[:, 1465:1466]); q = np.where((np.arange(W) < 737)[None, :, None], (255., 243., 200.), (206., 226., 250.))
m0, m1 = mask(575), mask(R1); old, new = bg * (1 - m0) + q * m0, bg * (1 - m1) + q * m1; z = np.abs(m0 - m1)[..., 0] > 0
v = old - INK; k = (1 - ((a - INK) * v).sum(2) / (v * v).sum(2)).clip(0, 1); k[k < .04] = 0; o = a.copy(); p = a + (1 - k)[..., None] * (new - old); p[k == 0] = new[k == 0]; o[z] = p[z]
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(sys.argv[2], **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print("깨끗한 바탕과 차이(글자 밖)", np.abs(a - old)[(k < .02)][:].max().round(1), "바뀐 점", int((np.abs(o.round() - a).max(2) > 0).sum()))
