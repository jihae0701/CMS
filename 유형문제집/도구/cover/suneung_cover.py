# -*- coding: utf-8 -*-
"""수능특작 앞표지: 사용자 시안(2000×1680, 가로로 넓음)을 책 판형 210×285mm(1474×2000, CLIMATH 앞표지와 같은 크기)로 다시 놓는다.

python3 suneung_cover.py <시안> <출력 png>

틀(2026-12-10 사용자 '책테두리처럼 되어 있는 선들이 책 끝과 일정한 간격' + 지난해 인쇄본 '대수 실전 겨울방학 특강' 사진):
- 테두리 선: 왼쪽 세로선·오른쪽 세로선·윗선·아랫선이 판 끝에서 모두 같은 거리 M = 12.5mm(87.7px).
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
M = 12.5 * MM                       # 테두리 선 ~ 판 끝
OH = M                              # 가로선이 세로선 밖으로 나가는 길이 = 판 끝까지
k = 1.3                             # 글자 배율(시안 → 판)
kc = 1.14                           # 원 배율
BG = (84, 66, 136)                  # #544288
PEACH = (251, 206, 205)             # 원·선 색(시안 진한 화소 가운데값)

src = Image.open(SRC).convert("RGB")
assert src.size == (2000, 1680), src.size

# 시안 기준 자리
sLX, sRX, sTY, sBY = 405.5, 1430, 88, 1598            # 세로선 x, 윗선·아랫선 y
LX, RX, TY, BY = M, W - M, M, H - M                   # 판에서

page = Image.new("RGB", (W, H), BG)
P = 4

def paste(box, x, y):
    """시안 box를 k배로 줄여/늘려 왼쪽 위가 (x, y)가 되게 붙임(여백 P 포함)."""
    x0, y0, x1, y1 = box
    c = src.crop((x0 - P, y0 - P, x1 + P, y1 + P))
    c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    page.paste(c, (round(x - P * k), round(y - P * k)))
    return (x, y, x + (x1 - x0) * k, y + (y1 - y0) * k)

R = {}
for nm, b in [("logo", (486, 167, 673, 218)), ("title", (486, 288, 863, 376)), ("sub", (486, 449, 766, 500))]:
    R[nm] = paste(b, LX + (b[0] - sLX) * k, TY + (b[1] - sTY) * k)
bx = (1292, 96, 1418, 241)
R["box"] = paste(bx, RX + 1 - (bx[2] - bx[0]) * k, TY + 4)
n27 = (1214, 1496, 1383, 1550)
R["2027"] = paste(n27, RX + (n27[0] - sRX) * k, BY + (n27[1] - sBY) * k)
vt = (399, 1291, 418, 1570)
R["vt"] = paste(vt, LX + (vt[0] - sLX) * k, BY + (vt[1] - sBY) * k)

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
lw = 2.0 * k * K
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
print(OUT, page.size, "테두리 선 판 끝에서 %.1fpx(%.1fmm)" % (M, M / MM), "세로선 x %.1f·%.1f 가로선 y %.1f·%.1f" % (LX, RX, TY, BY))
for nm, v in R.items():
    print(" ", nm, [round(t) for t in v])
print("  원", round(XC(586)), round(c_top), round(XC(1251)), round(YC(1351)))
