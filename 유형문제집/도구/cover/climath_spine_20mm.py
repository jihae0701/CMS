# -*- coding: utf-8 -*-
"""CLIMATH 책등만 20mm 폭으로 따로 (2027-01-01 사용자 '책등들 파일은 넉넉히 20mm로 만들어둬', '나중에 잘라서 사용할거야').
python climath_spine_20mm.py <표지 폴더>  → <표지>/책등20mm/<이름>_책등_20mm.png (141×2000px = 20.1×285mm, 해상도값 넣음)
- 글자 가운데 줄 x 1364가 새 그림 한가운데: x 1294~1434. 그림 오른쪽 끝(1413) 밖 21px은 거울처럼 이어 붙임(글자는 1381까지라 안 걸림).
"""
import os, sys, glob
import numpy as np
from PIL import Image
D = sys.argv[1]; O = os.path.join(D, "책등20mm"); os.makedirs(O, exist_ok=True); DPI = 2000 / 285 * 25.4
for p in sorted(glob.glob(os.path.join(D, "CLIMATH_*_책등.png"))):
    a = np.array(Image.open(p).convert("RGB")); assert a.shape == (2000, 1414, 3), p
    b = np.concatenate([a, a[:, ::-1][:, 1:22]], 1)[:, 1294:1435]
    n = os.path.basename(p)[:-4]; Image.fromarray(b).save(os.path.join(O, n + "_20mm.png"), dpi=(DPI, DPI))
print(len(glob.glob(os.path.join(O, "*.png"))), "장")
