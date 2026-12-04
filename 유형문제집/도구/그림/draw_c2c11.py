# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 11단원 '무리함수' — 사용자 파일의 스캔(BMP) 그림 18개를 그림 규칙대로 다시 그림 (2026-12-04).
python 도구/그림/draw_c2c11.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c11_*.png, 문서 폭은 c2c11_widths.json
값은 문제·해설의 값을 따름. 정의역 밖은 점선(원본과 같게), 해설의 끝점은 속 찬 점(반지름 4.2). 파랑·빨강 선은 검정으로.
원본에서 화살표로 가리킨 글자는 같은 자리를 가는 굽은 지시선(작은 화살촉, 10단원과 같음).
문제 그림(q09·q11·q12~q16·q27·q28)은 8~10단원 문제 그림과 같이 글씨 1.6배·선 1.4배(`draw_c2c08.bold`).
- s08 (image8, 04 대표 해설) / q09 (image9, 04 대표 문제): y=√(−3x+9)−2, 끝점 (3, −2), y절편 1
- q11 (image11, 04 유제 문제): y=a√(bx+c)의 그래프(끝점이 x축 양의 부분, y절편 음수) — 그림은 y=−0.9√(1.6−x)
- q12~q16 (image12~16, 04 유제 선지 ①~⑤): 유리함수 개형(점근선 점선). ⑤가 답(점근선 x>0, y>0, b<0)
- s21 (image21, 06 대표 해설): y=2√(x+2)와 직선 ㉠ y=x+2, ㉡ y=x+3(접선)
- s22 (image22, 06 유제 해설): y=√(x−1)과 접선 y=x/2 (원본 y=mx)
- q27 (image27, 03 유형 문제): y=√(3x+9)−1, 끝점 (−3, −1), y절편 2
- q28 (image28, 03 유형 문제): y=−√(4x+4)+3, 끝점 (−1, 3), y절편 1
- s30 (image30, 05 유형 해설): y=−√(−3x−9)+2, −15≤x≤−6 실선, (−15, −4), (−6, −1), 끝점 x=a/3(=−3)
- s31 (image31, 05 유형 해설): y=√(−2x+2)−1, a≤x≤−1 실선(a=−7), (a, 3), (−1, b=1), 끝점 (1, −1)
- s32 (image32, 06 유형 해설): y=√(4−2x)와 접선 y=−x+a (a=5/2)
- s33 (image33, 06 유형 해설): y=√(x−3)과 (0, 1)을 지나는 직선 (ⅰ) y=−x/3+1, (ⅱ) y=x/6+1(접선)
- s34 (image34, 09 유형 해설): y=√(x−5)+5, x=√(y−5)+5, y=x (교점 (5, 5), (6, 6))
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, DASH, LN
from draw_c2c01 import O
from draw_c2c08 import graph, bold
from draw_c2c10 import fr, hyp, asym, pointer, xt, yt, R

OPT_W = 7800                                # 선지 ①~⑤ 그림 문서 폭(원본 7700~8200)


def sq(F, a, b, p, q, x0, x1, dashed=False, n=600):
    """y=a√(b(x−p))+q 를 x0~x1(정의역 안)에서. 끝점 근처가 고르게 그려지도록 s=√(b(x−p))로 나눔"""
    s0, s1 = math.sqrt(max(0.0, b * (x0 - p))), math.sqrt(max(0.0, b * (x1 - p)))
    lo, hi = F.yr
    run, runs = [], []
    for i in range(n + 1):
        s = s0 + (s1 - s0) * i / n
        x, y = p + s * s / b, a * s + q
        if lo <= y <= hi:
            run.append((x, y))
        elif run:
            runs.append(run); run = []
    if run:
        runs.append(run)
    for r in runs:
        if len(r) > 1:
            F.polyline(r, DASH if dashed else "")


def line(F, m, c, x0, x1):
    """y=mx+c (보이는 y 범위로 자름)"""
    lo, hi = F.yr
    pts = []
    for x in (x0, x1):
        y = m * x + c
        if y > hi:
            x = (hi - c) / m
        elif y < lo:
            x = (lo - c) / m
        pts.append((x, m * x + c))
    F.seg(pts[0], pts[1], LN)
    return pts


# ---------------------------------------------------------------- 04 대표문항(문제·해설), 유제
def g8():
    F = Frame((-2.6, 4.3), (-2.8, 2.7), 56, 56, (14, 12, 14, 12)); F.axes()
    sq(F, 1, -3, 3, -2, F.xr[0], 3)
    F.dashed((3, -2), (3, 0)); F.dashed((3, -2), (0, -2))
    O(F)
    xt(F, 3, "3", "cb", 0, -6)
    yt(F, 1, "1", "rb", -6, -2); yt(F, -2, "-2")
    return F.render()


def q11():
    F = Frame((-3.3, 3.1), (-2.5, 2.0), 56, 56, (14, 12, 14, 12)); F.axes()
    sq(F, -0.9, -1, 1.6, 0, F.xr[0], 1.6)
    O(F)
    return F.render()


def opt(c, k, oanc, odx, ody):
    def f():
        F = Frame((-2.3, 2.5), (-2.1, 2.5), 40, 40, (14, 12, 14, 12)); F.axes()
        asym(F, c[0], c[1]); hyp(F, lambda x: k / (x - c[0]) + c[1], c[0])
        O(F, oanc, odx, ody)
        return F.render()
    return f


q12 = opt((-1.1, 0.55), 0.3, "lt", 5, 5)
q13 = opt((0.7, 0.45), 0.3, "rt", -5, 5)
q14 = opt((-1.0, 0.5), -0.3, "lt", 5, 5)
q15 = opt((0.5, -0.75), -0.4, "rb", -5, -5)
q16 = opt((0.6, 0.5), -0.3, "rt", -5, 5)


# ---------------------------------------------------------------- 03 유형 문제
def q27():
    F = Frame((-4.1, 5.3), (-2.0, 4.1), 50, 50, (14, 12, 14, 12)); F.axes()
    sq(F, 1, 3, -3, -1, -3, F.xr[1])
    F.dashed((-3, -1), (-3, 0)); F.dashed((-3, -1), (0, -1))
    O(F)
    xt(F, -3, "-3", "rb", -2, -6)
    yt(F, 2, "2", "rb", -6, -2); yt(F, -1, "-1", "lc", 6, 0)
    return F.render()


def q28():
    F = Frame((-2.4, 4.6), (-2.0, 4.0), 56, 56, (14, 12, 14, 12)); F.axes()
    sq(F, -1, 4, -1, 3, -1, F.xr[1])
    F.dashed((-1, 3), (0, 3)); F.dashed((-1, 3), (-1, 0))
    O(F)
    xt(F, -1, "-1", "ct", -10, 6)
    yt(F, 3, "3", "lc", 6, 0); yt(F, 1, "1", "lb", 6, -2)
    return F.render()


# ---------------------------------------------------------------- 05 유형 해설
def s30():
    F = Frame((-17.6, 2.6), (-5.0, 3.4), 22, 40, (14, 12, 14, 12)); F.axes()
    f = (-1, -3, -3, 2)                     # y=−√(−3(x+3))+2
    sq(F, *f, F.xr[0], -15, True); sq(F, *f, -15, -6); sq(F, *f, -6, -3, True)
    A, B, E = (-15, -4), (-6, -1), (-3, 2)
    F.dashed(A, (-15, 0)); F.dashed(A, (0, -4)); F.dashed(B, (-6, 0))
    F.dashed(E, (-3, 0)); F.dashed(E, (0, 2))
    dot(F, A, R); dot(F, B, R)
    O(F, "lb", 5, -5)
    xt(F, -15, "-15", "cb", 0, -6); xt(F, -6, "-6", "cb", -4, -6)
    xt(F, -3, fr(("a", "3")), "ct", 0, 6)
    yt(F, 2, "2", "lc", 6, 0); yt(F, -4, "-4", "lc", 6, 0)
    F.lab((-17.4, 2.3), "y=-\\sqrt{-3x+a}+2", "lc")
    return F.render()


def s31():
    F = Frame((-8.8, 2.5), (-1.8, 4.9), 60, 80, (14, 12, 14, 12)); F.axes()
    f = (1, -2, 1, -1)                      # y=√(−2(x−1))−1
    sq(F, *f, F.xr[0], -7, True); sq(F, *f, -7, -1); sq(F, *f, -1, 1, True)
    A, B, E = (-7, 3), (-1, 1), (1, -1)
    F.dashed(A, (-7, 0)); F.dashed(A, (0, 3)); F.dashed(B, (-1, 0)); F.dashed(B, (0, 1))
    F.dashed(E, (1, 0)); F.dashed(E, (0, -1))
    dot(F, A, R); dot(F, B, R)
    O(F)
    xt(F, -7, "a", "ct", 0, 6); xt(F, -1, "-1", "ct", -8, 6); xt(F, 1, "1", "cb", 2, -6)
    yt(F, 3, "3", "lc", 6, 0); yt(F, 1, "b", "lc", 6, 0); yt(F, -1, "-1", "rc", -6, 0)
    F.lab((-8.6, 4.45), "y=\\sqrt{-2x+2}-1", "lc")
    return F.render()


# ---------------------------------------------------------------- 06 대표·유제·유형 해설
def s21():
    F = Frame((-3.7, 3.5), (-1.3, 5.7), 56, 56, (14, 40, 30, 12)); F.axes()
    sq(F, 2, 1, -2, 0, -2, F.xr[1])
    p1 = line(F, 1, 2, -3.3, 3.5)           # ㉠ y=x+2 (점 (−2, 0)을 지남)
    p2 = line(F, 1, 3, -3.7, 3.5)           # ㉡ y=x+3 (접선)
    F.lab(p1[1], r"\text{㉠}", "lb", 4, -2); F.lab(p2[1], r"\text{㉡}", "lb", 4, -2)
    O(F)
    xt(F, -2, "-2", "ct", 0, 6)
    yt(F, 2, "a", "lt", 6, 4)
    X, Y = F.P(-2.0, 4.6)
    F.lab((-2.0, 4.6), "y=2\\sqrt{x+2}", "cc")
    pointer(F, (X + 52, Y + 10), (0.9, 2 * math.sqrt(2.9)), -0.3)
    X, Y = F.P(2.0, 1.2)
    F.lab((2.0, 1.2), "y=x+a", "cc")
    pointer(F, (X - 12, Y - 14), (0.8, 2.8), 0.3)
    return F.render()


def s22():
    F = Frame((-1.1, 6.6), (-1.0, 3.7), 56, 56, (14, 12, 150, 12)); F.axes()
    sq(F, 1, 1, 1, 0, 1, F.xr[1])
    p = line(F, 0.5, 0, -1.1, 6.6)
    O(F, "lt", 5, 5)
    xt(F, 1, "1", "ct", 2, 6)
    F.lab(p[1], "y=mx", "lc", 6, 0)
    F.lab((6.6, math.sqrt(5.6)), "y=\\sqrt{x-1}", "lc", 6, 0)
    return F.render()


def s32():
    F = Frame((-4.0, 3.9), (-1.3, 4.4), 50, 50, (60, 12, 14, 12)); F.axes()
    sq(F, 1, -2, 2, 0, F.xr[0], 2)
    p = line(F, -1, 2.5, -1.9, 3.8)
    O(F)
    xt(F, 2, "2", "ct", -4, 6)
    F.lab((-3.9, 1.9), "y=\\sqrt{4-2x}", "lc")
    F.lab(p[0], "y=-x+a", "rc", -8, 4)
    return F.render()


def s33():
    F = Frame((-1.2, 14.6), (-3.7, 4.0), 30, 40, (14, 12, 60, 12)); F.axes()
    sq(F, 1, 1, 3, 0, 3, F.xr[1])
    p1 = line(F, -1 / 3, 1, -1.2, 13.2)     # (ⅰ) 점 (3, 0)을 지남
    p2 = line(F, 1 / 6, 1, -1.2, 14.6)      # (ⅱ) 접선
    O(F)
    xt(F, 3, "3", "ct", 0, 6)
    yt(F, 1, "1", "rb", -6, -6)
    F.lab(p1[1], "(\\mathrm{i})", "lc", 6, 0); F.lab(p2[1], "(\\mathrm{ii})", "lc", 6, 0)
    X, Y = F.P(11.5, 1.3)
    F.lab((11.5, 1.3), "y=\\sqrt{x-3}", "cc")
    pointer(F, (X - 50, Y - 12), (8.6, math.sqrt(5.6)), 0.3)
    return F.render()


# ---------------------------------------------------------------- 09 유형 해설
def s34():
    F = Frame((-1.3, 9.6), (-1.3, 9.9), 40, 40, (14, 12, 210, 12)); F.axes()
    sq(F, 1, 1, 5, 5, 5, 9.6)
    graph(F, lambda x: (x - 5) ** 2 + 5, 5, 7.3, False, 400)
    F.seg((-1.3, -1.3), (8.6, 8.6), LN)
    F.dashed((5, 5), (5, 0)); F.dashed((5, 5), (0, 5))
    O(F, "lt", 5, 5)
    xt(F, 5, "5", "ct", 0, 6); yt(F, 5, "5")
    F.lab((7.25, 9.75), "x=\\sqrt{y-5}+5", "lc", 8, 0)
    F.lab((8.6, 8.6), "y=x", "lt", 4, 2)
    F.lab((9.6, 5 + math.sqrt(4.6)), "y=\\sqrt{x-5}+5", "lc", 6, 0)
    return F.render()


FIGS = {"c2c11_s08.png": (g8, None, "image8"), "c2c11_q09.png": (bold(g8), None, "image9"),
        "c2c11_q11.png": (bold(q11), None, "image11"),
        "c2c11_q12.png": (bold(q12), OPT_W, "image12"), "c2c11_q13.png": (bold(q13), OPT_W, "image13"),
        "c2c11_q14.png": (bold(q14), OPT_W, "image14"), "c2c11_q15.png": (bold(q15), OPT_W, "image15"),
        "c2c11_q16.png": (bold(q16), OPT_W, "image16"),
        "c2c11_s21.png": (s21, None, "image21"), "c2c11_s22.png": (s22, None, "image22"),
        "c2c11_q27.png": (bold(q27), None, "image27"), "c2c11_q28.png": (bold(q28), None, "image28"),
        "c2c11_s30.png": (s30, None, "image30"), "c2c11_s31.png": (s31, None, "image31"),
        "c2c11_s32.png": (s32, None, "image32"), "c2c11_s33.png": (s33, None, "image33"),
        "c2c11_s34.png": (s34, None, "image34")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c11_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w, img = FIGS[name]
        W[name] = {"image": img, "doc": M.fit_shoot(name, fn, w, HERE)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
