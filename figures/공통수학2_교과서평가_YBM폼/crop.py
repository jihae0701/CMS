import sys, json
import pymupdf as fitz
from PIL import Image
import numpy as np
d = fitz.open(sys.argv[1]); out = sys.argv[2]
H = 793.33
# 이름: (쪽, 반쪽 L/R, x0, y0, x1, y1)  — 반쪽 그림(0.85배) 좌표
C = {
 'f_p92_05': (2, 'L', 178, 452, 398, 612), 'f_p92_11': (2, 'R', 182, 1296, 398, 1518),
 'f_p94_04': (3, 'L', 298, 1222, 498, 1388), 'f_p95_10': (4, 'L', 228, 698, 642, 892),
 'f_p114_07': (6, 'L', 228, 1006, 562, 1208), 'f_p114_10': (6, 'R', 296, 442, 514, 642),
 'f_p128_08': (7, 'L', 282, 1332, 518, 1502), 'f_p130_02': (8, 'L', 172, 528, 612, 1042),
 'f_p130_05': (8, 'R', 148, 392, 432, 572), 'f_p130_06': (8, 'R', 152, 952, 422, 1172),
 'f_p132_17': (10, 'R', 188, 342, 392, 542), 'f_p140_02': (13, 'L', 180, 736, 618, 1088),
 'f_p140_09': (14, 'L', 432, 696, 622, 828), 'f_p141_13': (14, 'R', 198, 1172, 458, 1398),
}
for k, (pg, side, x0, y0, x1, y1) in C.items():
    ox = 0 if side == 'L' else H
    r = fitz.Rect(ox + x0 / 0.85, y0 / 0.85, ox + x1 / 0.85, y1 / 0.85)
    pix = d[pg - 1].get_pixmap(matrix=fitz.Matrix(1.3, 1.3), clip=r)
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    a = np.asarray(im).astype(float)
    mx, mn = a.max(2), a.min(2); sat = (mx - mn) / np.maximum(mx, 1); lum = a.mean(2)
    dark_col = (sat > 0.25) & (lum < 200)          # 색 선(파랑·주황) → 검정
    b = a.copy(); b[dark_col] = [0, 0, 0]
    Image.fromarray(b.astype('uint8')).save(f'{out}/{k}.png')
    print(k, im.size)
