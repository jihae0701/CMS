# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅰ 앞표지 파란 바탕에 그러데이션 (2027-01-01): python climath_cover_m_mi1_grad.py <표지 폴더> [1 2 3]
- 평평한 바탕 (83,174,205)을 세 색 그러데이션(가운데 색 = 지금 바탕색)으로 바꿈. 방향은 미적분Ⅱ와 같음(왼쪽 아래 → 오른쪽 위).
- 글자·흰 선·제목은 그대로: 화소마다 바탕이 비치는 비율(색기 B-R / 바탕 색기)만큼만 색을 옮김. 그러데이션 원은 바탕과 함께 옮겨 스며든 가장자리가 그대로 이어짐.
"""
import os, sys
import numpy as np
from PIL import Image
od = sys.argv[1]; KINDS = sys.argv[2:] or list("123")
f = np.asarray(Image.open(os.path.join(od, "CLIMATH_m_미적분1_앞표지.png")).convert("RGB")).astype(float)
Y0, Y1 = 264, 1666; FLAT = np.array((83.0, 174.0, 205.0)); H, W = f.shape[:2]
b = f[Y0:Y1].copy(); b[-1] = b[-2]                            # 맨 아랫줄(받은 그림의 번짐) 정리
yy, xx = np.mgrid[Y0:Y1, 0:W]
w = np.clip((b.max(2) - b.min(2)) / (FLAT.max() - FLAT.min()), 0, 1); w[w > .93] = 1
circ = (np.hypot(xx - 738, yy - 669) < 178) | (np.hypot(xx - 741, yy - 1052) < 290)
w = np.where(circ, np.clip((246 - b.min(2)) / 50, 0, 1) * np.clip((b.max(2) - 30) / 90, 0, 1), w)[..., None]
top = np.hypot(xx - 738, yy - 669) < 178                     # 위 산호분홍 원: 분홍이 진한 만큼 바탕이 덜 비침 → 분홍은 원래 색 그대로
w = np.where(top[..., None], w * np.clip(1 - (b[..., :1] - 83) / 172, 0, 1), w)
v = (.75, -.66); z = xx * v[0] + yy * v[1]; z = (z - z.min()) / (z.max() - z.min())
COL = {"1": ((38, 116, 184), (142, 216, 228)), "2": ((48, 122, 200), (126, 216, 194)), "3": ((60, 190, 200), (112, 134, 218)),
       "2위": ((48, 122, 200), (126, 216, 194))}              # 2위: 민트가 위쪽 한가운데에서 둥글게 퍼짐
dd = np.hypot(xx - (W - 1) / 2, (yy - Y0) / 1.25); ztop = 1 - dd / dd.max()
for k in KINDS:
    c0, c1 = COL[k]; g = np.stack([np.interp(ztop if k == "2위" else z, (0, .5, 1), (c0[i], FLAT[i], c1[i])) for i in range(3)], -1)
    o = f.copy(); o[Y0:Y1] = b + w * (g - FLAT + np.random.default_rng(1).uniform(-.5, .5, g.shape))
    Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, f"시안/CLIMATH_m_미적분1_앞표지_시안그라{k}.png"))
