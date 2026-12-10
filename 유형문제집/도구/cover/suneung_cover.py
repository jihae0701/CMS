# -*- coding: utf-8 -*-
"""수능특작 앞표지: 사용자 시안(2000×1680, 가로로 넓음)을 책 판형 210×285mm(1474×2000, CLIMATH 앞표지와 같은 크기)로 다시 놓는다.

python3 suneung_cover.py <시안> <출력 png>

- 글자·로고(CLIMATH, 수능특작, 과목명, 평촌 CMS 고등부 상자, 세로 C L I M A T H, 2027)는 시안 화소를 오려 0.9배로 옮김
  (바탕이 한 가지 색이라 네모로 오려 붙여도 이음매가 없음).
- 선 4개와 원 5개는 시안에서 잰 자리·굵기·색으로 다시 그림(4배로 그려 줄임).
- 세로 배치: 위 무리(윗선·로고·제목·과목·상자)는 위에서부터 0.9배, 아래 무리(아랫선·2027·세로 글자)는 아래에서부터 0.9배,
  원 무리는 그 사이에 시안의 위아래 틈 비율(188:145) 그대로. 왼쪽 세로선은 세로 글자 위 43px까지, 오른쪽 세로선은 원 위 + 55px부터 아래 끝까지 늘림.
- 가로: x = 737 + (X − 1000)×0.9 (시안 가운데를 판 가운데에).
"""
import sys
from PIL import Image, ImageDraw

SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 1474, 2000
s = 0.9
BG = (84, 66, 136)          # #544288
PEACH = (251, 206, 205)     # 원·선 색(시안 진한 화소 가운데값)
SH = 1680                   # 시안 높이

src = Image.open(SRC).convert("RGB")
assert src.size == (2000, 1680), src.size

X = lambda x: 737 + (x - 1000) * s
YT = lambda y: y * s                       # 위 무리
YB = lambda y: H - (SH - y) * s            # 아래 무리
sub_bot, n27_top = YT(500), YB(1496)
c_top0, c_bot0 = 688, 1351
gap = (n27_top - sub_bot) - (c_bot0 - c_top0) * s
c_top = sub_bot + gap * 188 / (188 + 145)
YC = lambda y: c_top + (y - c_top0) * s    # 원 무리

page = Image.new("RGB", (W, H), BG)

# --- 시안에서 오려 옮기는 것 (x0, y0, x1, y1, 무리)
P = 4
crops = [
    ((486, 167, 673, 218), YT),     # CLIMATH 로고
    ((486, 288, 863, 376), YT),     # 수능특작
    ((486, 449, 766, 500), YT),     # 확률과 통계
    ((1292, 96, 1418, 241), YT),    # 평촌 CMS 고등부 상자
    ((399, 1291, 418, 1570), YB),   # 세로 C L I M A T H
    ((1214, 1496, 1383, 1550), YB), # 2027
]
for (x0, y0, x1, y1), Y in crops:
    c = src.crop((x0 - P, y0 - P, x1 + P, y1 + P))
    nw, nh = round(c.width * s), round(c.height * s)
    c = c.resize((nw, nh), Image.LANCZOS)
    page.paste(c, (round(X(x0 - P)), round(Y(y0 - P))))

# --- 선·원 (4배로 그려 줄임)
K = 4
m = Image.new("L", (W * K, H * K), 0)
d = ImageDraw.Draw(m)
lw = 2.0 * s * K
def hline(x0, x1, y):
    d.rectangle([X(x0) * K, y * K - lw / 2, X(x1) * K, y * K + lw / 2], fill=255)
def vline(x, y0, y1):
    d.rectangle([X(x) * K - lw / 2, y0 * K, X(x) * K + lw / 2, y1 * K], fill=255)
hline(299, 882, YT(88))                     # 윗선
vline(405.5, 0, YB(1291) - 48 * s)          # 왼쪽 세로선(세로 글자 위까지)
vline(1430, YC(749), H)                     # 오른쪽 세로선(원 위에서 아래 끝까지)
hline(969, 1552, YB(1598))                  # 아랫선
r, step, cw = 195.3, 68.6, 4.0 * s * K      # 원 반지름·간격(시안), 원 선 굵기
for k in range(5):
    cx, cy = X(586 + r + k * step), YC(688 + r + k * step)
    R = r * s
    d.ellipse([(cx - R) * K - cw / 2, (cy - R) * K - cw / 2, (cx + R) * K + cw / 2, (cy + R) * K + cw / 2], outline=255, width=round(cw))
m = m.resize((W, H), Image.LANCZOS)
page.paste(Image.new("RGB", (W, H), PEACH), (0, 0), m)

page.save(OUT, dpi=(178.3, 178.3))
print(OUT, page.size, "원 위", round(c_top), "과목 아래", round(sub_bot), "2027 위", round(n27_top))
