# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 3단원 '도형의 이동' — 사용자 파일에 붙어 있던 스캔(BMP) 그림 23개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c03.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c03_*.png, 문서 폭은 c2c03_widths.json
값은 문제·해설의 값을 따름. 문서의 PNG 그림(image1·4·6~9·19·20·26·33~35)은 이미 같은 기준이라 그대로 둔다.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH, STROKE, LN, AX
from draw_c2c01 import O, tick, foot
from draw_c2c02 import circle, geo, ext, add, unit, darc


def axes_at(F, ox, xr, yr, xname="x", yname="y"):
    """한 그림 안에 좌표평면을 여러 개 둘 때: 원점이 (ox, 0)인 x축·y축"""
    (a, y0), (b, _) = F.P(ox + xr[0], 0), F.P(ox + xr[1], 0)
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (a, y0, b, y0, AX))
    F.labels.append((b + 0.3, y0 + 1.1, xname, 22, "rt"))
    (x0, yb), (_, yt) = F.P(ox, yr[0]), F.P(ox, yr[1])
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (x0, yb, x0, yt, AX))
    F.labels.append((x0 - 10, yt + 3.7, yname, 22, "rc"))


def shape(F, pts, ox=0.0, xs=None, ys=None, xlab="below", ylab="left", olab="rt"):
    """꼭짓점 pts(닫힌 도형)를 굵은 선으로, 꼭짓점에서 축까지 점선과 눈금 글자.
    xs/ys: 눈금을 붙일 x·y 값(None이면 꼭짓점 좌표 모두). xlab: x 눈금 글자를 축 아래(below)/위(above),
    ylab: y 눈금 글자를 축 왼쪽(left)/오른쪽(right). 원점이 (ox, 0)."""
    S = lambda p: (p[0] + ox, p[1])
    F.svg.append('<polygon points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join("%.1f,%.1f" % F.P(*S(p)) for p in pts), STROKE))
    xs = sorted({p[0] for p in pts}) if xs is None else xs
    ys = sorted({p[1] for p in pts}) if ys is None else ys
    for x in xs:
        cand = [p for p in pts if abs(p[0] - x) < 1e-9]
        if cand:
            near = min(cand, key=lambda p: abs(p[1]))
            if abs(near[1]) > 1e-9 and not (min(q[1] for q in pts) < 0 < max(q[1] for q in pts)):
                F.dashed(S((x, 0)), S(near))
        if xlab == "below":
            F.lab(S((x, 0)), M_num(x), "ct", 0, 8)
        else:
            F.lab(S((x, 0)), M_num(x), "cb", 0, -8)
    for y in ys:
        cand = [p for p in pts if abs(p[1] - y) < 1e-9]
        if cand:
            near = min(cand, key=lambda p: abs(p[0]))
            if abs(near[0]) > 1e-9 and not (min(q[0] for q in pts) < 0 < max(q[0] for q in pts)):
                F.dashed(S((0, y)), S(near))
        if ylab == "left":
            F.lab(S((0, y)), M_num(y), "rc", -8, 0)
        else:
            F.lab(S((0, y)), M_num(y), "lc", 8, 0)
    F.pt(S((0, 0)), "O", olab, -5 if olab[0] == "r" else 5, 5 if olab[1] == "t" else -5)


def M_num(v):
    return ("%d" % v) if abs(v - round(v)) < 1e-9 else ("%g" % v)


def arrow(F, p, q, wd=LN):
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                 % (F.P(*p) + F.P(*q) + (wd,)))


# ---------------------------------------------------------------- 02 유형 해설: 원 (x+1)²+(y−2)²=4 → x²+y²=4 (m=1, n=−2)
def s02():
    F = geo((-3.6, 5.6), (-2.7, 4.6), 52, (20, 16, 20, 16)); F.axes(); O(F, "lt", 5, 5)
    circle(F, (-1, 2), 2); circle(F, (0, 0), 2)
    F.dashed((-1, 0), (-1, 2))
    arrow(F, (-1, 2), (-0.08, 0.16), 2.4)
    dot(F, (-1, 2))
    F.lab((-1, 0), "-1", "ct", -8, 8); F.lab((0, 2), "2", "lc", 6, 10)
    F.lab((0.6, 3.5), "(x+1)^{2}+(y-2)^{2}=4", "lb", 0, 0)
    F.lab((1.5, -1.6), "x^{2}+y^{2}=4", "lt", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 07 대표문항 해설 (1): A(0, 2), B(6, 3), x축 위의 P, A'(0, −2)
def s07a():
    A, B, Ap = (0, 2), (6, 3), (0, -2)
    P = (2.4, 0)
    F = geo((-1.2, 7.2), (-2.9, 3.9), 46, (20, 20, 20, 16)); F.axes(); O(F, "rt", -5, 5)
    F.seg(A, P, STROKE); F.seg(P, B, STROKE); F.seg(Ap, P, LN)
    F.dashed(Ap, B)
    tick(F, A, P, 2); tick(F, Ap, P, 2)
    for p in (A, B, Ap, P):
        dot(F, p)
    F.lab(A, "2", "rc", -8, 0); F.pt(A, "A", "lb", 8, -2)
    F.lab(Ap, "-2", "rc", -8, 0); F.pt(Ap, "A'", "lt", 8, 2)
    F.pt(P, "P", "ct", 2, 8)
    F.lab(B, r"\mathrm{B}(6,\ 3)", "cb", 0, -8)
    return F.render()


# ---------------------------------------------------------------- 07 유제 해설: A(2, 3), B(6, 1), A'(−2, 3), B'(6, −1), P(0, 2), Q(4, 0)
def s07b():
    A, B, Ap, Bp, P, Q = (2, 3), (6, 1), (-2, 3), (6, -1), (0, 2), (4, 0)
    F = geo((-3.4, 7.4), (-2.0, 4.2), 46, (20, 16, 20, 16)); F.axes(); O(F, "rt", -5, 5)
    F.seg(A, P, STROKE); F.seg(P, Q, STROKE); F.seg(Q, B, STROKE)
    F.seg(Ap, P, LN); F.seg(Q, Bp, LN)
    F.dashed(Ap, A); F.dashed(B, Bp)
    tick(F, A, P, 1); tick(F, Ap, P, 1); tick(F, Q, B, 2); tick(F, Q, Bp, 2)
    for p in (A, B, Ap, Bp, P, Q):
        dot(F, p)
    F.lab(A, r"\mathrm{A}(2,\ 3)", "lb", 4, -6)
    F.lab(Ap, r"\mathrm{A'}(-2,\ 3)", "cb", 0, -8)
    F.lab(B, r"\mathrm{B}(6,\ 1)", "cb", 0, -8)
    F.lab(Bp, r"\mathrm{B'}(6,\ -1)", "ct", 0, 8)
    F.pt(P, "P", "rt", -8, 6); F.pt(Q, "Q", "ct", -6, 8)
    return F.render()


# ---------------------------------------------------------------- 08 유제 문제: f(x, y)=0 (꼭짓점 (1, 1), (1, 2), (2, 2))
T0 = [(1, 1), (1, 2), (2, 2)]


def p08():
    F = geo((-0.7, 3.0), (-0.7, 3.0), 60, (20, 16, 20, 16)); F.axes()
    shape(F, T0)
    F.lab((1.0, 2.2), "f(x,\\ y)=0", "lb", 0, 0)
    return F.render()


def two(left, right, xl, xr_, yr, sep=1.6):
    """⇒로 이은 두 좌표평면. left/right: (꼭짓점, 옵션)"""
    w = xr_[1] - xr_[0]
    off = w + sep
    F = geo((xl[0], xl[1] + sep + (xr_[1] - xr_[0])), yr, 46, (20, 16, 20, 16))
    axes_at(F, 0, xl, yr); shape(F, left[0], 0, **left[1])
    ox = xl[1] + sep - xr_[0]
    axes_at(F, ox, xr_, yr); shape(F, right[0], ox, **right[1])
    F.lab((xl[1] + sep / 2, yr[1] / 2 + 0.3), r"\Rightarrow", "cc", 0, 0, 30)
    return F.render()


# ---------------------------------------------------------------- 08 유제 해설: 직선 y=x 대칭 → y축 대칭 → y축 방향 1 평행이동
def s08a():
    return two((T0, {}), ([(1, 1), (2, 1), (2, 2)], {}), (-0.7, 3.0), (-0.7, 3.0), (-0.7, 3.0))


def s08b():
    return two(([(1, 1), (2, 1), (2, 2)], {}), ([(-1, 1), (-2, 1), (-2, 2)], {"ylab": "right", "olab": "lt"}),
               (-0.7, 3.0), (-3.0, 1.1), (-0.7, 3.0))


def s08c():
    return two(([(-1, 1), (-2, 1), (-2, 2)], {"ylab": "right", "olab": "lt"}), ([(-1, 2), (-2, 2), (-2, 3)], {"ylab": "right", "olab": "lt"}),
               (-3.0, 1.1), (-3.0, 1.1), (-0.7, 3.7))


# ---------------------------------------------------------------- 08 유제 선택지 ①~⑤ (모두 같은 크기)
def ch(pts, xr, yr, **kw):
    def f():
        F = geo(xr, yr, 60, (20, 16, 20, 16)); F.axes()
        shape(F, pts, **kw)
        return F.render()
    return f


C1 = ch([(1, 1), (2, 1), (2, 2)], (-0.8, 3.2), (-0.7, 3.1))
C2 = ch([(-2, 1), (-2, 2), (-1, 1)], (-3.2, 0.8), (-0.7, 3.1), ylab="right", olab="lt")
C3 = ch([(-2, 2), (-2, 3), (-1, 2)], (-3.2, 0.8), (-0.6, 3.2), ylab="right", olab="lt")
C4 = ch([(-2, -1), (-1, -1), (-1, -2)], (-3.2, 0.8), (-3.1, 0.7), xlab="above", ylab="right", olab="lt")
C5 = ch([(1, -1), (2, -1), (2, -2)], (-0.8, 3.2), (-3.1, 0.7), xlab="above", olab="rt")


# ---------------------------------------------------------------- 10 유형 해설: A(4, 3)를 y=2x 대칭 → A'(0, 5), B(6, 1) → B'(6, −1)
def s10a():
    A, Ap, B, Bp = (4, 3), (0, 5), (6, 1), (6, -1)
    P, Q = (5 / 3, 10 / 3), (5, 0)
    Mm = (2, 4)
    F = geo((-1.0, 7.6), (-2.0, 6.4), 46, (20, 16, 20, 16)); F.axes(); O(F, "rt", -5, 5)
    F.seg((-0.9, -1.8), (3.1, 6.2), LN)
    F.seg(A, P, STROKE); F.seg(P, Q, STROKE); F.seg(Q, B, STROKE)
    F.seg(Ap, P, LN); F.seg(Q, Bp, LN)
    F.dashed(A, Ap); F.dashed(B, Bp)
    right_mark(F, Mm, A, (3, 6), 0.22)
    tick(F, Ap, Mm, 1); tick(F, Mm, A, 1)
    tick(F, B, (6, 0), 2); tick(F, (6, 0), Bp, 2)
    right_mark(F, (6, 0), B, (7, 0), 0.22)
    for p in (A, Ap, B, Bp, P, Q):
        dot(F, p)
    F.lab(A, r"\mathrm{A}(4,\ 3)", "lc", 10, 0)
    F.lab(Ap, r"\mathrm{A'}(0,\ 5)", "lb", 8, -6)
    F.lab(B, r"\mathrm{B}(6,\ 1)", "cb", 0, -10)
    F.lab(Bp, r"\mathrm{B'}(6,\ -1)", "ct", 0, 8)
    F.pt(P, "P", "rc", -10, 4); F.pt(Q, "Q", "ct", -10, 8)
    F.lab((3.1, 6.2), "y=2x", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 10 유형 해설: A(0, 5), B(6, 3), B'(6, −3), P(a, 0), (α, 0)  (원본처럼 x축만)
def s10b():
    A, B, Bp = (0, 5), (6, 3), (6, -3)
    al = 15 / 4
    P = (1.6, 0)
    F = geo((-1.0, 8.0), (-3.9, 6.0), 44, (20, 16, 20, 16)); F.xaxis(-1.0, 8.0)
    F.seg(A, Bp, STROKE)
    F.dashed(A, P); F.dashed(P, B); F.dashed(B, Bp)
    tick(F, B, (6, 0), 2); tick(F, (6, 0), Bp, 2)
    right_mark(F, (6, 0), B, (7, 0), 0.25)
    for p in (A, B, Bp, P, (al, 0)):
        dot(F, p)
    F.lab(A, r"\mathrm{A}(0,\ 5)", "lb", 6, -6)
    F.lab(B, r"\mathrm{B}(6,\ 3)", "lb", 8, -4)
    F.lab(Bp, r"\mathrm{B'}(6,\ -3)", "lt", 8, 4)
    F.pt(P, "P", "ct", 0, 8)
    F.lab((al, 0), r"(\alpha,\ 0)", "lb", 8, -6)
    return F.render()


# ---------------------------------------------------------------- 10 유형: 두 원 O₁(0, 3) r2, O₂(12, 6) r4, x축 위의 P (P(4, 0), A(1.6, 1.8), B(8.8, 3.6))
O1, O2, O3 = (0, 3), (12, 6), (12, -6)
uu = (0.8, -0.6)
PA, PP, PB = (1.6, 1.8), (4, 0), (8.8, 3.6)
PBp = (8.8, -3.6)


def s10c():
    F = geo((-2.6, 17.6), (-10.6, 11.2), 22, (20, 16, 20, 16)); F.axes(); O(F, "rt", -5, 5)
    circle(F, O1, 2); circle(F, O2, 4); circle(F, O3, 4)
    F.dashed(O1, O2); F.dashed(O1, O3); F.dashed(O2, O3); F.dashed(O2, PB)
    F.seg(PA, PB, STROKE); F.seg(PB, PP, STROKE); F.seg(PA, PP, STROKE)
    right_mark(F, (12, 0), (11, 0), O2, 0.7)
    for p in (O1, O2, O3, PA, PB, PBp, PP):
        dot(F, p)
    F.pt(O1, r"O_{1}", "rc", -9, 0); F.pt(O2, r"O_{2}", "lb", 8, -4); F.pt(O3, r"O_{3}", "lt", 8, 4)
    F.pt(PA, "A", "ct", -4, 8); F.pt(PB, "B", "rc", -12, -9); F.pt(PBp, "B'", "rt", -8, 4); F.pt(PP, "P", "ct", 0, 8)
    F.pt((12, 0), "H", "lb", 8, -4)
    F.leader((1.0, 3 + math.sqrt(3)), (1.3, 7.4)); F.lab((1.3, 7.4), "x^{2}+(y-3)^{2}=4", "lb", 2, 0)
    F.lab((3.6, 10.4), "(x-12)^{2}+(y-6)^{2}=16", "lc", 0, 0)
    return F.render()


def p10c():
    F = geo((-2.6, 17.6), (-1.6, 11.2), 22, (20, 16, 20, 16)); F.axes(); O(F, "rt", -5, 5)
    circle(F, O1, 2); circle(F, O2, 4)
    F.seg(PA, PB, STROKE); F.seg(PB, PP, STROKE); F.seg(PA, PP, STROKE)
    for p in (PA, PB, PP):
        dot(F, p)
    F.pt(PA, "A", "ct", -4, 8); F.pt(PB, "B", "rc", -12, -9); F.pt(PP, "P", "ct", 0, 8)
    F.leader((1.0, 3 + math.sqrt(3)), (1.3, 7.4)); F.lab((1.3, 7.4), "x^{2}+(y-3)^{2}=4", "lb", 2, 0)
    F.lab((3.6, 10.4), "(x-12)^{2}+(y-6)^{2}=16", "lc", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 04 유형 문제: f(x, y)=0 ((0, 2)와 (4, 0)을 잇는 선분)
def p04a():
    F = geo((-0.8, 5.2), (-0.8, 3.0), 50, (20, 16, 20, 16)); F.axes(); O(F, "rt", -5, 5)
    F.seg((0, 2), (4, 0), STROKE)
    F.lab((0, 2), "2", "rc", -8, 0); F.lab((4, 0), "4", "ct", 0, 8)
    F.lab((2.0, 1.4), "f(x,\\ y)=0", "lb", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 04 유형 문제: f(x, y)=0 (직사각형 1≤x≤3, 1≤y≤2) 과 선택지 ①~⑤
R0 = [(1, 1), (3, 1), (3, 2), (1, 2)]


def p04b():
    F = geo((-0.8, 4.0), (-0.8, 3.0), 56, (20, 16, 20, 16)); F.axes()
    shape(F, R0)
    return F.render()


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


D1 = ch(rect(-1, 1, 1, 2), (-2.1, 2.1), (-0.9, 3.1), olab="rt")
D2 = ch(rect(-3, -1, 1, 2), (-3.6, 0.6), (-0.9, 3.1), ylab="right", olab="lt")
D3 = ch(rect(-2, -1, 0, 2), (-3.1, 1.1), (-0.9, 3.1), ys=[2], ylab="right", olab="lt")
D4 = ch(rect(-2, -1, -3, -1), (-3.1, 1.1), (-3.5, 0.5), xlab="above", ylab="right", olab="lt")
D5 = ch(rect(2, 3, -3, -1), (-0.9, 3.3), (-3.5, 0.5), xlab="above", olab="rt")


FIGS = {"c2c03_s02.png": (s02, None), "c2c03_s07a.png": (s07a, None), "c2c03_s07b.png": (s07b, None),
        "c2c03_p08.png": (p08, None), "c2c03_s08a.png": (s08a, None), "c2c03_s08b.png": (s08b, None), "c2c03_s08c.png": (s08c, None),
        "c2c03_c1.png": (C1, 10000), "c2c03_c2.png": (C2, 10000), "c2c03_c3.png": (C3, 10000), "c2c03_c4.png": (C4, 10000), "c2c03_c5.png": (C5, 10000),
        "c2c03_s10a.png": (s10a, None), "c2c03_s10b.png": (s10b, None), "c2c03_s10c.png": (s10c, 13000), "c2c03_p10c.png": (p10c, 15000),
        "c2c03_p04a.png": (p04a, None), "c2c03_p04b.png": (p04b, None),
        "c2c03_d1.png": (D1, 9200), "c2c03_d2.png": (D2, 9200), "c2c03_d3.png": (D3, 9200), "c2c03_d4.png": (D4, 9200), "c2c03_d5.png": (D5, 9200)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c03_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
