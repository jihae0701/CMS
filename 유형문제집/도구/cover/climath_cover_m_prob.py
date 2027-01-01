# -*- coding: utf-8 -*-
"""CLIMATH(m) 확률과 통계 앞표지 시안 (2027-01-01): python climath_cover_m_prob.py <표지 폴더> <물결|노을|달>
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
if __name__ == "__main__": sv(cover(art(K1)), f"시안/CLIMATH_m_확률과통계_앞표지_시안{K1}.png")
