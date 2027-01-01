# -*- coding: utf-8 -*-
"""M 워크북 책등의 '워크북' 상자 자리만 바꿈: climath_cover_m_alg_wb.py로 딴 폴더에 만든 책등에서 상자 둘레(x 1334~1395, y 640~900)만 정식에 옮김.
python climath_wb_box_gap.py <표지> <딴 폴더>   (사용자 '간격 3.2mm로 하기'. 앞 그림은 시안/이전_<이름>_워크북_책등_상자간격2.5mm.png)"""
import os, sys, shutil
import numpy as np
from PIL import Image
D, T = sys.argv[1:3]; A = lambda p: np.array(Image.open(p).convert("RGB"))
for n, t in [("CLIMATH_공통수학1_m_워크북", "CLIMATH_공통수학1_워크북")] + [("CLIMATH_m_%s_워크북" % k,) * 2 for k in ("대수", "미적분1", "미적분2", "확률과통계")]:
    p = os.path.join(D, n + "_책등.png"); o = os.path.join(D, "시안", "이전_%s_책등_상자간격2.5mm.png" % n)
    if not os.path.exists(o): shutil.copy(p, o)
    a = A(p); a[640:900, 1334:1396] = A(os.path.join(T, t + "_책등.png"))[640:900, 1334:1396]; Image.fromarray(a).save(p)
