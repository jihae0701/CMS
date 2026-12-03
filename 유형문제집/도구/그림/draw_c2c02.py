# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 2단원 '원의 방정식' — 사용자 파일에 붙어 있던 스캔(BMP) 그림 19개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c02.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c02_*.png, 문서 폭은 c2c02_widths.json
값은 해설의 값을 따름(문자가 남는 그림은 해설의 답으로 그림: image2 k=20, image16 k=−9, image5 k=2√3, image10 k=5, image12 k=2, image17 a=0·b=1, image23 k=10).
좌표축이 없던 원본 그림은 축 없이 그림. 문서의 PNG 그림(image3·11·13·14·18·19·21·27)은 이미 같은 기준이라 그대로 둔다.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, dim_arc, DASH, STROKE, LN
from draw_c2c01 import O, tick, foot, flat_arc


def circle(F, c, r, wd=STROKE, extra=""):
    t = [i / 360 * 2 * math.pi for i in range(361)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" %s/>'
                 % (" ".join("%.1f,%.1f" % F.P(c[0] + r * math.cos(a), c[1] + r * math.sin(a)) for a in t), wd, extra))


def arc(F, c, r, a0, a1, wd=STROKE):
    t = [a0 + (a1 - a0) * i / 180 for i in range(181)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"/>'
                 % (" ".join("%.1f,%.1f" % F.P(c[0] + r * math.cos(a), c[1] + r * math.sin(a)) for a in t), wd))


def ext(p, q, a=0.0, b=0.0):
    """선분 pq를 p 쪽으로 a배, q 쪽으로 b배 늘인 두 끝점"""
    d = (q[0] - p[0], q[1] - p[1])
    return (p[0] - d[0] * a, p[1] - d[1] * a), (q[0] + d[0] * b, q[1] + d[1] * b)


def add(p, v, k=1.0):
    return (p[0] + v[0] * k, p[1] + v[1] * k)


def unit(p, q):
    d = (q[0] - p[0], q[1] - p[1]); n = math.hypot(*d)
    return (d[0] / n, d[1] / n)


def tangent_pts(C, r, A):
    """점 A에서 원(C, r)에 그은 두 접선의 접점"""
    d = math.hypot(A[0] - C[0], A[1] - C[1])
    base = math.atan2(A[1] - C[1], A[0] - C[0]); a = math.acos(r / d)
    return [(C[0] + r * math.cos(base + s * a), C[1] + r * math.sin(base + s * a)) for s in (1, -1)]


def darc(F, p, q, label, side, chars=None, bulge=None, kmin=0.2, size=M.FONT):
    """dim_arc와 같은 약속(가운데를 끊은 점선 호, 선분 길이의 0.2배 이상 휨)인데 글자 크기를 보이는 글자 수(chars)로 잰다.
    휨은 글자가 선분에서 8px 넘게 떨어질 만큼 이상, 끊는 길이는 글자 둘레 8px 넘게 비울 만큼으로 잡는다.
    bulge를 주면 그 값을 쓰되 위의 최소값보다 작아지지는 않는다."""
    (x1, y1), (x2, y2) = F.P(*p), F.P(*q)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    c, s_ = abs(dx) / n, abs(dy) / n
    w = (chars or len(label)) * 0.6 * size
    h = size * (1.9 if "dfrac" in label else 0.8)
    need = (w * s_ + h * c) / 2 + 11
    b = max(need, bulge if bulge is not None else max(16, kmin * n))
    nx, ny = -dy / n * side, dx / n * side
    cx, cy = mx + nx * 2 * b, my + ny * 2 * b
    dash = 'fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5,4"'
    B = lambda t: ((1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2)
    def sub(t0, t1):
        a, e = B(t0), B(t1)
        d0 = (2 * (1 - t0) * (cx - x1) + 2 * t0 * (x2 - cx), 2 * (1 - t0) * (cy - y1) + 2 * t0 * (y2 - cy))
        hh = (t1 - t0) / 2
        cc = (a[0] + d0[0] * hh, a[1] + d0[1] * hh)
        return '<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" %s/>' % (a + cc + e + (dash,))
    Mid = B(0.5)
    half = min((w / 2 + 11) / max(c, 1e-6), (h / 2 + 11) / max(s_, 1e-6))
    t = 0.5
    while t > 0.04 and math.hypot(B(t)[0] - Mid[0], B(t)[1] - Mid[1]) < half:
        t -= 0.002
    F.svg.append(sub(0, t)); F.svg.append(sub(1 - t, 1))
    F.labels.append((Mid[0], Mid[1], label, size, "cc", "dim"))

def geo(xr, yr, s=60, m=(20, 20, 20, 20)):
    return Frame(xr, yr, s, s, m)


# ---------------------------------------------------------------- 04 대표문항 해설: 두 원의 공통현 (k=20, OM=2, PM=4)
def common_chord(R1, d, xm, ym, ticks=True, mlab_leader=True):
    Oc, Oc2, Mp = (0, 0), (d, 0), (xm, 0)
    P, Q = (xm, ym), (xm, -ym)
    R2 = math.hypot(d - xm, ym)
    lo = min(-R1, d - R2) - 0.3; hi = max(R1, d + R2) + 0.3
    F = geo((lo, hi), (-max(R1, R2) - 0.4, max(R1, R2) + 0.4), 34, (30, 30, 30, 30))
    circle(F, Oc, R1); circle(F, Oc2, R2)
    F.seg((xm, ym + 0.9), (xm, -ym - 0.9), STROKE)
    F.seg(Oc, Oc2, LN); F.seg(Oc, P, LN)
    right_mark(F, Mp, P, Oc2, 0.35)
    if ticks:
        tick(F, P, Mp, 2); tick(F, Mp, Q, 2)
    for p in (Oc, Oc2):
        dot(F, p)
    F.pt(Oc, "O", "rc", -10, 0); F.pt(Oc2, "O'", "lc", 10, 0)
    F.pt(P, "P", "rb", -8, -6); F.pt(Q, "Q", "rt", -8, 6)
    return F, Mp


def s2():
    F, Mp = common_chord(math.sqrt(20), 5, 2, 4)
    F.leader(Mp, (2.9, -1.5)); F.pt((2.9, -1.5), "M", "lt", 2, 0)
    return F.render()


def s16():
    # x²+y²=4 (r=2)와 중심 (−3/2, 2)인 원(k=−9, 반지름 √15.25)을 중심선이 가로가 되도록 놓음: OO'=5/2, OM=1, PM=√3
    F, Mp = common_chord(2, 2.5, 1, math.sqrt(3))
    F.pt(Mp, "M", "lt", 10, 8)
    return F.render()


# ---------------------------------------------------------------- 06 대표문항(1) 해설: 원 x²+y²=5 위의 점 P(2, 1)에서의 접선
def s4():
    P = (2, 1)
    F = geo((-2.7, 3.9), (-2.8, 3.1), 62)
    r = math.sqrt(5)
    circle(F, (0, 0), r)
    t = (-1, 2)
    a, b = add(P, t, -0.95), add(P, t, 0.85)
    F.seg(a, b, LN); F.seg((0, 0), P, LN)
    right_mark(F, P, (0, 0), b, 0.22)
    dot(F, (0, 0)); dot(F, P)
    F.lab((0, 0), r"\mathrm{O}(0,\ 0)", "ct", 0, 10)
    F.lab(P, r"\mathrm{P}(2,\ 1)", "lc", 12, -4)
    return F.render()


# ---------------------------------------------------------------- 08 대표문항 해설: x²+y²=10, y=−x+k (k=2√3), 현 AB=4
def s5():
    k = 2 * math.sqrt(3); r = math.sqrt(10)
    xa, xb = (k - math.sqrt(20 - k * k)) / 2, (k + math.sqrt(20 - k * k)) / 2
    A, B, H = (xa, k - xa), (xb, k - xb), (k / 2, k / 2)
    F = geo((-3.6, 4.4), (-4.4, 4.6), 52, (60, 50, 20, 40))
    circle(F, (0, 0), r)
    a, b = ext(A, B, 0.55, 0.55)
    F.seg(a, b, LN)
    F.seg((0, 0), A, LN); F.seg((0, 0), B, LN); F.seg((0, 0), H, LN)
    right_mark(F, H, (0, 0), B, 0.28)
    tick(F, A, H, 2); tick(F, H, B, 2)
    darc(F, (0, 0), A, r"\sqrt{10}", -1, 3)
    darc(F, A, B, "4", -1, 1, 14)
    dot(F, (0, 0))
    F.pt((0, 0), "O", "ct", 0, 10); F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "lc", 10, 6); F.pt(H, "H", "lt", 4, 8)
    F.lab(a, "y=-x+k", "rb", -2, -4)
    F.lab((0, -r), "x^{2}+y^{2}=10", "ct", 0, 10)
    return F.render()


# ---------------------------------------------------------------- 08 유제 해설: x²+y²=9, 4x+3y−5=0, OH=1, AH=2√2
def s6():
    H = (0.8, 0.6); u = (0.6, -0.8); h = 2 * math.sqrt(2)
    A, B = add(H, u, -h), add(H, u, h)
    F = geo((-3.6, 4.4), (-3.7, 4.8), 52, (20, 30, 20, 40))
    circle(F, (0, 0), 3)
    a, b = ext(A, B, 0.22, 0.3)
    F.seg(a, b, LN)
    F.seg((0, 0), A, LN); F.seg((0, 0), B, LN); F.seg((0, 0), H, LN)
    right_mark(F, H, (0, 0), B, 0.28)
    tick(F, A, H, 2); tick(F, H, B, 2)
    darc(F, (0, 0), A, "3", -1, 1)
    dot(F, (0, 0))
    F.pt((0, 0), "O", "ct", 0, 10); F.pt(A, "A", "rb", -6, -8); F.pt(B, "B", "lc", 10, 6); F.pt(H, "H", "lb", 8, -4)
    F.lab(a, "4x+3y-5=0", "lb", 4, -6)
    F.lab((0, -3), "x^{2}+y^{2}=9", "ct", 0, 10)
    return F.render()


# ---------------------------------------------------------------- 11 대표문항 해설: C(3, 4), 반지름 1, A(2, 1), 접점 P(2, 4)
def s7():
    C, A, P = (3, 4), (2, 1), (2, 4)
    F = geo((1.0, 5.2), (0.4, 5.6), 92, (20, 50, 20, 16))
    circle(F, C, 1)
    F.seg(P, C, LN); F.seg(P, A, LN); F.seg(A, C, LN)
    right_mark(F, P, C, A, 0.14)
    darc(F, P, C, "1", 1, 1)
    for p in (A, C):
        dot(F, p)
    F.pt(P, "P", "rc", -10, 0)
    F.lab(C, r"\mathrm{C}(3,\ 4)", "cb", 6, -10)
    F.lab(A, r"\mathrm{A}(2,\ 1)", "lc", 10, 2)
    F.lab((3, 5), "(x-3)^{2}+(y-4)^{2}=1", "cb", 0, -10)
    return F.render()


# ---------------------------------------------------------------- 11 유제 해설: C(−2, 1), 반지름 2, A(4, 5), 접점 P
def s8():
    C, A = (-2, 1), (4, 5)
    P = max(tangent_pts(C, 2, A), key=lambda p: p[1] - p[0] * 0.3)
    F = geo((-4.6, 5.6), (-1.9, 6.0), 46, (20, 20, 20, 40))
    circle(F, C, 2)
    F.seg(P, A, LN); F.seg(C, A, LN); F.seg(C, P, LN)
    right_mark(F, P, C, A, 0.3)
    darc(F, C, P, "2", 1, 1)
    for p in (A, C):
        dot(F, p)
    F.pt(P, "P", "cb", -4, -10)
    F.lab(C, r"\mathrm{C}(-2,\ 1)", "ct", 8, 8)
    F.lab(A, r"\mathrm{A}(4,\ 5)", "cb", 0, -10)
    F.lab((-2, -1), "(x+2)^{2}+(y-1)^{2}=4", "ct", 0, 10)
    return F.render()


# ---------------------------------------------------------------- 12 대표문항 해설: 중심 (2, 0), 반지름 √2, 직선 y=x+4
def s9():
    C, Fo = (2, 0), (-1, 3)
    u = unit(Fo, C)
    P1, P2 = add(C, u, -math.sqrt(2)), add(C, u, math.sqrt(2))
    F = geo((-3.0, 5.4), (-2.2, 5.2), 52, (20, 30, 20, 40))
    circle(F, C, math.sqrt(2))
    a, b = (-2.6, 1.4), (1.0, 5.0)
    F.seg(a, b, LN)
    F.seg(Fo, P2, LN)
    right_mark(F, Fo, b, C, 0.25)
    darc(F, Fo, C, r"3\sqrt{2}", -1, 3)
    darc(F, P1, C, r"\sqrt{2}", 1, 2, 16)
    darc(F, C, P2, r"\sqrt{2}", 1, 2, 16)
    for p in (P1, C, P2):
        dot(F, p)
    F.pt(P1, "P", "rb", -8, -4); F.pt(P2, "P", "lt", 8, 2)
    F.leader(C, (3.6, 1.2)); F.lab((3.6, 1.2), r"(2,\ 0)", "lc", 2, 0)
    F.lab(b, "y=x+4", "lb", 2, -2)
    F.leader((2 - 1.0, -1.0), (0.4, -1.7)); F.lab((0.4, -1.7), "x^{2}+y^{2}-4x+2=0", "ct", 0, 4)
    return F.render()


# ---------------------------------------------------------------- 12 유제 해설: 중심 (1, −2), 반지름 2√2, 직선 x−y+k=0 (k=5)
def s10():
    C, Fo = (1, -2), (-3, 2)
    r = 2 * math.sqrt(2)
    u = unit(Fo, C)
    P = add(C, u, -r)
    F = geo((-5.0, 4.4), (-5.4, 4.0), 40, (20, 50, 30, 40))
    circle(F, C, r)
    a, b = (-5.0, 0.0), (-1.0, 4.0)
    F.seg(a, b, LN)
    F.seg(Fo, C, LN)
    right_mark(F, Fo, b, C, 0.32)
    darc(F, Fo, C, r"\dfrac{|k+3|}{\sqrt{2}}", -1, 4, 120)
    darc(F, P, C, r"2\sqrt{2}", 1, 3)
    dot(F, P); dot(F, C)
    F.pt(P, "P", "rb", -8, -6)
    F.lab(C, r"(1,\ -2)", "lt", 8, 6)
    F.lab(b, "x-y+k=0", "lb", 2, -2)
    F.lab((1, -2 - r), "(x-1)^{2}+(y+2)^{2}=8", "ct", 0, 10)
    return F.render()


# ---------------------------------------------------------------- 01 유형 해설: 중심 (5, −4), 반지름 3 (k=2), 제4사분면
def s12():
    C = (5, -4)
    F = Frame((-1.5, 9.2), (-8.2, 1.4), 40, 40, (30, 16, 20, 12)); F.axes(); O(F)
    circle(F, C, 3)
    F.dashed(C, (5, 0)); F.dashed(C, (0, -4))
    dot(F, C)
    F.lab((5, 0), "5", "cb", 0, -6); F.lab((0, -4), "-4", "rc", -6, 0)
    F.lab(C, r"(5,\ -4)", "lt", 6, 6)
    return F.render()


# ---------------------------------------------------------------- 04 유형 해설: A(−1, 1), B(2, 1), C(3, 1), 반지름 2, 접점 P
def s15():
    A, B, C = (-1, 1), (2, 1), (3, 1)
    P = (2, 1 + math.sqrt(3))
    F = Frame((-1.9, 5.8), (-0.9, 3.6), 58, 58, (20, 16, 20, 12)); F.axes(); O(F)
    circle(F, C, 2)
    F.seg(A, C, STROKE); F.seg(A, P, STROKE); F.seg(P, C, STROKE)
    right_mark(F, P, A, C, 0.2)
    darc(F, P, C, "2", 1, 1)
    for x in (-1, 2, 3):
        F.dashed((x, 1), (x, 0))
    for p in (A, B, C):
        dot(F, p)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "cb", -10, -6); F.pt(C, "C", "lb", 8, -4); F.pt(P, "P", "cb", 0, -10)
    F.lab((-1, 0), "-1", "ct", 0, 6); F.lab((2, 0), "2", "ct", 0, 6); F.lab((3, 0), "3", "ct", 6, 6)
    F.lab((0, 1), "1", "lt", 6, 6)
    return F.render()


# ---------------------------------------------------------------- 05 유형 해설: 두 원이 (1, 1)에서 둘레를 이등분 (a=0, b=1)
def s17():
    C1, C2 = (0, 1), (1, 1)
    r1 = math.sqrt(5)
    F = geo((-2.6, 3.4), (-1.6, 3.6), 70, (30, 30, 30, 16))
    circle(F, C1, r1); circle(F, C2, 2)
    F.seg((1, 3), (1, -1), LN)
    dot(F, C2)
    F.lab(C2, r"(1,\ 1)", "rc", -10, 0)
    F.lab((C1[0] + r1 * math.cos(2.2), C1[1] + r1 * math.sin(2.2)), r"\text{㉠}", "rb", -4, -4)
    F.lab((C2[0] + 2 * math.cos(0.75), C2[1] + 2 * math.sin(0.75)), r"\text{㉡}", "lb", 6, -4)
    return F.render()


# ---------------------------------------------------------------- 08 유형 문제: 태극 문양(반지름 2인 원, 반지름 1인 반원 두 개)
def p20():
    # 사용자가 보낸 그림(2026-12-03)대로: 축 ±2.9 안팎, x축 눈금 글자는 모두 축 아래, y축 눈금 글자는 축 왼쪽, O는 왼쪽 위
    F = Frame((-2.85, 2.9), (-2.9, 3.35), 70, 70, (20, 16, 20, 12)); F.axes()
    circle(F, (0, 0), 2)
    arc(F, (1, 0), 1, 0, math.pi)
    arc(F, (-1, 0), 1, math.pi, 2 * math.pi)
    dot(F, (-1, 0)); dot(F, (1, 0))
    F.pt((0, 0), "O", "rb", -10, -8)
    F.lab((-2, 0), "-2", "rt", -6, 8); F.lab((-1, 0), "-1", "ct", 0, 8)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "lt", 6, 8)
    F.lab((0, 2), "2", "rb", -10, -10); F.lab((0, -2), "-2", "rt", -10, 10)
    return F.render()


# ---------------------------------------------------------------- 08 유형 해설: 중심 C, 반지름 2, 현 AB, CH=AH=√2
def s22():
    s2_ = math.sqrt(2)
    C, A, B, H = (0, s2_), (-s2_, 0), (s2_, 0), (0, 0)
    F = geo((-2.5, 2.5), (-0.9, 3.7), 70, (20, 20, 20, 16))
    circle(F, C, 2)
    F.seg((-2.5, 0), (2.5, 0), LN)
    F.seg(C, A, LN); F.seg(C, B, LN); F.seg(C, H, LN)
    right_mark(F, H, C, B, 0.22)
    tick(F, A, H, 2); tick(F, H, B, 2)
    dot(F, C)
    F.pt(C, "C", "cb", 0, -10); F.pt(A, "A", "rt", -6, 6); F.pt(B, "B", "lt", 6, 6); F.pt(H, "H", "ct", -6, 6)
    return F.render()


# ---------------------------------------------------------------- 08 유형 해설: C(2, 1), 반지름 3, y=−2x+k (k=10), 현 AB=4
def s23():
    C, H = (2, 1), (4, 2)
    u = (1 / math.sqrt(5), -2 / math.sqrt(5))
    A, B = add(H, u, -2), add(H, u, 2)
    F = geo((-1.4, 6.6), (-2.4, 5.4), 52, (20, 50, 20, 16))
    circle(F, C, 3)
    a, b = ext(A, B, 0.45, 0.35)
    F.seg(a, b, STROKE)
    F.seg(C, A, LN); F.seg(C, H, LN)
    right_mark(F, H, C, B, 0.25)
    tick(F, A, H, 2); tick(F, H, B, 2)
    darc(F, C, A, "3", -1, 1)
    darc(F, A, H, "2", 1, 1, 24); darc(F, H, B, "2", 1, 1, 24)
    dot(F, C)
    F.lab(C, r"\mathrm{C}(2,\ 1)", "ct", 0, 10)
    F.pt(A, "A", "lb", 6, -4); F.pt(B, "B", "lc", 10, 0)
    F.leader(H, (5.0, 2.9)); F.pt((5.0, 2.9), "H", "lc", 4, 0)
    F.lab(a, "y=-2x+k", "rb", -2, -4)
    return F.render()


# ---------------------------------------------------------------- 09 유형 해설: C(−2, −1), 반지름 2, P(3, 2), 접점 T
def s24():
    C, P = (-2, -1), (3, 2)
    T = min(tangent_pts(C, 2, P), key=lambda p: p[1])
    F = geo((-4.4, 4.6), (-3.4, 3.0), 50, (20, 16, 20, 16))
    circle(F, C, 2)
    F.seg(C, P, LN); F.seg(C, T, LN); F.seg(T, P, LN)
    right_mark(F, T, C, P, 0.28)
    dot(F, C); dot(F, P)
    F.pt(C, "C", "rb", -6, -6); F.pt(T, "T", "ct", 0, 10)
    F.lab(P, r"\mathrm{P}(3,\ 2)", "cb", 0, -10)
    return F.render()


# ---------------------------------------------------------------- 09 유형 해설: C(0, 1), 반지름 √5, A(2, −3), 두 접선이 이루는 각 60°
def s25():
    C, A = (0, 1), (2, -3)
    r = math.sqrt(5)
    B, D = sorted(tangent_pts(C, r, A), key=lambda p: -p[0])
    F = Frame((-3.6, 4.6), (-4.4, 4.0), 48, 48, (20, 16, 60, 40)); F.axes(); O(F, "lt", 6, 5)
    circle(F, C, r)
    for T in (B, D):
        F.seg(ext(A, T, 0, 0.45)[0], ext(A, T, 0, 0.45)[1], LN)
        F.seg(C, T, LN)
        right_mark(F, T, C, A, 0.3)
    F.seg(C, A, LN)
    X, Y = F.P(*A)
    for T, side, L in ((B, 0, (3.2, -1.9)), (D, 1, (-0.5, -3.6))):
        a1 = math.atan2(-(T[1] - A[1]), T[0] - A[0]); a2 = math.atan2(-(C[1] - A[1]), C[0] - A[0])
        rr = 46
        F.svg.append('<path d="M%.1f,%.1f A%d,%d 0 0,%d %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6"/>'
                     % (X + rr * math.cos(a1), Y + rr * math.sin(a1), rr, rr, side, X + rr * math.cos(a2), Y + rr * math.sin(a2)))
        am = (a1 + a2) / 2
        Lx, Ly = F.P(*L)
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"/>'
                     % (X + rr * math.cos(am), Y + rr * math.sin(am), Lx, Ly))
        F.labels.append((Lx + (4 if side == 0 else -4), Ly, r"30^{\circ}", M.FONT, "lc" if side == 0 else "rc"))
    dot(F, C); dot(F, A)
    F.pt(C, "C", "rb", -8, -4); F.lab((0, 1), "1", "lb", 6, -6)
    F.pt(B, "B", "lc", 10, 0); F.pt(D, "D", "rt", -6, 6)
    F.lab(A, r"\mathrm{A}(2,\ -3)", "lt", 8, 6)
    return F.render()


# ---------------------------------------------------------------- 10 유형 해설: 중심 (1, −1), 반지름 3, 직선 x+y+8=0, 거리 4√2
def s26():
    C, Fo = (1, -1), (-3, -5)
    u = unit(C, Fo)
    P1, P2 = add(C, u, 3), add(C, u, -3)
    F = geo((-6.2, 4.6), (-7.0, 2.6), 42, (20, 30, 40, 16))
    circle(F, C, 3)
    a, b = (-5.6, -2.4), (-0.4, -7.6 + 1.0)
    F.seg((-6.0, -2.0), (-1.4, -6.6), LN)
    F.seg(Fo, P2, LN)
    right_mark(F, Fo, (-1.4, -6.6), C, 0.32)
    darc(F, P2, C, "3", 1, 1); darc(F, C, P1, "3", 1, 1)
    darc(F, C, Fo, r"4\sqrt{2}", -1, 3, 120)
    for p in (P1, C, P2):
        dot(F, p)
    F.pt(P1, "P", "rc", -10, 0); F.pt(P2, "P", "lb", 6, -4)
    F.lab(C, r"(1,\ -1)", "lc", 16, 2)
    F.lab((-1.4, -6.6), "x+y+8=0", "lc", 8, 0)
    return F.render()


# ---------------------------------------------------------------- 10 유형 해설: 두 원 (1, 3) 반지름 2, (−2, −1) 반지름 1, 중심거리 d=5
def s28():
    C1, C2 = (1, 3), (-2, -1)
    u = (0.6, 0.8)
    P2, P1 = add(C1, u, 2), add(C1, u, -2)
    Q1, Q2 = add(C2, u, 1), add(C2, u, -1)
    F = geo((-4.0, 4.0), (-2.6, 5.6), 52, (30, 20, 20, 16))
    circle(F, C1, 2); circle(F, C2, 1)
    F.seg(Q2, P2, LN)
    darc(F, C1, P2, "2", -1, 1)
    darc(F, C2, C1, "d", -1, 1)
    darc(F, Q2, C2, "1", -1, 1)
    for p in (C1, C2, P1, P2, Q1, Q2):
        dot(F, p)
    F.lab(C1, r"(1,\ 3)", "lc", 12, 6)
    F.leader(C2, (-0.6, -1.9)); F.lab((-0.6, -1.9), r"(-2,\ -1)", "lc", 2, 0)
    F.lab(P2, r"\mathrm{P''}", "lb", 6, -2); F.lab(P1, r"\mathrm{P'}", "lt", 10, 6)
    F.lab(Q1, r"\mathrm{Q'}", "lt", 10, 6); F.lab(Q2, r"\mathrm{Q''}", "rt", -4, 6)
    return F.render()


FIGS = {"c2c02_s2.png": (s2, None), "c2c02_s4.png": (s4, None), "c2c02_s5.png": (s5, None), "c2c02_s6.png": (s6, None),
        "c2c02_s7.png": (s7, None), "c2c02_s8.png": (s8, None), "c2c02_s9.png": (s9, None), "c2c02_s10.png": (s10, None),
        "c2c02_s12.png": (s12, None), "c2c02_s15.png": (s15, None), "c2c02_s16.png": (s16, None), "c2c02_s17.png": (s17, None),
        "c2c02_p20.png": (p20, 6900), "c2c02_s22.png": (s22, None), "c2c02_s23.png": (s23, None), "c2c02_s24.png": (s24, None),
        "c2c02_s25.png": (s25, None), "c2c02_s26.png": (s26, None), "c2c02_s28.png": (s28, None)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c02_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
