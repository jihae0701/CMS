# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 5단원 '삼각함수' 그림 — 올림포스 고난도 대수 03의 스캔 그림, 유형ON 0535·0543, 수능완성 02강 1·7번,
STEP3 내신 변형(성남외고 11·평촌고 20)을 그림 규칙(그림규칙/math-figure-rules)대로 다시 그림 (2026-11-30).
python 도구/그림/draw_alg5.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/alg5_*.png, 문서 폭은 alg5_widths.json
값은 문제·해설의 값을 따름(답이 드러나는 문제 그림은 개형). 원본의 색 면은 연한 색, 점선은 보조선.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH, SKY
from draw_alg3 import O, hdash, vdash
from draw2_1 import angle_arc, tick

PI = math.pi
PINK = "#f6c9c4"
YEL = "#fdeeb5"
GRAY = "#dcdcdc"


def arc(F, c, r, a0, a1, extra="", wd=None, n=240):
    """중심 c, 반지름 r, 각 a0→a1(라디안) 호"""
    pts = [(c[0] + r * math.cos(a0 + (a1 - a0) * i / n), c[1] + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), wd or M.STROKE, extra))


def circle(F, c, r, extra=""):
    arc(F, c, r, 0, 2 * PI, extra)


def apt(c, r, a):
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


def sector_fill(F, c, r, a0, a1, color, n=120):
    F.poly([c] + [apt(c, r, a0 + (a1 - a0) * i / n) for i in range(n + 1)], color)


def pts(F, L):
    for p, n, a, dx, dy in L:
        dot(F, p); F.pt(p, n, a, dx, dy)


# ---------------------------------------------------------------- 7번: 반지름 3, 호의 길이 2π인 부채꼴 OAB (중심각 2π/3)
def k07():
    O_ = (0, 0); r = 3; t = 2 * PI / 3
    A, B = apt(O_, r, 0), apt(O_, r, t)
    F = Frame((-1.9, 3.5), (-1.0, 3.2), 70, 70, (16, 14, 16, 14))
    arc(F, O_, r, 0, t); F.seg(O_, A, M.STROKE); F.seg(O_, B, M.STROKE)
    F.pt(O_, "O", "rc", -8, 0); F.pt(A, "A", "lc", 8, 0); F.pt(B, "B", "rb", -4, -2)
    M.dim_arc(F, O_, A, "3", 1)     # 2026-12-08 사용자: 선분 OA 길이 점선은 아래로
    return F.render()


# ---------------------------------------------------------------- 26번 해설: 반지름 6인 원, A(0°), P(60°), Q(210°)
def k26s():
    O_ = (0, 0); r = 3
    A, P, Q = apt(O_, r, 0), apt(O_, r, PI / 3), apt(O_, r, 7 * PI / 6)
    F = Frame((-3.6, 3.9), (-3.4, 3.6), 44, 44, (16, 14, 16, 14))
    circle(F, O_, r)
    for X in (A, P, Q):
        F.seg(O_, X)
    dot(F, O_); F.pt(O_, "O", "ct", 2, 8)
    F.pt(A, "A", "lc", 6, 0); F.pt(P, "P", "lb", 2, -4); F.pt(Q, "Q", "rc", -6, 2)
    return F.render()


# ---------------------------------------------------------------- 27번: l1: y=-2/3x+1/3, l2: y=3/5x-11/5, 원 x²+y²=25
def _k27(sol):
    A, B, C = (2, -1), (-4, 3), (-3, -4)
    l1 = lambda x: -2 / 3 * x + 1 / 3
    l2 = lambda x: 3 / 5 * x - 11 / 5
    F = Frame((-6.6, 7.4), (-6.4, 6.6), 30, 30, (20, 16, 40, 12)); F.axes(); O(F)
    circle(F, (0, 0), 5)
    F.seg((-5.3, l1(-5.3)), (6.6, l1(6.6))); F.seg((-5.6, l2(-5.6)), (6.6, l2(6.6)))
    if sol:
        for X in (A, B, C):
            F.seg((0, 0), X)
        right_mark(F, (0, 0), B, C, 0.55)
    pts(F, ((A, "A", "ct", 4, 8), (B, "B", "rb", -4, -4), (C, "C", "rt", -6, 2)))
    F.lab((-5.3, l1(-5.3)), "l_1", "rb", -2, -2); F.lab((6.6, l2(6.6)), "l_2", "lb", 2, -2)
    F.lab(apt((0, 0), 5, 1.15), "C", "lb", 4, -4)
    return F.render()


def k27(): return _k27(False)
def k27s(): return _k27(True)


# ---------------------------------------------------------------- 30번 해설: P(25°) 제1사분면, Q(x축 대칭), R(y=x 대칭)
def k30s():
    r = 3.0; a = math.radians(25)
    P, Q, R = apt((0, 0), r, a), apt((0, 0), r, -a), apt((0, 0), r, PI / 2 - a)
    F = Frame((-0.8, 4.2), (-1.8, 3.4), 64, 64, (20, 16, 50, 12)); F.axes(); O(F)
    F.seg((-0.6, -0.6), (3.3, 3.3), 1.5)
    for X in (P, Q, R):
        F.seg((0, 0), X)
    F.dashed(P, Q); F.dashed(P, R)
    H = (P[0], 0); right_mark(F, H, (H[0] + 1, 0), P, 0.16)
    tick(F, P, H, 2); tick(F, H, Q, 2)
    m = ((P[0] + R[0]) / 2, (P[1] + R[1]) / 2); right_mark(F, m, (3, 3), P, 0.16)
    tick(F, R, m, 1); tick(F, m, P, 1)
    pts(F, ((P, "P", "lc", 6, 0), (Q, "Q", "lt", 4, 4), (R, "R", "cb", 0, -6)))
    angle_arc(F, (0, 0), R, P, 40); angle_arc(F, (0, 0), P, Q, 30)
    F.lab(apt((0, 0), 0.95, (PI / 2 - a + a) / 2), r"\alpha", "lc", 2, 0)
    F.lab(apt((0, 0), 0.78, -0.25), r"\beta", "lc", 4, 4)
    F.lab((3.3, 3.3), "y=x", "lc", 4, 0)
    return F.render()


# ---------------------------------------------------------------- 47번 해설: A(-1,1), B(√3,3), θ=∠AOB
def k47s():
    A, B = (-1, 1), (3 ** 0.5, 3)
    F = Frame((-1.8, 2.6), (-0.8, 3.7), 70, 70, (20, 16, 20, 12)); F.axes(); O(F)
    F.seg((0, 0), A); F.seg((0, 0), B)
    hdash(F, 1, -1, 0); vdash(F, -1, 0, 1); hdash(F, 3, 0, B[0]); vdash(F, B[0], 0, 3)
    pts(F, ((A, "A", "rb", -4, -4), (B, "B", "lb", 4, -2)))
    F.lab((0, 1), "1", "lb", 4, -2); F.lab((0, 3), "3", "rc", -6, 0)
    F.lab((-1, 0), "-1", "ct", -2, 6); F.lab((B[0], 0), r"\sqrt{3}", "ct", 0, 6)
    angle_arc(F, (0, 0), B, A, 26); F.lab((0.12, 0.45), r"\theta", "lc", 4, 0)
    return F.render()


# ---------------------------------------------------------------- 49번: 지름 8√3인 원 O1, 지름 OB인 원 O2, ∠POB=π/6
def _k49(sol):
    R = 4 * 3 ** 0.5; r = R / 2
    O_, Op, A, B = (0, 0), (r, 0), (-R, 0), (R, 0)
    P = apt(O_, R, PI / 6); Q = apt(O_, 2 * r * math.cos(PI / 6), PI / 6)
    F = Frame((-R - 1.0, R + 1.2), (-R - 0.8, R + 0.9), 24, 24, (16, 14, 16, 14))
    if not sol:
        # 호 BP(A 쪽 아님), 호 BQ(O 쪽 아님), 선분 PQ로 둘러싸인 부분
        reg = [apt(O_, R, PI / 6 * i / 60) for i in range(61)] + [Q]
        aq = math.atan2(Q[1] - Op[1], Q[0] - Op[0])
        reg += [apt(Op, r, aq - aq * i / 60) for i in range(61)]
        F.poly(reg, PINK)
    circle(F, O_, R); circle(F, Op, r)
    F.seg(A, B); F.seg(O_, P)
    pts(F, ((A, "A", "rc", -6, 0), (B, "B", "lc", 6, 0), (O_, "O", "ct", -4, 8), (P, "P", "lb", 4, -2), (Q, "Q", "rb", -4, -6)))
    F.lab(apt(O_, R, 2.2), "O_1", "rb", -2, -2); F.lab(apt(Op, r, -1.9), "O_2", "ct", 0, 8)
    if sol:
        H = (Q[0] / 2, Q[1] / 2)
        F.seg(Op, Q); F.seg(Op, H); right_mark(F, H, O_, Op, 0.45)
        dot(F, Op); F.lab(Op, r"\mathrm{O'}", "ct", 4, 8); F.pt(H, "H", "rb", -4, -2)
    else:
        angle_arc(F, O_, B, P, 30); F.lab(apt(O_, 1.9, -0.36), r"\frac{\pi}{6}", "lc", 0, 0)
    return F.render()


def k49(): return _k49(False)
def k49s(): return _k49(True)


# ---------------------------------------------------------------- 50번: y=(tan 5π/12)x, y=mx, 원 C 중심 A(√2,√2) 반지름 1
def _k50(sol):
    A = (2 ** 0.5, 2 ** 0.5); d = 3 ** 0.5
    P, Q = apt((0, 0), d, 5 * PI / 12), apt((0, 0), d, PI / 12)
    B = (A[0] / 2, A[1] / 2)
    F = Frame((-0.6, 3.6), (-0.6, 3.6), 74, 74, (20, 16, 150, 12)); F.axes(); O(F)
    ap, aq = math.atan2(P[1] - A[1], P[0] - A[0]), math.atan2(Q[1] - A[1], Q[0] - A[0])
    reg = [(0, 0), P] + [apt(A, 1, ap + (aq + 2 * PI - ap) * i / 80) for i in range(81)] if aq < ap else None
    if reg is None:
        reg = [(0, 0), P] + [apt(A, 1, ap + (aq - ap) * i / 80) for i in range(81)]
    F.poly(reg, GRAY)
    circle(F, A, 1)
    t1, t2 = math.tan(5 * PI / 12), math.tan(PI / 12)
    F.seg((-0.15, -0.15 * t1), (3.45 / t1, 3.45)); F.seg((-0.5, -0.5 * t2), (3.5, 3.5 * t2))
    F.lab((3.45 / t1, 3.45), r"y=\left(\tan\frac{5}{12}\pi\right)x", "lc", 6, 0)
    F.lab((3.5, 3.5 * t2), "y=mx", "lc", 6, 0)
    if sol:
        F.seg((0, 0), A); F.seg(A, P); F.seg(A, Q)
        right_mark(F, P, (0, 0), A, 0.14); right_mark(F, Q, (0, 0), A, 0.14)
    dot(F, A); F.pt(A, "A", "lb", 4, -4); dot(F, B); F.pt(B, "B", "rb", -2, -4)
    F.pt(P, "P", "rc", -6, 0); F.pt(Q, "Q", "ct", 2, 8)
    F.lab(apt(A, 1, 0.9), "C", "lb", 4, -2)
    return F.render()


def k50(): return _k50(False)
def k50s(): return _k50(True)


# ---------------------------------------------------------------- 유형ON 0535: 반지름 8 부채꼴 4개(중심각 θ) + 반지름 5 부채꼴 4개
def on535():
    th = PI / 6; ph = PI / 2 - th; R, r = 8, 5
    F = Frame((-8.8, 8.8), (-8.8, 8.8), 14, 14, (12, 12, 12, 12))
    a = PI / 2 - th / 2 + 0.15
    for k in range(4):
        b = a + k * PI / 2
        sector_fill(F, (0, 0), R, b, b + th, SKY); sector_fill(F, (0, 0), r, b + th, b + th + ph, YEL)
    for k in range(4):
        b = a + k * PI / 2
        arc(F, (0, 0), R, b, b + th); arc(F, (0, 0), r, b + th, b + th + ph)
        F.seg((0, 0), apt((0, 0), R, b), M.STROKE); F.seg((0, 0), apt((0, 0), R, b + th), M.STROKE)
        F.lab(apt((0, 0), 2.1, b + th / 2), r"\theta", "cc", 0, 0)
    return F.render()


# ---------------------------------------------------------------- 유형ON 0543: 반지름 4, 호의 길이 π인 부채꼴 OAB, P는 선분 OB 위
def on543():
    O_ = (0, 0); r = 4; t = PI / 4
    A, B = apt(O_, r, 0), apt(O_, r, t); P = apt(O_, 2.2, t)
    F = Frame((-0.7, 5.0), (-1.1, 3.3), 60, 60, (16, 14, 16, 14))
    arc(F, O_, r, 0, t); F.seg(O_, A, M.STROKE); F.seg(O_, B, M.STROKE); F.seg(P, A)
    F.pt(O_, "O", "rc", -6, 0); F.pt(A, "A", "lc", 6, 2); F.pt(B, "B", "cb", 0, -6); F.pt(P, "P", "rb", -4, -2)
    M.dim_arc(F, O_, A, "4", 1)     # 2026-12-08 사용자: 선분 OA 길이 점선은 아래로
    m = apt(O_, r, t / 2)
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5,4"/>'
                 % (F.P(*apt(O_, r + 0.05, 0.03)) + F.P(*apt(O_, r + 0.75, t / 2)) + F.P(*apt(O_, r + 0.05, t - 0.03))))
    F.lab(apt(O_, r + 0.5, t / 2), r"\pi", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 수능완성 02강 1번: 반원 C1(지름 AB=2), 원 C2(반지름 1/2, B에서 접함)
def sn01():
    O1, B, A = (0, 0), (1, 0), (-1, 0); O2 = (1, 0.5); P = (0.6, 0.8)
    F = Frame((-1.4, 2.0), (-0.35, 1.35), 150, 150, (16, 14, 16, 14))
    arc(F, O1, 1, 0, PI); F.seg(A, (1.35, 0)); circle(F, O2, 0.5)
    F.seg(O1, P); F.seg(O2, P); F.seg(O2, B)
    pts(F, ((O1, "O_1", "ct", 0, 8), (O2, "O_2", "lc", 8, 0), (P, "P", "rb", -2, -4)))
    F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "ct", 6, 8)
    F.lab(apt(O1, 1, 2.2), "C_1", "rb", -4, -2); F.lab(apt(O2, 0.5, 0.35), "C_2", "lc", 6, 0)
    return F.render()


# ---------------------------------------------------------------- 수능완성 02강 7번: 원 x²+y²=4, P(제2사분면), Q(0, 2/sinθ), R(-2/cosθ, 0)
def sn07():
    th = math.radians(125); s, c = math.sin(th), math.cos(th)
    P = (2 * c, 2 * s); Q = (0, 2 / s); R = (-2 / c, 0); P2 = (-2 * c, 2 * s)
    F = Frame((-3.0, 4.3), (-2.6, 3.4), 56, 56, (20, 16, 20, 12))
    F.poly([(0, 0), R, Q, P], GRAY)
    F.axes(); O(F); circle(F, (0, 0), 2)
    F.seg((P[0] - 0.9 * s, P[1] + 0.9 * c), (Q[0] + 0.5 * s, Q[1] - 0.5 * c))   # P에서의 접선(P 바깥으로 조금, Q 지나서 조금)
    F.seg(Q, (R[0] + 0.35, -0.35 * (Q[1] / R[0])))
    F.seg((0, 0), P)
    angle_arc(F, (0, 0), (1, 0), P, 22); F.lab((0.42, 0.42), r"\theta", "lb", 0, 0)
    pts(F, ((P, "P", "rb", -4, -2), (Q, "Q", "rb", -8, -6), (R, "R", "ct", 2, 8)))
    F.lab(apt((0, 0), 2, -0.9), "C", "lt", 4, 2)
    return F.render()


# ---------------------------------------------------------------- STEP3 2026 성남외고 중간 11 변형: 원 x²+y²=9, P(-1, 2√2), H(-1, 0), A(3, 0)
def sn11v():
    P, H, A = (-1, 2 * 2 ** 0.5), (-1, 0), (3, 0)
    F = Frame((-4.0, 4.4), (-3.6, 3.9), 42, 42, (20, 16, 20, 12))
    F.poly([A, P, H], PINK)
    F.axes(); O(F); circle(F, (0, 0), 3)
    F.seg((0, 0), P); F.seg(P, H); F.seg(P, A)
    right_mark(F, H, A, P, 0.32)
    angle_arc(F, (0, 0), A, P, 20); F.lab((0.28, 0.42), r"\theta", "lb", 0, 0)
    pts(F, ((P, "P", "rb", -4, -2), (A, "A", "lt", 4, 4)))
    F.pt(H, "H", "ct", -4, 8)
    F.lab(apt((0, 0), 3, -0.75), "C", "lt", 4, 2)
    return F.render()


# ---------------------------------------------------------------- STEP3 2026 평촌고 중간 20 변형: 반지름 9, 중심각 π/3인 부채꼴과 내접원
def pc20v():
    O_ = (0, 0); R = 9; t = PI / 3; r = 3
    A, B = apt(O_, R, 0), apt(O_, R, t); P = apt(O_, 2 * r, t / 2)
    F = Frame((-1.2, 10.4), (-1.9, 8.6), 32, 32, (16, 14, 16, 14))
    arc(F, O_, R, 0, t); F.seg(O_, A, M.STROKE); F.seg(O_, B, M.STROKE)
    circle(F, P, r); dot(F, P)
    F.pt(O_, "O", "rc", -6, 0); F.pt(A, "A", "lc", 8, 0); F.pt(B, "B", "rb", -2, -4)
    F.lab(apt(P, r, 1.2), "C", "lb", 4, -2)
    M.dim_arc(F, O_, A, "9", 1)     # 2026-12-08 사용자: 선분 OA 길이 점선은 아래로
    return F.render()


FIGS = {"alg5_k07.png": k07, "alg5_k26s.png": k26s, "alg5_k27.png": k27, "alg5_k27s.png": k27s, "alg5_k30s.png": k30s,
        "alg5_k47s.png": k47s, "alg5_k49.png": k49, "alg5_k49s.png": k49s, "alg5_k50.png": k50, "alg5_k50s.png": k50s,
        "alg5_on535.png": on535, "alg5_on543.png": on543, "alg5_sn01.png": sn01, "alg5_sn07.png": sn07,
        "alg5_sn11v.png": sn11v, "alg5_pc20v.png": pc20v}

if __name__ == "__main__":
    wf = os.path.join(HERE, "alg5_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name] if isinstance(FIGS[name], tuple) else (FIGS[name], None)
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
