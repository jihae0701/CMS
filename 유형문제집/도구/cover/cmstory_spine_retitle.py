# -*- coding: utf-8 -*-
"""CMStory 책등을 다른 책으로: 띠 색·학년·책 이름만 바꿈 (2026-12-21, CMStory 확률과 통계 — 원본 책등 그림 없음).

python cmstory_spine_retitle.py <틀 책등.png(4000px, 대수)> <출력.png> <#새 대표색> "<책 이름>" "<학년>" <띠 원래 색 #RRGGBB> <책 이름 크기 잴 책등.png(미적분Ⅰ)>

- 틀: 다 만든 CMStory 대수 책등(띠·CLIMATH 로고·CMStory·cms 로고 자리는 모든 CMStory 책등과 같음).
- 띠: 원래 띠 색과 흰색 사이 섞인 정도(띠 색이 흰색에서 가장 많이 다른 채널로 잼)를 그대로 새 색으로 → 흰 CLIMATH 로고 가장자리까지 그대로.
- 학년: 틀의 '고2'(나눔스퀘어라운드 Bold, 시계 방향 90°)를 같은 글꼴로 그려 크기·자리를 맞춘 뒤(겹침 점수 출력) 그 크기·자리(위 끝·가로 가운데)에 새 학년.
- 책 이름: 미적분Ⅰ 책등의 '미적분'(Pretendard Bold, 시계 방향 90°)으로 글꼴 크기를 잼(잉크 길이·겹침) → 새 이름을 같은 크기로,
  위 끝 = 틀 책 이름 위 끝(고2와 띄움이 다른 책과 같음), 가로 가운데 = 미적분 가운데 줄.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
ROUND = os.path.join(FONTS, "NanumSquareRoundB.ttf")
PRET = os.path.join(FONTS, "Pretendard-Bold.otf")
SS = 4                                   # 글자 그릴 때 4배로 그려 줄임


def hx(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def mask(text, font, size):
    """글자 덮임(0~1), 시계 방향 90° 돌림, 잉크 상자로 자름. (덮임, 잉크 상자 안 위치는 상자 왼쪽 위 기준)"""
    f = ImageFont.truetype(font, int(round(size * SS)))
    l, t, r, b = f.getbbox(text)
    im = Image.new("L", (r - l + 8 * SS, b - t + 8 * SS), 0)
    ImageDraw.Draw(im).text((4 * SS - l, 4 * SS - t), text, font=f, fill=255)
    im = im.rotate(-90, expand=True)
    a = np.asarray(im, float) / 255
    ys, xs = np.where(a > 0.02)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    H = int(np.ceil(a.shape[0] / SS)) * SS; W = int(np.ceil(a.shape[1] / SS)) * SS
    p = np.zeros((H, W)); p[:a.shape[0], :a.shape[1]] = a
    return p.reshape(H // SS, SS, W // SS, SS).mean(axis=(1, 3))


def ink_box(cov):
    ys, xs = np.where(cov > 0.25)
    return ys.min(), ys.max(), xs.min(), xs.max()


def fit(cov_ref, text, font, lo, hi):
    """참 덮임(잘라 낸 것)과 가장 잘 겹치는 글꼴 크기. 잉크 길이(세로)로 맞춘 뒤 겹침 점수."""
    y0, y1, x0, x1 = ink_box(cov_ref)
    ref = cov_ref[y0:y1 + 1, x0:x1 + 1]
    best = None
    for s in np.arange(lo, hi, 0.25):
        m = mask(text, font, s)
        if abs(m.shape[0] - ref.shape[0]) > 1:
            continue
        h, w = min(m.shape[0], ref.shape[0]), min(m.shape[1], ref.shape[1])
        a, b = m[:h, :w] > 0.5, ref[:h, :w] > 0.5
        sc = (a & b).sum() / max((a | b).sum(), 1)
        if best is None or sc > best[1]:
            best = (s, sc)
    return best


def main():
    src, out, newc, title, grade, oldc, refsp = sys.argv[1:8]
    im = np.asarray(Image.open(src).convert("RGB"), float)
    H, W, _ = im.shape
    newc, oldc = hx(newc), hx(oldc)

    # 1) 띠: 위쪽(책 이름 위)에서 원래 띠 색이 섞인 화소를 새 색으로
    ch = int(np.argmax(255 - oldc))                  # 흰색과 가장 다른 채널
    top = im[:900]
    t = np.clip((255 - top[..., ch]) / (255 - oldc[ch]), 0, 1)
    near = np.abs(top - (255 - (255 - oldc) * t[..., None])).max(axis=2) < 40     # 띠 색~흰색 섞임인 화소만
    top[near] = 255 - (255 - newc) * t[near][:, None]
    im[:900] = top

    # 2) 고2·책 이름 찾기: CMStory 아래, cms 로고 위의 잉크 무리
    gray = im.min(axis=2)
    rows = np.where((gray[1560:3400] < 200).any(axis=1))[0] + 1560
    groups, s, p = [], rows[0], rows[0]
    for r in rows[1:]:
        if r > p + 40:
            groups.append((s, p)); s = r
        p = r
    groups.append((s, p))
    (g0, g1), (n0, n1) = groups[0], groups[1]
    cov_all = 1 - gray / 255
    cols = np.where((cov_all[g0:g1 + 1] > 0.25).any(axis=0))[0]
    gx0, gx1 = cols.min(), cols.max()
    gcov = cov_all[g0 - 4:g1 + 5, gx0 - 4:gx1 + 5]
    dark = im[g0:g1 + 1, gx0:gx1 + 1][cov_all[g0:g1 + 1, gx0:gx1 + 1] > 0.8]
    gcol = np.median(dark, axis=0)
    gs, gsc = fit(gcov, "고2", ROUND, 20, 60)
    print(f"학년 y {g0}~{g1} x {gx0}~{gx1}, 글꼴 {gs}px(겹침 {gsc:.2f}), 색 {gcol.round()}")

    # 책 이름 크기: 미적분Ⅰ 책등의 '미적분'
    ref = np.asarray(Image.open(refsp).convert("RGB"), float)
    rg = 1 - ref.min(axis=2) / 255
    r_rows = np.where((rg[1760:2100] > 0.25).any(axis=1))[0] + 1760
    # Ⅰ 앞에서 자름: 가장 큰 빈 틈
    gaps = np.diff(r_rows)
    cut = r_rows[np.argmax(gaps)]
    m0, m1 = r_rows[0], cut
    rcols = np.where((rg[m0:m1 + 1] > 0.25).any(axis=0))[0]
    mx0, mx1 = rcols.min(), rcols.max()
    ts, tsc = fit(rg[m0 - 4:m1 + 5, mx0 - 4:mx1 + 5], "미적분", PRET, 30, 90)
    mcx = (mx0 + mx1) / 2
    print(f"미적분 y {m0}~{m1} x {mx0}~{mx1}, 글꼴 {ts}px(겹침 {tsc:.2f}), 가운데 x {mcx}")

    # 3) 지우고 새로 씀
    im[g0 - 6:n1 + 7, min(gx0, mx0) - 30:max(gx1, mx1) + 31] = 255
    def put(cov, y, xc, col):
        h, w = cov.shape
        x = int(round(xc - (w - 1) / 2))
        reg = im[y:y + h, x:x + w]
        reg[:] = reg * (1 - cov[..., None]) + col * cov[..., None]
        return y, y + h - 1, x, x + w - 1
    gm = mask(grade, ROUND, gs)
    gb = put(gm, g0, (gx0 + gx1) / 2, gcol)
    tm = mask(title, PRET, ts)
    tb = put(tm, n0, mcx, newc)
    print(f"'{grade}' y {gb[0]}~{gb[1]} x {gb[2]}~{gb[3]} / '{title}' y {tb[0]}~{tb[1]} x {tb[2]}~{tb[3]} (틀 책 이름 y {n0}~{n1})")
    Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8)).save(out)
    print("→", out)


if __name__ == "__main__":
    main()
