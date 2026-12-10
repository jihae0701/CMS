# -*- coding: utf-8 -*-
"""수능특작 앞표지: 사용자 시안(2000×1680, 가로로 넓음)을 책 판형 210×285mm(1474×2000, CLIMATH 앞표지와 같은 크기)로 다시 놓는다.

python3 suneung_cover.py <시안> <출력 png>

틀(2026-12-10 사용자 '책테두리처럼 되어 있는 선들이 책 끝과 일정한 간격' + 지난해 인쇄본 '대수 실전 겨울방학 특강' 사진):
- 테두리 선: 왼쪽 세로선·오른쪽 세로선·윗선·아랫선이 판 끝에서 모두 같은 거리 M = 12.5mm(87.7px).
  · 2026-12-10 사용자 '윗선·아랫선을 판 끝에서 모두 14mm로' → 윗선·아랫선만 MT = 14mm(98.3px), 세로선은 12.5mm 그대로.
- 평촌 CMS 고등부 상자(2026-12-10 사용자 'CMS 글자 대신 로고, 어울리는 글씨로 평촌 고등부도 다시'): 시안 화소 대신 다시 그림 —
  테두리(시안 126×145 × 1.3), 가운데 줄 = cms 로고(`표지/원본/cms_master_charcoal.png` 모양을 선 색으로), 위·아래 줄 '평 촌'·'고등부' =
  G마켓 산스 Medium(로고처럼 획 굵기가 고른 기하학 고딕; `도구/cover/fonts/gmarketsansmedium-normal.woff`, npm @noonnu/gmarket-sans-medium 0.1.0).
  줄 높이·글자 폭은 시안 글자 자리(평촌 124~145, CMS 160~179, 고등부 195~215, 글자 x 1315~1393)에 맞춤.
- 굵기(2026-12-10 사용자 '로고만 두꺼워서 조화롭지 않네. 로고는 조금 얇게, 다른 직각 선들과 세로 C L I M A T H 두께는 조금 더 두껍게'):
  · cms 로고: 원본 크기에서 반지름 LOGO_THIN_SRC 원판으로 고르게 깎음(획 약 50 → 38px, 표지에서 6.3 → 4.8px).
    (처음엔 4배 그림에서 네모 MinFilter로 깎았는데 대각선 쪽이 더 깎여 모양이 달라 보인다고 하여 바꿈.)
  · 직각 선(테두리 선 4개·상자 테두리): 2.6 → LINE_W px, 상자 2.1 → BOX_W px.
  · 세로 C L I M A T H: 시안 화소에서 글자 몫(alpha)을 뽑아 4배로 키워 VT_GROW px씩 불린 뒤 선 색으로 칠함(획 약 2 → 3px).
  (인쇄본 사진을 펴서 잰 값: 왼쪽 85·오른쪽 93·위 81·아래 89px, 평균 87px ≈ 12.4mm)
  · 윗선은 왼쪽 판 끝까지, 아랫선은 오른쪽 판 끝까지 이어짐(인쇄본 모서리 사진 그대로).
  · 왼쪽 세로선: 위 끝 ~ 세로 글자 위, 오른쪽 세로선: 원 위 ~ 아래 끝 (시안·인쇄본과 같음).
- 글자·로고(CLIMATH, 수능특작, 과목명, 평촌 CMS 고등부 상자, 세로 C L I M A T H, 2027)는 시안 화소를 오려 1.3배로 옮김
  (인쇄본의 로고·상자·연도·세로 글자 크기가 시안의 1.3배와 맞음). 바탕이 한 가지 색이라 네모로 오려 붙여도 이음매가 없음.
  · 위 무리(로고·제목·과목)는 시안에서 (왼쪽 세로선, 윗선)에 대한 자리 × 1.3.
  · 상자: 오른쪽 끝을 오른쪽 세로선에(인쇄본처럼), 위는 윗선 + 4px.
  · 2027은 (오른쪽 세로선, 아랫선), 세로 글자는 (왼쪽 세로선, 아랫선)에 대한 시안 자리 × 1.3.
- 원 5개는 시안에서 잰 반지름·간격·색으로 다시 그림(4배로 그려 줄임). 크기는 인쇄본 그림(삼각형 묶음, 높이 757px)과 같게 시안의 1.14배,
  가로는 두 세로선 가운데, 세로는 과목 아래 ~ 2027 위 사이에 시안의 위아래 틈 비율(188:145).
"""
import sys
from PIL import Image, ImageDraw

SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 1474, 2000
MM = W / 210.0
M = 12.5 * MM                       # 세로선 ~ 판 끝
MT = 14 * MM                        # 윗선·아랫선 ~ 판 끝
OH = M                              # 가로선이 세로선 밖으로 나가는 길이 = 판 끝까지
k = 1.3                             # 글자 배율(시안 → 판)
kc = 1.14                           # 원 배율
BG = (84, 66, 136)                  # #544288
PEACH = (251, 206, 205)             # 원·선 색(시안 진한 화소 가운데값)
LINE_W, BOX_W = 3.4, 2.8            # 테두리 선·상자 테두리 굵기(px)
LOGO_THIN_SRC, VT_GROW = 6, 2       # 로고 원본(잉크 폭 792px, 획 약 50px)에서 깎는 반지름, 세로 글자를 4배에서 불리는 px

def erode_disk(img, r):
    """L 그림을 반지름 r 원판으로 깎음(회색조 침식). 네모 MinFilter는 대각선 쪽을 √2배 더 깎아 둥근 획 모양이 바뀌므로 원판을 씀."""
    import numpy as np
    a = np.asarray(img).astype(np.int16)
    pad = np.pad(a, r)
    out = a.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r + r * 0.5:
                out = np.minimum(out, pad[r + dy:r + dy + a.shape[0], r + dx:r + dx + a.shape[1]])
    return Image.fromarray(out.astype(np.uint8))

src = Image.open(SRC).convert("RGB")
assert src.size == (2000, 1680), src.size

# 시안 기준 자리
sLX, sRX, sTY, sBY = 405.5, 1430, 88, 1598            # 세로선 x, 윗선·아랫선 y
LX, RX, TY, BY = M, W - M, MT, H - MT                  # 판에서

page = Image.new("RGB", (W, H), BG)
P = 4

def paste(box, x, y):
    """시안 box를 k배로 줄여/늘려 왼쪽 위가 (x, y)가 되게 붙임(여백 P 포함)."""
    x0, y0, x1, y1 = box
    c = src.crop((x0 - P, y0 - P, x1 + P, y1 + P))
    c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    page.paste(c, (round(x - P * k), round(y - P * k)))
    return (x, y, x + (x1 - x0) * k, y + (y1 - y0) * k)

import os
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_BOX = os.path.join(HERE, "fonts", "gmarketsansmedium-normal.woff")
LOGO = os.path.join(HERE, "..", "..", "표지", "원본", "cms_master_charcoal.png")

def draw_box(box, x, y):
    """평촌 [cms 로고] 고등부 상자를 (x, y)에 다시 그림. 시안 좌표 → (x, y) + (시안 − box 왼쪽 위) × k."""
    from PIL import ImageFont
    x0, y0, x1, y1 = box
    S4 = 4
    bw, bh = (x1 - x0) * k, (y1 - y0) * k
    mk = Image.new("L", (round(bw * S4) + 8, round(bh * S4) + 8), 0)
    dd = ImageDraw.Draw(mk)
    T = lambda sx, sy: ((sx - x0) * k * S4, (sy - y0) * k * S4)
    st = BOX_W * S4
    dd.rectangle([st / 2, st / 2, bw * S4 - st / 2, bh * S4 - st / 2], outline=255, width=round(st))
    def word(chars, sy0, sy1, sx0=1315, sx1=1393):
        """글자들을 잉크 높이 (sy1−sy0)로, 첫 글자 왼쪽 = sx0, 끝 글자 오른쪽 = sx1, 가운데 글자는 고르게."""
        hpx = (sy1 - sy0) * k * S4
        f = ImageFont.truetype(FONT_BOX, 100)
        b = f.getbbox("평")
        f = ImageFont.truetype(FONT_BOX, round(100 * hpx / (b[3] - b[1])))
        ink = [f.getbbox(c) for c in chars]
        L, _ = T(sx0, 0); Rr, _ = T(sx1, 0)
        ws = [i[2] - i[0] for i in ink]
        free = (Rr - L - sum(ws)) / (len(chars) - 1)
        cx = L
        _, ty = T(0, sy0)
        top = min(i[1] for i in ink)
        for c, i, w_ in zip(chars, ink, ws):
            dd.text((cx - i[0], ty - top), c, font=f, fill=255)
            cx += w_ + free
    word("평촌", 124, 145)
    word("고등부", 195, 215)
    lg = Image.open(LOGO).convert("RGBA").split()[3]
    lg = erode_disk(lg.crop(lg.getbbox()), LOGO_THIN_SRC)   # 원 모양으로 고르게 깎음(원본 크기에서)
    lw_, lh_ = T(1393, 0)[0] - T(1315, 0)[0], None
    lh_ = lw_ * lg.height / lg.width
    lg = lg.resize((round(lw_), round(lh_)), Image.LANCZOS)
    cy = T(0, (160 + 179) / 2)[1]
    mk.paste(lg, (round(T(1315, 0)[0]), round(cy - lh_ / 2)), lg)
    mk = mk.resize((round(mk.width / S4), round(mk.height / S4)), Image.LANCZOS)
    page.paste(Image.new("RGB", mk.size, PEACH), (round(x), round(y)), mk)
    return (x, y, x + bw, y + bh)

R = {}
for nm, b in [("logo", (486, 167, 673, 218)), ("title", (486, 288, 863, 376)), ("sub", (486, 449, 766, 500))]:
    R[nm] = paste(b, LX + (b[0] - sLX) * k, TY + (b[1] - sTY) * k)
bx = (1292, 96, 1418, 241)
R["box"] = draw_box(bx, RX + 1 - (bx[2] - bx[0]) * k, TY + 4)
n27 = (1214, 1496, 1383, 1550)
R["2027"] = paste(n27, RX + (n27[0] - sRX) * k, BY + (n27[1] - sBY) * k)
vt = (399, 1291, 418, 1570)
def paste_grow(box, x, y, grow):
    """시안 box의 글자 몫을 뽑아 4배에서 grow px씩 불려 선 색으로 칠함."""
    import numpy as np
    from PIL import ImageFilter
    x0, y0, x1, y1 = box
    c = np.asarray(src.crop((x0 - P, y0 - P, x1 + P, y1 + P))).astype(float)
    bgv, pv = np.array(BG, float), np.array(PEACH, float)
    al = np.clip(((c - bgv) @ (pv - bgv)) / ((pv - bgv) @ (pv - bgv)), 0, 1)
    a = Image.fromarray((al * 255).astype("uint8"))
    w4, h4 = round(a.width * k * 4), round(a.height * k * 4)
    a = a.resize((w4, h4), Image.LANCZOS).filter(ImageFilter.MaxFilter(2 * grow + 1))
    a = a.resize((round(a.width / 4), round(a.height / 4)), Image.LANCZOS)
    page.paste(Image.new("RGB", a.size, PEACH), (round(x - P * k), round(y - P * k)), a)
    return (x, y, x + (x1 - x0) * k, y + (y1 - y0) * k)

R["vt"] = paste_grow(vt, LX + (vt[0] - sLX) * k, BY + (vt[1] - sBY) * k, VT_GROW)

# 원 무리 자리
c_top0, c_bot0 = 688, 1351
sub_bot, n27_top = R["sub"][3], R["2027"][1]
gap = (n27_top - sub_bot) - (c_bot0 - c_top0) * kc
c_top = sub_bot + gap * 188 / (188 + 145)
cx_mid0 = (586 + 1251) / 2
XC = lambda x: (LX + RX) / 2 + (x - cx_mid0) * kc
YC = lambda y: c_top + (y - c_top0) * kc

# --- 선·원 (4배로 그려 줄임)
K = 4
m = Image.new("L", (W * K, H * K), 0)
d = ImageDraw.Draw(m)
lw = LINE_W * K
def hline(x0, x1, y):
    d.rectangle([x0 * K, y * K - lw / 2, x1 * K, y * K + lw / 2], fill=255)
def vline(x, y0, y1):
    d.rectangle([x * K - lw / 2, y0 * K, x * K + lw / 2, y1 * K], fill=255)
hline(LX - OH - 2, LX + (882 - sLX) * k, TY)                  # 윗선
vline(LX, 0, R["vt"][1] - 48 * k)                          # 왼쪽 세로선(세로 글자 위까지)
vline(RX, YC(749), H)                                      # 오른쪽 세로선(원 위에서 아래 끝까지)
hline(RX - (sRX - 969) * k, RX + OH + 2, BY)                   # 아랫선
r, step, cw = 195.3, 68.6, 4.0 * kc * K                    # 원 반지름·간격(시안), 원 선 굵기
for i in range(5):
    cx, cy = XC(586 + r + i * step), YC(688 + r + i * step)
    Rr = r * kc
    d.ellipse([(cx - Rr) * K - cw / 2, (cy - Rr) * K - cw / 2, (cx + Rr) * K + cw / 2, (cy + Rr) * K + cw / 2], outline=255, width=round(cw))
m = m.resize((W, H), Image.LANCZOS)
page.paste(Image.new("RGB", (W, H), PEACH), (0, 0), m)

page.save(OUT, dpi=(178.3, 178.3))
print(OUT, page.size, "세로선 판 끝에서 %.1fpx(%.1fmm), 가로선 %.1fpx(%.1fmm)" % (M, M / MM, MT, MT / MM), "세로선 x %.1f·%.1f 가로선 y %.1f·%.1f" % (LX, RX, TY, BY))
for nm, v in R.items():
    print(" ", nm, [round(t) for t in v])
print("  원", round(XC(586)), round(c_top), round(XC(1251)), round(YC(1351)))
