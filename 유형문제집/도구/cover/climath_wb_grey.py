# -*- coding: utf-8 -*-
"""워크북 표지의 띠 밖 회색을 한 값 #E7E7E7로 (사용자 '워크북 표지 회색도 통일하기' → '#E7E7E7로 통일'). ±5 안의 얼룩도 맞춤.
python climath_wb_grey.py <표지>   (워크북 앞표지·책등·뒤표지 모두. 여러 번 돌려도 같음. 로고·글자·색 띠는 그대로. 뒤에 climath_spine_20mm.py)"""
import os, sys, glob
import numpy as np
from PIL import Image
G = 231      # #E7E7E7 (사용자 '#E7E7E7로 통일')
for p in sorted(glob.glob(os.path.join(sys.argv[1], "CLIMATH_*워크북_*.png"))):
    im = Image.open(p); a = np.array(im.convert("RGB")); near = (abs(a.astype(int) - G) <= 5).all(2)
    zone = np.zeros(near.shape, bool); zone[near.mean(1) > .9 if "앞표지" in p else near[:, 1180:1410].mean(1) > .5] = True      # 띠 밖 줄
    zone[:255] = True; zone[1675:] = True
    if "앞표지" not in p: zone[:, :1170] = True                                                                                # 책등·뒤표지의 왼쪽 바탕
    m = near & zone; n = int((a[m] != G).any(1).sum()); a[m] = G
    Image.fromarray(a).save(p, **({"dpi": im.info["dpi"]} if "dpi" in im.info else {})); print(os.path.basename(p), n)
