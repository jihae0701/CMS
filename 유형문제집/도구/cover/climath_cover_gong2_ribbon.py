# -*- coding: utf-8 -*-
"""(m) 공통수학2 앞표지: 유리 띠를 처음부터 새로 그려 양쪽에 넣는 시안 (2027-01-01)
python climath_cover_gong2_ribbon.py <표지 폴더> <종류 1|2|3>  → 시안/CLIMATH_공통수학2_앞표지_시안새띠N.png
띠 = 나선 모양 선 P(t)를 한 방향 E로 밀어 만든 면. 접히는 곳(윤곽)에서 나눠 뒤쪽 면 → 앞쪽 면 차례로 겹침. 글자·제목·로고는 지금 표지 것을 그대로 얹음.
"""
import os, sys
import numpy as np, cv2
from PIL import Image
od, KIND = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], od, "0"]
src = open(os.path.join(HERE, "climath_cover_m_mi2.py"), encoding="utf-8").read().split("def art(k")[0]
G = {"__name__": "m2", "__file__": os.path.join(HERE, "x")}; exec(src, G); L, LO, MM = (np.asarray(G[k]).astype(float) for k in ("L", "LO", "mm")); CX, CY = G["CX"], G["CY"]; H, W = L.shape
rd = lambda n: np.asarray(Image.open(os.path.join(od, n + ".png")).convert("RGB")).astype(float); Y0, Y1 = 264, 1666; yy, xx = np.mgrid[0:H, 0:W].astype(float)
st = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); mix = lambda a, b, w: a * (1 - w[..., None]) + np.asarray(b, float) * w[..., None]
cur = rd("CLIMATH_공통수학2_앞표지"); row = rd("CLIMATH_공통수학2_책등")[:, 1200:1240].mean(1); K = 2                       # 바탕: 왼쪽 끝은 책등 띠 색과 같게
Yk, Xk = np.mgrid[0:(Y1 - Y0) * K, 0:W * K].astype(float); Yk = (Yk + .5) / K - .5 + Y0; Xk = (Xk + .5) / K - .5
ys = np.arange(Y0 + 2, Y1 - 2); pf = np.stack([np.polyval(np.polyfit((ys - 965) / 700, row[ys, c], 7), (Yk - 965) / 700) for c in range(3)], -1); sx = st(Xk, 0, 900); im = pf + sx[..., None] * np.array((9., 7., 1.)) - st(Xk, 900, 1473)[..., None] * np.array((4., 6., 3.))
ramp = lambda v, P: np.stack([np.interp(v, [p[0] for p in P], [p[1][c] for p in P]) for c in range(3)], -1)
def ribbon(im, cx, cy, A, B, pitch, h, lean, t0, t1, grow=0., sway=0., wob=(0., 1., 0.), a0=.30, edge=1., flip=1):
    """cx,cy: 가운데 길의 위치(t=0), A·B: 옆·앞뒤 반지름, pitch: 한 바퀴에 내려가는 길이, h: 띠 폭, lean: 띠를 미는 방향의 기울기"""
    t = np.linspace(t0, t1, 24001); n = t / (2 * np.pi); wv = 1 + wob[0] * np.sin(wob[1] * t + wob[2]); rA = A * (1 + grow * n) * wv; rB = B * (1 + grow * n) * wv; px = cx + flip * (rA * np.cos(t)) + sway * n; py = cy + pitch * n + rB * np.sin(t); hh = h * (1 + grow * n)
    E = np.array((lean, 1.)) / np.hypot(lean, 1); u = px * E[1] - py * E[0]; du = np.gradient(u, t); dv = np.gradient(px * E[0] + py * E[1], t); z = np.cos(t); sg = np.sign(du); cutp = np.r_[0, np.nonzero(np.diff(sg))[0] + 1, len(t)]
    U = Xk * E[1] - Yk * E[0]; V = Xk * E[0] + Yk * E[1]; pv = px * E[0] + py * E[1]; segs = [(a, b) for a, b in zip(cutp[:-1], cutp[1:]) if b - a > 20]; segs.sort(key=lambda s: (np.mean(np.sin(t[s[0]:s[1]])) > 0, t[s[0]]))   # 뒤쪽(sin<0) 먼저
    for a, b in segs:
        front = np.mean(np.sin(t[a:b])) > 0; o = np.arange(a, b); o = o if du[(a + b) // 2] > 0 else o[::-1]; uu = u[o]; T = np.interp(U, uu, t[o]); inside = np.clip(np.minimum(U - uu[0], uu[-1] - U) * K + .5, 0, 1)
        top = np.interp(T, t, pv); HH = np.interp(T, t, hh); sl = np.interp(T, t, np.clip(dv / np.where(np.abs(du) < 1e-6, 1e-6, du), -60, 60)); k = 1 / np.sqrt(1 + sl * sl); d0 = (V - top) * k; d1 = (top + HH - V) * k
        cov = inside * np.clip(d0 * K + .5, 0, 1) * np.clip(d1 * K + .5, 0, 1)
        if cov.max() == 0: continue
        s = np.clip((V - top) / HH, 0, 1); half = (uu[-1] - uu[0]) / 2; f = np.sqrt(np.clip(1 - ((U - (uu[0] + uu[-1]) / 2) / half) ** 2, 0, 1)); q = (U - uu[0]) / (2 * half)      # f: 정면 1, 접히는 곳 0
        tb, td, tl, tn = (np.array(c, float) for c in TONE[OUT if front else IN]); base = tb + (s - .5)[..., None] * 14; deep = np.broadcast_to(td, im.shape); lite = np.broadcast_to(tl, im.shape); w = (1 - f) ** 1.6; col = mix(base, deep, np.clip(w * (.95 if front else .6), 0, 1))
        sh = np.exp(-((q - .30 - .12 * s) / .10) ** 2) * .75 + np.exp(-((q - .78 + .10 * s) / .05) ** 2) * .45; col = mix(col, lite, np.clip(sh * (.9 if front else .7), 0, 1))
        al = (a0 + (.12 if front else 0)) * (1 + .5 * s) + .42 * w + .16 * sh; al = np.clip(al * (1 - .30 * np.exp(-((q - .55) / .16) ** 2)), 0, .93); im = mix(im, col, al * cov)
        for d, top_ in ((d0, True), (d1, False)):                                       # 두꺼운 유리 모서리: 짙은 선 - 파란 띠 - 밝은 선
            var = .5 + .5 * np.sin(T * 1.0 + (.6 if top_ else 2.4)); wd = (1.5 + 7.5 * var ** 1.5) * edge; vis = (1. if front else .62) * (1 if top_ else .8)
            band = st(d, 0, .8) * (1 - st(d, wd, wd + 1.2)); im = mix(im, mix(lite, deep, .35 + .65 * var), band * cov * vis * .78)
            im = mix(im, (252, 255, 255), np.exp(-((d - wd - 1.9) / 1.3) ** 2) * cov * vis * (.35 + .5 * (1 - var))); im = mix(im, tn, np.clip(1.5 - d, 0, 1) * cov * vis * (.25 + .65 * var))
        rim = np.exp(-np.minimum(U - uu[0], uu[-1] - U) / 2.2) * cov; im = mix(im, lite, rim * .5)
    return im
TONE = {"보라": ((168, 172, 255), (104, 98, 236), (230, 228, 255), (58, 46, 170)), "파랑": ((122, 190, 255), (30, 108, 242), (208, 236, 255), (8, 36, 140)), "민트": ((140, 236, 214), (18, 178, 172), (216, 255, 240), (4, 96, 108)), "연두": ((190, 240, 170), (70, 190, 120), (238, 255, 220), (20, 110, 70))}
OUT, IN = {"1": ("파랑", "민트"), "2": ("보라", "민트"), "3": ("민트", "보라")}[KIND]
pi = np.pi
im = ribbon(im, 1335, 285, 345, 118, 800, 330, -.20, -1.9 * pi, 4.2 * pi, flip=-1, sway=115, wob=(.16, .55, .4))      # 오른쪽: 위에서 아래로 내려가며 바깥으로
im = ribbon(im, 215, 1640, 300, 104, 700, 290, .20, -5.1 * pi, 1.6 * pi, sway=105, wob=(.15, .6, 2.0))                 # 왼쪽: 아래에서 위로 올라가며 바깥으로
band = cv2.resize(im.astype(np.float32), (W, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(float) + np.random.default_rng(1).uniform(-.5, .5, (Y1 - Y0, W, 1)); o = cur.copy(); o[Y0 - 8:Y0] = 254.; o[Y1:Y1 + 8] = 254.; o[Y0:Y1] = band
def over(o, a, c): return o * (1 - a[..., None]) + np.asarray(c, float) * a[..., None]
ang = np.degrees(np.arctan2(yy - CY, xx - CX)); rc = np.hypot(xx - CX, yy - CY); cut = rc[(L > .9) & (rc < 130)].min(); RC = np.clip(cut + .5 - rc, 0, 1) * np.clip(rc - (cut - 4) + .5, 0, 1) * ((ang > 150) | (ang < -42)) * (xx < 989)
ink = np.median(cur[L > .99], 0); o = over(over(over(over(o, LO, 255.), RC, 255.), L, ink), MM, ink)
bx = (slice(1432, 1590), slice(445, 1030)); r = cur[bx]; wht = (r.min(2) > 236).astype(np.uint8); n, lb, sts, _ = cv2.connectedComponentsWithStats(wht); big = np.isin(lb, [i for i in range(1, n) if sts[i, 4] > 150]).astype(np.uint8)     # 제목과 두 줄
e = lambda k: cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))) > 0; lum = r.mean(2); a = np.where(e(3), 1., np.where(e(9), np.clip((205 - lum) / 180, 0, 1), 0)); c = np.where(e(3)[..., None], r, 18.)
for rw in (slice(0, 24), slice(132, 158)):                                                  # 두 줄은 길이 방향으로 똑같으니 깨끗한 곳(x 620)을 씀
    X = np.arange(445, 1030); m = (X > 461) & (X < 1012); a[rw, :] = np.where(m, a[rw, 175:176], a[rw, :]); c[rw, :] = np.where(m[None, :, None], c[rw, 175:176], c[rw, :])
o[bx] = o[bx] * (1 - a[..., None]) + c * a[..., None]
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, f"시안/CLIMATH_공통수학2_앞표지_시안새띠{KIND}.png"))
