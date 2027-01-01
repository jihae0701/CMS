# -*- coding: utf-8 -*-
"""CLIMATH(m) 공통수학1·2·대수 앞표지 큰 CLI MATH에 미적분Ⅰ처럼 흰 테두리(4px)와 ⓜ 둘레 흰 호 (2027-01-01)
python climath_cover_m_outline.py <표지 폴더> → 시안/CLIMATH_m_<책>_앞표지_시안테두리{가,나}.png  (가: ⓜ 검정 그대로 / 나: ⓜ도 미적분Ⅰ처럼 흰색)
"""
import os, sys
import numpy as np, cv2
from PIL import Image
od = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], od, "0"]
src = open(os.path.join(HERE, "climath_cover_m_mi2.py"), encoding="utf-8").read().split("def art(k")[0].replace("__file__", repr(os.path.join(HERE, "x")))
G = {"__name__": "m2", "__file__": os.path.join(HERE, "x")}; exec(src, G); L, LO, MM = (G[k].astype(float) for k in ("L", "LO", "mm")); CX, CY = G["CX"], G["CY"]; H, W = L.shape
yy, xx = np.mgrid[0:H, 0:W]; rc = np.hypot(xx - CX, yy - CY); ang = np.degrees(np.arctan2(yy - CY, xx - CX)); cut = rc[(L > .9) & (rc < 130)].min()
RC = np.clip(cut + .5 - rc, 0, 1) * np.clip(rc - (cut - 4) + .5, 0, 1) * ((ang > 150) | (ang < -42)) * (xx < 989)
over = lambda im, a, c: im * (1 - a[..., None]) + c * a[..., None]; mv = lambda a, dx, dy: cv2.warpAffine(a.astype(np.float32), np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), flags=cv2.INTER_LINEAR).astype(float)
def best(dark, T, box):
    y0, y1, x0, x1 = box; r = []
    for dy in np.arange(-3, 3.01, .5):
        for dx in np.arange(-3, 3.01, .5): r.append((np.abs(mv(T, dx, dy)[y0:y1:2, x0:x1:2] - dark[y0:y1:2, x0:x1:2]).mean(), dx, dy))
    return min(r)
for book, fn in (("공통수학1", "CLIMATH_공통수학1_앞표지"), ("공통수학2", "CLIMATH_공통수학2_앞표지"), ("대수", "CLIMATH_m_대수_앞표지")):
    im = np.asarray(Image.open(os.path.join(od, "시안/이전_" + fn + ".png")).convert("RGB")).astype(float); assert im.shape[:2] == (H, W), im.shape
    dark = np.clip((110 - im.max(2)) / 80, 0, 1); e, dx, dy = best(dark, L, (470, 1280, 455, 1005)); e2, mx, my = best(dark, MM, (CY - 85, CY + 86, CX - 85, CX + 86)); print(book, "글자 어긋남 (%.1f, %.1f) 차 %.3f / ⓜ (%.1f, %.1f) 차 %.3f" % (dx, dy, e, mx, my, e2))
    l, lo, arc, m = mv(L, dx, dy), mv(LO, dx, dy), mv(RC, dx, dy), mv(MM, mx, my)
    core = (cv2.erode((l > .98).astype(np.uint8), np.ones((5, 5), np.uint8))).astype(np.float32); bl = lambda a: cv2.GaussianBlur(a.astype(np.float32), (0, 0), 12)
    col = np.stack([bl(im[..., c] * core) / np.maximum(bl(core), 1e-3) for c in range(3)], -1)        # 그 책 글자 색 그대로
    o = over(over(over(im, lo, 255.0), arc, 255.0), l, col)
    Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, f"시안/CLIMATH_m_{book}_앞표지_시안테두리가.png"))
    Image.fromarray(over(o, np.clip(cv2.dilate(m.astype(np.float32), np.ones((3, 3), np.uint8)), 0, 1).astype(float), 252.0).round().clip(0, 255).astype(np.uint8)).save(os.path.join(od, f"시안/CLIMATH_m_{book}_앞표지_시안테두리나.png"))
