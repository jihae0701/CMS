# -*- coding: utf-8 -*-
"""CLIMATH(C) 대수 앞표지: 과목 이름의 '대'만 왼쪽으로 2mm(14px) (사용자 '대수 글씨에서 대 만 왼쪽으로 2mm이동').
python climath_cover_c_alg_dae.py <들어갈 그림(경계 옮긴 것)> <나갈 그림> [옮길 px=14]   '대' 둘레에 있던 옅은 얼룩도 바탕색으로 지움."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation
im = Image.open(sys.argv[1]); a = np.asarray(im.convert("RGB")).astype(float); D = int(sys.argv[3]) if len(sys.argv) > 3 else 14
Y0, Y1, X0, X1 = 1472, 1548, 655, 737; INK = np.array((14., 16., 16.)); L = np.median(a[Y0:Y1, 560:640], 1)[:, None]; p = a[Y0:Y1, X0:X1]
k = (1 - ((p - INK) * (L - INK)).sum(2) / ((L - INK) ** 2).sum(2)).clip(0, 1); core = k > .5; k[~binary_dilation(core, np.ones((3, 3)))] = 0; k[k < .06] = 0; k[k > .96] = 1
x = np.nonzero(core.any(0))[0] + X0; o = a.copy(); o[Y0:Y1, X0:X1] = L; q = o[Y0:Y1, X0 - D:X1 - D]; o[Y0:Y1, X0 - D:X1 - D] = np.where(k[..., None] > 0, L * (1 - k[..., None]) + INK * k[..., None], q)
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(sys.argv[2], **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print("'대' x %d~%d -> %d~%d" % (x[0], x[-1], x[0] - D, x[-1] - D))
