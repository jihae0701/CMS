# -*- coding: utf-8 -*-
"""CLIMATH 워크북 표지의 띠 밖 연회색을 조금 진하게: #F0F0F0 → #E8E8E8 (2027-01-01 사용자 '워크북 연회색이 실제표지론 흰색처럼 보여서 아주아주조금더 진하게').
python climath_wb_paper.py <표지 폴더> [새 값=232]   — CLIMATH 워크북 앞·책등·뒤 모두. 늘 240판(시안/이전_*_회색240.png)에서 다시 만들므로 여러 번 돌려도 됨. 색 띠 안은 그대로."""
import os, sys, glob, shutil
import numpy as np
from PIL import Image
D = sys.argv[1]; V = float(sys.argv[2]) if len(sys.argv) > 2 else 232.0
for p in sorted(glob.glob(os.path.join(D, "CLIMATH_*워크북_*.png"))):
    n = os.path.basename(p)[:-4]; o = os.path.join(D, "시안", "이전_" + n + "_회색240.png")
    if not os.path.exists(o): shutil.copy2(p, o)
    a = np.array(Image.open(o).convert("RGB")).astype(float); H, W = a.shape[:2]; pc = a[20, W - 20]; assert abs(pc - 240).max() <= 1.5, (n, pc)
    y = np.nonzero(np.abs(a[200:1750, W - 20] - pc).max(1) > 8)[0] + 200; y0, y1 = y.min(), y.max() + 1; x0 = 0
    if "앞표지" not in n: x = np.nonzero(np.abs(np.median(a[1000:1400], 0) - pc).max(1) > 8)[0]; x0 = x.min()
    k = np.ones((H, W, 1)) * V / 240; k[y0:y1, x0:] = 1; b = (a * k).round().clip(0, 255).astype(np.uint8); Image.fromarray(b).save(p)
    print(n[8:], "띠", y0, y1 - 1, "x", x0, "종이", b[20, W - 20], "띠 안 차이", np.abs(b[y0:y1, x0:] - a[y0:y1, x0:]).max())
