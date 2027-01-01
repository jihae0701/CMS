# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 앞표지 시안 (2027-01-01): python climath_cover_m_mi2.py <표지 폴더> [1 2 3]
- 짜임은 M 미적분Ⅰ과 같음: 단색 띠(y 264~1665), 흰 테두리(4px) 검은 CLI MATH, 흰 ⓜ, 흰 제목(검은 테두리 2px)·둥근 끝 제목 줄, 그러데이션 원·가는 흰 선.
- 1 코랄: 원 둘과 원호(미적분Ⅰ을 뒤집은 짝) / 2 보라: 사인·코사인 곡선 / 3 청록: 구분구적법 막대와 곡선
"""
import os, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv; KINDS = argv[2:] or list("123")
sys.argv = [argv[0], argv[1], "0"]                 # 글자 떼기·'Ⅱ' 만들기만 가져옴
c2 = open(os.path.join(HERE, "climath_cover_c_mi2.py"), encoding="utf-8").read().replace("__file__", repr(os.path.join(HERE, "x")))
exec(c2.split("def mask(kind")[0])
WHITE = np.array((252.0, 252.0, 252.0)); CX, CY = 917, 1191                                   # ⓒ·ⓜ 가운데
yy, xx = np.mgrid[0:H, 0:W]; R = np.hypot(xx - CX, yy - CY)
L = alpha.copy(); L[1400:] = 0; L[R < 92] = 0                                              # CLI MATH만
word_a = alpha.copy(); word_a[:1400] = 0
mm = black_alpha(rd("CLIMATH_m_대수_앞표지.png"), [(825, 1100, 1010, 1285)]); mm[R > 92] = 0   # ⓜ 모양
def grow(a, r, s=4):
    big = cv2.resize(a.astype(np.float32), (W * s, H * s), interpolation=cv2.INTER_LINEAR)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r * s + 1,) * 2)
    return cv2.resize(cv2.dilate((big > 0.5).astype(np.uint8), k).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
LO, WO = grow(L, 4), grow(word_a, 2)
over = lambda im, a, c: im * (1 - a[..., None]) + np.asarray(c, float) * a[..., None]
Q = 4
def shape(fn):
    m = Image.new("L", (W * Q, h * Q), 0); fn(ImageDraw.Draw(m), lambda x, y: (x * Q, (y - BY0) * Q)); return np.asarray(m.resize((W, h), Image.LANCZOS)).astype(float) / 255
def disc(im, x, y, r, c0, c1, ang, a0=1.0, a1=1.0):
    m = shape(lambda d, p: d.ellipse([p(x - r, y - r), p(x + r, y + r)], fill=255)); v = (np.cos(np.radians(ang)), np.sin(np.radians(ang)))
    t = np.clip((((xx[:h] - x) * v[0] + (yy[:h] + BY0 - y) * v[1]) / r + 1) / 2, 0, 1)[..., None]
    return im * (1 - m[..., None] * (a0 * (1 - t) + a1 * t)) + (np.array(c0, float) * (1 - t) + np.array(c1, float) * t) * (m[..., None] * (a0 * (1 - t) + a1 * t))
def path(im, pts, w=1.5, a=1.0): return over(im, shape(lambda d, p: d.line([p(*q) for q in pts], fill=255, width=round(w * Q), joint="curve")) * a, (250, 253, 255))
def arc(im, x, y, r, a0, a1, w=1.4): return path(im, [(x + r * np.cos(np.radians(a)), y + r * np.sin(np.radians(a))) for a in np.linspace(a0, a1, 400)], w)
def ring(im, x, y, r=16): return path(im, [(x + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 90)], 2.2)
def title_lines(im):
    for cy in (1441.65, 1577.65):
        for t, c in ((1.45, (45, 38, 45)), (0, (255, 255, 255))):
            X0, Y0, w0, h0 = 445, int(cy) - 10, 590, 20; m = Image.new("L", (w0 * 8, h0 * 8), 0)
            ImageDraw.Draw(m).rounded_rectangle(((455.3 - t - X0) * 8, (cy - 2.1 - t - Y0) * 8, (1020.3 + t - X0) * 8 - 1, (cy + 2.1 + t - Y0) * 8 - 1), radius=(4.2 + 2 * t) * 4, fill=255)
            a = np.asarray(m.resize((w0, h0), Image.LANCZOS)).astype(float) / 255; im[Y0:Y0 + h0, X0:X0 + w0] = over(im[Y0:Y0 + h0, X0:X0 + w0], a, c)
def art(k):
    if k == "1":
        g = (236, 116, 108); b = np.ones((h, W, 3)) * g
        b = disc(b, 800, 700, 292, (255, 206, 104), (246, 132, 104), 60); b = disc(b, 655, 1120, 178, (238, 92, 132), (196, 92, 178), 75, .9, 1)
        b = arc(b, 455, 560, 232, 62, 262); b = arc(b, 985, 1235, 300, -78, 92); b = ring(b, 330, 420); b = ring(b, 1090, 1215)
    elif k == "2":
        g = (112, 100, 190); b = np.ones((h, W, 3)) * g
        b = disc(b, 610, 650, 200, (255, 140, 168), (122, 104, 192), 60, 1, .2); b = disc(b, 830, 1060, 290, (106, 128, 220), (92, 190, 222), 55)
        X = np.linspace(-5, W + 5, 900); w = 2 * np.pi / 980
        for ph, a in ((0, 1), (np.pi / 2, .8)): b = path(b, [(x, 860 - 330 * np.sin((x - 60) * w + ph)) for x in X], 1.5, a)
        for n in range(4):                                # sin = cos 인 점
            x = 60 + (np.pi / 4 + n * np.pi) / w
            if 0 < x < W: b = ring(b, x, 860 - 330 * np.sin((x - 60) * w))
    elif k in ("보라1", "보라2", "보라3"):      # 2027-01-01 '보라색, 사인 곡선 말고 다른 곡선으로'
        g = (112, 100, 190); b = np.ones((h, W, 3)) * g; pink = ((255, 140, 168), (122, 104, 192)); blue = ((106, 128, 220), (92, 190, 222))
        if k == "보라1":                                # y = e^x, y = ln x, y = x
            ox, oy, u = 690, 905, 232; P = lambda x, y: (ox + u * x, oy - u * y)
            b = disc(b, 905, 620, 205, *pink, 60, 1, .2); b = disc(b, 590, 1060, 285, *blue, 55)
            for n in np.arange(-3.1, 3.3, .075):       # y = x 점선(제목 위까지)
                if n > -1.95: b = path(b, [P(n, n), P(n + .04, n + .04)], 1.3, .75)
            b = path(b, [P(x, np.exp(x)) for x in np.linspace(-3.1, 1.06, 500)], 2); b = path(b, [P(np.exp(y), y) for y in np.linspace(-2.02, 1.3, 500)], 2)
            for x in (-1.75, .9): b = ring(b, *P(x, np.exp(x))); b = ring(b, *P(np.exp(x), x))
        elif k == "보라2":                              # 등각나선 r = a e^(bθ)
            b = disc(b, 560, 640, 205, *pink, 60, 1, .2); b = disc(b, 850, 1040, 285, *blue, 55)
            q = np.log(1.9) / (2 * np.pi); c = (775, 850); r = lambda t: 292 * np.exp(q * (t - np.pi / 2)); P = lambda t: (c[0] + r(t) * np.cos(t), c[1] + r(t) * np.sin(t))
            b = path(b, [P(t) for t in np.linspace(-6 * np.pi, 3.62 * np.pi, 3000)], 2)
            for t in (np.pi * 1.87, np.pi * 2.22, np.pi * 2.86): b = ring(b, *P(t))
        else:                                            # 사이클로이드와 구르는 원
            R0 = 212; x0 = 737 - np.pi * R0; y0 = 1352; P = lambda t: (x0 + R0 * (t - np.sin(t)), y0 - R0 * (1 - np.cos(t)))
            for t, col, a1 in ((1.45, pink, .2), (4.35, blue, 1)):
                b = disc(b, x0 + R0 * t, y0 - R0, R0, *col, 60, 1, a1); b = path(b, [(x0 + R0 * t + R0 * np.cos(z), y0 - R0 + R0 * np.sin(z)) for z in np.linspace(0, 2 * np.pi, 400)], 1.3, .8)
                b = path(b, [(x0 + R0 * t, y0 - R0), P(t)], 1.3, .8); b = ring(b, *P(t), 11)
            b = path(b, [P(t) for t in np.linspace(-1.9, 2 * np.pi + 1.9, 1500)], 2.2); b = path(b, [(-5, y0), (W + 5, y0)], 1.5)
    else:
        g = (40, 150, 140); b = np.ones((h, W, 3)) * g
        fx = lambda x: 1060 - 400 * np.sin((x - 130) / 1214 * np.pi) - 250 * ((x - 130) / 1214) ** 2
        n = 11; dx = 1214 / n
        for i in range(n):
            x0 = 130 + i * dx; y0 = fx(x0 + dx / 2); m = shape(lambda d, p: d.rectangle([*p(x0 + 4, y0), *p(x0 + dx - 4, 1345)], fill=255))
            t = np.clip((yy[:h] + BY0 - y0) / (1345 - y0), 0, 1); f = i / (n - 1); top = np.array((250, 226, 120)) * (1 - f) + np.array((126, 226, 196)) * f
            b = over(b, m * (1 - t) ** 1.15 * .95, top)
        X = np.linspace(70, 1400, 800); b = path(b, [(x, fx(x)) for x in X], 1.8); b = path(b, [(60, 1345), (1414, 1345)], 1.5)
        b = ring(b, 130 + 1214 * .0, fx(130)); b = ring(b, 130 + 1214, fx(1344))
    return b
for k in KINDS:
    im = np.ones((H, W, 3)) * 254.0; im[:250] = cur[:250]; im[1680:] = cur[1680:]; im[BY0:BY1] = art(k)
    im = over(im, LO, (255, 255, 255)); im = over(im, L, (4, 5, 6)); im = over(im, mm, WHITE)
    im = over(im, WO, BLACK); im = over(im, word_a, WHITE); title_lines(im)
    sv(im, f"시안/CLIMATH_m_미적분2_앞표지_시안{k}.png")
