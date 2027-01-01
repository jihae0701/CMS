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
mm = black_alpha(rd("시안/이전_CLIMATH_m_대수_앞표지.png"), [(825, 1100, 1010, 1285)]); mm[R > 92] = 0   # ⓜ 모양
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
    elif k in ("디자인1", "디자인2", "디자인3", "그라1", "그라2", "그라3", "그라2이동", "그라2뺌", "그라2파랑", "그라2파랑만", "그라2파랑고운선", "그라2파랑리본반전"):      # 2027-01-01 '꼭 수학과 연관없는 곡선이어도 돼 디자인적으로 예쁘게'
        g = (112, 100, 190); b = np.ones((h, W, 3)) * g; mix = lambda c, t: np.array([np.interp(t, np.linspace(0, 1, len(c)), [q[i] for q in c]) for i in range(3)])
        PAL = [(255, 158, 176), (250, 190, 196), (176, 168, 240), (118, 206, 236)]
        gr = k.startswith("그라")                     # 2027-01-01 '두 원을 가운데로 조금씩 이동하고 배경색 보라 그라데이션'
        if gr:                                          # (색 셋, 방향 벡터)
            cs, v = {"그라1": ([(84, 70, 168), (116, 100, 196), (164, 142, 226)], (.55, -.84)), "그라2": ([(92, 82, 184), (134, 104, 200), (196, 128, 204)], (.75, -.66)),
                     "그라3": ([(150, 110, 204), (112, 100, 196), (86, 112, 206)], (.5, .87))}[k[:3]]
            z = xx[:h] * v[0] + yy[:h] * v[1]; z = (z - z.min()) / (z.max() - z.min()); b = np.stack([np.interp(z, (0, .5, 1), [c[i] for c in cs]) for i in range(3)], -1)
            b = b + np.random.default_rng(1).uniform(-.5, .5, b.shape)   # 띠 지는 것 막기
        if k == "디자인1" or gr:                                # 가는 선 46줄이 비틀리며 흐르는 물결
            if k not in ("그라2뺌", "그라2파랑만"): b = disc(b, *((915, 790) if k in ("그라2이동", "그라2파랑", "그라2파랑고운선", "그라2파랑리본반전") else (1010, 625) if gr else (1120, 560)), 240, (255, 140, 168), (122, 104, 192), 110, .85, 0)
            b = disc(b, *((500, 1100, 280) if k.startswith("그라2파랑") else (450, 1105, 250) if gr else (330, 1180, 250)), (92, 190, 222), (112, 110, 200), -60, .85, 0)
            X = np.linspace(-20, W + 20, 260); N = 46
            for i in range(N):
                t = i / (N - 1); u = (X + 20) / (W + 40)
                y = 1150 - 560 * u + 210 * np.sin(2 * np.pi * (u * 1.05 + .12)) + (t - .5) * 430 * np.cos(2 * np.pi * (u * .78 + .04)) + 46 * np.sin(2 * np.pi * (u * 1.6 + t * .55))
                if k in ("그라2파랑고운선", "그라2파랑리본반전"):                # 같은 선을 수식 거리로 그림: 촘촘한 곳에 계단 무늬가 생기지 않음(굵기 1.67px 그대로)
                    f = lambda x: (lambda u: 1150 - 560 * u + 210 * np.sin(2 * np.pi * (u * 1.05 + .12)) + (t - .5) * 430 * np.cos(2 * np.pi * (u * .78 + .04)) + 46 * np.sin(2 * np.pi * (u * 1.6 + t * .55)))((x + 20) / (W + 40))
                    x_ = np.arange(W) + .5; x_ = W - x_ if k == "그라2파랑리본반전" else x_; sl = (f(x_ + .5) - f(x_ - .5)); dd = np.abs(np.arange(h)[:, None] + .5 + BY0 - f(x_)[None]) / np.hypot(1, sl)[None]; b = over(b, np.clip(1.667 / 2 + .5 - dd, 0, 1) * .92, mix(PAL, t)); continue
                m = Image.new("L", (W * 3, h * 3), 0); ImageDraw.Draw(m).line([(p * 3, (q - BY0) * 3) for p, q in zip(X, y)], fill=255, width=5, joint="curve")
                b = over(b, np.asarray(m.resize((W, h), Image.BOX)).astype(float) / 255 * .92, mix(PAL, t))
        elif k == "디자인2":                              # 겹쳐 흐르는 색 면(아래로 갈수록 앞, 옅은 그림자)
            LAY = [(540, 150, 1.0, .05, (132, 118, 208), (150, 128, 214)), (760, 170, .95, .30, (196, 132, 206), (136, 134, 222)), (960, 150, .9, .52, (255, 150, 176), (176, 140, 220)),
                   (1130, 140, .95, .78, (255, 196, 178), (150, 168, 238)), (1310, 110, 1.05, 1.02, (122, 150, 232), (110, 208, 232))]
            X = np.linspace(-10, W + 10, 400); u = X / W
            for y0, A, fr, ph, c0, c1 in LAY:
                y = y0 - 230 * (u - .5) + A * np.sin(2 * np.pi * (u * fr + ph)) + A * .25 * np.sin(2 * np.pi * (u * 2.1 * fr + ph * 2))
                m = shape(lambda d, p: d.polygon([p(q, r) for q, r in zip(X, y)] + [p(W + 10, 1700), p(-10, 1700)], fill=255))
                sh = cv2.GaussianBlur(np.roll(m, -10, 0).astype(np.float32), (0, 0), 20); b = over(b, sh * .20, (60, 44, 130))
                t = np.clip((xx[:h] / W * .75 + (yy[:h] + BY0 - y0) / 900 * .25), 0, 1)[..., None]; col = np.array(c0, float) * (1 - t) + np.array(c1, float) * t
                b = b * (1 - m[..., None]) + col * m[..., None]; b = path(b, list(zip(X, y)), 1.2, .55)
        else:                                            # 굵은 리본 한 줄이 고리를 만들며 지나감
            from scipy.interpolate import CubicSpline
            P = np.array([(-160, 1240), (120, 1290), (330, 1050), (250, 700), (420, 430), (760, 400), (1090, 560), (1240, 860), (1120, 1180), (900, 1250), (850, 1020), (1060, 760), (1330, 560), (1640, 420)], float)
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T) ** .6)]; tt = np.linspace(0, d[-1], 1500); c = CubicSpline(d, P)(tt); c[:, 1] -= BY0; Z = 2; w = 128
            C2 = [(92, 196, 226), (120, 140, 232), (196, 130, 214), (255, 146, 172), (255, 190, 166), (255, 150, 176), (150, 136, 226), (104, 200, 230)]
            base = Image.fromarray(b.astype(np.uint8)).resize((W * Z, h * Z)); K = 30; n = len(c)
            for j in range(0, n, K):                     # 겹치는 곳에 옅은 그림자가 지도록 토막마다 얹음
                seg = c[max(0, j - 1):j + K + 1] * Z; full = Image.new("L", base.size, 0); ds = ImageDraw.Draw(full); ds.line([tuple(q) for q in seg], fill=255, width=w * Z, joint="curve")
                for q in seg[::6]: ds.ellipse([q[0] - w * Z / 2, q[1] - w * Z / 2, q[0] + w * Z / 2, q[1] + w * Z / 2], fill=255)
                if 900 < j < 1260:
                    a = cv2.GaussianBlur(np.asarray(full).astype(np.float32) / 255, (0, 0), 26) * .16; near = Image.new("L", base.size, 0); dn = ImageDraw.Draw(near)
                    for q in c[max(0, j - 240):j + 1:4] * Z: dn.ellipse([q[0] - w * Z / 2, q[1] - w * Z / 2, q[0] + w * Z / 2, q[1] + w * Z / 2], fill=255)
                    a = a * (1 - np.asarray(near) / 255.0); arr = np.asarray(base).astype(np.float32); base = Image.fromarray((arr * (1 - a[..., None]) + np.array((56, 40, 120), np.float32) * a[..., None]).astype(np.uint8))
                dr = ImageDraw.Draw(base)
                for i in range(max(1, j), min(n, j + K)):
                    col = tuple(int(v) for v in mix(C2, i / n)); q = c[i] * Z; dr.ellipse([q[0] - w * Z / 2, q[1] - w * Z / 2, q[0] + w * Z / 2, q[1] + w * Z / 2], fill=col)
            b = np.asarray(base.resize((W, h), Image.LANCZOS)).astype(float)
            b = ring(b, 250, 430); b = ring(b, 1330, 1290)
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
