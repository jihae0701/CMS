# -*- coding: utf-8 -*-
"""표지 색 띠를 시리즈 기준 높이(y 264~1665)로 (사용자 '응 띠 높이 맞춰줘'). 띠 끝의 번짐 줄도 깨끗이.
python climath_cover_band.py <들어갈 그림> <나갈 그림> [그림]   '그림' = 띠 끝에 그림이 걸친 M 앞표지: 띠 안은 손대지 않고 넘친 줄만 자름."""
import sys
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]); a = np.asarray(im.convert("RGB")).astype(float); T, B = 264, 1666
up, dn = np.median(a[236:246], 0), np.median(a[1688:1698], 0); assert (up.min() > 225) and (dn.min() > 225), "띠 가까이에 글자가 있음"
i0, i1 = np.median(a[273:278], 0), np.median(a[1646:1651], 0); o = a.copy()
for s in range(246, T): o[s] = up
for s in range(B, 1688): o[s] = dn
if "그림" not in sys.argv: o[T:273] = i0; o[1651:B] = i1
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(sys.argv[2], **({"dpi": im.info["dpi"]} if "dpi" in im.info else {}))
