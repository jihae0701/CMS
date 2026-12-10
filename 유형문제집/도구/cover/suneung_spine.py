# -*- coding: utf-8 -*-
"""수능특작 책등(세네카): CLIMATH(m) 공통수학1·대수 책등과 같은 자리에 로고·제목을 놓는다.

python3 suneung_spine.py <시안> <출력 png> [책등 폭 mm, 기본 14]

- 판 높이 2000px = 285mm(앞표지와 같은 배율, 1474px = 210mm). 책등 폭 기본 14mm(98.5px) — CLIMATH(m) 책등 그림에서
  글자 가운데 줄(x 1364.75)이 그림 오른쪽 끝(1414)에서 49.25px → 책등 폭 98.5px로 본 값. 쪽수가 정해지면 셋째 인수로 바꿈.
- 바탕 #544288(앞표지와 같음). 글자는 모두 시계 방향 90°(위에서 아래로 읽음), 책등 가운데.
- 자리(CLIMATH(m) 책등에서 잰 값, y는 위 끝에서):
  · CLIMATH 로고: y 90~216(길이 126px) — 시안의 흰 CLIMATH 로고.
  · 제목: y 530부터(공통수학1 540, 대수 526) — '수능특작'(시안 연분홍 글자, 잉크 폭 30px = '공통수학1'과 같음),
    24px 띄우고 과목명 '확률과 통계'(시안 흰 글자, 잉크 폭 24px). (m의 'ⓜ' 자리에 과목명)
  · cms 로고: y 1782~1852(길이 70px), 선 색 #FBCECD.
"""
import os, sys
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
SW_MM = float(sys.argv[3]) if len(sys.argv) > 3 else 14.0
MM = 1474 / 210.0
SW, H = round(SW_MM * MM), 2000
BG = (84, 66, 136)
PEACH = (251, 206, 205)
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "..", "..", "표지", "원본", "cms_master_charcoal.png")

src = Image.open(SRC).convert("RGB")
page = Image.new("RGB", (SW, H), BG)
cx = SW / 2

def place(box, y0, length=None, thick=None):
    """시안 box(바탕 한 색)를 시계 방향으로 돌려 책등 가운데, 위 끝 y0에. length(세로 길이) 또는 thick(가로 폭)으로 크기."""
    x0, y0s, x1, y1 = box
    c = src.crop(box).rotate(-90, expand=True)          # 폭 = 원래 높이, 높이 = 원래 폭
    sc = length / c.height if length else thick / c.width
    c = c.resize((round(c.width * sc), round(c.height * sc)), Image.LANCZOS)
    page.paste(c, (round(cx - c.width / 2), round(y0)))
    return y0 + c.height

place((486, 167, 673, 218), 90, length=126)                  # CLIMATH 로고
y = place((486, 288, 863, 376), 530, thick=30)               # 수능특작
y = place((486, 449, 766, 500), y + 24, thick=24)            # 확률과 통계
print("제목 끝 y", round(y))

lg = Image.open(LOGO).convert("RGBA").split()[3]
lg = lg.crop(lg.getbbox()).rotate(-90, expand=True)
L = 70
lg = lg.resize((round(lg.width * L / lg.height), L), Image.LANCZOS)
page.paste(Image.new("RGB", lg.size, PEACH), (round(cx - lg.width / 2), 1782), lg)

page.save(OUT, dpi=(178.3, 178.3))
print(OUT, page.size, "책등 폭 %.1fmm" % SW_MM)
