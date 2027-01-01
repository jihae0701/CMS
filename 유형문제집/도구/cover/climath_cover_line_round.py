# -*- coding: utf-8 -*-
"""제목 위아래 두 선의 양끝을 둥글게((m) 미적분Ⅰ 표지와 같은 꼴). round_lines(a, bg, lines, ink): a 표지, bg 글자 없는 바탕, lines [(x0, x1, y0, y1)] 선 바깥 테두리(화소 경계)"""
import numpy as np
def round_lines(a, bg, lines, ink, sw=1.6, pad=7, N=8):
    o = a.copy()
    for x0, x1, y0, y1 in lines:
        R = (y1 - y0) / 2; yc = (y0 + y1) / 2
        for side, cx, xa, xb in ((-1, x0 + R, int(x0) - pad, int(np.ceil(x0 + R))), (1, x1 - R, int(x1 - R), int(x1) + pad)):
            ya, yb = int(y0) - pad, int(y1) + pad + 4; h, w = yb - ya, xb - xa
            Y, X = np.mgrid[0:h * N, 0:w * N]; Y = ya + (Y + .5) / N; X = xa + (X + .5) / N
            dx = np.where((X - cx) * side > 0, X - cx, 0); r = np.hypot(dx, Y - yc); m = lambda v: v.reshape(h, N, w, N).mean((1, 3))[..., None]
            out, inn = m((r <= R).astype(float)), m((r <= R - sw).astype(float)); b = bg[ya:yb, xa:xb]
            o[ya:yb, xa:xb] = b * (1 - out) + np.asarray(ink, float) * (out - inn) + 255. * inn
    return o
