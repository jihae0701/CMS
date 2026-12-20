# -*- coding: utf-8 -*-
"""CMStory 책등: 2배 고화질(4000px) + 아래 cms 로고를 CLIMATH(m) 책등과 같은 자리·크기로 (2026-12-20).
python cmstory_spine.py 표지/시안/이전_CMStory_공통수학N[_라이트]_책등_2000px.png 표지/CMStory_공통수학N[_라이트]_책등.png <#RRGGBB> [숫자 앞 더 띄기(4000px 기준)=4, 0이면 그대로] [배율=2] [학년빼기]
- 사용자: '책등 만들기'(앞표지·로고면을 4000px로 다시 만든 다음) + '하단 cms 로고 CLIMATH m 표지와 같은 위치 같은 크기로 맞추기'.
- 띠: 원래 가장자리 덮임 정도로 잰 사각형(소수 px까지)을 메인색으로 다시 그림(원래 띠는 JPEG 얼룩이 있음).
- 띠 안 CLIMATH 로고: BI 원본 벡터(표지/원본/클라이매쓰_BI.ai 1쪽 왼쪽 로고)를 시계 방향 90°로 돌려, 원래 흰 로고의 무게중심·퍼짐에 맞춰 크기·자리를 정하고 흰색으로.
- 띠 안 '유형문제집'(흰 글씨)·'CMStory'(검정 + 회색 그림자)·책 이름·'Lite'(메인색): 원래 화소의 덮임 정도를 2배로 키워 가장자리를 선명하게.
- 책 이름 '학'과 끝 숫자 사이: 앞표지·로고면처럼 조금 더 띄움(4000px 기준 +4px = 앞표지 +14px × 책등/앞표지 글자 크기 34.8/116.9). 숫자(와 Lite)만 아래로.
- 아래 cms 로고(cms Master Charcoal, 표지/원본/cms_master_charcoal.png): CLIMATH(m) 책등(표지/CLIMATH_공통수학1_책등.png 등)과 같은
  잉크 크기 20×71px(2000px 기준; 책 높이 같은 2000px), 세로 자리 y 1782~1852, 가로는 (m)처럼 위 CLIMATH 로고 가운데 줄에.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
LOGO_AI = os.path.join(ROOT, "표지", "원본", "클라이매쓰_BI.ai")
CMS = os.path.join(ROOT, "표지", "원본", "cms_master_charcoal.png")
sys.path.insert(0, HERE)
from roman_serif import take_flag, serif_I
SERIF, sys.argv = take_flag(sys.argv)          # '로마자가로선': 책 이름 끝 'Ⅰ'에 위아래 가로선(미적분 Ⅰ)
# '띠로고만': 위 띠에 CLIMATH 로고만(아래 '유형문제집'·'기출모음집' 글씨 뺌), 띠 높이·로고 크기·세로 자리는 CLIMATH(m) 책등과 같게
# (2026-12-20 사용자 '세네카 윗부분 파란색에 로고만 남기고 파란부분 높이도 climath m 세네카 참고')
LOGO_ONLY = "띠로고만" in sys.argv
# '이름색맞춤': 책 이름 글자 색을 대표색 그대로(원본 JPEG 글자 색이 흐린 책, 대수) / '자리맞춤': 고2·책 이름 세로 자리·책 이름 가로 가운데를 미적분Ⅰ 책등과 같게
NAMECOL = "이름색맞춤" in sys.argv
PLACE = "자리맞춤" in sys.argv
sys.argv = [a for a in sys.argv if a not in ("띠로고만", "이름색맞춤", "자리맞춤")]
M_BAND = 263                    # CLIMATH(m) 미적분Ⅰ 책등: 위 로고 칸 y 0~262, 색 띠는 263부터(2000px 기준)
M_LOGO = (90, 127)              # 같은 책등 CLIMATH 로고 잉크: 위 끝 y 90, 길이 127px(폭 34px)
TEXT_UP = 3 * 25.4 / 72 * 2000 / 285   # 사용자 '3pt 정도 위로 올려'·'CMStory 글씨 줄을 올리라는 뜻': 3pt = 1.06mm, 책 높이 285mm = 2000px → 7.4px
src, out, hexcol = sys.argv[1], sys.argv[2], sys.argv[3].lstrip("#")
DGAP = int(sys.argv[4]) if len(sys.argv) > 4 else 4
KZ = int(sys.argv[5]) if len(sys.argv) > 5 else 2
DROP_GRADE = len(sys.argv) > 6 and sys.argv[6] == "학년빼기"   # 원래 '고2' 같은 학년 표시를 지우고 책 이름을 그 자리(시작)로 올림 — 공통수학 책등과 같게
col = np.array([int(hexcol[i:i + 2], 16) for i in (0, 2, 4)], float)
CMS_BOX = (20, 71, 1782)        # CLIMATH(m) 책등 cms 로고: 잉크 폭·길이·위 끝(2000px 기준)

_src = Image.open(src).convert("RGB")
if _src.size != (2000, 2000):                   # 대수 책등 원본은 1932px — 2000px 기준 자리로 맞춰 키움
    print("원본 %dx%d → 2000x2000" % _src.size)
    _src = _src.resize((2000, 2000), Image.LANCZOS)
im = np.asarray(_src).astype(float)
H, W = im.shape[:2]; HW, WW = H * KZ, W * KZ
mx = im.max(2); sat = mx - im.min(2)
if DROP_GRADE:
    GR = (slice(860, 1130), slice(500, 600))
    sub = im[GR]; smx = sub.max(2); ssat = smx - sub.min(2)
    gr = (smx < 160) & (ssat < 40); tt = (ssat > 60) & (smx < 250)
    gy = np.nonzero(gr.any(1))[0]; ty = np.nonzero(tt.any(1))[0]
    assert len(gy) and len(ty) and gy.max() < ty.min(), (gy, ty)
    y0, y1 = GR[0].start + gy.min(), GR[0].start + ty.min()
    blk = im[y1 - 3:GR[0].stop, GR[1]].copy()
    im[y0 - 4:GR[0].stop, GR[1]] = 255
    im[y0 - 3:y0 - 3 + blk.shape[0], GR[1]] = blk
    mx = im.max(2); sat = mx - im.min(2)
    print("학년 표시 지움(y %d~%d), 책 이름을 %d → %d로 올림" % (y0, GR[0].start + gy.max(), y1, y0))
dcol = 255 - col
amt = np.clip(((255 - im) * dcol).sum(2) / (dcol * dcol).sum(), 0, 1)      # 메인색 몫


def up(a, order=3):
    return ndi.zoom(a, KZ, order=order, mode="nearest", grid_mode=True)


def crisp(c, sig=0.0):
    if sig: c = ndi.gaussian_filter(c, sig)
    return np.clip((up(c) - 0.5) * KZ * (1 + 0.6 * sig) + 0.5, 0, 1)


# ---------------------------------------------------------------- 띠(사각형)
band = (sat > 60) & (amt > 0.5)
lab, n = ndi.label(band); i = np.argmax(ndi.sum(band, lab, range(1, n + 1))) + 1
by, bx = np.nonzero(lab == i)
assert by.min() == 0
cx = amt[5:25].mean(0) * 0.5 + amt[372:380].mean(0) * 0.5
xf = bx.min() + 2; xl = bx.max() - 2
while cx[xf - 1] > 0.9: xf -= 1
while cx[xl + 1] > 0.9: xl += 1
L = xf - cx[xf - 1] - cx[xf - 2]; R = xl + 1 + cx[xl + 1] + cx[xl + 2]
cy = np.concatenate([amt[:, int(L) + 3:int(L) + 30], amt[:, int(R) - 30:int(R) - 3]], 1).mean(1)
yl = by.max() - 2
while cy[yl + 1] > 0.9: yl += 1
B = yl + 1 + cy[yl + 1] + cy[yl + 2]
print("띠: x %.2f ~ %.2f (폭 %.2f), y 0 ~ %.2f" % (L, R, R - L, B))


def span(a, b, n):                               # [a,b)(2000px 기준)를 KZ배 화소에 덮임
    t = np.arange(n)
    return np.clip(np.minimum(t + 1, b * KZ) - np.maximum(t, a * KZ), 0, 1)
BD = M_BAND if LOGO_ONLY else B                  # 그리는 띠 높이(원래 띠 B는 글씨 자리 재기에 그대로 씀)
Aband = span(0, BD, HW)[:, None] * span(L, R, WW)[None, :]
if LOGO_ONLY: print("띠 높이 %.2f → %d (CLIMATH(m) 책등과 같게)" % (B, BD))
Ot = 255 - Aband[..., None] * dcol

# ---------------------------------------------------------------- 띠 안 흰 것
wht = np.clip(1 - amt, 0, 1)
inner = np.zeros((H, W), bool); inner[:int(B) - 4, int(L) + 4:int(R) - 3] = True
wht *= inner
lg_rows = np.nonzero((wht[:, :] > 0.5).any(1))[0]
# 로고(위)와 '유형문제집'(아래)을 가르는 빈 줄
g = [[lg_rows[0], lg_rows[0]]]
for y in lg_rows[1:]:
    if y - g[-1][1] > 6: g.append([y, y])
    else: g[-1][1] = y
assert len(g) == 2, g
LY = (g[0][0] - 3, g[0][1] + 4); TYW = (g[1][0] - 3, g[1][1] + 4)
# CLIMATH 로고 벡터(돌림) — 무게중심·퍼짐 맞춤
pg = pymupdf.open(LOGO_AI)[0]; rr = None
for d in pg.get_drawings():
    if d.get("type") != "f" or d["rect"].x1 > pg.rect.width / 2 or d["rect"].width > pg.rect.width / 3: continue
    rr = d["rect"] if rr is None else rr | d["rect"]


def logo_cov(zoom):                               # 시계 방향 90° 돌린 로고 덮임(바탕 0, 잉크 1)
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom).prerotate(90), clip=rr, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].mean(2)
    return np.clip((255 - a) / (255 - a.min()), 0, 1)     # 로고 잉크(짙은 회색)를 덮임 1로


def moments(a):
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    m = a.sum(); my = (a * yy).sum() / m; mxx = (a * xx).sum() / m
    return m, mxx, my, np.sqrt((a * (yy - my) ** 2).sum() / m)


ow = np.where(wht[LY[0]:LY[1]] > 0.15, wht[LY[0]:LY[1]], 0)
m0, ocx, ocy, osd = moments(ow)
t8 = logo_cov(8.0); _, tcx, tcy, tsd = moments(t8)
sc = osd / tsd                                    # 2000px 기준 배율(8배 그림 대비)
zz = 8.0 * sc * KZ
if LOGO_ONLY: zz = M_LOGO[1] * KZ / rr.width      # 돌린 로고 길이 = (m) 책등 로고 길이
lc = logo_cov(zz)
_, lcx, lcy, _ = moments(lc)
ox = (ocx + 0.5) * KZ - 0.5 - lcx; oy = (LY[0] + ocy + 0.5) * KZ - 0.5 - lcy
if LOGO_ONLY: oy = M_LOGO[0] * KZ                 # 위 끝 = (m) 책등 로고 위 끝(가로 가운데는 원래 로고 자리 그대로)
oxi, oyi = int(np.floor(ox)), int(np.floor(oy))
lc = ndi.shift(lc, (oy - oyi, ox - oxi), order=1, mode="constant")
Ot[oyi:oyi + lc.shape[0], oxi:oxi + lc.shape[1]] = Ot[oyi:oyi + lc.shape[0], oxi:oxi + lc.shape[1]] * (1 - lc[..., None]) + 255 * lc[..., None]
LOGO_CX = (ox + lcx + 0.5) / KZ - 0.5
print("띠 CLIMATH 로고: 잉크 %.1f×%.1f px(2000px 기준), 가운데 x %.2f (원래 무게중심 %.2f)" % (lc.shape[1] / KZ, lc.shape[0] / KZ, LOGO_CX, ocx))
# '유형문제집'
w2 = np.zeros((H, W))
if not LOGO_ONLY: w2[TYW[0]:TYW[1]] = wht[TYW[0]:TYW[1]]
w2 = crisp(w2, 0.4)
Ot = Ot * (1 - w2[..., None]) + 255 * w2[..., None]

# ---------------------------------------------------------------- 띠 밖: CMStory(검정 + 회색 그림자)
CB = (slice(int(B) + 20, 860), slice(int(L) + 10, int(R) - 10))
reg = np.zeros((H, W), bool); reg[CB] = True
K = reg & (mx < 128)
assert K.sum() > 1000
dK = ndi.distance_transform_edt(~K)
k = np.where(reg & (dK <= 2), np.clip((240 - mx) / 240, 0, 1), 0); k[K & (mx < 60)] = 1
gry = reg & (sat < 12) & (mx >= 150) & (mx < 248) & (dK >= 1)
GREY = float(np.median(mx[gry & (mx < 235) & (dK >= 2)]))
g0 = np.where(gry, np.clip((255 - mx) / (255 - GREY), 0, 1), 0)
gx = ndi.grey_dilation(g0, size=5)
g0 = np.where(reg & (dK <= 2.5) & (mx < 200), gx, g0)            # 글자 가장자리 밑으로 이어 둠
G2 = crisp(g0, 0.4); K2 = crisp(k, 0.5)
Ot = Ot * (1 - (1 - GREY / 255) * G2)[..., None]
Ot = Ot * (1 - K2)[..., None] + 1.0 * K2[..., None]
print("CMStory: 그림자 회색 %.0f" % GREY)

# ---------------------------------------------------------------- 책 이름·Lite(메인색)
TB = (slice(860, 1130), slice(int(L) + 10, int(R) - 10))
sub = im[TB]; dark = 255 - sub.min(2)
lab2, n2 = ndi.label(dark > 12)
ys0, xs0 = TB[0].start * KZ, TB[1].start * KZ
cv = Ot[ys0:TB[0].stop * KZ, xs0:TB[1].stop * KZ]
cv[:] = 255
for j in range(1, n2 + 1):
    m = lab2 == j
    if m.sum() < 4: continue
    d = dark * ndi.binary_dilation(m, iterations=2)
    core = m & (dark >= 0.85 * d.max())
    if not core.any():                          # 옆 글자 가까이 붙은 작은 JPEG 얼룩(대수 원본): 제 덩어리 안에서 진한 곳
        core = m & (dark >= 0.85 * dark[m].max())
    c0 = np.median(sub[core], axis=0)
    if NAMECOL and c0.max() - c0.min() > 60: c0 = col.copy()
    c = np.clip(((255 - sub) * (255 - c0)).sum(2) / max(((255 - c0) ** 2).sum(), 1), 0, 1) * ndi.binary_dilation(m, iterations=2)
    c2 = crisp(c)
    cv[:] = cv * (1 - c2[..., None]) + c0 * c2[..., None]
if SERIF:                                       # 'Ⅰ' 가로선(책 이름 위 시작 그대로)
    sw, Wd, ext = serif_I(cv, None, rot=1)
    print("'Ⅰ' 가로선: 세로획 %.1fpx, 가로선 %.1fpx" % (sw, Wd))
# 끝 숫자(와 그 뒤 Lite)를 아래로 DGAP
c = (255 - cv.min(2)) > 100
rows = np.nonzero(c.any(1))[0]
gs = [[rows[0], rows[0]]]
for y in rows[1:]:
    if y - gs[-1][1] > 2: gs.append([y, y])
    else: gs[-1][1] = y
gap = lambda a, b: gs[b][0] - gs[a][1] - 1
# 한글 4자 + 숫자(+ Lite 2덩어리 'L','ite'); DGAP 0이면 안 건드림(미적분 Ⅰ처럼 끝이 숫자가 아닌 책)
if DGAP:
    assert len(gs) in (5, 7), gs
    a0 = gs[4][0] - 3
    blk = cv[a0:cv.shape[0] - 3 * KZ - DGAP].copy(); cv[a0:] = 255
    cv[a0 + DGAP:a0 + DGAP + blk.shape[0]] = blk
    print("책 이름: '학'과 숫자 사이 %d → %dpx(4000px 기준), 글자 사이 %s" % (gap(3, 4), gap(3, 4) + DGAP, [gap(q, q + 1) for q in range(3)]))

# 글씨 줄(CMStory·학년·책 이름) 시작 높이 = CLIMATH(m) 미적분Ⅰ 책등 책 이름 시작(y 532, 2000px 기준)
# (2026-12-20 사용자 '세네카 cmstory 글씨 시작 높이도 변경' — 띠를 줄이면서)
if LOGO_ONLY:
    M_TITLE = 532
    x0_, x1_ = int(L * KZ) + 4, int(R * KZ) - 4
    y_lo = int(np.ceil(BD * KZ)) + 2 * KZ
    colm = Ot[y_lo:1640 * KZ, x0_:x1_].min(2) < 200
    t0 = y_lo + int(np.argmax(colm.any(1)))
    dy = t0 - int(round((M_TITLE - TEXT_UP) * KZ))            # (m) 책 이름 시작보다 3pt 위
    assert dy >= 0 and M_TITLE * KZ - 4 * KZ > BD * KZ
    blk = Ot[t0 - 4 * KZ:1640 * KZ, x0_:x1_].copy()
    Ot[t0 - 4 * KZ:1640 * KZ, x0_:x1_] = 255
    Ot[t0 - 4 * KZ - dy:1640 * KZ - dy, x0_:x1_] = blk
    print("글씨 줄 시작 y %.1f → %.1f ((m) 책 이름 시작 %d보다 3pt 위, %.1fpx 위로, 2000px 기준)" % (t0 / KZ, (t0 - dy) / KZ, M_TITLE, dy / KZ))

    # 가로 자리(2026-12-20 사용자: 'CMStory (C·M·S 기준) 0.5mm 왼쪽, 고2 0.6mm 왼쪽이 되게'):
    # 책등 가운데((L+R)/2)에서 왼쪽으로 잰 잉크 상자 가운데. 원래는 CMStory 0.65mm·고2 0.86mm 왼쪽(원래 디자인 자리). 책 높이 285mm = 2000px.
    MM = 2000 * KZ / 285
    SC = (L + R) / 2 * KZ
    reg2 = Ot[y_lo:1640 * KZ, x0_:x1_]
    blkm = (reg2.max(2) < 120) & (reg2.max(2) - reg2.min(2) < 40)   # 검정만(초록 책 이름 등 색 글씨 빼고)
    rws = np.nonzero(blkm.any(1))[0]
    cl = [[rws[0], rws[0]]]
    for y in rws[1:]:
        if y - cl[-1][1] > 40 * KZ / 2: cl.append([y, y])
        else: cl[-1][1] = y
    assert len(cl) in (1, 2), cl                  # CMStory, (있으면) 학년(고2) — 공통수학 책등은 학년 없음
    for (c0, c1), name, off, caps in [(cl[0], 'CMStory', 0.5, 3), (cl[1] if len(cl) > 1 else None, '고2', 0.6, 0)][:len(cl)]:
        sub = blkm[c0:c1 + 1]
        if caps:                                  # C·M·S(앞 세 글자)만으로 잼 — 't o r y'는 낮은 글자·내림이 있어서
            rr_ = np.nonzero(sub.any(1))[0]; gg = [[rr_[0], rr_[0]]]
            for y in rr_[1:]:
                if y - gg[-1][1] > 3: gg.append([y, y])
                else: gg[-1][1] = y
            sub = sub[:gg[caps - 1][1] + 1]
        cc_ = np.nonzero(sub.any(0))[0]
        now = x0_ + (cc_.min() + cc_.max() + 1) / 2
        want = SC - off * MM
        d = want - now
        ya, yb = y_lo + c0 - 12 * KZ, y_lo + c1 + 12 * KZ
        reg_ = Ot[ya:yb, x0_:x1_]
        assert reg_[:, :8].min() > 250 and reg_[:, -8:].min() > 250
        Ot[ya:yb, x0_:x1_] = np.clip(ndi.shift(reg_, (0, d, 0), order=3, mode="nearest"), 0, 255)
        print("%s 가로: 가운데 %.1f → %.1f (책등 가운데 %.1f에서 %.2f → %.2fmm 왼쪽, %+.2fpx; 4000px 기준)" % (name, now, want, SC, (SC - now) / MM, off, d))

if LOGO_ONLY and PLACE:
    # 미적분Ⅰ 책등(4000px)과 같게: CMStory 끝 → 고2 시작 114px, 고2 끝 → 책 이름 시작 82px, 책 이름 잉크 가운데 = 책등 가운데에서 0.47mm 왼쪽
    GAP_CG, GAP_GT, NAME_OFF = 114, 82, 0.47
    nw = Ot[y_lo:1640 * KZ, x0_:x1_].min(2) < 200
    rws = np.nonzero(nw.any(1))[0]
    cl = [[rws[0], rws[0]]]
    for y in rws[1:]:
        if y - cl[-1][1] > 40 * KZ / 2: cl.append([y, y])
        else: cl[-1][1] = y
    assert len(cl) == 3, cl                       # CMStory, 고2, 책 이름
    (c0_, c1_), (g0_, g1_), (n0_, n1_) = [(y_lo + p_, y_lo + q_) for p_, q_ in cl]
    M_ = 12
    gb = Ot[g0_ - M_:g1_ + M_ + 1, x0_:x1_].copy(); nb = Ot[n0_ - M_:n1_ + M_ + 1, x0_:x1_].copy()
    Ot[g0_ - M_:g1_ + M_ + 1, x0_:x1_] = 255; Ot[n0_ - M_:n1_ + M_ + 1, x0_:x1_] = 255
    ng0 = c1_ + GAP_CG + 1; nn0 = ng0 + (g1_ - g0_) + GAP_GT + 1
    nm = nb.min(2) < 200; ncols = np.nonzero(nm.any(0))[0]
    dxn = (SC - NAME_OFF * MM) - (x0_ + (ncols.min() + ncols.max() + 1) / 2)
    nb = np.clip(ndi.shift(nb, (0, dxn, 0), order=3, mode="nearest"), 0, 255)
    Ot[ng0 - M_:ng0 - M_ + gb.shape[0], x0_:x1_] = np.minimum(Ot[ng0 - M_:ng0 - M_ + gb.shape[0], x0_:x1_], gb)
    Ot[nn0 - M_:nn0 - M_ + nb.shape[0], x0_:x1_] = np.minimum(Ot[nn0 - M_:nn0 - M_ + nb.shape[0], x0_:x1_], nb)
    print("자리맞춤: 고2 y %d → %d, 책 이름 y %d → %d, 책 이름 가로 %+.2fpx (4000px 기준, 미적분Ⅰ 책등과 같은 간격 %d·%d)" % (g0_, ng0, n0_, nn0, dxn, GAP_CG, GAP_GT))

# ---------------------------------------------------------------- 아래 cms 로고(CLIMATH(m) 책등과 같은 자리·크기)
old = np.zeros((H, W), bool); old[1650:1900, int(L):int(R)] = True
assert ((mx < 200) & old).sum() > 300
lgi = Image.open(CMS).convert("RGBA")
al = np.asarray(lgi)[..., 3]
yy, xx = np.nonzero(al > 8)
lgi = lgi.crop((xx.min(), yy.min(), xx.max() + 1, yy.max() + 1)).transpose(Image.Transpose.ROTATE_270)
cw, cl, ctop = CMS_BOX
rgb = np.asarray(lgi).astype(float)
cc = np.median(rgb[..., :3][rgb[..., 3] > 200], axis=0)
pre = Image.fromarray(np.dstack([rgb[..., :3] * rgb[..., 3:] / 255, rgb[..., 3]]).round().astype(np.uint8))
tw, th = cw * KZ, cl * KZ
a = np.asarray(pre.resize((tw, th), Image.LANCZOS)).astype(float)
aa = np.clip(a[..., 3] / 255, 0, 1)
x0 = int(round((LOGO_CX + 0.5) * KZ - tw / 2)); y0 = ctop * KZ
Ot[y0:y0 + th, x0:x0 + tw] = Ot[y0:y0 + th, x0:x0 + tw] * (1 - aa[..., None]) + cc * aa[..., None]
print("cms 로고: %dx%d px at (%d, %d) — 2000px 기준 x %.1f~%.1f, y %d~%d, 색 %s" % (tw, th, x0, y0, x0 / KZ, (x0 + tw) / KZ - 1, ctop, ctop + cl - 1, cc.round()))

Image.fromarray(Ot.round().clip(0, 255).astype(np.uint8)).save(out, optimize=True)
print("→", out, Ot.shape[1], "x", Ot.shape[0])
