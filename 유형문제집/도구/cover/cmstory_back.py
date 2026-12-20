# -*- coding: utf-8 -*-
"""CMStory 로고면(뒷표지): 새로 그린 고리 + CLIMATH 로고 + 2배 고화질 (2026-12-20).
python cmstory_back.py 표지/시안/이전_CMStory_공통수학N_로고면_2000px.png 표지/CMStory_공통수학N_로고면.png <#RRGGBB> [끝 숫자 앞 간격(4000px 기준)=18, 0이면 그대로] [배율=2]
- 사용자: '뒷표지도 다시 만들기' + '로고 climath로 바꾸기'(앞표지를 새 고리·CLIMATH 로고·4000px로 다시 만든 다음).
- 고리: 앞표지 고리와 같은 그림(cmstory_ring.render)을 0.3577배로 줄여 같은 자리에(원래 로고면 고리에 맞춰 잼: 가운데 (736.3, 877.0), 돌림 0).
  원래 로고면 고리도 앞표지 고리를 줄인 그림이라, 넓이 평균으로 줄이면 진하기가 같음(아래 몸통 15.6·10.6·10.1·13.1% ↔ 15.1·10.3·9.5·11.5%).
- 'CMStory' 글자: 원래 화소의 덮임 정도를 살짝 고르고(σ 0.8px) 2배로 키워 가장자리를 매끄럽고 선명하게(그냥 키우면 계단이 보임; 검정 #010101).
  그림자 = 글자를 1px(2배 2px) 불린 모양을 글자마다 잰 만큼 옮긴 것(C·M·S (3~4, −3~−4), t·o·r·y (0, −4~−5)), 바탕 × 215/255(원래 회색).
- '유형 + 기출'·책 이름: 덩어리(글자)마다 색·덮임 정도로 다시 그림. '+'는 '유형'과 '기출' 사이 가운데·글자 잉크 세로 가운데로(앞표지와 같은 규칙).
  책 이름 끝 숫자 앞 간격은 앞표지와 같은 비율로(앞 26px × 80.9/116.9 ≈ 18px, 4000px 기준) — 숫자만 오른쪽으로(왼쪽 끝 그대로).
- cms 고등부 로고 자리(878~1111 × 1762~1801)에 CLIMATH 로고(BI 벡터), 잉크 높이 40px(같은 높이), 가로 가운데(994.5) 맞춤.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cmstory_ring import render

LOGO_AI = os.path.join(HERE, "..", "..", "표지", "원본", "클라이매쓰_BI.ai")
from roman_serif import take_flag, serif_I
SERIF, sys.argv = take_flag(sys.argv)          # '로마자가로선': 책 이름 끝 'Ⅰ'에 위아래 가로선(미적분 Ⅰ)
src, out, hexcol = sys.argv[1], sys.argv[2], sys.argv[3].lstrip("#")
DGAP = float(sys.argv[4]) if len(sys.argv) > 4 else 18
KZ = int(sys.argv[5]) if len(sys.argv) > 5 else 2
col = np.array([int(hexcol[i:i + 2], 16) for i in (0, 2, 4)], float)

im = np.asarray(Image.open(src).convert("RGB")).astype(float)
H, W = im.shape[:2]
mx = im.max(2); sat = mx - im.min(2)
HW = H * KZ

# ---------------------------------------------------------------- 고리(앞표지 고리를 줄여서)
RS, RCX, RCY, ORG, RSZ, SR = 0.35774, 736.34, 877.0, (700.0, 400.0), 1400, 2
A = render(S=SR, size=RSZ, org=ORG).astype(np.float32)
PD = 16; A = np.pad(A, PD); org = (ORG[0] - PD / SR, ORG[1] - PD / SR)
fx = lambda t: (1391 + (t / KZ - RCX) / RS - org[0]) * SR
fy = lambda t: (1100 + (t / KZ - RCY) / RS - org[1]) * SR
tx0 = int(np.ceil((RCX + (org[0] + PD / SR / 2 - 1391) * RS) * KZ)); ty0 = int(np.ceil((RCY + (org[1] + PD / SR / 2 - 1100) * RS) * KZ))
tx1 = int(np.floor((RCX + (org[0] + (A.shape[1] - PD / 2) / SR - 1391) * RS) * KZ))
ty1 = int(np.floor((RCY + (org[1] + (A.shape[0] - PD / 2) / SR - 1100) * RS) * KZ))
r = Image.fromarray(A, "F").resize((tx1 - tx0, ty1 - ty0), Image.BOX, box=(fx(tx0), fy(ty0), fx(tx1), fy(ty1)))
P = np.zeros((HW, HW), np.float32); P[ty0:ty1, tx0:tx1] = np.asarray(r)
assert P[:, :2].max() == 0 and P[:, -2:].max() == 0 and P[:2].max() == 0 and P[-2:].max() == 0
Ot = 255 - P[..., None].astype(float) * (255 - col)


def up(a, order=3):
    return ndi.zoom(a, KZ, order=order, mode="nearest", grid_mode=True)


def crisp(c):                                   # 키운 덮임 정도의 가장자리 폭을 원래(1px)로
    return np.clip((up(c) - 0.5) * KZ + 0.5, 0, 1)


# ---------------------------------------------------------------- 'CMStory'
box = np.zeros((H, W), bool); box[830:935, 650:1110] = True
K = box & (mx < 128) & (sat < 40)
dK = ndi.distance_transform_edt(~K)
aK = np.where(box & (dK <= 2), np.clip((255 - im.mean(2)) / 255, 0, 1), 0) * (sat < 12); aK[K & (mx < 60)] = 1   # 고리 선(채도 있음)은 글자 가장자리에서 뺌
G = (sat < 10) & (mx > 170) & (mx < 238) & box
lab, nl = ndi.label(K)
aK2 = np.clip((up(ndi.gaussian_filter(aK, 0.8)) - 0.5) * 1.4 * KZ + 0.5, 0, 1); K2 = aK2 > 0.5   # 살짝 고른 뒤 키워 계단 없이
labu = ndi.zoom(lab, KZ, order=0, grid_mode=True, mode="nearest")
S2 = np.zeros((HW, HW))
sh = []
for i, sl in enumerate(ndi.find_objects(lab)):
    y0, y1, x0, x1 = sl[0].start - 15, sl[0].stop + 15, sl[1].start - 15, sl[1].stop + 15
    m = lab[y0:y1, x0:x1] == i + 1; g = G[y0:y1, x0:x1]; k = K[y0:y1, x0:x1]
    if m.sum() < 300: continue
    D = ndi.binary_dilation(m); kk = ndi.binary_dilation(k)
    best = max(((((np.roll(np.roll(D, dy, 0), dx, 1) & ~kk) & g).sum() / max(((np.roll(np.roll(D, dy, 0), dx, 1) & ~kk) | g).sum(), 1), dx, dy)
                for dy in range(-7, 2) for dx in range(-2, 7)))
    _, dx, dy = best; sh.append((sl[1].start, dx, dy))
    m2 = K2 & (labu == i + 1)
    a = np.clip((1.0 * KZ + 0.5) - ndi.distance_transform_edt(~m2), 0, 1)
    S2 = np.maximum(S2, np.roll(np.roll(a, dy * KZ, 0), dx * KZ, 1))
print("그림자(글자 왼쪽 x, dx, dy):", sh)
GREY = float(np.median(mx[G]))
Ot = Ot * (1 - (1 - GREY / 255) * S2)[..., None]
Ot = Ot * (1 - aK2)[..., None] + 1.0 * aK2[..., None]

# ---------------------------------------------------------------- '유형 + 기출'·책 이름(덩어리마다 다시)
def redraw(TB):
    sub = im[TB]; dark = 255 - sub.min(2)
    lab2, n2 = ndi.label(dark > 12)
    ys, xs = TB[0].start * KZ, TB[1].start * KZ
    cv = Ot[ys:TB[0].stop * KZ, xs:TB[1].stop * KZ]
    assert (P[ys:TB[0].stop * KZ, xs:TB[1].stop * KZ] < 0.002).all(), "글자 자리에 고리가 걸림"
    cv[:] = 255
    for i in range(1, n2 + 1):
        m = lab2 == i
        if m.sum() < 4: continue
        d = dark * ndi.binary_dilation(m, iterations=2)
        core = m & (dark >= 0.85 * d.max())
        c0 = np.median(sub[core], axis=0)
        c = np.clip(((255 - sub) * (255 - c0)).sum(2) / max(((255 - c0) ** 2).sum(), 1), 0, 1) * ndi.binary_dilation(m, iterations=2)
        c2 = crisp(c)
        cv[:] = cv * (1 - c2[..., None]) + c0 * c2[..., None]
TL = (slice(755, 805), slice(805, 980))       # '유형 + 기출'
TT = (slice(838, 935), slice(1125, 1490))     # 책 이름
assert (im[TL[0].start - 3:TL[0].stop + 3, TL[1].start - 3:TL[1].stop + 3].min(2) < 250).sum() > 0
redraw(TL); redraw(TT)
if SERIF:                                       # 'Ⅰ' 가로선(책 이름 왼쪽 시작 그대로)
    sw, Wd, ext = serif_I(Ot[TT[0].start * KZ:TT[0].stop * KZ, TT[1].start * KZ:TT[1].stop * KZ], None)
    print("'Ⅰ' 가로선: 세로획 %.1fpx, 가로선 %.1fpx" % (sw, Wd))


def groups(y0, y1, x0, x1, gap, thr=0.5):
    c = (255 - Ot[y0:y1, x0:x1].mean(2)) / 255 > thr
    cols = np.nonzero(c.any(0))[0]
    g = [[cols[0], cols[0]]]
    for x in cols[1:]:
        if x - g[-1][1] > gap: g.append([x, x])
        else: g[-1][1] = x
    return c, g


# '+'를 '유형'과 '기출' 사이 가운데, 세로는 글자 잉크 가운데로
RY0, RY1, RX0, RX1 = TL[0].start * KZ, TL[0].stop * KZ, TL[1].start * KZ, TL[1].stop * KZ
c, grp = groups(RY0, RY1, RX0, RX1, 4 * KZ)
grey = [abs(np.median(Ot[RY0:RY1, RX0 + g0:RX0 + g1 + 1][c[:, g0:g1 + 1]], axis=0)[0] - 91) < 30 for g0, g1 in grp]
ip = grey.index(True)
p0, p1 = grp[ip]; lR = grp[ip - 1][1]; rL = grp[ip + 1][0]
prow = np.nonzero(c[:, p0:p1 + 1].any(1))[0]
trow = np.nonzero(np.delete(c, np.s_[p0:p1 + 1], axis=1).any(1))[0]
dxp = int(round(lR + (rL - lR - (p1 - p0)) / 2 - p0))
dyp = int(round((trow.min() + trow.max()) / 2 - (prow.min() + prow.max()) / 2))
pad = 2 * KZ
yA, yB, xA, xB = RY0 + prow.min() - pad, RY0 + prow.max() + pad + 1, RX0 + p0 - pad, RX0 + p1 + pad + 1
pb = Ot[yA:yB, xA:xB].copy(); Ot[yA:yB, xA:xB] = 255
Ot[yA + dyp:yB + dyp, xA + dxp:xB + dxp] = np.minimum(Ot[yA + dyp:yB + dyp, xA + dxp:xB + dxp], pb)
print("'유형 + 기출': '+' 옮김 (%+d, %+d)px → 양쪽 간격 %d·%d" % (dxp, dyp, p0 + dxp - lR - 1, rL - (p1 + dxp) - 1))

# 책 이름 끝 숫자 앞 간격(숫자만 오른쪽으로)
TY0, TY1, TX0, TX1 = TT[0].start * KZ, TT[0].stop * KZ, TT[1].start * KZ, TT[1].stop * KZ
c, gs = groups(TY0, TY1, TX0, TX1, 1, thr=0.4)
g0 = gs[-1][0] - gs[-2][1] - 1
dd = int(round(DGAP - g0)) if DGAP > 0 else 0          # 0이면 안 건드림(미적분 Ⅰ처럼 끝이 숫자가 아닌 책)
if dd:
    a0 = TX0 + gs[-1][0] - 2
    band = Ot[TY0:TY1, a0:TX1 - 4 * KZ].copy(); Ot[TY0:TY1, a0:TX1] = 255
    Ot[TY0:TY1, a0 + dd:a0 + dd + band.shape[1]] = band
print("책 이름: 끝 숫자 앞 간격 %d → %dpx(숫자 %+dpx)" % (g0, g0 + dd, dd))

# ---------------------------------------------------------------- CLIMATH 로고(cms 고등부 로고 자리)
LG = (878, 1762, 1111, 1801)
assert (im[LG[1]:LG[3] + 1, LG[0]:LG[2] + 1].max(2) < 128).sum() > 500
pg = pymupdf.open(LOGO_AI)[0]; rr = None
for d in pg.get_drawings():
    if d.get("type") != "f" or d["rect"].x1 > pg.rect.width / 2 or d["rect"].width > pg.rect.width / 3: continue
    rr = d["rect"] if rr is None else rr | d["rect"]
z = (LG[3] - LG[1] + 1) * KZ / rr.height
pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=rr, alpha=False)
lg = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].astype(float)
ly0 = int(round(((LG[1] + LG[3] + 1) / 2) * KZ - pix.height / 2))
lx0 = int(round(((LG[0] + LG[2] + 1) / 2) * KZ - pix.width / 2))
assert (Ot[ly0 - 20:ly0 + pix.height + 20, lx0 - 20:lx0 + pix.width + 20] == 255).all()
Ot[ly0:ly0 + pix.height, lx0:lx0 + pix.width] *= lg / 255
print("CLIMATH 로고 %dx%d px at (%d, %d) — 2000px 기준 폭 %.1f, 높이 %.1f" % (pix.width, pix.height, lx0, ly0, pix.width / KZ, pix.height / KZ))

Image.fromarray(Ot.round().clip(0, 255).astype(np.uint8)).save(out, optimize=True)
print("→", out, Ot.shape[1], "x", Ot.shape[0])
