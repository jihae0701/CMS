# -*- coding: utf-8 -*-
"""CLIMATH(M) 책등의 과목 이름·ⓜ·워크북 상자를 한 덩어리로 위아래로 옮겨 시작 높이를 y 532로 맞춤 (사용자 '응 책등 글자 높이 맞춰줘').
python climath_spine_text_y.py <표지> <이름…>   (이름 예: CLIMATH_c_대수. 늘 이전 그림에서 다시 만들므로, 나중에 상자 간격을 고친 M 워크북은 climath_wb_box_gap.py도 다시 돌릴 것. 검은 글씨인 대수·공통수학1·2만. 옮기기 전 그림은 시안/이전_<이름>_글자높이전.png, 늘 그 그림에서 다시 만듦)
글자 = 바탕(글자 양옆 색을 가로로 이은 것)에 대한 비율. 옮긴 자리의 바탕에 그 비율을 곱함. 글자에 닿지 않는 화소는 그대로."""
import os, sys, shutil
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation
D = sys.argv[1]; Y = 532; X0, X1, T0, T1 = 1334, 1396, 500, 860
for n in sys.argv[2:]:
    p = os.path.join(D, n + "_책등.png"); o = os.path.join(D, "시안", "이전_%s_책등_글자높이전.png" % n)
    if not os.path.exists(o): shutil.copy(p, o)
    im = Image.open(o).convert("RGB"); a = np.asarray(im).astype(float); b = a[T0:T1, X0:X1]; w = X1 - X0
    l, r = np.median(b[:, :6], 1)[:, None], np.median(b[:, -6:], 1)[:, None]; t = np.linspace(0, 1, w)[None, :, None]; bg = l * (1 - t) + r * t
    ink = (bg - b).max(2) > 5; top = np.nonzero(((bg - b).max(2) > 60).any(1))[0][0] + T0; dy = Y - top; m = binary_dilation(ink, iterations=2)
    q = np.where(m[..., None], b / bg, 1.0); q2, m2 = np.roll(q, dy, 0), np.roll(m, dy, 0); out = np.where((m | m2)[..., None], bg * q2, b)
    a[T0:T1, X0:X1] = out; Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(p, **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print(n, "시작", top, "->", Y, "옮김", dy)
