# -*- coding: utf-8 -*-
"""CLIMATH(C) 확률과 통계 앞표지: 오른쪽 배경(하늘 → 보라)의 아래쪽 명도를 조금 높임 (사용자 '확통 오른쪽 배경 아래 명도 조금 높이기').
python climath_cover_c_prob_black.py <표지> → python climath_cover_c_prob_light.py <들어갈 그림> <나갈 그림> [맨 아래에서 높일 명도 L=5]
줄마다 배경색을 재고(오른쪽 끝 칸) Lab의 L만 y 800부터 아래로 갈수록 더 높임. 글자·선·삼각형·왼쪽과 만나는 점은 배경이 섞인 만큼만 바꿈."""
import sys
import numpy as np, cv2
from PIL import Image
im = Image.open(sys.argv[1]); a = np.asarray(im.convert("RGB")).astype(float); DL = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0
Y0, Y1, X0 = 266, 1664, 738; H = a[Y0:Y1, X0:]; bg = np.median(a[Y0:Y1, 1400:1470], 1)
lab = cv2.cvtColor((bg[None] / 255).astype(np.float32), cv2.COLOR_RGB2LAB); y = np.arange(Y0, Y1); t = np.clip((y - 800) / (1663 - 800), 0, 1); s = t * t * (3 - 2 * t)
lab2 = lab.copy(); lab2[0, :, 0] += DL * s; d = (cv2.cvtColor(lab2, cv2.COLOR_LAB2RGB) * 255 - cv2.cvtColor(lab, cv2.COLOR_LAB2RGB) * 255)[0][:, None]
B = bg[:, None]; best = np.full(H.shape[:2], 1e9); w = np.zeros(H.shape[:2])
tri = np.array((227., 226., 243.)); L = np.median(a[Y0:Y1, 600:690], 1)[:, None]                                        # 섞인 짝: 먹·흰색·삼각형·왼쪽 배경
for O in (np.array((14., 16., 16.)), np.array((45., 40., 62.)), np.array((255., 255., 255.)), tri, L):
    v = B - O; k = np.clip(((H - O) * v).sum(2) / np.maximum((v ** 2).sum(2), 1), 0, 1); r = np.linalg.norm(H - (O + k[..., None] * v), axis=2); u = r < best - 1e-6; best[u] = r[u]; w[u] = k[u]
pure = np.linalg.norm(H - B, axis=2) < 7; w[pure] = 1; w[w < .06] = 0
w[cv2.dilate(pure.astype(np.uint8), np.ones((9, 9), np.uint8)) == 0] = 0; w[np.linalg.norm(H - tri, axis=2) < 12] = 0      # 배경에서 먼 점(삼각형 안 글자)과 삼각형은 그대로
out = a.copy(); out[Y0:Y1, X0:] = H + w[..., None] * d; Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save(sys.argv[2], **({"dpi": im.info["dpi"]} if "dpi" in im.info else {}))
print("맨 아래 배경", bg[-5].round(), "->", (bg[-5] + d[-5, 0]).round(), "배경 가로차", np.abs(np.median(a[1600:1650, 800:900], (0, 1)) - np.median(a[1600:1650, 1420:1470], (0, 1))))
