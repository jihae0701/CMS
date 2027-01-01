# -*- coding: utf-8 -*-
"""(m) 대수 표지 6장의 그림 띠 높이를 다른 권과 같은 y 264~1665로 (2027-01-01 사용자 '응 대수 띠 높이 맞춰줘').
python climath_cover_alg_band.py <표지 폴더>   — 띠 밖으로 나온 위(y 264 위)·아래(y 1665 아래) 줄을 종이색으로. 전 것은 시안/이전_*_띠맞춤전.png
"""
import os, sys, shutil
import numpy as np
from PIL import Image
D = sys.argv[1]; Y0, Y1 = 264, 1666
for t in ("", "_워크북"):
    for n in ("앞표지", "책등", "뒤표지"):
        f = "CLIMATH_m_대수%s_%s.png" % (t, n); p = os.path.join(D, f); old = os.path.join(D, "시안", "이전_" + f[:-4] + "_띠맞춤전.png")
        if not os.path.exists(old): shutil.copy2(p, old)
        a = np.array(Image.open(old).convert("RGB")); pc = a[20, 700].copy()
        for r0, r1 in ((240, 246), (1680, 1690)): assert np.abs(a[r0:r1].astype(int) - pc).max() <= 12, (f, r0)     # 로고 따위가 걸리지 않는지
        a[240:Y0] = pc; a[Y1:1690] = pc; Image.fromarray(a).save(p); print("->", f, pc)
