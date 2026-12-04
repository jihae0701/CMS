# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 10단원 '유리함수' — 사용자 파일의 스캔(BMP) 그림 13개를 그림 규칙대로 다시 그림 (2026-12-04).
python 도구/그림/draw_c2c10.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c10_*.png, 문서 폭은 c2c10_widths.json
값은 문제·해설의 값을 따름. 점근선은 점선, 정의역 밖은 점선(원본과 같게), 끝점은 속 찬 점(반지름 4.2).
원본에서 화살표로 가리킨 글자(절편 등)는 같은 자리를 가는 굽은 지시선(작은 화살촉)으로.
문제 그림(q06·q20·q21)은 8·9단원 문제 그림과 같이 글씨 1.6배·선 1.4배(`draw_c2c08.bold`).
- s02 (image2, 01 대표 (1) 답·해설): y=4/(x−2)+1, 점근선 x=2, y=1, 절편 −2, −1
- s03 (image3, 01 대표 (2) 답·해설): y=(2x+1)/(x+1)=−1/(x+1)+2, 점근선 x=−1, y=2, 절편 −1/2, 1
- s04 (image4, 01 유제 (1) 답·해설): y=−2/(x+3)−1, 점근선 x=−3, y=−1, 절편 −5, −5/3
- s05 (image5, 01 유제 (2) 답·해설): y=(−3x+4)/(x−1)=1/(x−1)−3, 점근선 x=1, y=−3, 절편 4/3, −4
- q06 (image6, 04 대표 문제): y=(ax+b)/(x+c)의 그래프 — 점근선 x=−2, y=−2, (0, −3) 지남(답 y=(−2x−6)/(x+2))
- s07 (image7, 06 대표 해설): y=(2x+1)/(x−1)=3/(x−1)+2, 2≤x≤4 실선·나머지 점선, (2, 5), (4, 3), 절편 −1/2, −1
- s08 (image8, 06 유제 해설): y=(2x+5)/(2−x)=−9/(x−2)−2, 0≤x<2 또는 2<x≤5 실선, (0, 5/2), (5, −5), 절편 −5/2
- s09 (image9): y=(x+1)/(x−1)=2/(x−1)+1과 점 (1, 1)을 지나는 직선 y=mx−m+1, 절편 −1, −1
- s10 (image10): y=(x−2)/x=−2/x+1과 점 (0, 1)을 지나는 직선 y=ax+1, x절편 2
- s11 (image11): y=(2x−5)/(x−4)=3/(x−4)+2, 점근선 x=4, y=2, 절편 5/4, 5/2
- s12 (image12): y=(x+k−3)/(x−3)=k/(x−3)+1 (k>3인 모양, 그림은 k=4), 모든 사분면을 지남
- q20 (image20, 10 유형 문제): y=1/x, y=k/x (x>0) 위의 A, B, C, 직각삼각형 ABC(연노랑) — 그림은 k=3, A(1, 1)
- q21 (image21, 문제): y=4/(x−2) (x>2) 위의 점 P, 수선의 발 Q(x축), R(y축) — 그림은 P(3.5, 8/3)
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, DASH, STROKE, LN, right_mark
from draw_c2c01 import O
from draw_c2c08 import graph, bold

YELLOW = "#fff3bf"
R = 4.2                                     # 그래프 위 끝점(●) 반지름
POINT_ARROW = ('<marker id="ap" viewBox="0 0 13 10" refX="12" refY="5" markerWidth="5.2" markerHeight="4" orient="auto">'
               '<path d="M13,5 L0.5,0.3 L2.5,5 L0.5,9.7 z" fill="#000"/></marker>')


def fr(F):
    return "\\dfrac{%s}{%s}" % F


def hyp(F, f, a, dashed=False):
    """점근선 x=a의 양쪽 가지(보이는 y 범위 안만)"""
    graph(F, f, F.xr[0], a - 1e-4, dashed, 1200)
    graph(F, f, a + 1e-4, F.xr[1], dashed, 1200)


def asym(F, a=None, b=None):
    """점근선(점선): x=a, y=b — 보이는 범위 끝까지"""
    if a is not None:
        F.dashed((a, F.yr[0]), (a, F.yr[1]))
    if b is not None:
        F.dashed((F.xr[0], b), (F.xr[1], b))


def pointer(F, s, t, bend=0.3, gap=4):
    """굽은 지시선: 글자 쪽 s(화면 px)에서 점 t(수학 좌표)까지, 끝에 작은 화살촉"""
    if not any("id=\"ap\"" in e for e in F.svg):
        F.svg.append("<defs>%s</defs>" % POINT_ARROW)
    (x0, y0), (x1, y1) = s, F.P(*t)
    d = math.hypot(x1 - x0, y1 - y0)
    x1, y1 = x1 - (x1 - x0) / d * gap, y1 - (y1 - y0) / d * gap
    cx, cy = (x0 + x1) / 2 - (y1 - y0) * bend, (y0 + y1) / 2 + (x1 - x0) * bend
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.2" marker-end="url(#ap)"/>'
                 % (x0, y0, cx, cy, x1, y1))


def xt(F, x, t, anc="ct", dx=0, dy=6):
    F.lab((x, 0), t, anc, dx, dy)


def yt(F, y, t, anc="rc", dx=-6, dy=0):
    F.lab((0, y), t, anc, dx, dy)


# ---------------------------------------------------------------- 01 대표문항 (1)(2), 유제 (1)(2)
def s02():
    F = Frame((-3.4, 6.4), (-3.6, 5.2), 52, 52, (14, 12, 14, 12)); F.axes()
    asym(F, 2, 1); hyp(F, lambda x: 4 / (x - 2) + 1, 2)
    O(F, "lt", 5, 5)
    xt(F, -2, "-2", "ct", -4, 6); xt(F, 2, "2", "lt", 6, 6)
    yt(F, 1, "1", "rb", -6, -4); yt(F, -1, "-1", "rc", -8, 0)
    F.lab((6.3, 4.6), "y=" + fr(("4", "x-2")) + "+1", "rc")
    return F.render()


def s03():
    F = Frame((-4.6, 3.4), (-2.0, 5.6), 52, 52, (14, 12, 14, 12)); F.axes()
    asym(F, -1, 2); hyp(F, lambda x: -1 / (x + 1) + 2, -1)
    O(F, "lt", 5, 5)
    xt(F, -1, "-1", "rt", -6, 6)
    yt(F, 2, "2", "lb", 6, -4); yt(F, 1, "1", "rb", -6, -2)
    F.lab((-4.4, 5.1), "y=" + fr(("2x+1", "x+1")), "lc")
    X, Y = F.P(-2.9, -1.15)
    F.lab((-2.9, -1.15), "-" + fr(("1", "2")), "cc")
    pointer(F, (X + 22, Y - 8), (-0.5, 0), -0.35)
    return F.render()


def s04():
    F = Frame((-7.3, 1.7), (-5.2, 3.8), 52, 52, (14, 12, 14, 12)); F.axes()
    asym(F, -3, -1); hyp(F, lambda x: -2 / (x + 3) - 1, -3)
    O(F, "rb", -5, -5)
    xt(F, -5, "-5", "ct", 0, 6); xt(F, -3, "-3", "lt", 6, 6)
    F.lab((-7.1, 3.3), "y=-" + fr(("2", "x+3")) + "-1", "lc")
    X, Y = F.P(-1.9, -1.9)
    F.lab((-1.9, -1.9), "-1", "cc")
    pointer(F, (X + 18, Y - 8), (0, -1), -0.3)
    X, Y = F.P(1.0, -3.5)
    F.lab((1.0, -3.5), "-" + fr(("5", "3")), "cc")
    pointer(F, (X - 4, Y - 30), (0, -5 / 3), 0.3)
    return F.render()


def s05():
    F = Frame((-3.4, 5.4), (-6.2, 1.9), 52, 52, (14, 12, 14, 12)); F.axes()
    asym(F, 1, -3); hyp(F, lambda x: 1 / (x - 1) - 3, 1)
    O(F, "rt", -5, 5)
    xt(F, 1, "1", "rt", -6, 6)
    yt(F, -3, "-3", "rb", -6, -4); yt(F, -4, "-4", "rc", -8, 0)
    F.lab((5.2, 1.3), "y=" + fr(("-3x+4", "x-1")), "rc")
    X, Y = F.P(2.6, -1.25)
    F.lab((2.6, -1.25), fr(("4", "3")), "cc")
    pointer(F, (X - 16, Y - 22), (4 / 3, 0), 0.35)
    return F.render()


# ---------------------------------------------------------------- 04 대표문항 문제
def q06():
    F = Frame((-5.6, 3.6), (-6.6, 3.2), 52, 52, (14, 12, 14, 12)); F.axes()
    asym(F, -2, -2); hyp(F, lambda x: -2 / (x + 2) - 2, -2)
    O(F, "lb", 6, -5)
    xt(F, -2, "-2", "lb", 6, -6)
    yt(F, -2, "-2", "lb", 6, -4); yt(F, -3, "-3", "lt", 8, 2)
    return F.render()


# ---------------------------------------------------------------- 06 대표문항·유제 해설
def s07():
    F = Frame((-2.6, 4.9), (-1.9, 6.6), 56, 56, (14, 12, 14, 12)); F.axes()
    f = lambda x: 3 / (x - 1) + 2
    asym(F, 1, 2)
    graph(F, f, F.xr[0], 1 - 1e-4, True, 1200); graph(F, f, 1 + 1e-4, 2, True, 1200)
    graph(F, f, 2, 4); graph(F, f, 4, F.xr[1], True)
    A, B = (2, 5), (4, 3)
    F.dashed(A, (2, 0)); F.dashed(A, (0, 5)); F.dashed(B, (4, 0)); F.dashed(B, (0, 3))
    dot(F, A, R); dot(F, B, R)
    O(F, "lb", 6, -5)
    xt(F, 1, "1", "rt", -4, 6); xt(F, 2, "2", "ct", 2, 6); xt(F, 4, "4", "ct", 0, 6)
    yt(F, 5, "5"); yt(F, 3, "3"); yt(F, 2, "2", "rb", -6, -4); yt(F, -1, "-1", "lc", 8, 0)
    F.lab((4.8, 6.1), "y=" + fr(("2x+1", "x-1")), "rc")
    X, Y = F.P(-1.75, -0.85)
    F.lab((-1.75, -0.85), "-" + fr(("1", "2")), "cc")
    pointer(F, (X + 20, Y - 12), (-0.5, 0), -0.35)
    return F.render()


def s08():
    F = Frame((-4.0, 5.9), (-7.4, 6.4), 46, 40, (14, 12, 14, 12)); F.axes()
    f = lambda x: -9 / (x - 2) - 2
    asym(F, 2, -2)
    graph(F, f, F.xr[0], 0, True, 1200); graph(F, f, 0, 2 - 1e-4, False, 1200)
    graph(F, f, 2 + 1e-4, 5, False, 1200); graph(F, f, 5, F.xr[1], True)
    A, B = (0, 2.5), (5, -5)
    F.dashed(B, (5, 0)); F.dashed(B, (0, -5))
    dot(F, A, R); dot(F, B, R)
    O(F, "rt", -5, 5)
    xt(F, -2.5, "-" + fr(("5", "2")), "cb", -10, -8)
    xt(F, 2, "2", "lb", 6, -6); xt(F, 5, "5", "cb", 0, -6)
    yt(F, 2.5, fr(("5", "2")), "rc", -8, -8); yt(F, -2, "-2", "rt", -6, 4); yt(F, -5, "-5", "rc", -8, 0)
    F.lab((-3.9, -6.75), "y=" + fr(("2x+5", "2-x")), "lc")
    return F.render()


# ---------------------------------------------------------------- 07~09 해설
def s09():
    F = Frame((-3.9, 5.5), (-4.3, 5.4), 50, 50, (14, 12, 14, 12)); F.axes()
    asym(F, 1, 1); hyp(F, lambda x: 2 / (x - 1) + 1, 1)
    m = -1.15
    F.seg((-2.6, m * (-2.6) - m + 1), (4.6, m * 4.6 - m + 1), LN)
    dot(F, (1, 1), R)
    O(F, "ct", 10, 6)
    xt(F, -1, "-1", "ct", -4, 6); xt(F, 1, "1", "lt", 6, 6)
    yt(F, 1, "1", "rb", -6, -4); yt(F, -1, "-1", "rc", -8, 4)
    F.lab((5.3, 4.9), "y=" + fr(("x+1", "x-1")), "rc")
    F.lab((5.3, -3.7), "y=mx-m+1", "rc")
    return F.render()


def s10():
    F = Frame((-3.9, 5.1), (-2.8, 4.6), 52, 52, (14, 12, 14, 12)); F.axes()
    asym(F, None, 1); hyp(F, lambda x: -2 / x + 1, 0)
    F.seg((-2.4, 3.4), (3.8, -2.8), LN)
    dot(F, (0, 1), R)
    O(F)
    xt(F, 2, "2", "ct", 4, 6)
    yt(F, 1, "1", "rt", -6, 4)
    F.lab((-3.7, 4.1), "y=ax+1", "lc")
    X, Y = F.P(3.6, 3.0)
    F.lab((3.6, 3.0), "y=" + fr(("x-2", "x")), "cc")
    pointer(F, (X - 30, Y + 34), (2.9, 1 - 2 / 2.9), 0.3)
    return F.render()


def s11():
    F = Frame((-2.6, 7.6), (-3.2, 6.6), 50, 50, (14, 12, 14, 12)); F.axes()
    asym(F, 4, 2); hyp(F, lambda x: 3 / (x - 4) + 2, 4)
    O(F, "rt", -5, 5)
    xt(F, 2.5, fr(("5", "2")), "ct", -8, 6); xt(F, 4, "4", "lt", 6, 6)
    yt(F, 2, "2", "rb", -6, -4)
    F.lab((7.4, 6.0), "y=" + fr(("2x-5", "x-4")), "rc")
    X, Y = F.P(-1.6, -0.9)
    F.lab((-1.6, -0.9), fr(("5", "4")), "cc")
    pointer(F, (X + 6, Y - 30), (0, 1.25), -0.35)
    return F.render()


def s12():
    F = Frame((-3.2, 8.5), (-4.4, 6.0), 50, 50, (14, 12, 14, 12)); F.axes()
    asym(F, 3, 1); hyp(F, lambda x: 4 / (x - 3) + 1, 3)
    O(F, "lb", 6, -5)
    xt(F, 3, "3", "lt", 6, 6)
    yt(F, 1, "1", "rb", -6, -4)
    F.lab((8.4, 5.2), "y=" + fr(("x+k-3", "x-3")), "rc")
    return F.render()


# ---------------------------------------------------------------- 10 유형 문제 두 개
def q20():
    k = 3.0
    F = Frame((-0.6, 4.6), (-1.5, 4.6), 80, 80, (14, 12, 14, 12)); F.axes()
    A, B, C = (1, 1), (k, 1), (1, k)
    F.poly([A, B, C], YELLOW)
    graph(F, lambda x: 1 / x, 0.22, 4.6); graph(F, lambda x: k / x, 0.66, 4.6)
    F.seg(A, B, LN); F.seg(A, C, LN); F.seg(B, C, LN)
    right_mark(F, A, B, C, 0.2)
    O(F)
    F.pt(A, "A", "rt", -6, 6); F.pt(B, "B", "lb", 6, -4); F.pt(C, "C", "rc", -8, -4)
    F.lab((1.6, 3.95), "y=" + fr(("k", "x")), "lc")
    X, Y = F.P(2.5, -0.85)
    F.lab((2.5, -0.85), "y=" + fr(("1", "x")), "cc")
    pointer(F, (X + 40, Y - 36), (3.3, 1 / 3.3), 0.25)
    return F.render()


def q21():
    F = Frame((-0.7, 7.9), (-0.8, 7.6), 56, 56, (14, 12, 14, 12)); F.axes()
    f = lambda x: 4 / (x - 2)
    graph(F, f, 2.5, 7.9, False, 800)
    a = 3.5; P, Q, Rr = (a, f(a)), (a, 0), (0, f(a))
    F.seg(P, Q, LN); F.seg(P, Rr, LN)
    right_mark(F, Q, (0, 0), P, 0.32); right_mark(F, Rr, (0, 0), P, 0.32)
    dot(F, P, R)
    O(F)
    F.pt(P, "P", "lb", 8, -6); F.pt(Q, "Q", "ct", 0, 6); F.pt(Rr, "R", "rc", -8, 0)
    F.lab((3.3, 6.9), "y=" + fr(("4", "x-2")), "lc")
    return F.render()


FIGS = {"c2c10_s02.png": (s02, None, "image2"), "c2c10_s03.png": (s03, None, "image3"),
        "c2c10_s04.png": (s04, None, "image4"), "c2c10_s05.png": (s05, None, "image5"),
        "c2c10_q06.png": (bold(q06), None, "image6"), "c2c10_s07.png": (s07, None, "image7"),
        "c2c10_s08.png": (s08, None, "image8"), "c2c10_s09.png": (s09, None, "image9"),
        "c2c10_s10.png": (s10, None, "image10"), "c2c10_s11.png": (s11, None, "image11"),
        "c2c10_s12.png": (s12, None, "image12"), "c2c10_q20.png": (bold(q20), None, "image20"),
        "c2c10_q21.png": (bold(q21), None, "image21")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c10_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w, img = FIGS[name]
        W[name] = {"image": img, "doc": M.fit_shoot(name, fn, w, HERE)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
