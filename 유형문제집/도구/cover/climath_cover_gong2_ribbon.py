# -*- coding: utf-8 -*-
"""(m) 공통수학2 앞표지: 유리 띠를 처음부터 새로 그려 양쪽에 넣는 시안 (2027-01-01)
python climath_cover_gong2_ribbon.py <표지 폴더> <종류 1|2|3 | 가|나>  → 시안/CLIMATH_공통수학2_앞표지_시안새띠N.png
띠 = 나선 모양 선 P(t)를 한 방향 E로 밀어 만든 면. 접히는 곳(윤곽)에서 나눠 뒤쪽 면 → 앞쪽 면 차례로 겹침. 글자·제목·로고는 지금 표지 것을 그대로 얹음.
"""
import os, sys
import numpy as np, cv2
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d as gf1
from PIL import Image
od, KIND = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], od, "0"]
src = open(os.path.join(HERE, "climath_cover_m_mi2.py"), encoding="utf-8").read().split("def art(k")[0]
G = {"__name__": "m2", "__file__": os.path.join(HERE, "x")}; exec(src, G); L, LO, MM = (np.asarray(G[k]).astype(float) for k in ("L", "LO", "mm")); CX, CY = G["CX"], G["CY"]; H, W = L.shape
rd = lambda n: np.asarray(Image.open(os.path.join(od, n + ".png")).convert("RGB")).astype(float); Y0, Y1 = int(os.environ.get("RIB_Y0", 264)), 1666; yy, xx = np.mgrid[0:H, 0:W].astype(float)
st = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); mix = lambda a, b, w: a * (1 - w[..., None]) + np.asarray(b, float) * w[..., None]
cur = rd("시안/이전_CLIMATH_공통수학2_앞표지_새띠전"); row = rd("CLIMATH_공통수학2_책등")[:, 1200:1240].mean(1); K = 3                       # 바탕: 왼쪽 끝은 책등 띠 색과 같게
Yk, Xk = np.mgrid[0:(Y1 - Y0) * K, 0:W * K].astype(float); Yk = (Yk + .5) / K - .5 + Y0; Xk = (Xk + .5) / K - .5
ys = np.arange(266, Y1 - 2); pf = np.stack([np.polyval(np.polyfit((ys - 965) / 700, row[ys, c], 7), (Yk - 965) / 700) for c in range(3)], -1); sx = st(Xk, 0, 900); im = pf + sx[..., None] * np.array((9., 7., 1.)) - st(Xk, 900, 1473)[..., None] * np.array((4., 6., 3.))
ramp = lambda v, P: np.stack([np.interp(v, [p[0] for p in P], [p[1][c] for p in P]) for c in range(3)], -1)
def ribbon(im, cx, cy, A, B, pitch, h, lean, t0, t1, grow=0., sway=0., wob=(0., 1., 0.), a0=.30, edge=1., flip=1):
    """cx,cy: 가운데 길의 위치(t=0), A·B: 옆·앞뒤 반지름, pitch: 한 바퀴에 내려가는 길이, h: 띠 폭, lean: 띠를 미는 방향의 기울기"""
    t = np.linspace(t0, t1, 24001); n = t / (2 * np.pi); wv = 1 + wob[0] * np.sin(wob[1] * t + wob[2]); rA = A * (1 + grow * n) * wv; rB = B * (1 + grow * n) * wv; px = cx + flip * (rA * np.cos(t)) + sway * n; py = cy + pitch * n + rB * np.sin(t); hh = h * (1 + grow * n); return sheets(im, t, px, py, hh, lean, a0, edge)
def follow(im, P, h, lean, a0=.30, edge=1., first=True):          # 정한 점들을 지나는 윗선 P를 따라 띠를 만듦(지금 표지 띠 모양)
    P = np.array(P, float); k = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T) ** .75)]; t = np.linspace(0, k[-1], 24001); q = CubicSpline(k, P[:, :2])(t); hh = h * gf1(np.interp(t, k, P[:, 2]), 900, mode="nearest")
    return sheets(im, t * (2 * np.pi / 900 ** .75 / 1.6), q[:, 0], q[:, 1], hh, lean, a0, edge, first)
def sheets(im, t, px, py, hh, lean, a0, edge, first=None):
    E = np.array((lean, 1.)) / np.hypot(lean, 1); u = px * E[1] - py * E[0]; du = np.gradient(u, t); dv = np.gradient(px * E[0] + py * E[1], t); z = np.cos(t); sg = np.sign(du); cutp = np.r_[0, np.nonzero(np.diff(sg))[0] + 1, len(t)]
    UF = Xk * E[1] - Yk * E[0]; VF = Xk * E[0] + Yk * E[1]; full = im.copy(); pv = px * E[0] + py * E[1]; segs = [(a, b) for a, b in zip(cutp[:-1], cutp[1:]) if b - a > 20]; segs.sort(key=lambda s: (0 if first is not None else np.mean(np.sin(t[s[0]:s[1]])) > 0, t[s[0]])); t0, t1 = t[0], t[-1]   # 뒤쪽(sin<0) 먼저
    for i, (a, b) in enumerate(segs):
        front = (i % 2 == 0) == first if first is not None else np.mean(np.sin(t[a:b])) > 0; bx0, bx1 = min(px[a:b].min(), (px + E[0] * hh)[a:b].min()) - 50, max(px[a:b].max(), (px + E[0] * hh)[a:b].max()) + 50; by0, by1 = py[a:b].min() - 50 - Y0, (py + E[1] * hh)[a:b].max() + 50 - Y0
        sl_ = (slice(max(int(by0 * K), 0), max(int(by1 * K), 0)), slice(max(int(bx0 * K), 0), max(int(bx1 * K), 0)))
        if full[sl_].size == 0: continue
        im = full[sl_]; U, V = UF[sl_], VF[sl_]; o = np.arange(a, b); o = o if du[(a + b) // 2] > 0 else o[::-1]; uu = u[o]; T = np.interp(U, uu, t[o]); inside = st(np.minimum(U - uu[0], uu[-1] - U), -.1, 1.3)
        top = np.interp(T, t, pv); HH = np.interp(T, t, hh); sl = np.interp(T, t, np.clip(dv / np.where(np.abs(du) < 1e-6, 1e-6, du), -60, 60)); k = 1 / np.sqrt(1 + sl * sl); d0 = (V - top) * k; d1 = (top + HH - V) * k
        cov = inside * np.clip(d0 * K + .5, 0, 1) * np.clip(d1 * K + .5, 0, 1)
        if cov.max() == 0: continue
        s = np.clip((V - top) / HH, 0, 1); half = (uu[-1] - uu[0]) / 2; f = np.sqrt(np.clip(1 - ((U - (uu[0] + uu[-1]) / 2) / half) ** 2, 0, 1)); q = (U - uu[0]) / (2 * half)      # f: 정면 1, 접히는 곳 0
        me = LAST if LAST and i == len(segs) - 1 else OUT if front else IN; tb, td, tl, tn = (np.array(c, float) for c in TONE[me]); fr = float(front)
        xa = lambda n: .13 if n == "짙은보라" else .10 if n == "파란민트" else .26 if KIND in "다라마바사아자차카타파하거너더" and n == "파랑" else 0; ex = xa(me)
        if GRAD:                                                                         # 면마다 가운데에서 제 색, 접히는 곳에서는 이웃 면과 똑같이 섞인 색 → 색이 띠를 따라 이어짐
            fs = [(j % 2 == 0) == first for j in range(len(segs))]; ns = [LAST if LAST and j == len(segs) - 1 else OUT if v else IN for j, v in enumerate(fs)]; ns = [FIX.get(j, n_) for j, n_ in enumerate(ns)]; tk = [t[a_] + (t[b_ - 1] - t[a_]) * (.62 if j == 0 else .38 if j == len(segs) - 1 else .5) for j, (a_, b_) in enumerate(segs)]
            ps = np.clip(np.interp(T, tk, np.arange(len(tk))), 0, len(tk) - 1.0001); i0 = ps.astype(int); e_ = ps - i0; e_ = e_ * e_ * (3 - 2 * e_); gm = lambda v: np.asarray(v, float)[i0] * (1 - (e_ if np.ndim(v) == 1 else e_[..., None])) + np.asarray(v, float)[i0 + 1] * (e_ if np.ndim(v) == 1 else e_[..., None])
            tb, td, tl, tn = (gm([TONE[n][c] for n in ns]) for c in range(4)); ex = gm([xa(n) for n in ns]); fr = gm([float(v) for v in fs])
            if HEAD and i == 0: hw = (1 - st((T - t[a]) / (t[b - 1] - t[a]), *((.72, 1.) if KIND == "카" else (.62, 1.) if KIND in "타파하거" else (.52, 1.) if KIND in "바사아자차카타파하거" else (.40, .92)))) * (1 - .40 * np.clip((V - top) / HH, 0, 1)) * HEAD; tb, td, tl, tn = (mix(v, TONE["짙은보라"][c], hw) for c, v in enumerate((tb, td, tl, tn)))      # 띠가 시작하는 위쪽에 보랏빛
        base = tb + (s - .5)[..., None] * 14; deep = np.broadcast_to(td, im.shape); lite = np.broadcast_to(tl, im.shape); w = (1 - f) ** 1.6; col = mix(base, deep, np.clip(w * (.6 + .35 * fr), 0, 1))
        if GLASS:                                                                        # 유리: 그림자, 굴절, 맑은 가운데, 진한 접힘, 또렷한 빛줄기
            cs = cv2.GaussianBlur(cov.astype(np.float32), (0, 0), 9 * K); cs = cv2.warpAffine(cs, np.float32([[1, 0, 5 * K], [0, 1, 10 * K]]), cs.shape[::-1], borderMode=cv2.BORDER_REPLICATE); im = im * (1 - .07 * (cs * (1 - cov * .5))[..., None])
            bend = (2 * q - 1) * ((1 - f) ** 2 * 26 + 8) * K * (half / (half + 60)); rim_ = 9 * K * (np.exp(-d0 / 7) - np.exp(-np.maximum(d1, 0) / 7)); gy, gx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(np.float32)
            rf = cv2.remap(im.astype(np.float32), (gx - bend * cov).astype(np.float32), (gy - rim_ * cov).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(float); im = mix(im, rf, cov)
            hue = TONE[IN if front else OUT]; col = mix(col, np.array(hue[0], float), .16 * st(q + .25 * (s - .5), .45, .95) * f)                    # 은은한 빛깔 변화(다른 색이 살짝 비침)
            al = np.clip((a0 + .16 + ex) + .10 * s + .52 * w - .08 * np.exp(-((q - .52) / .2) ** 2), .10, .95); im = mix(im, col, al * cov)
            ln = lambda c0, wl, wr, sl: np.where(q + sl * (s - .5) < c0, np.exp(-((q + sl * (s - .5) - c0) / wl) ** 2), np.exp(-((q + sl * (s - .5) - c0) / wr) ** 2))     # 한쪽은 날카롭고 한쪽은 퍼지는 빛
            fade = .55 + .45 * np.cos((s - .35) * 2.6); gl = (ln(.27, .006, .085, .10) * .50 + ln(.335, .004, .010, .10) * .55 + ln(.80, .060, .005, -.08) * .38 + ln(.60, .03, .03, .05) * .14) * fade * (.8 + .2 * fr); im = mix(im, (255, 255, 255), np.clip(gl, 0, .8) * cov)
            ca = np.exp(-((d1 - 16) / 9) ** 2) * .28 + np.exp(-((d0 - 17) / 8) ** 2) * .20; im = mix(im, lite, ca * cov)                               # 모서리 안쪽으로 번지는 빛
        else:
            sh = np.exp(-((q - .30 - .12 * s) / .10) ** 2) * .75 + np.exp(-((q - .78 + .10 * s) / .05) ** 2) * .45; col = mix(col, lite, np.clip(sh * (.9 if front else .7), 0, 1))
            al = (a0 + (.12 if front else 0)) * (1 + .5 * s) + .42 * w + .16 * sh; al = np.clip(al * (1 - .30 * np.exp(-((q - .55) / .16) ** 2)), 0, .93); im = mix(im, col, al * cov)
        for d, top_ in ((d0, True), (d1, False)):                                       # 두꺼운 유리 모서리: 짙은 선 - 파란 띠 - 밝은 선
            var = .5 + .5 * np.sin(T * 1.0 + (.6 if top_ else 2.4)); wd = (1.5 + 7.5 * var ** 1.5) * edge; vis = (.62 + .38 * fr) * (1 if top_ else .8)
            band = st(d, 0, .8) * (1 - st(d, wd, wd + 1.2)); im = mix(im, mix(lite, deep, .35 + .65 * var), band * cov * vis * .78)
            im = mix(im, (252, 255, 255), np.exp(-((d - wd - 1.9) / 1.3) ** 2) * cov * vis * (.35 + .5 * (1 - var))); im = mix(im, tn, np.clip(1.5 - d, 0, 1) * cov * vis * (.25 + .65 * var))
        rim = np.exp(-np.minimum(U - uu[0], uu[-1] - U) / 2.2) * cov; im = mix(im, lite, rim * .5); full[sl_] = im
    return full
TONE = {"보라": ((168, 172, 255), (104, 98, 236), (230, 228, 255), (58, 46, 170)), "파랑": ((122, 190, 255), (30, 108, 242), (208, 236, 255), (8, 36, 140)), "민트": ((140, 236, 214), (18, 178, 172), (216, 255, 240), (4, 96, 108)), "짙은보라": ((180, 150, 255), (112, 66, 236), (238, 230, 255), (58, 26, 158)), "푸른민트": ((98, 222, 236), (6, 160, 204), (214, 252, 255), (0, 78, 122)), "연두": ((190, 240, 170), (70, 190, 120), (238, 255, 220), (20, 110, 70))}
LAST = None; HEAD, FIX = 0, {}; GRAD = KIND in "라마바사아자차카타파하거너더"; GLASS = KIND in "가나다라마바사아자차카타파하거너더"; OUT, IN = {"1": ("파랑", "민트"), "2": ("보라", "민트"), "3": ("민트", "보라"), "가": ("짙은보라", "푸른민트"), "나": ("푸른민트", "짙은보라"), "다": ("푸른민트", "짙은보라"), "라": ("푸른민트", "짙은보라"), "마": ("푸른민트", "짙은보라"), "바": ("푸른민트", "짙은보라"), "사": ("푸른민트", "짙은보라"), "아": ("푸른민트", "짙은보라"), "자": ("푸른민트", "짙은보라"), "차": ("푸른민트", "짙은보라"), "카": ("푸른민트", "짙은보라"), "타": ("푸른민트", "짙은보라"), "파": ("푸른민트", "짙은보라"), "하": ("푸른민트", "짙은보라"), "거": ("푸른민트", "짙은보라"), "너": ("푸른민트", "짙은보라"), "더": ("푸른민트", "짙은보라")}[KIND]
pi = np.pi
if KIND in "123":
    im = ribbon(im, 1335, 285, 345, 118, 800, 330, -.20, -1.9 * pi, 4.2 * pi, flip=-1, sway=115, wob=(.16, .55, .4))      # 오른쪽: 위에서 아래로 내려가며 바깥으로
    im = ribbon(im, 215, 1640, 300, 104, 700, 290, .20, -5.1 * pi, 1.6 * pi, sway=105, wob=(.15, .6, 2.0))                 # 왼쪽: 아래에서 위로 올라가며 바깥으로
else:             # 지금 표지의 띠가 지나가는 길을 따름: 오른쪽 큰 띠, 왼쪽 아래 작은 띠
    # 점마다 (x, 윗선 y, 굵기). 위로 갈수록 굵게, 위쪽 띠의 접힌 곳은 모두 화면 안에
    R = [(1760, 130, 1.55), (1600, 150, 1.53), (1420, 192, 1.5), (1250, 250, 1.46), (1135, 318, 1.42), (1092, 384, 1.38), (1115, 448, 1.34), (1205, 522, 1.3), (1320, 594, 1.26), (1405, 660, 1.22), (1436, 718, 1.18), (1412, 768, 1.14), (1330, 800, 1.1), (1200, 816, 1.07), (1040, 822, 1.03), (900, 828, 1), (822, 842, .97), (795, 876, .94), (828, 928, .92), (900, 985, .9), (1000, 1056, .87), (1110, 1138, .84), (1206, 1232, .8), (1262, 1322, .76), (1270, 1385, .73), (1232, 1452, .7), (1150, 1510, .67), (1020, 1566, .64), (880, 1620, .6), (760, 1676, .57), (690, 1740, .55)]
    Lf = [(-170, 1228, 1.7), (-60, 1244, 1.66), (60, 1254, 1.6), (200, 1258, 1.5), (290, 1262, 1.42), (340, 1284, 1.35), (352, 1318, 1.28), (326, 1368, 1.2), (250, 1440, 1.1), (160, 1520, 1), (100, 1580, .92), (76, 1622, .86), (100, 1648, .82), (160, 1642, .78), (270, 1614, .74), (380, 1590, .7), (450, 1590, .67), (496, 1620, .64), (516, 1680, .6), (500, 1760, .6)]
    LAST = "민트" if KIND in "다라마바사아자차카타파하거너더" else None; im = follow(im, R, 335, -.13, first=False, edge=1.15); LAST = None                # 다: 오른쪽 띠 맨 아래 면은 민트
    if KIND in "다라마바사아자차카타파하거너더":                                                       # 오른쪽은 '나' 그대로, 왼쪽은 매끈한 민트·파랑 띠(띠2의 길)
        OUT, IN = "민트", "파랑"; HEAD = {"마": .85, "바": .72, "사": .72, "아": .72, "자": .72, "차": .8, "카": .9, "타": .85, "파": .85, "하": .85, "거": .85, "너": .66, "더": .66}.get(KIND, 0); Lf = [(-260, 960, 2.12), (-120, 1030, 2.), (20, 1100, 1.87), (150, 1162, 1.72), (260, 1212, 1.58), (335, 1254, 1.44), (362, 1302, 1.33), (338, 1350, 1.24), (285, 1398, 1.16), (225, 1448, 1.08), (175, 1498, 1.), (156, 1542, .93), (178, 1578, .87), (245, 1604, .81), (330, 1626, .76), (410, 1652, .73), (455, 1692, .7), (440, 1740, .67), (380, 1800, .64)]
    if KIND == "바":                                                       # 왼쪽 띠를 위쪽에서 한 번 더 감음(오른쪽에서 접히고 왼쪽에서 접힌 뒤 앞의 띠로 이어짐)
        Lf = [(-330, 850, 1.98), (-180, 868, 1.96), (-30, 884, 1.93), (100, 902, 1.9), (195, 928, 1.87), (228, 966, 1.84), (198, 1008, 1.81), (138, 1048, 1.78), (92, 1086, 1.75), (82, 1118, 1.72), (114, 1148, 1.69), (182, 1180, 1.65)] + Lf[4:]
    if KIND == "사":                                                       # 위에서 비스듬히 내려오고, 왼쪽 접힘이 표지 끝 가까이(안에 다 보임)
        Lf = [(-330, 672, 1.88), (-180, 742, 1.86), (-14, 818, 1.83), (110, 874, 1.79), (188, 916, 1.75), (216, 956, 1.72), (190, 998, 1.69), (128, 1032, 1.67), (62, 1062, 1.65), (22, 1094, 1.63), (40, 1124, 1.62), (108, 1152, 1.61), (186, 1182, 1.6)] + Lf[4:]
    if KIND in "아자":                                                       # 같은 흐름에서 띠가 표지 왼쪽 밖으로 나갔다 돌아옴
        Lf = [(-330, 660, 1.9), (-180, 730, 1.88), (-20, 804, 1.85), (120, 866, 1.81), (214, 914, 1.77), (248, 960, 1.73), (212, 1004, 1.7), (124, 1036, 1.68), (20, 1060, 1.66), (-60, 1086, 1.64), (-84, 1110, 1.63), (-40, 1128, 1.62), (60, 1150, 1.61), (168, 1178, 1.6)] + Lf[4:]
    if KIND == "자":                                                       # 아와 같은 길, 굵기는 길을 따라 완만하게(위 1.5 → 아래 1.0)
        _p = np.array(Lf); _k = np.r_[0, np.cumsum(np.hypot(*np.diff(_p[:, :2], axis=0).T))]; Lf = [(x, y, float(np.interp(k_ / _k[-1], [0, .15, .85, 1], [1.54, 1.50, 1.04, 1.0]))) for (x, y, _), k_ in zip(Lf, _k)]; print("굵기(px)", [(int(x), int(y), round(w_ * 165)) for x, y, w_ in Lf])
    if KIND == "차":                                                       # 고르게 풀린 리본: 한 바퀴(n)마다 같은 간격·같은 폭으로 내려오는 나선. 오른쪽 접힘 n=0,1,2, 왼쪽 접힘 n=-.5,.5(표지 밖),1.5
        _n = np.linspace(-.46, 2.4, 41); _c = np.cos(2 * np.pi * _n); Lf = list(zip(66 + 98 * _n + (168 - 4 * _n) * _c, 918 + 350 * _n + 12 * _c, np.interp(_n, [-.5, 2.4], [1.50, 1.12])))
    if KIND in "카타하":                                                       # 고르게 풀리되 아래로 갈수록 작아지는 나선: 한 바퀴마다 굵기·감기는 폭·간격이 모두 같은 비율(q)로 줄어듦. 맨 윗단은 표지 밖에서 끝만 살짝 보임
        _q = .73; _n = np.linspace(-.46, 2.6, 45); _g = _q ** _n; _u = (1 - _g) / (1 - _q); _c = np.cos(2 * np.pi * _n); Lf = list(zip((-78 + 238 * _u if KIND == "카" else -18 + 188 * _u) + 195 * _g * _c, 846 + 462 * _u + 14 * _g * _c, 250 / 165 * _g))
    if KIND == "파":                                                       # 타에서 위쪽을 더 두껍게: 줄어드는 비율을 .73 → .64 로(굵기·폭·간격 함께)
        _q = .64; _n = np.linspace(-.46, 2.6, 45); _g = _q ** _n; _u = (1 - _g) / (1 - _q); _c = np.cos(2 * np.pi * _n); Lf = list(zip(-30 + 207 * _u + 215 * _g * _c, 790 + 520 * _u + 15 * _g * _c, 330 / 165 * _g))
    if KIND == "하": Lf = [(x, y, w_ * (1 + .34 * float(st(1.5 - n_, 0, 1.5)))) for (x, y, w_), n_ in zip(Lf, _n)]; print("굵기(px)", [(round(float(n_), 2), round(w_ * 165)) for (_, _, w_), n_ in zip(Lf, _n)][::6])       # 길·간격·아래 굵기는 타 그대로, 위쪽 굵기만 두껍게
    if KIND == "거":                                                       # 위쪽은 하 그대로 두껍게, 중간부터 아래는 더 얇게 하고 꼬임 간격도 좁힘. 반 바퀴마다: 가운데 x, 감기는 반폭, 윗선 y, 굵기
        _k = np.arange(-.5, 3.1, .5); _n = np.linspace(-.46, 2.98, 57); _f = lambda v: CubicSpline(_k, v)(_n); _c = np.cos(2 * np.pi * _n); _A = _f([228, 195, 166, 130, 98, 74, 56, 43])
        Lf = list(zip(_f([-137, -18, 83, 160, 210, 246, 272, 291]) + _A * _c, _f([555, 846, 1095, 1285, 1428, 1536, 1618, 1680]) + 14 * _A / 195 * _c, np.exp(_f(np.log([400, 335, 258, 180, 126, 92, 70, 54]))) / 165))
    if KIND in "타파하거더": FIX = {2: "파란민트"} if KIND == "더" else {4: "파란민트", 6: "파란민트"}; TONE["파란민트"] = tuple(tuple(.68 * m_ + .32 * b_ for m_, b_ in zip(TONE["민트"][c], TONE["파랑"][c])) for c in range(4))      # 타: 카에서 윗단을 조금 더 보이게, 맨 아래 단에 민트빛. 너: 마(띠8)에서 보랏빛을 줄임, 더: 너 + 맨 아래 단 민트빛
    im = follow(im, Lf, 165, -.01 if KIND in "다라마바사아자차카타파하거너더" else .08, edge=.8, first=False)
band = cv2.resize(im.astype(np.float32), (W, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(float) + np.random.default_rng(1).uniform(-.5, .5, (Y1 - Y0, W, 1)); o = cur.copy(); o[Y0 - 8:Y0] = 254.; o[Y1:Y1 + 8] = 254.; o[Y0:Y1] = band
def over(o, a, c): return o * (1 - a[..., None]) + np.asarray(c, float) * a[..., None]
ang = np.degrees(np.arctan2(yy - CY, xx - CX)); rc = np.hypot(xx - CX, yy - CY); cut = rc[(L > .9) & (rc < 130)].min(); RC = np.clip(cut + .5 - rc, 0, 1) * np.clip(rc - (cut - 4) + .5, 0, 1) * ((ang > 150) | (ang < -42)) * (xx < 989)
ink = np.median(cur[L > .99], 0); o = over(over(over(over(o, LO, 255.), RC, 255.), L, ink), MM, ink)
bx = (slice(1432, 1590), slice(445, 1030)); r = cur[bx]; wht = (r.min(2) > 236).astype(np.uint8); n, lb, sts, _ = cv2.connectedComponentsWithStats(wht); big = np.isin(lb, [i for i in range(1, n) if sts[i, 4] > 150]).astype(np.uint8)     # 제목과 두 줄
e = lambda k: cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))) > 0; lum = r.mean(2); a = np.where(e(3), 1., np.where(e(9), np.clip((205 - lum) / 180, 0, 1), 0)); c = np.where(e(3)[..., None], r, 18.)
for rw in (slice(0, 24), slice(132, 158)):                                                  # 두 줄은 길이 방향으로 똑같으니 깨끗한 곳(x 620)을 씀
    X = np.arange(445, 1030); m = (X > 461) & (X < 1012); a[rw, :] = np.where(m, a[rw, 175:176], a[rw, :]); c[rw, :] = np.where(m[None, :, None], c[rw, 175:176], c[rw, :])
o[bx] = o[bx] * (1 - a[..., None]) + c * a[..., None]
Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, f"시안/CLIMATH_공통수학2_앞표지_시안새띠{KIND}{os.environ.get("RIB_SUF", "")}.png"))
