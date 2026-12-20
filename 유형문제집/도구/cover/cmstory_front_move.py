# -*- coding: utf-8 -*-
"""CMStory 앞표지: 세로 'CMStory' 글씨와 검은 세로선을 왼쪽으로 옮기고, cms 고등부 로고 자리에 CLIMATH 로고, 2배 고화질로 (2026-12-20).
python cmstory_front_move.py 표지/시안/이전_CMStory_공통수학N_앞표지_2000px.png 표지/CMStory_공통수학N_앞표지.png [옮길 px(2000px 기준)=150] [배율=2] [새 고리 그림.png 또는 -] [끝 숫자 앞 더 띄기(2000px 기준)=0]
- 새 고리 그림(cmstory_ring.py로 그린 것)을 주면 바탕 고리를 통째로 그것으로 바꿈(메우기 결과는 안 씀).
- 사용자: 'CMStory 앞표지들에서 CMStory 글씨를 왼쪽으로 이동' → 시안 A 60·B 150·C 330px 중 'B안이 좋은데, 검은 세로선도 같은 크기만큼 왼쪽으로,
  아래 원형 선 메우기 한 건 티 안 나게 다시, cms 고등부 로고 자리에 CLIMATH 로고로 교체' + '표지 화소를 높여서 고화질로(파일 크기 1.5배 이상)'.
- 고리 메우기: 글씨·선이 가렸던 고리 왼쪽 부채꼴을 통째로 같은 고리 아래쪽 무늬로 바꿈(글자 둘레 경계 없음).
  · 각도마다 고리 안·바깥 둘레를 재고, 고리 폭 안 상대 위치(s)를 맞춰 가져옴.
  · 위 절반은 270.2° 축(고리 아래 무늬가 실제로 좌우 대칭인 축, 대칭 상관 0.87)으로 뒤집고, 아래 절반은 90.2° 돌림 → 9시 방향에서 접힘 없이 이어짐.
  · 바꾸는 각도 폭은 반지름마다 가려졌던 만큼만(안쪽 좁게), 양 끝 12°에서 원래 그림과 부드럽게 섞음.
- 글씨는 원래 화소에서 다시 그림: 검은 글자(덮임 정도) → 2배로 키워 가장자리 선명하게, 흰 테두리 4px(2배 8px),
  그림자 = 흰 테두리까지 포함한 글자 모양을 글자별로 잰 만큼 옮긴 것(위 글자 (0,-16), 아래 글자 (9~10,-12~-16)), 바탕 × 212/255(원래 회색).
- 세로선: 고리 밖 줄에서 잰 가운데(약간 기울어짐)·굵기(9.3px)로 곧은 선을 다시 그림(같은 거리만큼 왼쪽).
- 고화질: 고리 무늬는 Lanczos로 2배(원본 2000px 그림이라 매끄럽게 키우는 데까지), '유형 + 기출'·책 이름 글자는 덮임 정도를 키워 가장자리 선명하게,
  세로선·CLIMATH 로고는 큰 크기에서 새로 그림.
- CLIMATH 로고: BI 원본(표지/원본/클라이매쓰_BI.ai) 1쪽 왼쪽 로고 벡터를 큰 크기에서 바로 그림(색 그대로 #231F20 근처),
  cms 고등부 로고 자리(1595~1833 × 1822~1861)에 잉크 높이 40px(같은 높이), 오른쪽 끝·세로 가운데 맞춤.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_AI = os.path.join(HERE, "..", "..", "표지", "원본", "클라이매쓰_BI.ai")
sys.path.insert(0, HERE)
from roman_serif import take_flag, serif_I
SERIF, sys.argv = take_flag(sys.argv)          # '로마자가로선': 책 이름 끝 'Ⅰ'에 위아래 가로선(미적분 Ⅰ)
LSH = "세로선그림자" in sys.argv                  # 검은 세로선에도 글씨와 같은 흰 테두리·회색 그림자(2026-12-20 사용자 '검정선에 똑같이 그림자')
sys.argv = [a for a in sys.argv if a != "세로선그림자"]
src, out = sys.argv[1], sys.argv[2]
SHIFT = int(sys.argv[3]) if len(sys.argv) > 3 else 150
KZ = int(sys.argv[4]) if len(sys.argv) > 4 else 2
RING = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != "-" else None
DGAP = float(sys.argv[6]) if len(sys.argv) > 6 else 0   # 책 이름 끝 숫자 앞 간격 더하기(2000px 기준 px): 숫자 앞 글자들을 그만큼 왼쪽으로(오른쪽 끝 그대로)   # 새로 그린 고리 그림(cmstory_ring.py, W*KZ 크기) — 주면 고리를 통째로 이것으로

im = np.asarray(Image.open(src).convert("RGB")).astype(float)
H, W, _ = im.shape
mx, mn = im.max(2), im.min(2); sat = mx - mn
yy, xx = np.mgrid[0:H, 0:W]

# ---------------------------------------------------------------- 글씨(검은 글자·흰 테두리·그림자) 재기
X0, X1, Y0, Y1 = 755, 1077, 130, 1870
box = (xx >= X0) & (xx <= X1) & (yy >= Y0) & (yy <= Y1)
K = box & (mx < 128)
dK = ndi.distance_transform_edt(~K)
aK = np.where(box & (dK <= 2), np.clip((255 - im.mean(2)) / 255, 0, 1), 0); aK[K & (mx < 60)] = 1
aO = np.clip(4.5 - dK, 0, 1) * box
G = (sat < 10) & (mx > 185) & (mx < 235); L = mx > 250
KO = dK <= 4
lab, n = ndi.label(ndi.binary_dilation(K, iterations=2))
letters = []                                   # (글자 마스크, dx, dy)
aS = np.zeros((H, W))
for i in range(1, n + 1):
    comp = (lab == i) & K
    if comp.sum() < 500: continue
    ys, xs = np.nonzero(comp)
    sub = (slice(ys.min() - 45, ys.max() + 15), slice(xs.min() - 15, xs.max() + 30))
    ck = ndi.distance_transform_edt(~comp[sub]) <= 4
    best = None
    for dy in range(-30, -2):
        for dx in range(-6, 18):
            Sx = np.roll(np.roll(ck, dy, 0), dx, 1) & ~KO[sub]
            sc = (Sx & G[sub]).sum() - (Sx & L[sub]).sum()
            if best is None or sc > best[0]: best = (sc, dx, dy)
    letters.append((lab == i, best[1], best[2]))
    aS = np.maximum(aS, np.roll(np.roll(np.clip(4.5 - ndi.distance_transform_edt(~comp), 0, 1), best[2], 0), best[1], 1))
print("그림자(글자 가운데 y, dx, dy):", [(int(np.nonzero(m)[0].mean()), dx, dy) for m, dx, dy in letters])

# ---------------------------------------------------------------- 세로선 재기
LX0, LX1 = 1076, 1108
ln = (xx >= LX0) & (xx <= LX1) & (yy >= 120) & (yy <= 1890) & (mx < 90)
rows = np.nonzero(ln.any(1))[0]; yt, yb = rows.min(), rows.max()
wrow = [y for y in rows if y < 430 or y > 1770]
cs, ws = [], []
for y in wrow:
    cov = np.clip((255 - im[y, LX0:LX1 + 1].mean(1)) / 255, 0, 1)
    ws.append(cov.sum()); cs.append((cov * np.arange(LX0, LX1 + 1)).sum() / cov.sum())
LP = np.polyfit(wrow, cs, 1); LW = float(np.median(ws))
print("세로선: 가운데 x = %.5f*y + %.2f, 굵기 %.2f, y %d~%d" % (LP[0], LP[1], LW, yt, yb))

# ---------------------------------------------------------------- 고리 메우기
F = (aK > 0) | (aO > 0) | (aS > 0)
NEU = box & (sat < 14) & (mx < 250)
bad = (ndi.binary_dilation(F | NEU, iterations=3) & box) | ((xx >= LX0) & (xx <= LX1) & (yy >= yt - 3) & (yy <= yb + 3))
cx, cy = 1391.0, 1100.0
RAMP, PSI = 12.0, 270.2


def edge(th, inner):
    t = np.deg2rad(th); rs = np.arange(200, 720) if inner else np.arange(720, 200, -1)
    for r in rs:
        x = int(round(cx + r * np.cos(t))); y = int(round(cy - r * np.sin(t)))
        if not (0 <= x < W and 0 <= y < H): continue
        if bad[y, x]: return None
        if sat[y, x] > 30: return r
    return None


def fillnan(R):
    ok = ~np.isnan(R); idx = np.arange(360)
    return np.interp(idx, np.r_[idx[ok] - 360, idx[ok], idx[ok] + 360], np.r_[R[ok], R[ok], R[ok]])


def interp(R, a):
    a0 = np.floor(a).astype(int) % 360; f = a - np.floor(a)
    return R[a0] * (1 - f) + R[(a0 + 1) % 360] * f


Rin = fillnan(np.array([edge(a, True) or np.nan for a in range(360)], float))
Rout = fillnan(np.array([edge(a, False) or np.nan for a in range(360)], float))
th_all = np.degrees(np.arctan2(cy - yy, xx - cx)) % 360
s_all = (np.hypot(xx - cx, yy - cy) - interp(Rin, th_all)) / (interp(Rout, th_all) - interp(Rin, th_all))
cov = bad & (s_all > -0.05) & (s_all < 1.05) & (th_all > 90) & (th_all < 270)
NB = 40
sb = np.clip(((s_all + 0.05) / 1.1 * NB).astype(int), 0, NB - 1)
lo = np.full(NB, 180.0); hi = np.full(NB, 180.0)
for k in range(NB):
    m = cov & (sb == k)
    if m.any(): lo[k], hi[k] = th_all[m].min() - 0.5, th_all[m].max() + 0.5
lo = ndi.minimum_filter1d(lo, 3); hi = ndi.maximum_filter1d(hi, 3)
sc_ = np.clip((s_all + 0.05) / 1.1 * NB - 0.5, 0, NB - 1)
A0m = np.interp(sc_, np.arange(NB), lo); A1m = np.interp(sc_, np.arange(NB), hi)
print("바꾼 각도: 안쪽 %.1f~%.1f, 바깥 %.1f~%.1f (양 끝 %d° 섞음)" % (lo[2], hi[2], lo[-3], hi[-3], RAMP))
w_all = np.clip(np.minimum(th_all - (A0m - RAMP), (A1m + RAMP) - th_all) / RAMP, 0, 1)
w_all[(th_all < 90) | (th_all > 270)] = 0
ty, tx = np.nonzero(w_all > 0)
th = th_all[ty, tx]; s = s_all[ty, tx]; w = w_all[ty, tx]
phi = np.where(th < 180, PSI + (180 - th), PSI + (th - 180)) % 360
rr = interp(Rin, phi) + s * (interp(Rout, phi) - interp(Rin, phi))
sx = cx + rr * np.cos(np.deg2rad(phi)); sy = cy - rr * np.sin(np.deg2rad(phi))
vals = np.stack([ndi.map_coordinates(im[..., c], [sy, sx], order=1, mode="nearest") for c in range(3)], 1)
tb = bad[ty, tx]
assert not (tb & (w < 1) & (s > -0.05) & (s < 1.05)).any(), "가려진 곳이 섞는 띠에 걸림"
assert not ((ndi.map_coordinates(bad.astype(float), [sy, sx], order=0) > 0) & (s > -0.01) & (s < 1.01)).any(), "가져올 곳이 가려짐"
ws_ = np.clip(np.minimum(s + 0.01, 1.01 - s) / 0.02, 0, 1)
orig = im[ty, tx]
new = ws_[:, None] * vals + (1 - ws_[:, None]) * np.where(tb[:, None], 255.0, orig)
B = im.copy()
B[ty, tx] = w[:, None] * new + (1 - w[:, None]) * orig
B[bad & ((w_all == 0) | (s_all <= -0.05) | (s_all >= 1.05))] = 255

# cms 고등부 로고 지우기(흰 바탕)
LG = (1595, 1822, 1833, 1861)
assert (im[LG[1] - 8:LG[3] + 9, LG[0] - 8:LG[2] + 9].min(2) < 250).sum() > 0
B[LG[1] - 6:LG[3] + 7, LG[0] - 6:LG[2] + 7] = 255

# ---------------------------------------------------------------- 2배로
def up(a, order=3):
    return ndi.zoom(a, KZ, order=order, mode="nearest", grid_mode=True)


def crisp(c):                                   # 키운 덮임 정도의 가장자리 폭을 원래(1px)로
    return np.clip((up(c) - 0.5) * KZ + 0.5, 0, 1)


BB = np.asarray(Image.fromarray(B.round().clip(0, 255).astype(np.uint8)).resize((W * KZ, H * KZ), Image.LANCZOS)).astype(float)
if RING:                                        # 2026-12-20 '원 그림을 아예 처음부터 고화질로' → 바탕(고리)을 새 그림으로 통째로
    RG = np.asarray(Image.open(RING).convert("RGB")).astype(float)
    assert RG.shape == BB.shape, (RG.shape, BB.shape)
    assert RG[TB_ := (slice(160 * KZ, 430 * KZ), slice(1280 * KZ, 1870 * KZ))].min() >= 254   # 제목 자리에는 고리가 없어야
    assert RG[1810 * KZ:1875 * KZ, 1585 * KZ:1845 * KZ].min() >= 254                         # 로고 자리도
    BB = RG.copy()
    print("고리: 새 그림", RING)
# '유형 + 기출'·책 이름: 글자(덩어리)마다 색·덮임 정도로 다시
TB = (slice(170, 425), slice(1290, 1860))
sub = B[TB]; dark = 255 - sub.min(2)
lab2, n2 = ndi.label(dark > 12)
BB[TB[0].start * KZ:TB[0].stop * KZ, TB[1].start * KZ:TB[1].stop * KZ] = 255
canvas = BB[TB[0].start * KZ:TB[0].stop * KZ, TB[1].start * KZ:TB[1].stop * KZ]
for i in range(1, n2 + 1):
    m = lab2 == i
    if m.sum() < 4: continue
    d = dark * ndi.binary_dilation(m, iterations=2)
    core = m & (dark >= 0.85 * d.max())
    col = np.median(sub[core], axis=0)
    c = np.clip(((255 - sub) * (255 - col)).sum(2) / max(((255 - col) ** 2).sum(), 1), 0, 1) * ndi.binary_dilation(m, iterations=2)
    c2 = crisp(c)
    canvas[:] = canvas * (1 - c2[..., None]) + col * c2[..., None]

if SERIF:                                       # 'Ⅰ' 가로선, 늘어난 만큼 책 이름 줄을 왼쪽으로(오른쪽 끝 그대로)
    TR = (slice(280 * KZ, 420 * KZ), slice(1290 * KZ, 1860 * KZ))
    sw, Wd, ext = serif_I(BB[TR], None)
    sft = int(round(ext)); band = BB[TR].copy(); BB[TR] = 255; BB[TR][:, :-sft] = band[:, sft:]
    print("'Ⅰ' 가로선: 세로획 %.1fpx, 가로선 %.1fpx → 책 이름 줄 %dpx 왼쪽으로" % (sw, Wd, sft))

# 글씨 층(2배)
sh = SHIFT * KZ
def shl(a):
    o = np.zeros_like(a); o[:, :a.shape[1] - sh] = a[:, sh:]; return o
aK2 = crisp(aK)
K2 = aK2 > 0.5
aO2 = np.clip((4.0 * KZ + 0.5) - ndi.distance_transform_edt(~K2), 0, 1)
aS2 = np.zeros_like(aK2)
for m, dx, dy in letters:
    c2 = K2 & (up(m.astype(float), 1) > 0.5)
    a = np.clip((4.0 * KZ + 0.5) - ndi.distance_transform_edt(~c2), 0, 1)
    aS2 = np.maximum(aS2, np.roll(np.roll(a, dy * KZ, 0), dx * KZ, 1))
Y2, X2 = np.mgrid[0:H * KZ, 0:W * KZ]
xc2 = (LP[0] * ((Y2 + 0.5) / KZ - 0.5) + LP[1] + 0.5) * KZ - 0.5 - sh
aL2 = np.clip(LW * KZ / 2 + 0.5 - np.abs(X2 - xc2), 0, 1)
aL2 *= np.clip(np.minimum(Y2 - yt * KZ + 1, (yb + 1) * KZ - Y2), 0, 1)
S_, O_, K_ = shl(aS2), shl(aO2), shl(aK2)
if LSH:
    # 글씨 그림자처럼: 선을 흰 테두리(4px)까지 불린 모양을 아래쪽 글자(C·M·S)의 그림자 가로만큼, 세로는 조금 덜 옮김(2000px 기준 (9, -8); 처음 (9, -14) → 사용자 "위로 빗긴걸 조금 내려줘")
    LDX, LDY = 9, -8
    aOL = np.clip((4.0 * KZ + 0.5) - ndi.distance_transform_edt(~(aL2 > 0.5)), 0, 1)
    aSL = np.roll(np.roll(aOL, LDY * KZ, 0), LDX * KZ, 1)
    S_ = np.maximum(S_, aSL)
    print("세로선 그림자: (%+d, %+d)px(2000px 기준), 흰 테두리 4px" % (LDX, LDY))
Ot = BB * (1 - (1 - 212 / 255) * S_)[..., None]
if LSH:
    Ot = Ot * (1 - aOL)[..., None] + 255 * aOL[..., None]
Ot = Ot * (1 - aL2)[..., None]
Ot = Ot * (1 - O_)[..., None] + 255 * O_[..., None]
Ot = Ot * (1 - K_)[..., None]

# '유형 + 기출' 맞춤(2026-12-20 사용자 '유형 + 기출도 좌우 위아래 잘 맞춰보기'):
# '+'를 '유형'과 '기출' 사이 가운데(양쪽 간격 같게), 세로는 글자 잉크 가운데에; 줄 전체는 오른쪽 끝을 아래 책 이름 오른쪽 끝에 맞춤.
def ink(a, y0, y1, x0, x1, thr=0.5):
    c = (255 - a[y0:y1, x0:x1].mean(2)) / 255 > thr
    cols = np.nonzero(c.any(0))[0]; rows = np.nonzero(c.any(1))[0]
    return c, cols, rows
RY0, RY1, RX0, RX1 = 170 * KZ, 255 * KZ, 1500 * KZ, 1850 * KZ
c, cols, _ = ink(Ot, RY0, RY1, RX0, RX1)
grp = [[cols[0], cols[0]]]
for x in cols[1:]:
    if x - grp[-1][1] > 6 * KZ: grp.append([x, x])
    else: grp[-1][1] = x
grey = [abs(np.median(Ot[RY0:RY1, RX0 + g0:RX0 + g1 + 1][c[:, g0:g1 + 1]], axis=0)[0] - 91) < 30 for g0, g1 in grp]
ip = grey.index(True)
p0, p1 = grp[ip]; lR = grp[ip - 1][1]; rL = grp[ip + 1][0]
prow = np.nonzero(c[:, p0:p1 + 1].any(1))[0]
trow = np.nonzero(np.delete(c, np.s_[p0:p1 + 1], axis=1).any(1))[0]
dxp = int(round(lR + (rL - lR - (p1 - p0)) / 2 - p0))
dyp = int(round((trow.min() + trow.max()) / 2 - (prow.min() + prow.max()) / 2))
pad = 3 * KZ
pb = Ot[RY0 + prow.min() - pad:RY0 + prow.max() + pad + 1, RX0 + p0 - pad:RX0 + p1 + pad + 1].copy()
Ot[RY0 + prow.min() - pad:RY0 + prow.max() + pad + 1, RX0 + p0 - pad:RX0 + p1 + pad + 1] = 255
ty0, tx0 = RY0 + prow.min() - pad + dyp, RX0 + p0 - pad + dxp
Ot[ty0:ty0 + pb.shape[0], tx0:tx0 + pb.shape[1]] = np.minimum(Ot[ty0:ty0 + pb.shape[0], tx0:tx0 + pb.shape[1]], pb)
_, tcols, _ = ink(Ot, 280 * KZ, 420 * KZ, RX0, RX1)
if not len(tcols): _, tcols, _ = ink(Ot, 280 * KZ, 420 * KZ, RX0, RX1, thr=0.3)   # 파랑 책 이름(밝은 색, 미적분 Ⅰ)은 문턱을 낮춰 잡음
dxl = int(tcols.max() - cols.max())
if dxl:
    line = Ot[RY0:RY1, RX0:RX1].copy(); Ot[RY0:RY1, RX0:RX1] = 255
    Ot[RY0:RY1, RX0 + max(dxl, 0):RX1 + min(dxl, 0)] = line[:, max(-dxl, 0):line.shape[1] - max(dxl, 0)]
print("'유형 + 기출': '+' 옮김 (%+d, %+d)px → 양쪽 간격 %d·%d, 줄 전체 %+dpx(오른쪽 끝 = 책 이름 오른쪽 끝)"
      % (dxp, dyp, p0 + dxp - lR - 1, rL - (p1 + dxp) - 1, dxl))

# 책 이름 '…학'과 끝 숫자 사이 띄기(2026-12-20 사용자 '공통수학1에서 학과 1 사이 아주 조금 띄기')
if DGAP:
    TY0, TY1 = 280 * KZ, 420 * KZ
    c, cols, _ = ink(Ot, TY0, TY1, RX0 - 300 * KZ, RX1, thr=0.4)
    gs = [[cols[0], cols[0]]]
    for x in cols[1:]:
        if x - gs[-1][1] > 1: gs.append([x, x])
        else: gs[-1][1] = x
    d0 = RX0 - 300 * KZ + gs[-1][0]                 # 끝 숫자 왼쪽 끝
    g0 = gs[-1][0] - gs[-2][1] - 1
    dd = int(round(DGAP * KZ))
    # 옮기는 범위는 책 이름 자리(x 1285~, 고리·글씨·세로선 없음)만 — 처음엔 줄 전체(:d0)를 옮겨 그 높이의 세로선·'y'가 어긋났음(2026-12-20 고침)
    BX = 1285 * KZ
    assert Ot[TY0:TY1, BX - dd:BX + 20 * KZ].min() >= 254, "책 이름 왼쪽이 비어 있지 않음"
    band = Ot[TY0:TY1, BX:d0 - 2].copy(); Ot[TY0:TY1, BX:d0 - 2] = 255
    Ot[TY0:TY1, BX - dd:d0 - 2 - dd] = band
    print("책 이름: 끝 숫자 앞 간격 %d → %dpx(앞 글자들 왼쪽으로 %dpx)" % (g0, g0 + dd, dd))

# CLIMATH 로고(BI 벡터)를 큰 크기에서 그려 cms 로고 자리에
pg = pymupdf.open(LOGO_AI)[0]; r = None
for d in pg.get_drawings():
    if d.get("type") != "f" or d["rect"].x1 > pg.rect.width / 2 or d["rect"].width > pg.rect.width / 3: continue
    r = d["rect"] if r is None else r | d["rect"]
z = (LG[3] - LG[1] + 1) * KZ / r.height
pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=r, alpha=False)
lg = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].astype(float)
ly0 = int(round(((LG[1] + LG[3] + 1) / 2) * KZ - pix.height / 2)); lx1 = (LG[2] + 1) * KZ
Ot[ly0:ly0 + pix.height, lx1 - pix.width:lx1] *= lg / 255
print("CLIMATH 로고 %dx%d px at (%d, %d) — 2000px 기준 폭 %.1f, 높이 %.1f" % (pix.width, pix.height, lx1 - pix.width, ly0, pix.width / KZ, pix.height / KZ))

Image.fromarray(Ot.round().clip(0, 255).astype(np.uint8)).save(out, optimize=True)
print("→", out, Ot.shape[1], "x", Ot.shape[0])
