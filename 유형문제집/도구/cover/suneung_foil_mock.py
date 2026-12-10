# -*- coding: utf-8 -*-
"""수능특작 앞표지 — 홀로그램 박 예시 그림(실물 느낌을 보여 주는 참고용; 인쇄 파일 아님).

python3 suneung_foil_mock.py <인쇄 판 PDF> <박 판 PDF> <출력 PNG>

- 인쇄 판을 2배(2948×4000)로 그려 바탕 보라·연분홍을 화면 색으로 다시 칠하고, 박 판(K100) 자리에 홀로그램 무늬를 입힘.
- 홀로그램 무늬: 대각선으로 흐르는 옅은 무지개(색상 반복) + 잔물결 + 비스듬한 반사광 띠 + 박 가장자리의 얇은 밝음/그늘.
- 보는 각도를 바꾼 듯 무지개 위치를 옮긴 두 장을 나란히(왼쪽 = 정면, 오른쪽 = 조금 기울임), 아래에 박 부분 확대.
"""
import sys, colorsys
import numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageFilter

PR, FO, OUT = sys.argv[1:4]
MM = 72 / 25.4
Z = 2 * 1474 / (210 * MM)
clip = pymupdf.Rect(3 * MM, 3 * MM, 213 * MM, 288 * MM)

def render(path):
    pix = pymupdf.open(path)[0].get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=clip, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).astype(float)

base, foil = render(PR), render(FO)
H, W = base.shape[:2]
# 인쇄 판(CMYK를 mupdf가 바꾼 색) → 화면 색: 보라~연분홍 사이 몫으로 다시 칠함
pr, pk = base[60, 600], None
d = np.abs(base - pr).sum(2); pk = base.reshape(-1, 3)[d.argmax()]
t = np.clip(((base - pr) @ (pk - pr)) / ((pk - pr) @ (pk - pr)), 0, 1)[..., None]
BG, PE = np.array([84, 66, 136.]), np.array([251, 206, 205.])
img = BG + t * (PE - BG)
m = 1 - foil.mean(2) / 255                         # 박 몫 0~1

yy, xx = np.mgrid[0:H, 0:W].astype(float)
def holo(shift):
    u = (xx * 0.62 + yy * 0.78) / 1700 + shift
    u = u + 0.035 * np.sin(xx / 37 + yy / 53) + 0.02 * np.sin(yy / 11 - xx / 23)      # 잔물결
    hue = np.mod(u, 1.0)
    rgb = np.zeros((H, W, 3))
    # 옅은 무지개(채도 0.45, 밝기 0.97)
    h6 = hue * 6; i = np.floor(h6).astype(int) % 6; f = h6 - np.floor(h6)
    v, s = 0.97, 0.45
    p_, q_, t_ = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    tab = [(v, t_, p_), (q_, v, p_), (p_, v, t_), (p_, q_, v), (t_, p_, v), (v, p_, q_)]
    for k_, (r_, g_, b_) in enumerate(tab):
        sel = i == k_
        for c, val in enumerate((r_, g_, b_)):
            rgb[..., c] = np.where(sel, val if np.isscalar(val) else val, rgb[..., c])
    # 금속 느낌: 은색과 섞고 비스듬한 반사광 띠
    silver = 0.80 + 0.12 * np.sin((xx - yy) / 140 + shift * 9)
    rgb = 0.55 * rgb + 0.45 * silver[..., None]
    band = np.exp(-(((xx * 0.8 - yy * 0.6) / 1 - (700 + shift * 2600)) / 260) ** 2)
    rgb = rgb + 0.35 * band[..., None]
    return np.clip(rgb, 0, 1) * 255

def edge(mask):
    a = Image.fromarray((mask * 255).astype(np.uint8))
    hi = np.asarray(a.filter(ImageFilter.GaussianBlur(1.2))).astype(float) / 255
    sh = np.roll(np.roll(hi, 2, 0), 2, 1)
    return np.clip(hi - sh, -1, 1)          # 위·왼쪽 가장자리 +, 아래·오른쪽 −

ed = edge(m)
def compose(shift):
    h = holo(shift)
    out = img * (1 - m[..., None]) + h * m[..., None]
    out = out + (ed * 70)[..., None] * (m[..., None] > 0.05)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

a, b = compose(0.0), compose(0.33)
sw, sh_ = W // 3, H // 3
top = Image.new("RGB", (sw * 2 + 60, sh_ + 70), "white")
dr = ImageDraw.Draw(top)
top.paste(a.resize((sw, sh_), Image.LANCZOS), (20, 50)); top.paste(b.resize((sw, sh_), Image.LANCZOS), (sw + 40, 50))
# 확대: 로고·과목명, 원
z1 = a.crop((220, 330, 1700, 1330)).resize((740, 500), Image.LANCZOS)
z2 = b.crop((700, 1650, 2400, 3300)).resize((515, 500), Image.LANCZOS)
bot = Image.new("RGB", (top.width, 540), "white")
bot.paste(z1, (20, 20)); bot.paste(z2, (top.width - 20 - z2.width, 20))
sheet = Image.new("RGB", (top.width, top.height + bot.height), "white")
sheet.paste(top, (0, 0)); sheet.paste(bot, (0, top.height))
try:
    from PIL import ImageFont
    import glob
    fp = (glob.glob("/tmp/claude-0/s/*/scratchpad/fonts/package/dist/public/static/Pretendard-Medium.otf") or [None])[0]
    F = ImageFont.truetype(fp, 26) if fp else ImageFont.load_default()
    ImageDraw.Draw(sheet).text((20, 12), "홀로그램 박 예시 — 정면", font=F, fill=(40, 40, 40))
    ImageDraw.Draw(sheet).text((sw + 40, 12), "조금 기울여 볼 때(무지개 위치가 바뀜)", font=F, fill=(40, 40, 40))
except Exception:
    pass
sheet.save(OUT)
a.resize((1474, 2000), Image.LANCZOS).save(OUT.replace(".png", "_정면.png"))
print(OUT, sheet.size)
