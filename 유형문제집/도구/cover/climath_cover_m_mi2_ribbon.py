# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ '빛 리본'(그라2파랑고운선) 책등·뒤표지: python climath_cover_m_mi2_ribbon.py <표지> [확정]
띠 색 = 앞표지 왼쪽 끝 세로 색(리본 선이 지나는 y 1085~1500은 위아래 색으로 이음). 흰 글씨는 지금 책등에서 띠 색을 빼고 떼어 얹음. 확정이면 정식 세 장, 아니면 시안."""
import os, sys
import numpy as np
from PIL import Image
D = sys.argv[1]; fin = "확정" in sys.argv; Y0, Y1 = 264, 1666; K = "그라2파랑고운선"
rd = lambda n: np.asarray(Image.open(os.path.join(D, n + ".png")).convert("RGB")).astype(float)
def sv(a, n): Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(os.path.join(D, f"CLIMATH_m_미적분2_{n}.png" if fin else f"시안/CLIMATH_m_미적분2_{n}_시안{K}.png"))
f = rd(f"시안/CLIMATH_m_미적분2_앞표지_시안{K}"); y = np.arange(Y0, Y1); e = np.median(f[Y0:Y1, :8], 1); ok = (y < 1085) | (y > 1500); st = np.stack([np.polyval(np.polyfit(y[ok] - 965., e[ok, i], 3), y - 965.) for i in range(3)], -1)[:, None]
print("띠 색 맞춤 차이 최대 %.1f" % np.abs(st[ok, 0] - e[ok]).max(), st[0, 0].round(), st[-1, 0].round())
for n, x1 in (("책등", 1414), ("뒤표지", 1474)):
    src = f"시안/이전_CLIMATH_m_미적분2_{n}_두원"; o = rd(src if os.path.exists(os.path.join(D, src + ".png")) else f"CLIMATH_m_미적분2_{n}"); p = o[Y0:Y1, 1178:x1]; bg = np.median(p, 1)[:, None]; wh = np.array((252.,) * 3)
    al = np.clip(((p - bg) * (wh - bg)).sum(2) / ((wh - bg) ** 2).sum(2), 0, 1); al[al < .05] = 0; al = al[..., None]
    o[Y0:Y1, 1178:x1] = (st + np.random.default_rng(1).uniform(-.5, .5, p.shape)) * (1 - al) + wh * al; sv(o, n)
if fin: sv(f, "앞표지")
