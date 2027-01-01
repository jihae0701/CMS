# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅰ 앞표지: 민트가 위쪽 가운데인 바탕 + 아래 큰 원을 키우고 파랑→진파랑 (2027-01-01)
python climath_cover_m_mi1_circle.py <표지 폴더> <원본 앞표지 png> <나갈 png>
- 지금 표지를 층으로 나눔: 바탕·원 색(원 안은 글자에서 먼 화소로 다항식 맞춤) → 화소마다 p = t·바탕 + w·흰색 을 풀어 글자·흰 선만 떼어 냄 → 새 바탕·새 원 위에 그대로 얹음.
"""
import os, sys
import numpy as np, cv2
from PIL import Image
od, src, out = sys.argv[1:4]; KIND = (sys.argv[4:] or ["가"])[0]        # 가 부드러운 파랑 / 나 조금 더 진한 파랑
f = np.asarray(Image.open(src).convert("RGB")).astype(float); Y0, Y1 = 264, 1666; H, W = f.shape[:2]
FLAT = np.array((83.0, 174.0, 205.0)); b = f[Y0:Y1].copy(); b[-1] = b[-2]; yy, xx = np.mgrid[Y0:Y1, 0:W].astype(float)
T, B = (738.0, 669.0, 174.5), (741.0, 1052.0, 287.5)                 # 위 작은 원, 아래 큰 원
rt, rb = np.hypot(xx - T[0], yy - T[1]), np.hypot(xx - B[0], yy - B[1])
ink = (b.min(2) > 190) | (b.max(2) < 60); near = cv2.dilate(ink.astype(np.uint8), np.ones((11, 11), np.uint8)) > 0
def fit(m, cx, cy, r, deg=4):
    X = lambda q: np.stack([((xx[q] - cx) / r) ** i * ((yy[q] - cy) / r) ** j for i in range(deg + 1) for j in range(deg + 1 - i)], -1)
    idx = np.zeros_like(m); ys, xs = np.nonzero(m); s = np.random.default_rng(0).permutation(len(ys))[:20000]; idx[ys[s], xs[s]] = True
    c = np.linalg.lstsq(X(idx), b[idx], rcond=None)[0]; print("맞춤 오차", np.abs(X(idx) @ c - b[idx]).mean(0).round(2), "화소", m.sum()); return lambda q: X(q) @ c
old = np.ones_like(b) * FLAT; inB, inT = rb < B[2], rt < T[2]
old[inB] = fit((rb < B[2] - 4) & (rt > T[2] + 4) & ~near, *B)(inB); ft = fit((rt < T[2] - 4) & ~near, *T)(inT); old[inT] = ft
# 글자·선 떼기(최소제곱): p = t*old + w*255
a11, a12, a22 = (old ** 2).sum(2), old.sum(2) * 255, 3 * 255.0 ** 2; p1, p2 = (b * old).sum(2), b.sum(2) * 255; det = a11 * a22 - a12 ** 2
t = (p1 * a22 - p2 * a12) / det; w = (a11 * p2 - a12 * p1) / det; w = np.clip(w, 0, 1); t = np.clip(t, 0, 1)
low = ((w < .035) & (t > .93)) | (((np.abs(rt - T[2]) < 3) | (np.abs(rb - B[2]) < 3)) & ~near); w[low] = 0; t[low] = 1
# 큰 글자 CLI MATH·ⓜ 자리는 미적분Ⅱ와 같은 깨끗한 글자 모양으로 바꿔 끼움(원 가장자리와 겹친 곳의 얼룩 막기)
HERE = os.path.dirname(os.path.abspath(__file__)); keepv = (H, W); sv_argv = sys.argv; sys.argv = [sv_argv[0], od, "0"]
m2 = open(os.path.join(HERE, "climath_cover_m_mi2.py"), encoding="utf-8").read().split("def art(k")[0].replace("__file__", repr(os.path.join(HERE, "x"))); G = {"__name__": "m2", "__file__": os.path.join(HERE, "x")}; exec(m2, G); sys.argv = sv_argv
L, LO, MM = (G[k][Y0:Y1].astype(float) for k in ("L", "LO", "mm")); CX, CY = G["CX"], G["CY"]; rc = np.hypot(xx - CX, yy - CY); ang = np.degrees(np.arctan2(yy - CY, xx - CX))
cut = rc[(L > .9) & (rc < 130)].min(); RC = np.clip(cut + .5 - rc, 0, 1) * np.clip(rc - (cut - 4) + .5, 0, 1) * ((ang > 150) | (ang < -42)) * (xx < 989)   # ⓜ 둘레 흰 호
box = (xx > 458) & (xx < 1003) & (yy > 468) & (yy < 1280) & ~((xx < 471) & (np.abs(yy - 1008) < 9))
# 위 원호의 글자 사이 토막: 원본에서 읽은 점(839,633)(867.5,655)(895.5,670.5)을 지나는 매끈한 선 + 'I' 오른쪽 이음
from PIL import ImageDraw
pc = np.polyfit((839, 867.5, 895.5), (633, 655, 670.5), 2); im = Image.new("L", (200 * 8, 80 * 8), 0); dr = ImageDraw.Draw(im); P8 = lambda x, y: ((x - 820 + .5) * 8, (y - 620 + .5) * 8)
dr.line([P8(x, np.polyval(pc, x)) for x in np.linspace(839, 899, 60)], fill=255, width=10); dr.line([P8(980, 687.6), P8(987, 687.3)], fill=255, width=10)
arc = np.zeros((Y1 - Y0, W)); arc[620 - Y0:700 - Y0, 820:1020] = np.asarray(im.resize((200, 80), Image.BOX)) / 255 * .85
arc = np.maximum(arc, w * (w > .08) * ((xx > 985) & (yy > 676) & (yy < 692)))
side = (rb < 300) & ~box & (yy > 760) & ~((xx < 480) & (np.abs(yy - 1008) < 9)); w[side] = 0; t[side] = 1
wn, tn = arc, 1 - arc
for A, c in ((LO, 1.0), (RC, 1.0), (L, 0.016), (MM, .988)): wn = wn * (1 - A) + c * A; tn = tn * (1 - A)
chk = np.abs((old * tn[..., None] + 255 * wn[..., None]) - b).mean(2)[box]; print("글자 바꿔 낀 자리의 원본과 차이: 평균 %.2f, 30 넘는 화소 %.2f%%" % (chk.mean(), (chk > 30).mean() * 100), "자른 반지름 %.1f" % cut)
w = np.where(box, wn, w); t = np.where(box, tn, t)
# 새 바탕
c0, c1 = (48, 122, 200), (126, 216, 194); d = np.hypot(xx - (W - 1) / 2, (yy - Y0) / 1.25); z = 1 - d / d.max()
n = np.stack([np.interp(z, (0, .5, 1), (c0[i], FLAT[i], c1[i])) for i in range(3)], -1)
# 새 아래 원: 반지름 287 → 306, 파랑 → 진파랑
# 스밈·청록파랑은 배경과 같은 빛깔(사용자 '파랑이 배경과 안어울려')
R, k0, k1 = {"가": (306.0, (86, 176, 232), (38, 104, 200)), "나": (306.0, (74, 158, 232), (30, 84, 180)),
             "스밈": (306.0, (44, 150, 196), (16, 92, 158)), "더스밈": (287.5, (52, 156, 200), (20, 98, 168)), "더스밈왼쪽": (287.5, (52, 156, 200), (20, 98, 168)), "청록파랑": (306.0, (92, 196, 218), (20, 100, 164))}[KIND]; v = (np.cos(np.radians(62)), np.sin(np.radians(62))); NX = B[0] - (22 if KIND.endswith("왼쪽") else 0); rn = np.hypot(xx - NX, yy - B[1])      # 새 원 가운데 x
q = np.clip((((xx - NX) * v[0] + (yy - B[1]) * v[1]) / R + 1) / 2, 0, 1)[..., None]
inm = np.clip(R + .5 - rn, 0, 1)
if KIND.endswith("왼쪽"): inm = np.where(rc < 72, 1, inm)      # ⓜ 안쪽은 원 둘레에 갈라지지 않게 한 빛깔로
m = inm[..., None] * ({"스밈": .16 + .80 * q, "더스밈": .03 + .67 * q, "더스밈왼쪽": .03 + .67 * q}.get(KIND, 1)); n = n * (1 - m) + (np.array(k0, float) * (1 - q) + np.array(k1, float) * q) * m
# 위 산호분홍 원: 원래 진하기 그대로
k = np.zeros((Y1 - Y0, W)); k[inT] = np.clip((ft[:, 0] - FLAT[0]) / (255 - FLAT[0]), 0, 1); k = (k * np.clip(T[2] + .5 - rt, 0, 1))[..., None]; n = n * (1 - k) + np.array((255, 130, 130.0)) * k
n = n + np.random.default_rng(1).uniform(-.5, .5, n.shape); o = f.copy(); o[Y0:Y1] = n * t[..., None] + 255 * w[..., None]
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, out))
