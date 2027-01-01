# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 워크북 표지 — 앞·책등·뒤 (2026-12-13).
python climath_cover_m_alg_wb.py <표지 폴더> <Pretendard 폴더>
- 사용자: 대수(m) 표지 세 장(앞·책등·뒤, `표지/CLIMATH_m_대수_*.png`와 같은 그림) + '이거 이용하여 워크북 표지 만들기'.
- CLIMATH(m) 공통수학1 워크북 표지(climath_cover_m_wb.py, 사용자 확정판)와 같은 규칙:
  · 앞표지: (m) 대수 앞표지 그대로(워크북 표시 없음 — 2026-11-26 사용자 '앞표지에 워크북 표시 없애, 책등은 남겨').
  · 책등: ⓜ 그대로, 그 아래 둥근 네모 상자 안 '워크북'(공통수학1 (m) 워크북 책등과 같은 크기·모양, ⓜ 아래 간격도 같음 17px).
  · 뒤표지: (m) 대수 뒤표지 그대로.
  · 세 장 모두 색 띠 밖 흰 종이를 #E8E8E8(×232/255, 2027-01-01 전에는 #F0F0F0)로.
- 색 띠(그림에서 잼): 세로 y 264~1665(2027-01-01 띠 맞춤, 전에는 254~1671), 앞표지 가로 전부, 책등 x 510~1413, 뒤표지 x 1178~1473.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CDIR, PDIR = sys.argv[1:3]
# 다른 책: 뒤에 <책 이름> <띠 y0> <띠 y1+1> <책등 띠 x0>  예) CLIMATH_c_미적분2 264 1666 1178 (2027-01-01). 뒤표지 띠 x0이 1178이 아니면 하나 더: CLIMATH_공통수학2_m 264 1666 1178 1172
OPT = sys.argv[3:] or ["CLIMATH_m_대수", "264", "1666", "510"]
FB = lambda w: os.path.join(PDIR, "Pretendard-%s.otf" % w)
BLACK = np.array((14.0, 16.0, 16.0))
PAPER = 231        # 2027-01-01 240 → 232(연회색을 아주 조금 진하게)
SRC = OPT[0]
TAG = SRC + "_워크북"
Y0, Y1, SX0 = map(int, OPT[1:4])


def supersample(draw_fn, w, h, S=4):
    big = Image.new("L", (w * S, h * S), 0)
    draw_fn(ImageDraw.Draw(big), S)
    return np.asarray(big.resize((w, h), Image.LANCZOS)).astype(float) / 255.0


def paper(a, band):
    keep = a.copy()
    a = a * (PAPER / 255.0)
    x0, y0, x1, y1 = band
    a[y0:y1, x0:x1] = keep[y0:y1, x0:x1]
    return Image.fromarray(a.round().clip(0, 255).astype(np.uint8))


load = lambda n: np.asarray(Image.open(os.path.join(CDIR, "%s_%s.png" % (SRC, n))).convert("RGB")).astype(float)

# 앞표지
fr = load("앞표지")
paper(fr, (0, Y0, fr.shape[1], Y1)).save(os.path.join(CDIR, TAG + "_앞표지.png"))

# 책등: ⓜ 아래 '워크북' 둥근 네모 상자
sp = load("책등")
dark = sp.max(2) < 80; INK = BLACK
if not dark[600:760, 1330:1400].any():                    # 흰 글씨 책등((m) 미적분Ⅰ·Ⅱ): 상자도 흰색
    dark = sp.min(2) > 215; INK = np.array((252.0, 252.0, 252.0))
GAP = 22                                                   # ⓜ과 상자 사이 빈 줄 22px = 3.2mm (사용자 '간격 3.2mm로 하기')
bg_ = np.median(sp[:, 1334:1340], 1)[:, None]; dark = np.zeros(sp.shape[:2], bool); dark[:, 1334:1396] = abs(sp[:, 1334:1396] - bg_).max(2) > 60
ys, xs = np.where(dark[600:760, 1330:1400])
m_bot = ys.max() + 600                                     # ⓜ 아랫끝(652)
xs = xs[ys > ys.max() - 30]; cx = (xs.min() + xs.max()) / 2 + 1330                      # ⓜ 가운데(1364)
kind = "워크북"
f2 = ImageFont.truetype(FB("SemiBold"), 100)
b2 = f2.getbbox("가", anchor="ls")
ksz = 100 * 17.0 / (b2[3] - b2[1])                         # 글자 높이 17px
ft = ImageFont.truetype(FB("SemiBold"), ksz)
tb = ft.getbbox(kind, anchor="ls")
BW_, PADL = 34, 9
BL = int(tb[2] - tb[0] + 2 * PADL)
sby0, sbx0 = int(m_bot + GAP), int(round(cx - BW_ / 2))     # 공통수학1 (m): ⓜ 아랫끝 748 → 상자 765


def draw_box(dr, S):
    dr.rounded_rectangle((1 * S, 1 * S, (BL - 1) * S, (BW_ - 1) * S), radius=8 * S, outline=255, width=int(2 * S))


def draw_kind(dr, S):
    ff = ImageFont.truetype(FB("SemiBold"), ksz * S)
    b = ff.getbbox(kind, anchor="ls")
    dr.text((BL / 2 * S - (b[0] + b[2]) / 2, BW_ / 2 * S - (b[1] + b[3]) / 2), kind, font=ff, fill=255, anchor="ls")


bm = np.rot90(np.maximum(supersample(draw_box, BL, BW_), supersample(draw_kind, BL, BW_)), -1)
hh, ww = bm.shape
reg = sp[sby0:sby0 + hh, sbx0:sbx0 + ww]
sp[sby0:sby0 + hh, sbx0:sbx0 + ww] = reg * (1 - bm[..., None]) + INK * bm[..., None]
paper(sp, (SX0, Y0, 1414, Y1)).save(os.path.join(CDIR, TAG + "_책등.png"))
print("ⓜ 아랫끝", m_bot, "가운데 x", cx, "책등 상자", (sbx0, sby0, sbx0 + ww - 1, sby0 + hh - 1))

# 뒤표지
bk = load("뒤표지")
paper(bk, (int(OPT[4]) if len(OPT) > 4 else 1178, Y0, bk.shape[1], Y1)).save(os.path.join(CDIR, TAG + "_뒤표지.png"))
print("->", [TAG + "_%s.png" % n for n in ("앞표지", "책등", "뒤표지")])
