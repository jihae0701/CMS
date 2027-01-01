# -*- coding: utf-8 -*-
"""제목 위아래 두 선의 양끝을 '둥근 네모'로 (모서리만 반지름 R 만큼 굴림. 사용자: '둥글게맞추는데 둥근네모느낌').
python climath_cover_line_round.py <들어갈 png> <나갈 png> [R=2.4] [바탕 npy]   선 자리·굵기는 그림에서 재고, 끝 쪽 몇 화소만 다시 그림. 가려졌던 바탕은 둘레에서 메움."""
import sys
import numpy as np, cv2
from PIL import Image
def side(v, ink, bg, th=.10):                   # 바깥에서 안으로 들어오며 처음 만나는 테두리: 바깥 경계 자리와 굵기(화소보다 잘게)
    ck = np.clip((bg - v) / (bg - ink), 0, 1); a = np.nonzero((ck > th) & (np.r_[ck[1:], 0] > .5) | (ck > .7))[0][0]; wi = np.clip((255 - v[a + 1:a + 4]) / (255 - ink), 0, 1)
    return a + 1 - ck[a], ck[a] + np.where(wi > .10, wi, 0).sum()
def find(a):
    L = a.mean(2); r = []
    for p, q in ((1434, 1458), (1564, 1590)):
        v = np.median(L[p:q, 480:1000], 1); ink = v.min(); y0, s0 = side(v, ink, np.median(v[:3])); y1, s1 = side(v[::-1], ink, np.median(v[-3:])); y0, y1 = p + y0, q - y1; yc = int((y0 + y1) / 2)
        h = np.median(L[yc - 1:yc + 2, 440:1040], 0); x0, _ = side(h[10:40], ink, np.median(h[9:13])); x1, _ = side(h[::-1][10:40], ink, np.median(h[::-1][9:13])); r.append((450 + x0, 1030 - x1, y0, y1, (s0 + s1) / 2))
    return r
def round_lines(a, lines, R=2.4, bg=None, N=10):
    o = a.copy(); q = [np.median(a[y, 480:1000], 0) for l in lines for y in range(int(l[2]) - 1, int(np.ceil(l[3])) + 1)]; ink = min(q, key=lambda v: v.sum())      # 선 자체의 검정
    if bg is None:
        m = np.zeros(a.shape[:2], np.uint8)
        for x0, x1, y0, y1, _ in lines: m[int(y0 - .15):int(np.ceil(y1 + .15)), int(x0 - .15):int(np.ceil(x1 + .15))] = 1
        bg = cv2.inpaint(a.round().clip(0, 255).astype(np.uint8), m, 3, cv2.INPAINT_TELEA).astype(float)
    for x0, x1, y0, y1, sw in lines:
        ya, yb = int(y0) - 2, int(np.ceil(y1)) + 2; h = yb - ya
        for xa, xb in ((int(x0) - 2, int(x0) + 7), (int(x1) - 7, int(np.ceil(x1)) + 2)):
            w = xb - xa; Y, X = np.mgrid[0:h * N, 0:w * N]; Y = ya + (Y + .5) / N; X = xa + (X + .5) / N; m = lambda v: v.reshape(h, N, w, N).mean((1, 3))[..., None]
            def sd(k, r): dx = np.abs(X - (x0 + x1) / 2) - ((x1 - x0) / 2 - k - r); dy = np.abs(Y - (y0 + y1) / 2) - ((y1 - y0) / 2 - k - r); return np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) + np.minimum(np.maximum(dx, dy), 0) - r
            out, inn = m((sd(0, R) <= 0).astype(float)), m((sd(sw, max(R - sw, .3)) <= 0).astype(float)); b = np.where(((Y.reshape(h, N, w, N).mean((1, 3)) > y0 - .4) & (Y.reshape(h, N, w, N).mean((1, 3)) < y1 + .4) & (np.abs(X.reshape(h, N, w, N).mean((1, 3)) - (x0 + x1) / 2) < (x1 - x0) / 2 + .4))[..., None], bg[ya:yb, xa:xb], a[ya:yb, xa:xb]); o[ya:yb, xa:xb] = b * (1 - out) + ink * (out - inn) + 255. * inn
    return o
if __name__ == "__main__":
    a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); ls = find(a); o = round_lines(a, ls, float(sys.argv[3]) if len(sys.argv) > 3 else 2.4, np.load(sys.argv[4]) if len(sys.argv) > 4 else None); Image.fromarray(o.round().clip(0, 255).astype(np.uint8)).save(sys.argv[2])
    d = np.abs(o.round() - a).max(2); y, x = np.nonzero(d); print(sys.argv[2].split("/")[-1], [tuple(round(float(v), 2) for v in l) for l in ls], "바뀐 화소", len(x), "x", sorted({int(v) // 20 * 20 for v in x}), "y", y.min(), y.max())
