"""CMStory 풀이집 표지: 본책 표지(앞표지·로고면·책등, 4000px)를 받아
흰 바탕을 연한 회색으로 바꾸고, 책등이면 책 이름 뒤에 '풀이집'을 씀.

쓰기: python3 cmstory_pulyi.py 본책표지.png 출력.png [#E6E6E6] [책등] [글꼴.ttf]

- 회색 바꾸기: out = p - (255-g) * min(p)/255  (모든 채널에 같은 양)
  · 흰 바탕(255) → g, 검정(0)은 그대로, 회색 그림자는 곱하기(종이 위 인쇄)와 같고,
    색(파랑)은 가장 작은 채널만큼만 아주 조금 어두워짐. 글자 가장자리도 그대로 이어짐.
  · 책등의 파란 띠 안(흰 로고·흰 글씨)은 건드리지 않음.
- '풀이집'(책등): 원본 '고2'와 같은 둥근 글꼴(나눔스퀘어라운드 Bold), 검정(고2 색),
  글자 높이 = '미적분'의 글자 높이, 기준선 = '미적분'과 같게, 책 이름 끝에서 '고2'~'미적분' 사이만큼 띄움.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
rest = sys.argv[3:]
grey = next((r for r in rest if r.startswith('#')), '#E6E6E6')
SPINE = '책등' in rest
FONT = next((r for r in rest if r.endswith(('.ttf', '.otf'))), None)
# '풀이집' 글자 크기 더하기/빼기(pt): 예 '-1pt' (2026-12-20 사용자 '풀이집 글씨 크기 1pt 줄이기')
DPT = float(next((r[:-2] for r in rest if r.endswith('pt')), 0))
# '기준크기=68.75': 책 이름이 '미적분'이 아닌 글자라 높이로 잴 수 없을 때(확률과 통계) — 다른 책(미적분Ⅰ·대수)에서 잰 '미적분' 글꼴 크기(px)를 그대로
FIXS = next((float(r.split('=')[1]) for r in rest if r.startswith('기준크기=')), None)
PT_PX = 25.4 / 72 * 4000 / 285                  # 1pt(4000px 그림, 책 높이 285mm) = 4.95px
g = int(grey[1:3], 16)
assert grey[1:3] == grey[3:5] == grey[5:7], '무채색 회색만'

a = np.asarray(Image.open(src).convert('RGB')).astype(float)
H, W, _ = a.shape
assert (H, W) == (4000, 4000)

# 책등 기준(4000px): 글자 줄 x 1040~1140, 파란 띠 x 957.4~1251.6 · y 0~771.2
BAND = (958, 1251, 0, 771)          # 띠 안쪽(가장자리 걸친 화소는 제외 → 회색 바꾸기 적용)


def groups(rows):
    gs, s, p = [], rows[0], rows[0]
    for r in rows[1:]:
        if r > p + 1:
            gs.append((s, p))
            s = r
        p = r
    gs.append((s, p))
    return gs


if SPINE:
    assert FONT, '책등은 글꼴 파일(나눔스퀘어라운드 Bold)을 주세요'
    X0, X1 = 1040, 1145
    reg = a[:, X0:X1]
    sat = reg.max(2) - reg.min(2)
    dark = reg.min(2)
    # 책 이름(파랑): 띠 아래(y 900~3000)의 파랑 글자
    blu = (sat > 60) & (dark < 200)
    blu[:900] = False
    blu[3000:] = False
    rr = np.where(blu.any(1))[0]
    t0, t1 = rr.min(), rr.max()
    cc = np.where(blu[t0:t1 + 1].any(0))[0]
    tx0, tx1 = X0 + cc.min(), X0 + cc.max()     # '미적분 Ⅰ' 글자 높이 방향(x)
    # '고2'(검정): 책 이름 바로 앞 150px 안의 검정 무리(띠·글씨 줄을 올려도 따라감)
    blk = (dark < 128) & (sat < 30)
    blk[:t0 - 150] = False
    blk[t0:] = False
    gr = groups(np.where(blk.any(1))[0])
    g2 = (gr[0][0], gr[-1][1])
    gap = t0 - g2[1] - 1
    # 고2 색: 진한 화소의 가운데 값
    m = (a[g2[0]:g2[1] + 1, X0:X1].min(2) < 60)
    col = np.median(a[g2[0]:g2[1] + 1, X0:X1][m], axis=0)
    print(f"고2 y {g2[0]}~{g2[1]}, 책 이름 y {t0}~{t1}·x {tx0}~{tx1}, 사이 {gap}px, 고2 색 {col.round()}")

    # '미적분'만의 x 범위(Ⅰ 제외): 책 이름 무리 중 마지막(Ⅰ) 앞까지
    tg = groups(rr)
    # 끝 덩어리가 'Ⅰ'(세로로 짧음)이면 빼고 잼 — 대수처럼 로마 숫자 없는 책은 전부
    last = tg[-2][1] if (len(tg) > 1 and tg[-1][1] - tg[-1][0] < 40) else tg[-1][1]
    mj = blu[tg[0][0]:last + 1]
    cc = np.where(mj.any(0))[0]
    mx0, mx1 = X0 + cc.min(), X0 + cc.max() + 1
    mh = mx1 - mx0

    SS = 4                                       # 4배로 그려 줄임(부분 화소 자리)

    def draw(txt, size):
        f = ImageFont.truetype(FONT, size)
        asc = f.getmetrics()[0]
        im = Image.new('L', (size * (len(txt) + 2), size * 2), 0)
        ImageDraw.Draw(im).text((size, size // 2), txt, font=f, fill=255)
        c = np.asarray(im) / 255.
        base = size // 2 + asc                   # 기준선 줄
        return c, base

    # 글자 크기: '미적분' 잉크 높이를 실제와 맞춤
    best = None
    for s4 in range(60 * SS, 140 * SS):
        c, base = draw('미적분', s4)
        r = np.where((c > 0.5).any(1))[0]
        h = (r.max() - r.min() + 1) / SS
        if best is None or abs(h - mh) < best[0]:
            best = (abs(h - mh), s4, r.min(), base)
    _, s4, top4, base4 = best
    print(f"'미적분' 글자 높이 {mh}px → 글꼴 크기 {s4 / SS:.2f}px")
    if FIXS:
        s4 = int(round(FIXS * SS))
        print(f"기준크기 {FIXS}px로(책 이름이 '미적분'이 아님)")
    s4m = s4
    if DPT:
        s4 = int(round(s4 + DPT * PT_PX * SS))
        print(f"'풀이집' 글꼴 크기 {s4m / SS:.2f} → {s4 / SS:.2f}px ({DPT:+g}pt), 가운데 줄을 '미적분' 가운데 줄에 맞춤")
    c, base = draw('풀이집', s4)
    # 세로 쓰기(시계 방향 90°): 글자 위쪽이 x 큰 쪽 — 고2·미적분과 같은 방향
    rows = np.where((c > 0.004).any(1))[0]
    cols = np.where((c > 0.004).any(0))[0]
    c = c[:, cols.min():cols.max() + 1]
    # 글자 윗변(미적분 잉크 위 top4)을 실제 미적분 윗변(mx1)에 맞추기 → 행 r 은 x = mx1 - (r - top4)/SS
    cr = np.rot90(c, -1)        # (가로→세로): 원래 행 r 이 열 (h-1-r) 로
    hgt = c.shape[0]
    # 4배 → 1배 : 위치를 4배 격자에 맞춰 상자 평균
    x_left = mx1 - (hgt - top4) / SS            # 열 0 의 x
    if DPT:                                     # 크기가 다르면 잉크 가운데 = '미적분' 잉크 가운데
        ir = np.where((c > 0.5).any(1))[0]
        x_left = (mx0 + mx1) / 2 - (2 * hgt - 1 - ir.max() - ir.min()) / (2 * SS)
    y_top = t1 + 1 + gap                        # 첫 글자 시작 y
    ox = int(np.floor(x_left))
    fx = int(round((x_left - ox) * SS))
    ink_rows = np.where((cr > 0.004).any(1))[0]
    cr = cr[ink_rows.min():]
    pad = np.zeros((cr.shape[0] + SS, cr.shape[1] + fx + SS))
    pad[:cr.shape[0], fx:fx + cr.shape[1]] = cr
    hh, ww = pad.shape[0] // SS, pad.shape[1] // SS
    cov = pad[:hh * SS, :ww * SS].reshape(hh, SS, ww, SS).mean((1, 3))
    sub = a[y_top:y_top + hh, ox:ox + ww]
    assert (sub.min() > 250), "'풀이집' 자리가 비어 있지 않음"
    a[y_top:y_top + hh, ox:ox + ww] = sub * (1 - cov[..., None]) + col * cov[..., None]
    m = cov > 0.5
    yy, xx = np.where(m)
    print(f"'풀이집': y {y_top + yy.min()}~{y_top + yy.max()}, x {ox + xx.min()}~{ox + xx.max()}")

# 흰 바탕 → 회색
k = (255 - g) * a.min(2, keepdims=True) / 255.
if SPINE:
    x0, x1, y0, _ = BAND
    # 띠 아래 끝: 띠 왼쪽 안쪽 줄에서 위부터 이어진 파랑 줄(가장자리 걸친 줄은 제외) — 띠 높이가 책마다 다를 수 있음
    cc = a[:, x0 + 12]                      # 로고·글씨가 없는 띠 왼쪽 안쪽 줄
    blue = (cc.max(1) - cc.min(1)) > 150
    y1 = int(np.argmin(blue)) - 1          # 마지막 꽉 찬 파랑 줄(가장자리 걸친 줄은 회색 바꾸기 적용)
    assert 200 < y1 < 800, y1
    k[y0:y1 + 1, x0:x1 + 1] = 0
b = np.clip(np.round(a - k), 0, 255).astype(np.uint8)
Image.fromarray(b).save(out, optimize=True)
print(f"바탕 {grey} → {out} {W} x {H}")
