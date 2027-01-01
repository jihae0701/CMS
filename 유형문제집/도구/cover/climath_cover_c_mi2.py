# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 앞표지 시안 (2027-01-01): python climath_cover_c_mi2.py <표지 폴더> [1 2 3]
- 짜임은 C 미적분Ⅰ(기울인 정사각형)·확률과 통계(삼각형)와 같음: 색 띠(y 264~1665)를 x 737에서 둘로 나눈 세로 그러데이션 + 큰 도형 하나(색 엇갈림).
- 글자(CLI MATH·ⓒ·'미적분')는 미적분Ⅰ 앞표지에서 떼어 그대로, 'Ⅰ'을 둘 이어 'Ⅱ'(세리프가 이어짐). 로고·제목 줄 그대로.
- C 시리즈: 대수 동그라미(노랑·분홍보라), 미적분Ⅰ 정사각형(연두·분홍주황), 확률과 통계 삼각형(보라·하늘) → 겹치지 않는 도형·책등 색으로.
- 1 기울인 육각형(분홍·파랑) / 2 기울인 오각형(파랑·레몬) / 3 엇갈린 반원 둘(청록·산호분홍) → 표지/시안/CLIMATH_c_미적분2_앞표지_시안{1,2,3}.png
"""
import os, re, sys
import numpy as np
from PIL import Image, ImageDraw
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "climath_cover_mi1_square.py"), encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- 앞표지")[0])     # black_alpha·vgrad·lines 그대로 씀
PLAN = {   # 왼쪽 위·아래, 오른쪽 위·아래, 도형 왼쪽·오른쪽 색
    "1": ((250, 190, 212), (246, 208, 214), (140, 176, 238), (176, 204, 246), (206, 220, 250), (253, 222, 232)),
    "2": ((104, 160, 238), (196, 236, 236), (255, 238, 146), (255, 208, 150), (255, 243, 200), (206, 226, 250)),
    "3": ((96, 190, 198), (156, 216, 220), (248, 168, 170), (252, 206, 196), (253, 222, 216), (204, 236, 238)),
}
cur = rd("시안/이전_CLIMATH_c_미적분1_앞표지.png"); H, W = cur.shape[:2]; h = BY1 - BY0
alpha = black_alpha(cur, [(450, 460, 1015, 1285), (560, 1465, 920, 1555)])
# 'Ⅰ' → 'Ⅱ'
T = alpha[1465:1555]; xs = np.where(T.max(0) > 0.5)[0]; g = [xs[0]] + [b for a, b in zip(xs, xs[1:]) if b - a > 12]; ix0, ix1, tx0 = int(g[-1]) - 2, int(xs[-1]) + 3, int(xs[0]) - 2
I = T[:, ix0:ix1].copy(); step = (ix1 - ix0) - 9
word = np.zeros((90, ix0 - tx0 + step + I.shape[1])); word[:, :ix0 - tx0] = T[:, tx0:ix0]
word[:, ix0 - tx0:ix0 - tx0 + I.shape[1]] = I; k = ix0 - tx0 + step; word[:, k:k + I.shape[1]] = np.maximum(word[:, k:k + I.shape[1]], I)
alpha[1465:1555, 540:940] = 0; nx = round((455.3 + 1020.3) / 2 - word.shape[1] / 2); alpha[1465:1555, nx:nx + word.shape[1]] = word


def mask(kind, S=4):
    m = Image.new("L", (W * S, h * S), 0); d = ImageDraw.Draw(m); p = lambda x, y: (x * S, (y - BY0) * S)
    if kind in "12":
        n, r, t, cy = (6, 545, 12, 872) if kind == "1" else (5, 575, -80, 870)
        d.polygon([p(737 + r * np.cos(np.radians(a * 360 / n + t)), cy + r * np.sin(np.radians(a * 360 / n + t))) for a in range(n)], fill=255)
    else:      # 왼쪽 반원은 위로, 오른쪽 반원은 아래로 어긋남
        d.pieslice([p(737 - 455, 790 - 455), p(737 + 455, 790 + 455)], 90, 270, fill=255)
        d.pieslice([p(737 - 455, 975 - 455), p(737 + 455, 975 + 455)], -90, 90, fill=255)
    return np.asarray(m.resize((W, h), Image.LANCZOS)).astype(float)[..., None] / 255.0


for kind in (sys.argv[2:] or list("123")):
    lt, lb, rt, rb, sl, sr = PLAN[kind]
    band = np.empty((h, W, 3)); band[:, :SPLIT] = vgrad(lt, lb, h)[:, None]; u = (np.linspace(0, 1, h) ** (1.7 if kind == '2' else 1))[:, None]; band[:, SPLIT:] = (np.array(rt, float) * (1 - u) + np.array(rb, float) * u)[:, None]     # 2번은 노랑이 더 아래까지
    q = np.empty((h, W, 3)); q[:, :SPLIT] = sl; q[:, SPLIT:] = sr; m = mask(kind); band = band * (1 - m) + q * m
    im = cur.copy(); im[250:BY0] = 254.0; im[BY1:1680] = 254.0; im[BY0:BY1] = band
    im = im * (1 - alpha[..., None]) + BLACK * alpha[..., None]; lines(im)
    sv(im, f"시안/CLIMATH_c_미적분2_앞표지_시안{kind}.png"); print(kind, "제목 x", nx, nx + word.shape[1])
