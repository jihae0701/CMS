# -*- coding: utf-8 -*-
"""CLIMATH(C) 확률과 통계 뒤표지 폭 1446 → 1474 (사용자 '응' — '뒤표지 폭도 다른 책과 같게 넓힐까요?'). 모자란 28px은 책등 쪽 띠라서 띠(x 1178~)를 오른쪽으로 늘임. 로고·띠 시작 자리는 그대로.
python climath_cover_c_prob_back.py <들어갈 그림> <나갈 그림>"""
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")); H, W = a.shape[:2]; assert W == 1446
o = np.full((H, 1474, 3), 255, np.uint8); o[:, :1150] = a[:, :1150]; o[264:1666, 1178:] = a[264:1666, 1440:1441]
Image.fromarray(o).save(sys.argv[2])
