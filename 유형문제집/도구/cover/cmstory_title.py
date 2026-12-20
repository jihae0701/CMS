"""CMStory 앞표지·로고면(4000px)의 책 이름을 다른 책 이름으로 바꿔 씀 (2026-12-20, 대수 표지).

쓰기: python3 cmstory_title.py 입력.png 출력.png 앞|뒤 "대수" "#FF3251" 글꼴.otf [기준글="미적분"]

- 원래 책 이름(미적분 Ⅰ, Pretendard Bold — 원래 글자와 겹침 0.89로 가장 닮음)을 지우고 같은 글꼴·같은 크기로 새 이름을 씀.
  크기·기준선: 기준글('미적분')을 같은 글꼴로 그려 그 잉크 위·아래가 실제 '미적분' 잉크 위·아래와 맞는 크기를 찾고,
  새 이름을 같은 크기·같은 기준선으로 그림(한글 잉크 높이가 같아짐).
- 가로: 앞표지는 오른쪽 끝 맞춤(원래 책 이름 오른쪽 끝 = '기출 + 변형' 줄 오른쪽 끝), 로고면은 왼쪽 시작 맞춤(CMStory 다음 자리).
- 4배로 그려 상자 평균으로 줄임(부분 화소 자리). 색 = 책 대표색.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

src, out, side, text, hexcol, FONT = sys.argv[1:7]
REF = sys.argv[7] if len(sys.argv) > 7 else '미적분'
col = np.array([int(hexcol.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)], float)
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
assert a.shape[:2] == (4000, 4000)
KZ = 2
# 책 이름 자리(2000px 기준): 앞 y 280~420 · x 1290~1860, 뒤 y 838~935 · x 1125~1490
Y0, Y1, X0, X1 = (280, 420, 1290, 1860) if side == '앞' else (838, 935, 1125, 1490)
Y0, Y1, X0, X1 = Y0 * KZ, Y1 * KZ, X0 * KZ, X1 * KZ
reg = a[Y0:Y1, X0:X1]
sat = reg.max(2) - reg.min(2)
ink = (sat > 40) & (reg.min(2) < 230)
rows = np.nonzero(ink.any(1))[0]; cols = np.nonzero(ink.any(0))[0]
ty0, ty1 = Y0 + rows.min(), Y0 + rows.max() + 1
tx0, tx1 = X0 + cols.min(), X0 + cols.max() + 1
# 한글(기준글) 잉크 위·아래: 'Ⅰ'(마지막 덩어리)을 빼고 잼
gs = [[cols[0], cols[0]]]
for x in cols[1:]:
    if x - gs[-1][1] > 6 * KZ: gs.append([x, x])
    else: gs[-1][1] = x
hg = ink[:, :gs[-1][0]] if len(gs) > 1 else ink
hr = np.nonzero(hg.any(1))[0]
hy0, hy1 = Y0 + hr.min(), Y0 + hr.max() + 1
print(f"원래 책 이름: y {ty0}~{ty1} x {tx0}~{tx1}, 한글 잉크 y {hy0}~{hy1}(높이 {hy1 - hy0}), 덩어리 {len(gs)}")

SS = 4


def draw(txt, size):
    f = ImageFont.truetype(FONT, size)
    im = Image.new('L', (size * (len(txt) + 2), size * 2), 0)
    ImageDraw.Draw(im).text((size // 2, size // 2), txt, font=f, fill=255)
    return np.asarray(im) / 255.


best = None
for s4 in range(40 * SS, 320 * SS):
    c = draw(REF, s4)
    r = np.nonzero((c > 0.5).any(1))[0]
    h = (r.max() - r.min() + 1) / SS
    if best is None or abs(h - (hy1 - hy0)) < best[0]:
        best = (abs(h - (hy1 - hy0)), s4, r.min())
_, s4, rtop = best
c = draw(text, s4)
r = np.nonzero((c > 0.004).any(1))[0]; q = np.nonzero((c > 0.004).any(0))[0]
c = c[r.min():r.max() + 1, q.min():q.max() + 1]
y_top = hy0 + (r.min() - rtop) / SS             # 새 이름 잉크 위 끝(4000px)
wq = c.shape[1] / SS
x_left = (tx1 - wq) if side == '앞' else tx0
oy, ox = int(np.floor(y_top)), int(np.floor(x_left))
fy, fx = int(round((y_top - oy) * SS)), int(round((x_left - ox) * SS))
pad = np.zeros((c.shape[0] + fy + SS, c.shape[1] + fx + SS))
pad[fy:fy + c.shape[0], fx:fx + c.shape[1]] = c
hh, ww = pad.shape[0] // SS, pad.shape[1] // SS
cov = pad[:hh * SS, :ww * SS].reshape(hh, SS, ww, SS).mean((1, 3))

# 원래 책 이름 지우기(둘레 여백이 흰색인지 확인)
m = 6 * KZ
box = a[ty0 - m:ty1 + m, tx0 - m:tx1 + m]
edge = np.concatenate([box[:4].reshape(-1, 3), box[-4:].reshape(-1, 3), box[:, :4].reshape(-1, 3), box[:, -4:].reshape(-1, 3)])
assert edge.min() > 250, "책 이름 둘레가 비어 있지 않음"
a[ty0 - m:ty1 + m, tx0 - m:tx1 + m] = 255
sub = a[oy:oy + hh, ox:ox + ww]
assert sub.min() > 250
a[oy:oy + hh, ox:ox + ww] = sub * (1 - cov[..., None]) + col * cov[..., None]
mm = cov > 0.5; yy, xx = np.nonzero(mm)
print(f"'{text}': 글꼴 {s4 / SS:.2f}px, y {oy + yy.min()}~{oy + yy.max()} x {ox + xx.min()}~{ox + xx.max()}, 색 {hexcol}")
Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(out, optimize=True)
print('→', out)
