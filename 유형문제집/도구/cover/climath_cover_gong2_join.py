# -*- coding: utf-8 -*-
"""(m) 공통수학2 앞표지: 오른쪽은 처음 시안(새띠나) 그림 그대로, 왼쪽은 새 띠를 이어 붙임. python climath_cover_gong2_join.py <표지 폴더> → 시안띠4(왼쪽 유리 방식), 시안띠5(왼쪽도 같은 그림 방식), 시안띠6(띠5에서 오른쪽 맨 아래 면을 민트로), 시안띠7(띠6에서 색이 접히는 곳을 지나 서서히 이어지게), 시안띠8(띠7에서 왼쪽 띠 위쪽에 보랏빛), 시안띠9(왼쪽 띠를 위에서 한 번 더 감고 보라를 줄임), 시안띠10·11(왼쪽 띠가 위에서 비스듬히 내려옴), 시안띠12(띠11에서 왼쪽 띠 굵기를 완만하게), 시안띠13(왼쪽 띠를 고르게 풀린 나선으로), 시안띠14(나선이 아래로 갈수록 같은 비율로 작아짐), 시안띠15(띠14에서 윗단을 조금 더, 맨 아래 단에 민트빛), 시안띠16(위쪽을 더 두껍게), 시안띠17(띠15의 길·간격 그대로, 위쪽 굵기만 두껍게), 시안띠18(띠17에서 중간 아래를 더 얇고 촘촘하게)
두 그림의 바탕은 x 540~720에서 같으므로 그 사이에서 바꿈. 위쪽 가장자리 몇 줄은 RIB_Y0=256 RIB_SUF=위 로 그린 새띠나위에서 가져와 책등과 높이를 맞춤."""
import sys, os
import numpy as np
from PIL import Image
od = sys.argv[1]; p = lambda n: os.path.join(od, "시안/CLIMATH_공통수학2_앞표지_시안%s.png" % n); L = lambda n: np.asarray(Image.open(p(n)).convert("RGB")).astype(float)
na, s3, da = L("새띠나"), L("띠3"), L("새띠다"); up = L("새띠나위"); gr, gu = L("새띠라"), L("새띠라위"); w = np.clip((np.arange(1474) - 580) / 100, 0, 1)[None, :, None]
cov = np.clip((np.arange(250, 268) - 260.5), 0, 1)                  # 책등 띠 시작(y 261)과 같은 높이
for n, le, ri, up in (("띠4", s3, na, up), ("띠5", da, na, up), ("띠6", da, da, up), ("띠7", gr, gr, gu), ("띠8", L("새띠마"), gr, gu), ("띠9", L("새띠바"), gr, gu), ("띠10", L("새띠사"), gr, gu), ("띠11", L("새띠아"), gr, gu), ("띠12", L("새띠자"), gr, gu), ("띠13", L("새띠차"), gr, gu), ("띠14", L("새띠카"), gr, gu), ("띠15", L("새띠타"), gr, gu), ("띠16", L("새띠파"), gr, gu), ("띠17", L("새띠하"), gr, gu), ("띠18", L("새띠거"), gr, gu)):
    o = le * (1 - w) + ri * w; o[250:268] = 254 * (1 - cov[:, None, None]) + up[250:268] * cov[:, None, None]
    Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(p(n))
