# -*- coding: utf-8 -*-
"""책등의 둥근 상자(개념유형·워크북)만 아래로 옮겨 ⓒ·ⓜ과의 빈 줄을 22px(3.2mm)로 (사용자 '응 C도 3.2mm로 맞춰줘').
python climath_spine_box_gap.py <표지> <이름…>   (검은 글씨 책등. 앞 그림 시안/이전_<이름>_책등_상자간격2.4mm.png에서 늘 다시 만듦)"""
import os, sys, shutil
import numpy as np
from PIL import Image
D = sys.argv[1]; GAP = 22; X0, X1 = 1334, 1396
for n in sys.argv[2:]:
    p = os.path.join(D, n + "_책등.png"); o = os.path.join(D, "시안", "이전_%s_책등_상자간격2.4mm.png" % n)
    if not os.path.exists(o): shutil.copy(p, o)
    im = Image.open(o).convert("RGB"); a = np.asarray(im).astype(float); w = X1 - X0; b = a[:, X0:X1]
    l, r = np.median(b[:, :6], 1)[:, None], np.median(b[:, -6:], 1)[:, None]; t = np.linspace(0, 1, w)[None, :, None]; bg = l * (1 - t) + r * t
    y = np.nonzero(((bg - b).max(2) > 60)[420:1250].any(1))[0] + 420; seg = np.split(y, np.nonzero(np.diff(y) > 6)[0] + 1)
    c1, s0, s1 = seg[-2][-1], seg[-1][0], seg[-1][-1]; dy = GAP - (s0 - c1 - 1); T0, T1 = s0 - 5, s1 + 6; q = b[T0:T1] / bg[T0:T1]
    out = b.copy(); out[T0:T1] = bg[T0:T1]; out[T0 + dy:T1 + dy] = bg[T0 + dy:T1 + dy] * q
    a[:, X0:X1] = out; Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(p, **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print(n, "상자", s0, "->", s0 + dy)
