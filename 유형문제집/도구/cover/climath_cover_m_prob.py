# -*- coding: utf-8 -*-
"""CLIMATH(m) 확률과 통계 앞표지 시안 (2027-01-01): python climath_cover_m_prob.py <표지 폴더> <물결|노을|달|확정>
보관해 둔 시안 셋(climath_cover_m_mi2_b.py)의 그림은 그대로, 제목만 '확률과 통계'로. 제목 글자는 C 확률과 통계 앞표지의 흰 글자를 떼어 씀 → 시안/CLIMATH_m_확률과통계_앞표지_시안<종류>.png"""
import os, sys
HERE1 = os.path.dirname(os.path.abspath(__file__)); K1 = sys.argv[2]
exec(open(os.path.join(HERE1, "climath_cover_m_mi2_b.py"), encoding="utf-8").read().split('if __name__ == "__main__"')[0].replace("__file__", repr(os.path.join(HERE1, "x"))))
def prob_word():
    c = rd("CLIMATH_c_확률과통계_앞표지.png"); y0, y1, x0, x1 = 1470, 1550, 550, 925; p = c[y0:y1, x0:x1]; Z = 6
    g = cv2.resize(p.min(2).astype(np.float32), None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); n, lab = cv2.connectedComponents((g > 150).astype(np.uint8), connectivity=4); keep = np.zeros(g.shape, np.uint8)
    for i in range(1, n):
        q = lab == i
        if q.sum() > 60 and np.median(g[q]) > 247: keep[q] = 1                       # 흰 글자 조각만(바탕·글자 속 구멍은 색이 있음)
    near = cv2.resize(cv2.dilate(keep, np.ones((9, 9), np.uint8)).astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) > .3
    a = np.clip((p.min(2) - 20) / 228, 0, 1) * near; xs = np.nonzero((a > .5).any(0))[0]; w = np.zeros((H, W)); s = round((455.3 + 1020.3) / 2 - (x0 + (xs[0] + xs[-1] + 1) / 2)); w[y0:y1, x0 + s:x1 + s] = a; return w
word_a = prob_word(); WO = grow(word_a, 2)
def cover(band):
    im = np.ones((H, W, 3)) * 254.0; im[:250] = cur[:250]; im[1680:] = cur[1680:]; im[BY0:BY1] = np.clip(band, 0, 255)
    im = over(im, LO, (255, 255, 255)); im = over(im, L, (4, 5, 6)); im = over(im, mm, WHITE); im = over(im, WO, BLACK); im = over(im, word_a, WHITE); title_lines(im); return im
def fix():
    """'2 노을' 확정: 앞표지 = 시안 노을. 책등(x 1178~1413)·뒤표지(x 1178~1473) 띠는 노을 바탕의 왼쪽 끝 세로 색 + 같은 고운 입자(원·점무늬는 접힘선에서 끝남).
    책등 글자 = C 확률과 통계 책등의 제목을 흰색으로, ⓒ 자리에 (m) 공통수학1 책등의 ⓜ(가운데 같은 자리)."""
    fr = rd("시안/CLIMATH_m_확률과통계_앞표지_시안노을.png"); sv(fr, "CLIMATH_m_확률과통계_앞표지.png"); t = (Yb[:, 0] - BY0) / h
    g = grad([(0, C(36, 66, 158)), (.52, C(40, 72, 164)), (.78, C(98, 96, 154)), (1, C(206, 142, 104))], np.clip(t + .05 * np.sin(.4) - .02, 0, 1))[:, None]
    def ink(n):                                                                       # 검은 글자 진하기(바탕은 가로로 한 색)
        s = rd(n + ".png"); r = s[480:900, 1300:1414]; bg = np.median(r[:, -14:], 1)[:, None]; a = np.clip(((bg - r) / (bg - 6)).mean(2), 0, 1); a[a < .06] = 0; return a
    a, m = ink("CLIMATH_c_확률과통계_책등"), ink("CLIMATH_공통수학1_책등"); cut = np.nonzero((a > .3).any(1))[0]; g0 = np.split(cut, np.nonzero(np.diff(cut) > 1)[0] + 1)[-1][0] - 4
    a[g0:] = m[g0:]; A = np.zeros((H, 1414)); A[480:900, 1300:1414] = a; print("ⓜ 자리 y", g0 + 484, "글자 끝", np.nonzero((a > .3).any(1))[0][-1] + 480)
    for base, x1, n in (("책등", 1414, "책등"), ("뒤표지", W, "뒤표지")):
        o = rd("CLIMATH_m_미적분2_%s.png" % base); o[250:1680, 1170:] = 255.0; nz = grain(np.zeros((h, W, 3)), 4.2)[:, :x1 - 1178]; o[BY0:BY1, 1178:x1] = g + nz
        if n == "책등": o = o * (1 - A[..., None]) + WHITE * A[..., None]
        sv(o, "CLIMATH_m_확률과통계_%s.png" % n)
if __name__ == "__main__":
    if K1 == "확정": fix()
    else: sv(cover(art(K1)), f"시안/CLIMATH_m_확률과통계_앞표지_시안{K1}.png")
