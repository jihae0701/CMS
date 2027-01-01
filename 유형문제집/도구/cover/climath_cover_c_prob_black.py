# -*- coding: utf-8 -*-
"""CLIMATH(C) 확률과 통계 앞표지 과목 이름을 흰 글씨(검은 테두리) → 검은 글씨로 (사용자 '응 검은 글씨로 바꿔줘').
python climath_cover_c_prob_black.py <표지>   (늘 시안/이전_CLIMATH_c_확률과통계_앞표지_흰글씨.png에서 만듦)
흰 부분의 모양을 그대로 검게(미적분Ⅱ C의 글자색), 테두리와 글자 자리는 좌우 바탕색으로 메움.
RING=3이면 바깥에 흰 선 3px(사용자 '바깥 흰선두르기'), 정식은 '흰선빼기'로 0."""
import os, sys
import numpy as np, cv2
from PIL import Image
D = sys.argv[1]; im = Image.open(os.path.join(D, "시안", "이전_CLIMATH_c_확률과통계_앞표지_흰글씨.png")).convert("RGB"); a = np.asarray(im).astype(float)
Y0, Y1, X0, X1 = 1470, 1550, 552, 922; p = a[Y0:Y1, X0:X1]; K = 8; BOLD = float(os.environ.get("BOLD", 0)); RING = float(os.environ.get("RING", 0)); DX = float(os.environ.get("DX", -8.4))      # 제목 전체를 왼쪽 1.2mm (사용자 '확률과 통계는 다같은 왼쪽으로 1.2mm이동')
# 바탕: 줄마다 왼쪽·오른쪽 색, 가운데 경계는 글자 위아래 줄에서 잰 섞임
L = np.median(a[Y0:Y1, X0 - 30:X0], 1); R = np.median(a[Y0:Y1, X1:X1 + 15], 1)
free = [r for r in range(Y0, Y1) if r < 1474 or r > 1546]; rows = np.array(free) - Y0
l, r = L[rows][:, None], R[rows][:, None]; w = np.median(((p[rows] - l) * (r - l)).sum(2) / ((r - l) ** 2).sum(2), 0)
w[np.abs(w) < .04] = 0; w[np.abs(w - 1) < .04] = 1; res = np.median(p[rows] - (l * (1 - w[None, :, None]) + r * w[None, :, None]), 0); res[(w == 0) | (w == 1)] = 0
bg = L[:, None] * (1 - w[None, :, None]) + R[:, None] * w[None, :, None] + res[None]
# 글자 모양: 크게 늘려 밝은 덩어리 가운데 흰 것만
b = cv2.resize(p.astype(np.float32), None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); g = b.min(2); n, lab = cv2.connectedComponents((b[..., 0] > 135).astype(np.uint8), connectivity=4)
m = np.zeros(g.shape, np.uint8)
for i in range(1, n):
    q = lab == i
    if q.sum() > 200 and np.percentile(g[q], 75) > 246: m[q] = 255
d = cv2.distanceTransform(m, cv2.DIST_L2, 5) - cv2.distanceTransform(255 - m, cv2.DIST_L2, 5)
d = cv2.GaussianBlur(d, (0, 0), K * .35); d0 = d; d = cv2.warpAffine(d, np.float32([[1, 0, DX * K], [0, 1, 0]]), d.shape[::-1], borderValue=-1e3); al = cv2.resize(((d + BOLD * K) > 0).astype(np.float32), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)[..., None]
k = np.asarray(Image.open(os.path.join(D, "CLIMATH_c_미적분2_앞표지.png")).convert("RGB")).astype(float)[1475:1545, 600:870]; INK = np.median(k[k.max(2) < 40], 0)
rm = (d + (BOLD + RING) * K) > 0; n2, l2, st, _ = cv2.connectedComponentsWithStats((~rm).astype(np.uint8), connectivity=4)
for i in range(1, n2):
    if st[i, 4] < 40 * K * K: rm[l2 == i] = True                                      # 'ㅎ'·'ㅇ' 안에 남는 바탕색 점은 흰색으로
rg = cv2.resize(rm.astype(np.float32), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)[..., None]
old = cv2.resize(((np.maximum(d, d0) + 4 * K) > 0).astype(np.float32), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)[..., None] > 0                     # 옛 테두리가 닿은 곳만 바탕을 새로 칠함
far = np.ones_like(old); mid = np.nonzero((w > 0) & (w < 1))[0]; far[:, mid.min() - 1:mid.max() + 2] = False; old = old | far            # 글자 둘레 얼룩도 바탕색으로(좌우 경계 칸만 원래 점)
base = np.where(old, bg, p); base = base * (1 - rg) + 255 * rg if RING else base; out = a.copy(); out[Y0:Y1, X0:X1] = base * (1 - al) + INK * al; o = os.environ.get("OUT") or os.path.join(D, "CLIMATH_c_확률과통계_앞표지.png")
Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save(o, **({"dpi": Image.open(os.path.join(D, "시안", "이전_CLIMATH_c_확률과통계_앞표지_흰글씨.png")).info["dpi"]} if "dpi" in Image.open(os.path.join(D, "시안", "이전_CLIMATH_c_확률과통계_앞표지_흰글씨.png")).info else {}))
print("잉크", INK, "글자 덩어리", n, "검은 비율 %.3f" % al.mean())
