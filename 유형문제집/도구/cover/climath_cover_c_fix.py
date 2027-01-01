# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ(파랑 오각형)·대수(동그라미) 정식 표지 세 장 (2027-01-01): python climath_cover_c_fix.py <표지 폴더>
- 책등·뒤표지 색 띠(y 264~1665, 책등 x 1178~1413, 뒤 x 1178~1473)는 앞표지 띠 왼쪽 끝 세로 색 그대로 → 이음매에서 색이 이어짐.
- 미적분Ⅱ 책등 글씨: 미적분Ⅰ 책등의 'Ⅰ'을 둘 이어 'Ⅱ', ⓒ는 그만큼 아래로. 대수 책등 글씨는 그대로.
"""
import os, shutil
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "climath_cover_mi1_square.py"), encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- 앞표지")[0])
STEP = 10
def pieces(book, front, spine, back, two):
    a = rd(front)
    if not two:      # 받은 그림의 번진 띠 가장자리(위아래 몇 줄)를 또렷하게
        a[250:BY0] = 254.0; a[BY1:1680] = 254.0; a[BY0:BY0 + 5] = a[BY0 + 5]; a[BY1 - 5:BY1] = a[BY1 - 6]
    sv(a, f"CLIMATH_c_{book}_앞표지.png")
    st = np.median(a[BY0:BY1, 0:12], axis=1)
    if not two:      # 그림에서 온 색이라 세로로 살짝 고름(줄 자국 없게)
        t = np.arange(len(st)); st = np.stack([np.polyval(np.polyfit(t / len(t), st[:, c], 5), t / len(t)) for c in range(3)], 1)
    sp = rd(spine); al = black_alpha(sp, [(1300, 480, 1414, 780)], thr=60, wide=150)
    if two:
        I = al[634:658].copy(); C = al[660:712].copy(); al[634:740] = 0
        al[634:658] = I; al[634 + STEP:658 + STEP] = np.maximum(al[634 + STEP:658 + STEP], I); al[660 + STEP:712 + STEP] = np.maximum(al[660 + STEP:712 + STEP], C)
    sp[250:BY0, 1170:] = 255.0; sp[BY1:1680, 1170:] = 255.0; sp[BY0:BY1, 1170:1178] = 255.0; sp[BY0:BY1, 1178:1414] = st[:, None]
    sv(sp * (1 - al[..., None]) + BLACK * al[..., None], f"CLIMATH_c_{book}_책등.png")
    bk = rd(back); bk[250:BY0, 1170:] = 255.0; bk[BY1:1680, 1170:] = 255.0; bk[BY0:BY1, 1170:1178] = 255.0; bk[BY0:BY1, 1178:1474] = st[:, None]
    sv(bk, f"CLIMATH_c_{book}_뒤표지.png")
pieces("미적분2", "시안/CLIMATH_c_미적분2_앞표지_시안2.png", "시안/이전_CLIMATH_c_미적분1_책등.png", "시안/이전_CLIMATH_c_미적분1_뒤표지.png", True)
pieces("대수", "시안/바꿈_CLIMATH_c_대수_앞표지.png", "시안/바꿈_CLIMATH_c_대수_책등.png", "시안/바꿈_CLIMATH_c_대수_뒤표지.png", False)
