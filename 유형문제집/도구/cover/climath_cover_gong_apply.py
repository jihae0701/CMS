# -*- coding: utf-8 -*-
"""climath_cover_gong_fix.py로 만든 시안배경고침을 (m) 공통수학1·2 정식 앞표지로 바꾸고, 공통수학1 워크북 앞표지·책등·뒤표지의 바탕 가로 줄도 같이 고르게 함.
python climath_cover_gong_apply.py <표지 폴더>   (한 번만; 두 번 해도 결과는 거의 같음)"""
import os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d as gf1
od = sys.argv[1]; rd = lambda n: np.asarray(Image.open(os.path.join(od, n + ".png")).convert("RGB")).astype(float); sv = lambda a, n: Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, n + ".png"))
f1 = rd("시안/CLIMATH_공통수학1_앞표지_시안배경고침"); wb = rd("CLIMATH_공통수학1_m_워크북_앞표지"); wb[267:1660] = f1[267:1660]; sv(wb, "CLIMATH_공통수학1_m_워크북_앞표지"); sv(f1, "CLIMATH_공통수학1_앞표지"); sv(rd("시안/CLIMATH_공통수학2_앞표지_시안배경고침"), "CLIMATH_공통수학2_앞표지")
T = np.median(f1[:, 4:24], 1)
for n in ("CLIMATH_공통수학1_책등", "CLIMATH_공통수학1_뒤표지", "CLIMATH_공통수학1_m_워크북_책등", "CLIMATH_공통수학1_m_워크북_뒤표지"):
    a = rd(n); row = np.median(a[:, 1190:1230], 1); d = T - row; d[:268] = 0; d[1658:] = 0; print(n, "고친 차 최대 %.1f" % np.abs(d).max()); p = a[:, 1178:]; k = (np.abs(p - row[:, None]).max(2) < 40)[..., None]
    a[:, 1178:] = np.where(k, p + d[:, None] + np.random.default_rng(1).uniform(-.4, .4, p.shape[:2])[..., None] * (np.abs(d).max(1) > 0)[:, None, None], p); sv(a, n)
