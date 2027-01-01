# -*- coding: utf-8 -*-
"""CLIMATH(C) 대수·확률과 통계 앞표지의 좌우 색 경계를 가운데(x 736|737, 미적분Ⅰ·Ⅱ와 같음)로 (사용자 '응' — 'C 대수와 확률과 통계의 좌우 색 경계도 가운데로 맞출까요?').
python climath_cover_c_split.py 대수|확률과통계 <들어갈 그림> <나갈 그림>
- 대수: 경계 725 → 737, 경계에 중심이 맞춰져 있던 원(중심 726, 반지름 525)도 12px 함께. 확률과 통계: 경계 742~745 → 737, 삼각형은 그대로.
- 글자가 걸친 점은 먹이 섞인 만큼(k)만 두고 바탕만 바꿈. 제목 위아래 선은 옆 칸을 이어 씀."""
import sys
import numpy as np
from PIL import Image
B, I, O = sys.argv[1:4]; im = Image.open(I); a = np.asarray(im.convert("RGB")).astype(float); H, W = a.shape[:2]; X = np.arange(W); C = 737; Y0, Y1 = 258, 1672
INK = np.array((11., 13., 13.)); N = 8
def comp(p, old, new, edge):                                     # p = (1-k)old + k·먹 → (1-k)new + k·먹
    v = old - INK; k = 1 - ((p - INK) * v).sum(-1) / (v * v).sum(-1); k = k.clip(0, 1); k[k < .06] = 0; q = p + (1 - k)[..., None] * (new - old); free = (k < .06) | (edge & (k < .25)); q[free] = new[free]; q[k > .97] = p[k > .97]; return q
def lines(o, x0, x1, src):
    for r0, r1 in ((1436, 1448), (1572, 1584)): o[r0:r1, x0:x1] = a[r0:r1, src][:, None]
if B == "대수":
    L, R = np.median(a[:, 30:110], 1)[:, None], np.median(a[:, 1380:1460], 1)[:, None]; cl, cr = np.median(a[700:1100, 260:400], (0, 1)), np.median(a[700:1100, 1050:1190], (0, 1))
    def clean(s, cx, cy=875.93, r=525.0):
        y, x = np.mgrid[0:H, 0:W]; m = np.clip(r + .5 - np.hypot(x - cx, y - cy), 0, 1)[..., None]; left = (x < s)[..., None]
        return np.where(left, L * (1 - m) + cl * m, R * (1 - m) + cr * m), np.abs(np.hypot(x - cx, y - cy) - r) < 5
    old, e0 = clean(725, 725.98); new, e1 = clean(C, 737.98); z = (np.abs(old - new).max(2) > .01) | e0 | e1; z[:Y0] = z[Y1:] = False; z[:, 719:738] |= ((np.arange(H) > Y0) & (np.arange(H) < Y1))[:, None]
    o = a.copy(); q = comp(a, old, new, e0 | e1); o[z] = q[z]; lines(o, 719, C, 700); lines(o, C, C + 1, 800)
else:
    x0, x1 = 733, 758; xs = np.arange(x0, x1); o = a.copy()
    bl, br = np.median(a[:, 60:110], 1), np.median(a[:, 1400:1470], 1); il, ir = np.median(a[1180:1260, 420:460], (0, 1)), np.median(a[900:1200, 1060:1120], (0, 1))
    P = []                                                          # 삼각형 아랫변: 오른쪽 색이 바뀌는 높이
    for x in range(800, 1000, 10): t = ((a[1370:1450, x] - ir) * (br[1370:1450] - ir)).sum(1) / ((br[1370:1450] - ir) ** 2).sum(1); i = np.nonzero(t > .5)[0][0]; P.append((x, 1370 + i - (t[i] - .5) / (t[i] - t[i - 1])))
    s, b = np.polyfit(*np.array(P).T, 1); print("아랫변 y = %.4fx + %.2f" % (s, b))
    pr = lambda rows: np.median([((a[y, xs] - bl[y]) * (br[y] - bl[y])).sum(1) / ((br[y] - bl[y]) ** 2).sum() for y in rows], 0).clip(0, 1); pt, pb = pr(range(290, 330)), pr(range(1590, 1650))
    for y in range(Y0, Y1):
        ins = np.clip((s * xs + b) - y + .5, 0, 1)[:, None] if y > 1000 else np.full((len(xs), 1), float(y > 600)); w = (pt if y < 1000 else pb)[:, None]; n = (xs >= C)[:, None].astype(float)
        f = lambda w: (bl[y] * (1 - w) + br[y] * w) * (1 - ins) + (il * (1 - w) + ir * w) * ins
        o[y, x0:x1] = comp(a[y, x0:x1], f(w), f(n), np.ones(len(xs), bool))
    lines(o, x0, C, 700); lines(o, C, x1, 800)
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(O, **({"dpi": im.info["dpi"]} if "dpi" in im.info else {}))
d = np.abs(o.round() - a).max(2); w = np.argwhere(d > 0); print(B, "바뀐 범위", w.min(0), w.max(0))
