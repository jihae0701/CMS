# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 1단원 '점과 직선' — 사용자 파일에 붙어 있던 스캔(BMP) 그림을 그림 규칙(그림규칙/math-figure-rules)대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c01.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c01_*.png, 문서 폭은 c2c01_widths.json
값은 문제·해설의 값을 따름. 원본의 회색·색 선은 검은 선, 점선은 원본에서 점선인 직선(비교용 직선)과 보조선.
문서의 PNG 그림(image7~12·14~16·18)은 이미 같은 기준으로 그려져 있어 그대로 둔다.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame, dot, right_mark, dim_arc, DASH, STROKE, LN


def O(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def tri(F, *P):
    for i in range(len(P)):
        F.seg(P[i], P[(i + 1) % len(P)], STROKE)


def tick(F, p, q, n=2, L=7):
    """선분 pq의 가운데에 같은 길이 표시(짧은 금 n개)"""
    (x1, y1), (x2, y2) = F.P(*p), F.P(*q)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    s = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / s, (y2 - y1) / s
    for k in range(n):
        o = (k - (n - 1) / 2) * 5
        cx, cy = mx + ux * o, my + uy * o
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.6"/>'
                     % (cx - uy * L + ux * 3, cy + ux * L + uy * 3, cx + uy * L - ux * 3, cy - ux * L - uy * 3))


def angle_dot(F, v, p, q, r=24):
    """꼭짓점 v에서 v->p, v->q 사이 각의 가운데에 작은 점(같은 각 표시)"""
    X, Y = F.P(*v)
    a1 = math.atan2(-(p[1] - v[1]) * F.sy, (p[0] - v[0]) * F.sx)
    a2 = math.atan2(-(q[1] - v[1]) * F.sy, (q[0] - v[0]) * F.sx)
    d = (a2 - a1) % (2 * math.pi)
    if d > math.pi:
        a1, d = a2, 2 * math.pi - d
    a = a1 + d / 2
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="3" fill="#000"/>' % (X + r * math.cos(a), Y + r * math.sin(a)))


def foot(P, A, B):
    """점 P에서 직선 AB에 내린 수선의 발"""
    dx, dy = B[0] - A[0], B[1] - A[1]
    t = ((P[0] - A[0]) * dx + (P[1] - A[1]) * dy) / (dx * dx + dy * dy)
    return (A[0] + t * dx, A[1] + t * dy)


def line_x(f, F, x0, x1, extra=""):
    """직선 y=f(x)를 보이는 y 범위 안에서만"""
    lo, hi = F.yr
    pts = []
    for x in (x0, x1):
        pts.append((x, f(x)))
    (xa, ya), (xb, yb) = pts
    def clip(x, y, ox, oy):
        if y > hi: return (ox + (x - ox) * (hi - oy) / (y - oy), hi)
        if y < lo: return (ox + (x - ox) * (lo - oy) / (y - oy), lo)
        return (x, y)
    a = clip(xa, ya, xb, yb); b = clip(xb, yb, xa, ya)
    F.seg(a, b, LN, extra)
    return a, b


# ---------------------------------------------------------------- 01 대표문항 해설: O, A(a, 4), B(2, 1), ∠AOB=90°(a=-2)
def s01():
    A, B = (-2, 4), (2, 1)
    F = Frame((-2.9, 3.3), (-0.9, 4.9), 62, 62, (60, 16, 16, 12)); F.axes(); O(F, "lt", 6, 5)
    tri(F, (0, 0), A, B)
    F.dashed(A, (-2, 0)); F.dashed(A, (0, 4)); F.dashed(B, (2, 0)); F.dashed(B, (0, 1))
    right_mark(F, (0, 0), A, B, 0.28)
    dot(F, A); dot(F, B)
    F.lab(A, r"\mathrm{A}(a,\ 4)", "rc", -10, 0)
    F.lab(B, r"\mathrm{B}(2,\ 1)", "lc", 10, 0)
    F.lab((-2, 0), "a", "ct", 0, 7); F.lab((2, 0), "2", "ct", 0, 7)
    F.lab((0, 4), "4", "lc", 7, 0); F.lab((0, 1), "1", "rb", -6, -3)
    return F.render()


# ---------------------------------------------------------------- 각의 이등분선 예제: A(2, 3), B(-2, -1), C(8, -3), D (∠A의 이등분선과 BC의 교점)
def p_bis():
    A, B, C = (2, 3), (-2, -1), (8, -3)
    D = ((3 * B[0] + 2 * C[0]) / 5, (3 * B[1] + 2 * C[1]) / 5)
    F = Frame((-3.6, 9.3), (-3.9, 4.4), 44, 44, (110, 16, 16, 48)); F.axes(); O(F)
    tri(F, A, B, C)
    F.seg(A, D, LN)
    angle_dot(F, A, B, D, 30); angle_dot(F, A, D, C, 30)
    F.lab(A, r"\mathrm{A}(2,\ 3)", "cb", 0, -9)
    F.lab(B, r"\mathrm{B}(-2,\ -1)", "rc", -8, 0)
    F.lab(C, r"\mathrm{C}(8,\ -3)", "ct", -10, 8)
    F.pt(D, "D", "ct", 0, 9)
    return F.render()


# ---------------------------------------------------------------- 외각의 이등분선 예제: A(0, 3), B(-5, -9), C(4, 0), Q(77/8, 45/8)
def p_ext():
    A, B, C = (0, 3), (-5, -9), (4, 0)
    Q = (77 / 8, 45 / 8)
    F = Frame((-6.2, 11.6), (-10.2, 9.4), 21, 21, (16, 16, 16, 40)); F.axes(); O(F, "rt", -5, 5)
    tri(F, A, B, C)
    u = ((A[0] - B[0]) / 13, (A[1] - B[1]) / 13)
    E = (A[0] + u[0] * 5.8, A[1] + u[1] * 5.8)       # 변 BA의 연장선
    F.seg(A, E, LN)
    F.seg(A, Q, LN)
    F.seg(C, (C[0] + (Q[0] - C[0]) * 1.22, C[1] + (Q[1] - C[1]) * 1.22), LN)   # 반직선 BC의 연장
    angle_dot(F, A, E, Q, 22); angle_dot(F, A, Q, C, 22)
    dot(F, Q)
    F.lab(A, r"\mathrm{A}(0,\ 3)", "rc", -10, 2)
    F.lab(B, r"\mathrm{B}(-5,\ -9)", "ct", 22, 8)
    F.lab(C, r"\mathrm{C}(4,\ 0)", "lt", 6, 7)
    F.pt(Q, "Q", "rb", -2, -10)
    return F.render()


# ---------------------------------------------------------------- 10 대표문항 해설 (i): 세 직선이 (1, -5)에서 만남 (a=-5)
def s10a():
    F = Frame((-2.9, 7.6), (-7.9, 1.9), 34, 34, (20, 16, 60, 12)); F.axes(); O(F, "rt", -5, 5)
    line_x(lambda x: -2 * x - 3, F, -3, 3)
    line_x(lambda x: x - 6, F, -2, 7.5)
    line_x(lambda x: -5 * x, F, -0.22, 1.6, DASH)
    F.dashed((1, -5), (1, 0)); F.dashed((1, -5), (0, -5))
    dot(F, (1, -5))
    F.lab((1, 0), "1", "lb", 5, -4); F.lab((0, -5), "-5", "rc", -6, 0)
    F.lab((1, -5), r"(1,\ -5)", "lc", 12, 4)
    F.leader((-0.17, 0.85), (0.3, 1.4)); F.lab((0.3, 1.4), "ax-y=0", "lc", 2, 0)
    F.lab((5.0, -1.7), "x-y-6=0", "lc", 0, 0)
    F.lab((2.45, -7.9), "2x+y+3=0", "lb", 8, 0)
    return F.render()


# ---------------------------------------------------------------- 10 대표문항 해설 (ii): ax-y=0이 두 직선 중 하나와 평행 (a=-2, 1)
def s10b():
    F = Frame((-3.6, 8.2), (-7.6, 3.2), 32, 32, (20, 16, 60, 12)); F.axes()
    F.lab((0, 0), r"\mathrm{O}", "cc", -30, 15)
    line_x(lambda x: -2 * x - 3, F, -4, 3)
    line_x(lambda x: x - 6, F, -2, 8.0)
    line_x(lambda x: -2 * x, F, -1.6, 3.0, DASH)
    line_x(lambda x: x, F, -3.6, 3.0, DASH)
    dot(F, (1, -5))
    F.leader((1, -5), (-0.3, -6.0)); F.lab((-0.3, -6.0), r"(1,\ -5)", "rc", -4, 0)
    F.lab((3.0, 3.0), "ax-y=0", "lc", 8, 6)
    F.lab((3.0, -6.0), "ax-y=0", "lc", 8, 0)
    F.lab((5.4, -1.6), "x-y-6=0", "lc", 0, 0)
    F.lab((2.3, -7.6), "2x+y+3=0", "lb", 10, 0)
    return F.render()


# ---------------------------------------------------------------- 04 유형 해설: B(-1, 4), P, C, A(5, 1) 한 직선 위, BP=PC=CA
def s04():
    A, B = (5, 1), (-1, 4)
    P, C = (1, 3), (3, 2)
    F = Frame((-1.5, 5.5), (0.6, 4.4), 90, 90, (16, 16, 16, 34))
    F.seg(B, A, LN)
    for p, q in ((B, P), (P, C), (C, A)):
        tick(F, p, q, 2)
    for p, n in ((B, "B"), (P, "P"), (C, "C"), (A, "A")):
        dot(F, p); F.pt(p, n, "ct", 0, 12)
    return F.render()


# ---------------------------------------------------------------- 06 유형: P(3, 7), Q(1, 1), R(9, 3)에서 같은 거리의 직선 l
def p_l():
    P, Q, R = (3, 7), (1, 1), (9, 3)
    A, B, C = (2, 4), (6, 5), (5, 2)
    d = (B[0] - A[0], B[1] - A[1])
    L0, L1 = (A[0] - d[0] * 0.48, A[1] - d[1] * 0.48), (B[0] + d[0] * 0.85, B[1] + d[1] * 0.85)
    F = Frame((-0.7, 11.2), (-0.9, 8.2), 44, 44, (20, 16, 20, 12)); F.axes(); O(F)
    F.seg(L0, L1, STROKE)
    for p, q in ((P, Q), (Q, R), (R, P), (A, B), (B, C), (C, A)):
        F.seg(p, q, LN)
    for X in (P, Q, R):
        f = foot(X, A, B)
        F.seg(X, f, LN)
        right_mark(F, f, X, B if X != R else A, 0.3)
        tick(F, X, f, 1)
    tick(F, Q, C, 2); tick(F, C, R, 2)
    for p in (P, Q, R, A, B, C):
        dot(F, p)
    F.lab(P, r"\mathrm{P}(3,\ 7)", "cb", 0, -9)
    F.lab(Q, r"\mathrm{Q}(1,\ 1)", "lt", 12, 4)
    F.lab(R, r"\mathrm{R}(9,\ 3)", "lt", 8, 6)
    F.pt(A, "A", "rb", -6, -8); F.pt(B, "B", "cb", 2, -12); F.pt(C, "C", "ct", 0, 9)
    F.lab(L1, "l", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 08 유형 해설: A(0, 0)=O, B(5, 0), C(3, 6), 수심 (3, 1)
def s08():
    A, B, C = (0, 0), (5, 0), (3, 6)
    H = (3, 1)
    Fb = foot(A, B, C)
    F = Frame((-0.9, 6.6), (-0.9, 7.0), 46, 46, (40, 16, 16, 12)); F.axes()
    tri(F, A, B, C)
    F.seg(C, (3, 0), LN)
    F.seg((-0.7, -0.7 / 3), (Fb[0] + 0.9, (Fb[0] + 0.9) / 3), LN)     # 점 A를 지나고 BC에 수직인 직선 y=x/3
    right_mark(F, (3, 0), C, B, 0.28); right_mark(F, Fb, B, A, 0.28)
    F.dashed(C, (0, 6)); F.dashed(H, (0, 1))
    dot(F, H)
    F.pt(A, "A", "rt", -6, 6); F.pt((0, 0), "O", "lt", 6, 6)
    F.pt(B, "B", "lb", 6, -6); F.pt(C, "C", "cb", 0, -9)
    F.lab((3, 0), "3", "ct", -10, 6); F.lab((5, 0), "5", "ct", 6, 6)
    F.lab((0, 6), "6", "rc", -6, 0); F.lab((0, 1), "1", "rc", -6, -6)
    return F.render()


# ---------------------------------------------------------------- 09 유형 해설: 서로 평행한 세 직선
def s09():
    F = Frame((0, 4.2), (0, 3.4), 40, 40, (16, 16, 16, 16))
    for x0 in (0.3, 1.5, 2.7):
        F.seg((x0, 0.1), (x0 + 1.2, 3.3), LN)
    return F.render()


# ---------------------------------------------------------------- 12 유형 해설: A(0, 1), B(2, -2), C(k, 3) (k=4), 높이 h
def s12a():
    A, B, C = (0, 1), (2, -2), (4, 3)
    H = foot(C, A, B)
    F = Frame((-1.4, 5.9), (-3.0, 4.0), 56, 56, (100, 16, 120, 12)); F.axes(); O(F, "rt", -5, 5)
    tri(F, A, B, C)
    F.seg(C, H, LN)
    right_mark(F, H, C, B, 0.26)
    dim_arc(F, H, C, "h", 1, 30)
    for p in (A, B, C):
        dot(F, p)
    F.lab(A, r"\mathrm{A}(0,\ 1)", "rc", -12, -10)
    F.lab(B, r"\mathrm{B}(2,\ -2)", "lc", 10, 4)
    F.lab(C, r"\mathrm{C}(k,\ 3)", "lc", 10, 0)
    return F.render()


# ---------------------------------------------------------------- 12 유형 해설: 평행사변형 OABC, O, A(2, 1), B(3, 2), C(1, 1), 높이 h
def s12b():
    A, B, C = (2, 1), (3, 2), (1, 1)
    H = foot(C, (0, 0), A)
    F = Frame((-0.5, 4.0), (-0.6, 2.9), 120, 120, (16, 16, 110, 12)); F.axes(); O(F, "rt", -5, 5)
    tri(F, (0, 0), A, B, C)
    F.seg(C, H, LN)
    right_mark(F, H, C, A, 0.12)
    for p in (A, B, C):
        dot(F, p)
    F.leader((1.1, 0.8), (1.6, 1.04)); F.lab((1.6, 1.04), "h", "lc", 2, 0)
    F.lab(A, r"\mathrm{A}(2,\ 1)", "lt", 4, 8)
    F.lab(B, r"\mathrm{B}(3,\ 2)", "lc", 10, 0)
    F.lab(C, r"\mathrm{C}(1,\ 1)", "rb", -6, -6)
    return F.render()


def flat_arc(F, p, q, label, side, bulge, size=M.FONT):
    """dim_arc와 같은 모양(가운데를 끊은 점선 호)이되 휘는 정도를 bulge(픽셀)로 직접 정한다(0.2배 최소 없음).
    호가 축 등과 겹칠 때 사용자 요청으로 곡률을 줄인 그림에 쓴다."""
    (x1, y1), (x2, y2) = F.P(*p), F.P(*q)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    nx, ny = -dy / n * side, dx / n * side
    cx, cy = mx + nx * 2 * bulge, my + ny * 2 * bulge
    dash = 'fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5,4"'
    B = lambda t: ((1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2)
    def sub(t0, t1):
        a, b = B(t0), B(t1)
        d0 = (2 * (1 - t0) * (cx - x1) + 2 * t0 * (x2 - cx), 2 * (1 - t0) * (cy - y1) + 2 * t0 * (y2 - cy))
        h = (t1 - t0) / 2
        c = (a[0] + d0[0] * h, a[1] + d0[1] * h)
        return '<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" %s/>' % (a + c + b + (dash,))
    Mid = B(0.5)
    half = (len(label) * 0.62 * size) / 2 + 10 if abs(dx) >= abs(dy) else size * 0.75 / 2 + 14
    t = 0.5
    while t > 0 and math.hypot(B(t)[0] - Mid[0], B(t)[1] - Mid[1]) < half:
        t -= 0.002
    F.svg.append(sub(0, t)); F.svg.append(sub(1 - t, 1))
    F.labels.append((Mid[0], Mid[1], label, size, "cc", "dim"))


# ---------------------------------------------------------------- 02 유형 34번: 평행사변형 ABCD, B(1, 3), D(7, 11), AB=5, BC=7 (문제 그림·해설 그림)
def _pgram(sol):
    Bp, Dp, Mp = (1, 3), (7, 11), (4, 7)
    th = math.acos(0.76); a0 = math.atan2(4, 3) + th
    Ap = (Bp[0] + 5 * math.cos(a0), Bp[1] + 5 * math.sin(a0))
    Cp = (2 * Mp[0] - Ap[0], 2 * Mp[1] - Ap[1])
    F = Frame((-0.9, 9.0), (-0.9, 12.2), 44, 44, (20, 16, 120, 12)); F.axes(); O(F)
    tri(F, Ap, Bp, Cp, Dp)
    F.seg(Ap, Cp, STROKE if not sol else LN)
    if sol:
        F.seg(Bp, Dp, LN)
        tick(F, Ap, Mp, 2); tick(F, Mp, Cp, 2)
        dot(F, Mp); F.pt(Mp, "M", "cb", -4, -12)
    for q in (Bp, Dp):
        dot(F, q)
    flat_arc(F, Bp, Ap, "5", -1, 14)
    dim_arc(F, Bp, Cp, "7", 1)
    F.pt(Ap, "A", "rb", -6, -6)
    F.lab(Bp, r"\mathrm{B}(1,\ 3)", "lt", -6, 12)
    F.pt(Cp, "C", "lc", 10, 0)
    F.lab(Dp, r"\mathrm{D}(7,\ 11)", "lc", 10, 0)
    return F.render()


def p34():
    return _pgram(False)


def s34():
    return _pgram(True)


# 그림 파일 -> (함수, 문서 폭). 글자처럼 취급하는 그림(TAC)은 긴 변 10000(None), 오른쪽에 떠 있는 그림은 원래 폭과 비슷하게
FIGS = {"c2c01_s01.png": (s01, None), "c2c01_bis.png": (p_bis, None), "c2c01_ext.png": (p_ext, None),
        "c2c01_s10a.png": (s10a, None), "c2c01_s10b.png": (s10b, None), "c2c01_s04.png": (s04, None),
        "c2c01_l.png": (p_l, None), "c2c01_s08.png": (s08, None), "c2c01_s09.png": (s09, 6400),
        "c2c01_s12a.png": (s12a, None), "c2c01_s12b.png": (s12b, None),
        "c2c01_p34.png": (p34, None), "c2c01_s34.png": (s34, None)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c01_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
