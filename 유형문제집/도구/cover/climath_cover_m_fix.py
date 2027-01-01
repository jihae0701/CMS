# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅰ(민트 그러데이션)·미적분Ⅱ(파랑→남보라, 위아래 두 원) 정식 표지 세 장 (2027-01-01): python climath_cover_m_fix.py <표지 폴더>
- 책등·뒤표지 색 띠(y 264~1665, 책등 x 1178~1413, 뒤 x 1178~1473) = 앞표지 바탕 왼쪽 끝 세로 색(선 물결 없는 바탕 그러데이션) → 이음매에서 색이 이어짐.
- 책등 흰 글씨는 전 미적분Ⅰ 책등에서 떼어 그대로 얹음. 미적분Ⅱ는 'Ⅰ'을 둘 이어 'Ⅱ', ⓜ는 그만큼 아래로(C 미적분Ⅱ와 같은 10px).
"""
import os, sys
import numpy as np
from PIL import Image
D = sys.argv[1]; Y0, Y1, W = 264, 1666, 1474; STEP = 10
rd = lambda n: np.asarray(Image.open(os.path.join(D, n + ".png")).convert("RGB")).astype(float)
sv = lambda a, n: Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(os.path.join(D, n + ".png"))
y = np.arange(Y0, Y1, dtype=float); FLAT = np.array((83.0, 174.0, 205.0)); WHITE = np.array((252.0, 252.0, 252.0))
def strip1():
    d = np.hypot((W - 1) / 2, (y - Y0) / 1.25); z = 1 - d / np.hypot((W - 1) / 2, (Y1 - 1 - Y0) / 1.25); return z, [(48, 122, 200), FLAT, (126, 216, 194)]
def strip2():                                   # 시안 위아래5(2027-01-01 사용자 '5'): 위 밝은 파랑 → 아래 남보라. (색이 꺾이는 자리 0.42)
    return (y - Y0) / (Y1 - 1 - Y0), [(124, 152, 248), (96, 112, 230), (64, 50, 162)]
sp0, bk0 = rd("시안/이전_CLIMATH_m_미적분1_책등"), rd("시안/이전_CLIMATH_m_미적분1_뒤표지")
al = np.zeros(sp0.shape[:2]); r = sp0[480:780, 1300:1414]; d = WHITE - FLAT; al[480:780, 1300:1414] = np.clip(((r - FLAT) * d).sum(2) / (d * d).sum(), 0, 1); al[al < .05] = 0
ys = np.nonzero((al[480:780] > .5).any(1))[0] + 480; g = np.split(ys, np.nonzero(np.diff(ys) > 1)[0] + 1); I, M = (g[-2][0] - 3, g[-2][-1] + 4), (g[-1][0] - 3, g[-1][-1] + 4); print("Ⅰ", I, "ⓜ", M)
for book, src, (z, cs), two in (("미적분1", "시안/CLIMATH_m_미적분1_앞표지_시안파랑원더스밈왼쪽", strip1(), False), ("미적분2", "시안/CLIMATH_m_미적분2_앞표지_시안위아래5", strip2(), True)):
    if book not in (sys.argv[2:] or ["미적분1"]): continue      # 미적분2를 만들려면 인수로 미적분2
    st = np.stack([np.interp(z, (0, .42 if two else .5, 1), [c[i] for c in cs]) for i in range(3)], -1)[:, None]
    a = rd(src); a[250:Y0] = 254.0; a[Y1:1690] = 254.0; sv(a, f"CLIMATH_m_{book}_앞표지"); e = np.abs(np.median(a[Y0:Y1, :6], 1) - st[:, 0]).max(1); print(book, "앞표지 끝과 색 차: 가운데값 %.1f, 95%% %.1f" % (np.median(e), np.percentile(e, 95)))
    A = al.copy()
    if two:
        i, m = al[slice(*I)].copy(), al[slice(*M)].copy(); A[I[0]:M[1]] = 0; A[slice(*I)] = i
        A[I[0] + STEP:I[1] + STEP] = np.maximum(A[I[0] + STEP:I[1] + STEP], i); A[M[0] + STEP:M[1] + STEP] = np.maximum(A[M[0] + STEP:M[1] + STEP], m)
    for base, x1, n in ((sp0, 1414, "책등"), (bk0, W, "뒤표지")):
        o = base.copy(); o[250:1680, 1170:] = 255.0; o[Y0:Y1, 1178:x1] = st + np.random.default_rng(1).uniform(-.5, .5, (Y1 - Y0, x1 - 1178, 3))
        if n == "책등": o = o * (1 - A[..., None]) + WHITE * A[..., None]
        sv(o, f"CLIMATH_m_{book}_{n}")
