# -*- coding: utf-8 -*-
"""(m) 공통수학1·2 앞표지 배경의 어색한 곳 다듬기 (2027-01-01): python climath_cover_gong_fix.py <표지 폴더> [1|2]
원본 시안/이전_CLIMATH_공통수학N_앞표지_배경고치기전.png → 시안/CLIMATH_공통수학N_앞표지_시안배경고침.png
공통수학1: 고리 구멍 안 분홍 조각 둘, m 위 흰 얼룩, 왼쪽 아래 고리 끝 테두리, 바탕 가로 줄
공통수학2: 왼쪽 리본 윗선 끊김(두 곳)·점·뭉개진 끝, 제목 둘레 긁힌 자국, ⓜ 둘레 얼룩, 오른쪽 위 리본 경계·선
"""
import os, sys
import numpy as np, cv2
from PIL import Image
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as gf1
od = sys.argv[1]; ARG = sys.argv[2:]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], od, "0"]
src = open(os.path.join(HERE, "climath_cover_m_mi2.py"), encoding="utf-8").read().split("def art(k")[0]
G = {"__name__": "m2", "__file__": os.path.join(HERE, "x")}; exec(src, G); L, LO, MM = (np.asarray(G[k]).astype(float) for k in ("L", "LO", "mm")); CX, CY = G["CX"], G["CY"]
H, W = L.shape; yy, xx = np.mgrid[0:H, 0:W].astype(float); Y0, Y1 = 264, 1666
rd = lambda n: np.asarray(Image.open(os.path.join(od, n + ".png")).convert("RGB")).astype(float)
sv = lambda a, n: Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, n + ".png"))
mix = lambda a, b, w: a * (1 - w[..., None]) + b * w[..., None]
st = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
def poly(P, n=400, k=8):                                         # 닫힌 부드러운 곡선 안쪽(계단 없이)
    P = np.array(P + P[:1], float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = CubicSpline(t, P, bc_type="periodic")(np.linspace(0, t[-1], n))
    x0, y0 = (q.min(0) - 4).astype(int); x1, y1 = (q.max(0) + 5).astype(int); m = np.zeros(((y1 - y0) * k, (x1 - x0) * k), np.uint8)
    cv2.fillPoly(m, [((q - (x0, y0) + .5) * k).round().astype(np.int32)], 255); o = np.zeros((H, W)); o[y0:y1, x0:x1] = cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) / 255.; return o
def stroke(P, width, n=200, k=8):                                # 곡선 따라 선(각 점의 진행 비율도 돌려줌)
    P = np.array(P, float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = CubicSpline(t, P)(np.linspace(0, t[-1], n)); d = np.full((H, W), 99.); s = np.zeros((H, W))
    x0, y0 = (q.min(0) - 12).astype(int); x1, y1 = (q.max(0) + 13).astype(int); Dd = np.hypot(xx[y0:y1, x0:x1, None] - q[:, 0], yy[y0:y1, x0:x1, None] - q[:, 1]); d[y0:y1, x0:x1] = Dd.min(2); s[y0:y1, x0:x1] = Dd.argmin(2) / (n - 1)
    return np.clip(width / 2 + .5 - d, 0, 1), s, d
def fill(im, mask, box, it=3000):                                # 둘레 색으로 부드럽게 메움
    y0, y1, x0, x1 = box; a = im[y0:y1, x0:x1].copy(); m = mask[y0:y1, x0:x1]; k = (~m).astype(float); b = gf(a * k[..., None], (6, 6, 0)) / np.maximum(gf(k, 6), 1e-4)[..., None]; a[m] = b[m]
    for _ in range(it): a[m] = ((np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 4)[m]
    o = im.copy(); o[y0:y1, x0:x1] = a; return o
box = (CY - 90, CY + 91, CX - 90, CX + 91); glyph = lambda c: np.clip(MM, 0, 1)
def one():
    a = rd("시안/이전_CLIMATH_공통수학1_앞표지_배경고치기전"); row = np.median(a[:, 4:24], 1)
    T = row.copy(); T[Y0:Y1] = gf1(np.pad(row[Y0:Y1], ((120, 120), (0, 0)), mode="reflect", reflect_type="odd"), 30, axis=0)[120:-120]
    bg = np.repeat(row[:, None], W, 1); ln = a[:, 940:960].mean(1); bg[1568:1584] = ln[1568:1584, None]                       # 제목 줄이 지나는 높이는 줄까지
    h1 = poly([(1300, 592), (1330, 607), (1352, 619), (1376, 633), (1398, 648), (1416, 663), (1432, 681), (1446, 701), (1457, 721), (1461, 736), (1456, 747), (1441, 754), (1420, 756.5), (1396, 755), (1366, 749.5), (1338, 740.5), (1318, 731.5), (1290, 690), (1285, 620)])
    h2 = poly([(480, 1470), (500, 1482), (522, 1497), (540, 1513), (555, 1531), (570, 1551), (584, 1573), (592, 1592), (596, 1607), (594, 1616), (586, 1621), (565, 1623), (552, 1620), (540, 1615.5), (528, 1610), (515, 1605), (502, 1598), (490, 1590), (482, 1578), (486, 1555), (474, 1500)])
    a = mix(a, bg, np.maximum(h1, h2))
    g = glyph(0); ins = (np.hypot(xx - CX, yy - CY) < 58); drop = (a.min(2) > 226) & ins & (yy < CY); n, lb = cv2.connectedComponents(drop.astype(np.uint8)); k = np.bincount(lb[drop]).argmax(); drop = cv2.dilate((lb == k).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    ink = np.median(a[(g > .99) & ins], 0); b = fill(a, (drop & ins) | (cv2.dilate((g > .004).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0), box); near = gf((drop & ins).astype(float), 1.5)
    a = mix(a, mix(b, np.broadcast_to(ink, a.shape), g), np.clip(near * 2.5, 0, 1) * (ins & (np.hypot(xx - CX, yy - CY) < 57)))
    s, t, d = stroke([(702, 1572), (698, 1588), (689, 1603), (677, 1615), (664, 1624), (646, 1632)], 3); w = gf(s, .8) * .75 * st(t, 0, .35) * (1 - st(t, .78, 1)); a = mix(a, np.broadcast_to(np.array((226., 138., 152.)), a.shape), w)
    dl = (T - row)[:, None]; ttl = (yy > 1435) & (yy < 1585) & (xx > 450) & (xx < 1025); skip = ((a.min(2) > 240) | (a.max(2) < 40) | (ttl & ((a.min(2) > 205) | (a.max(2) < 200))))[..., None]; rng = np.random.default_rng(1).uniform(-.5, .5, (H, W, 1)); band = ((yy >= Y0 + 2) & (yy < Y1 - 2))[..., None]
    return np.where(band & ~skip, a + dl + rng * .8, a)
def two():
    a = rd("시안/이전_CLIMATH_공통수학2_앞표지_배경고치기전"); o = a.copy()
    for x0, x1, y0, y1 in ((38, 58, 1268, 1290), (183, 212, 1258, 1296)):                      # ②점, ①윗선 끊김
        for x in range(x0 + 1, x1): t = st(x, x0, x1); o[y0:y1, x] = a[y0:y1, x0 - 2:x0 + 1].mean(1) * (1 - t) + a[y0:y1, x1:x1 + 3].mean(1) * t
    px = np.arange(W, dtype=float); r0, r1 = 1306, 1326                                          # 리본 오른쪽 휘는 곳의 짧은 끊김
    cut = lambda r, sh: np.stack([np.interp(px[240:285] + sh, px, a[r, :, c]) for c in range(3)], -1)
    edge = lambda r: 245 + np.argmin(a[r, 245:275, 0]); e0, e1 = edge(r0), edge(r1); em = (e0 + e1) / 2 + 1.2
    for y in range(r0 + 1, r1):
        t = (y - r0) / (r1 - r0); e = (1 - t) ** 2 * e0 + 2 * t * (1 - t) * (2 * em - (e0 + e1) / 2) + t * t * e1; o[y, 240:285] = cut(r0, e0 - e) * (1 - st(t, 0, 1)) + cut(r1, e1 - e) * st(t, 0, 1)
    a = o; p, q = np.array((4., 1399.5)), np.array((94., 1498.)); ll = np.hypot(*(q - p)); u = (q - p) / ll; s = (xx - p[0]) * u[0] + (yy - p[1]) * u[1]; d = (xx - p[0]) * u[1] - (yy - p[1]) * u[0]   # ③ 왼쪽 끝
    curve = np.interp(xx[0], [70, 93, 113, 130, 150, 170], [1517, 1498.5, 1482.5, 1468.5, 1451.5, 1434]); up = np.clip(curve[None] - 2.2 - yy, 0, 1); s0 = 42.; zone = (xx < 150) & (yy > 1390) & (yy < 1502)
    k = (xx < 75) & (yy > 1462) & (yy < 1500) & (d < -14); A = np.stack([np.ones(k.sum()), xx[k], yy[k]], 1); cf = np.linalg.lstsq(A, a[k], rcond=None)[0]; bgp = cf[0] + xx[..., None] * cf[1] + yy[..., None] * cf[2]
    ref = np.median(np.stack([cv2.remap(a.astype(np.float32), (p[0] + u[0] * v + u[1] * np.arange(0, 60)).astype(np.float32)[None], (p[1] + u[1] * v - u[0] * np.arange(0, 60)).astype(np.float32)[None], cv2.INTER_LINEAR)[0] for v in range(30, 44)]), 0); ref[:3] = ref[3]
    pr = np.stack([np.interp(d, np.arange(60), ref[:, c]) for c in range(3)], -1); g = np.clip((s - s0) / (ll - s0), 0, 1); tgt = mix(pr, np.broadcast_to(np.array((170., 223., 188.)), pr.shape), g * .9)
    w = (1 - st(d, 8, 46)) * st(s, 34, 56) * zone; new = mix(a, tgt, w * (d > -2)); cov = np.clip(d + .5, 0, 1); new = np.where((d < 1)[..., None], mix(bgp, tgt, cov), new); z = zone * up * st(s, 36, 50) * np.clip((d + 16) / 8, 0, 1) * (s < ll + 12) * (d < 50); a = mix(a, new, z)
    bx = (slice(1452, 1570), slice(584, 742)); r = a[bx]; wht = (r.min(2) > 240).astype(np.uint8); n, lb, sts, _ = cv2.connectedComponentsWithStats(wht); big = np.isin(lb, [i for i in range(1, n) if sts[i, 4] > 150]).astype(np.uint8)   # ④ 제목 둘레
    keep = cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); Y, X = np.mgrid[0:r.shape[0], 0:r.shape[1]] / 100.; B = np.stack([np.ones_like(X), X, Y, X * X, X * Y, Y * Y], -1); ok = cv2.dilate(keep, np.ones((3, 3), np.uint8)) == 0
    for _ in range(5): cf = np.linalg.lstsq(B[ok], r[ok], rcond=None)[0]; f = B @ cf; ok = ok & (np.abs(r - f).max(2) < 3)
    edge = np.minimum.reduce([X * 100, Y * 100, X.max() * 100 - X * 100, Y.max() * 100 - Y * 100]); wb = st(edge, 0, 10) * (1 - gf(keep.astype(float), .6)); ins = cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    lum = np.clip((f.mean(2) - r.mean(2)) / (f.mean(2) - 20), 0, 1); ring = (keep > 0) & (ins == 0); rr = mix(r, f, wb); rr[ring] = (f * (1 - lum[..., None]) + 20 * lum[..., None])[ring]; a = a.copy(); a[bx] = rr
    g = glyph(0); oth = np.maximum(np.maximum(L, LO), 0) > .004; wh = a.min(2) > 235; gd = cv2.dilate((g > .004).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; bad0 = gd | oth | (cv2.dilate(wh.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)     # ⑤ ⓜ 둘레
    y0, y1, x0, x1 = box; m = a[y0:y1, x0:x1].mean(2); ng = ~bad0[y0:y1, x0:x1]; med = np.zeros_like(m); R = 9
    for j in range(m.shape[0]):
        for i in range(m.shape[1]):
            if ng[j, i]: sl = (slice(max(j - R, 0), j + R + 1), slice(max(i - R, 0), i + R + 1)); med[j, i] = np.median(m[sl][ng[sl]])
    line = np.abs((yy - 1172.) + (xx - 858) * .17) < 7; near = cv2.dilate((g > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))) > 0
    sp = np.zeros((H, W), bool); sp[y0:y1, x0:x1] = ng & (np.abs(med - m) > 1.6); sp &= near & ~line; sp = (cv2.dilate(sp.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~oth & ~wh; print("ⓜ 얼룩 화소", int(sp.sum()))
    b = fill(a, sp | gd, box); ink = np.median(a[g > .99], 0); a = mix(a, mix(b, np.broadcast_to(ink, a.shape), g), ((sp | gd) & ~wh & ~(LO > .004)).astype(float))
    rows = np.arange(520, 720); ex = np.array([1085 + np.argmax(gf1(a[y - 2:y + 3].mean(0)[1085:1145] @ np.array((-1., .5, 0.)), 1, order=1)) for y in rows]); cf = np.polyfit(np.r_[rows, [845] * 60], np.r_[ex, [1092.5] * 60], 1); cf = np.polyfit(rows[np.abs(np.polyval(cf, rows) - ex) < 4], ex[np.abs(np.polyval(cf, rows) - ex) < 4], 1); print("⑥ 경계", np.polyval(cf, [500, 730, 848]).round(1))
    xe = np.interp(yy[:, 0], [520, 720, 847], [np.polyval(cf, 520), np.polyval(cf, 720), 1091.5])[:, None]; u = xx - xe; ref = np.stack([np.median([np.interp(np.arange(0, 90), px - xe[y, 0], a[y, :, c]) for y in range(695, 718)], 0) for c in range(3)], -1); ref[:2] = ref[2]   # ⑥
    pr = np.stack([np.interp(u, np.arange(90), ref[:, c]) for c in range(3)], -1); g = np.clip((yy - 712) / 140, 0, 1); tgt = pr + g[..., None] * (np.array((150., 205., 238.)) - ref[20]) * .8
    ly = np.minimum(np.arange(H), 834); lf = np.stack([gf1(a[ly, (xe[:, 0] - 18).round().astype(int), c], 4) for c in range(3)], -1)[:, None]; cv = np.interp(px, [1060, 1090, 1120, 1160, 1200], [842.5, 848, 853.3, 861, 869])[None]; top = np.clip(cv - 2.5 - yy, 0, 1)
    new = mix(a, tgt, 1 - st(u, 22, 66)); new = np.where((u < 1)[..., None], mix(np.broadcast_to(lf, a.shape), tgt, np.clip(u + .5, 0, 1)), new); a = mix(a, new, top * st(yy, 712, 742) * st(u, -18, -8) * (u < 70) * (yy < 866))
    s, t, d = stroke([(1183, 777), (1174, 793), (1165, 809), (1157, 824), (1150.5, 839), (1144.5, 854)], 1.2); w = gf(s, .5) * .42 * st(t, .25, .6) * top; a = mix(a, np.broadcast_to(np.array((78., 140., 178.)), a.shape), w)
    return a
def move(a, D=90):                                               # 왼쪽 아래 작은 리본을 오른쪽으로 D만큼 옮기고 왼쪽을 이어 그림(사용자 2027-01-01)
    big = np.zeros((H, W), np.uint8); cv2.fillPoly(big, [np.array([(-60, 1276), (0, 1276), (60, 1273), (120, 1264), (175, 1260), (215, 1261), (246, 1269), (269, 1291), (277, 1320), (284, 1370), (291, 1440), (293, 1480), (286, 1506), (268, 1548), (258, 1576), (300, 1575), (345, 1574), (398, 1577), (415, 1602), (430, 1628), (450, 1675), (440, 1700), (-60, 1700)], np.int32)], 1); big = big > 0
    pocket = np.zeros((H, W), np.uint8); cv2.fillPoly(pocket, [np.array([(-5, 1404), (40, 1452), (78, 1497), (60, 1513), (20, 1555), (-5, 1584)], np.int32)], 1); rib = big & (pocket == 0) & (yy < Y1 + 4)
    y0, y1, x0, x1 = 1230, 1661, 0, 560; white = cv2.dilate(((a.min(2) > 240) | (a.max(2) < 60)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; ok = (~rib & ~white)[y0:y1, x0:x1]
    X, Y = (xx[y0:y1, x0:x1] - 280) / 280, (yy[y0:y1, x0:x1] - 1445) / 215; B = np.stack([X ** i * Y ** j for i in range(3) for j in range(5)], -1); reg = a[y0:y1, x0:x1]
    spn = rd("CLIMATH_공통수학2_책등")[y0:y1, 1200:1240].mean(1); off = np.median((a[1412:1574, 1:4].mean(1) - spn[1412 - y0:1574 - y0]), 0); spn = spn + off   # 왼쪽 끝 바탕은 책등 띠 색을 따름(리본에 가려 보이지 않던 곳)
    Bs = np.stack([np.full(y1 - y0, -1.) ** i * Y[:, 0] ** j for i in range(3) for j in range(5)], -1); cf = np.linalg.lstsq(np.r_[B[ok], Bs * 12], np.r_[reg[ok], spn * 12], rcond=None)[0]; f = B @ cf; print("바탕 맞춤 차 95%%: %.2f" % np.percentile(np.abs(reg - f)[ok], 95)); res = np.zeros_like(a); res[y0:y1, x0:x1] = reg - f
    res = fill(res, rib, (y0, y1, x0, x1), 1500); bg = a.copy(); R = rib[y0:y1, x0:x1]; bg[y0:y1, x0:x1][R] = (f + res[y0:y1, x0:x1])[R]; bot = slice(1658, 1672); flat = np.median(a[bot, 470:500], 1)[:, None]; flat = flat + (np.clip(f[-1] - f[-1, 485], -12, 12)[None, np.r_[0:560, np.full(W - 560, 485)]]) * (yy[bot, :] < 1664.5)[..., None]; rb = rib[bot]; bg[bot] = np.where(rb[..., None], flat, bg[bot])
    d = (a - bg) * rib[..., None]; cap = np.interp(xx[0], [345, 370, 392, 410, 421], [1585, 1589.5, 1601, 1618, 1634]); d[(xx > 358) & (xx < 421) & (yy < cap[None])] = 0
    o = bg.copy(); o[:, D:560 + D] += d[:, :560]; o[:, :D + 1] = bg[:, :D + 1]
    # 1) 위 띠: 윗선과 아랫변을 왼쪽으로 잇고, 그 사이를 원래 왼쪽 끝 색으로 채움
    g = a.mean(2); px = np.arange(0, 36); ry = np.array([1278 + np.argmin(np.diff(gf1(g[1278:1292, x], .6))) for x in px]) + 1.; c1 = np.polyfit(px, gf1(ry, 3), 1); rim0 = np.polyval(c1, 0); xs = np.arange(D + 4) - D
    rim = rim0 + c1[0] * xs - 4.2e-4 * xs ** 2; low = CubicSpline([-D - 30, -D, -60, -28, 0, 8], [1306.5, 1317.5, 1338.5, 1369, 1398.3, 1407.2])(xs); print("윗선", rim[[0, -1]].round(1), "아랫변", low[[0, -1]].round(1))
    at = lambda Yq, Xq: cv2.remap(a.astype(np.float32), np.atleast_2d(Xq).astype(np.float32), np.atleast_2d(Yq).astype(np.float32), cv2.INTER_LINEAR)
    for i, x in enumerate(xs):
        sx = 3 + 34 * (1 - np.exp(min(x - 3, 0) / 34.)); y = np.arange(1262, 1420); th = 9.; v = np.clip((y - rim[i] - th) / (low[i] - rim[i] - th), 0, 1); sr, sl = np.polyval(c1, sx) , 1398.3 + 1.12 * sx
        col = at(sr + th + v * (sl - 2.5 - sr - th), np.full(len(y), sx))[0]; k = 1 - .3 * min(-x / D, 1); up = at(np.polyval(c1, 3) + (y - rim[i]) / k, np.full(len(y), 3.))[0]; w = np.clip((rim[i] + th * k - y) / 1.5 + .5, 0, 1)[:, None]
        col = col * (1 - w) + up * w; al = (np.clip(y - rim[i] + 4, 0, 1) * np.clip(low[i] + .5 - y, 0, 1))[:, None]; o[y, i] = o[y, i] * (1 - al) + col * al
    # 2) 왼쪽 휨: 바깥 선을 한 바퀴 돌려 잇고, 안쪽은 원래 왼쪽 끝 색
    P = np.array([(8, 1580.3), (0, 1592.8), (-8.5, 1608), (-13, 1622), (-10.5, 1634), (0, 1644.6), (10, 1648.8)]); t = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; sp = CubicSpline(t, P); q = sp(np.linspace(0, t[-1], 500)); tan = sp(np.linspace(0, t[-1], 500), 1); tan /= np.hypot(*tan.T)[:, None]; nor = np.stack([tan[:, 1], -tan[:, 0]], 1)
    dl = np.arange(-7, 30, .25); prof = lambda k: at(q[k][1] + dl * nor[k][1], q[k][0] + dl * nor[k][0])[0]
    if (nor[250] @ np.array((1., 0.))) < 0: nor = -nor
    ka = int(np.argmin(np.hypot(*(q - (4.5, 1585.5)).T))); kb = int(np.argmin(np.hypot(*(q - (5, 1647)).T))); pa, pb = prof(ka), prof(kb); pa[:4 * 5] = pa[4 * 5]
    Yg, Xg = np.mgrid[1575:1662, -22:1].astype(float); dd = np.hypot(Xg[..., None] - q[:, 0], Yg[..., None] - q[:, 1]); k = dd.argmin(2); sg = ((Xg - q[k, 0]) * nor[k, 0] + (Yg - q[k, 1]) * nor[k, 1]); de = np.sign(sg) * dd.min(2); g = st((k - ka) / (kb - ka), .1, .95)
    ip = lambda p: np.stack([np.interp(de, dl, p[:, c]) for c in range(3)], -1); col = ip(pa) * (1 - g[..., None]) + ip(pb) * g[..., None]
    inner = np.median(a[1612:1634, 0:6], (0, 1)); w = st(de, 9, 14)[..., None]; fillc = np.stack([gf1(a[1575:1662, 0:4, c].mean(1), 2) for c in range(3)], -1)[:, None]; ir = ((Yg > 1606) & (Yg < 1638))[..., None]; col = col * (1 - w) + np.where(ir, fillc, inner) * w
    wall = np.clip((Xg - (Yg - 1652) / 1.75) * .87 + .5, 0, 1) * (Yg > 1622) * st(Yg, 1624, 1634); al = np.maximum(np.clip(de + 1.4 + 3.4 * g, 0, 1), np.clip(de + 7, 0, 1) * wall * (Yg < 1658))[..., None]; rg = o[1575:1662, D - 22:D + 1]; o[1575:1662, D - 22:D + 1] = rg * (1 - al) + col * al
    return o
if __name__ == "__main__":
    if "1" in ARG or not ARG: sv(one(), "시안/CLIMATH_공통수학1_앞표지_시안배경고침")
    if "2" in ARG or not ARG: sv(move(two()), "시안/CLIMATH_공통수학2_앞표지_시안배경고침")
