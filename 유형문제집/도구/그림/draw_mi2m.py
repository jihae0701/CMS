# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 문제 그림 (2026-12-15).
내신고쟁이(G..)·수능특강(SN)·기출의 미래(GM) 문제 그림을 그림 약속(그림규칙/math-figure-rules)대로 다시 그림. 해설 그림은 그대로 둠.
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_mi2m.py [파일 …] → 도구/그림/mi2p_<목록>_<번호>.png, 폭 mi2p_widths.json
문제 그림이라 글씨 1.6배·선 1.4배(extras.bold). mi2_fill.py가 문항 그림 자리에 이 PNG를 넣는다.
값(문자로만 주어진 것은 보기 좋은 값으로):
- G11_126  a=9 (P(2, 9), k=2) — y축은 0.2배로 줄여 그림
- GM_107   n=1 (T: y=(√3/2)x², P(2, 2√3), 원 반지름 2√3, R(−1, √3)) — 원본 hwp에 문제 그림이 없어 문제 글로 그림
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, DASH, SKY, GREEN, PINK, YELLOW, STROKE, LN, AX, right_mark, dot
from extras import bold, graph, pointer
from draw_alg7 import lines, circle, frame, lerp, ang, dims, foot

PI = math.pi


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def cen(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


def tri(F, a, b, c, wd=LN):
    lines(F, a, b, c, a, wd=wd)


def arcpts(c, r, a0, a1, n=60):
    """중심 c, 반지름 r, 각 a0 → a1(도)"""
    return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def arc(F, c, r, a0, a1, wd=STROKE):
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join("%.1f,%.1f" % F.P(*q) for q in arcpts(c, r, a0, a1)), wd))


def arrow(F, p, q):
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                 % (F.P(*p) + F.P(*q) + (AX,)))


def vdots(F, p, step=0.12, r=2.0):
    for i in range(3):
        dot(F, (p[0], p[1] - step * i), r)


def hdots(F, p, step=0.12, r=2.0):
    for i in range(3):
        dot(F, (p[0] + step * i, p[1]), r)


def pts(f, a, b, n=120):
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]


# ================================================================ 1단원 수열의 극한
def G11_126():                      # y=a^{x-1}, y=3^x 가 점 P에서 만남
    a = 9.0
    f = lambda x: a ** (x - 1)
    g = lambda x: 3 ** x
    F = Frame((-1.0, 2.7), (-1.0, 13.5), 190, 38, (20, 20, 170, 24)); F.axes()
    graph(F, g, -0.95, math.log(13.2, 3))
    graph(F, f, -0.95, 1 + math.log(13.2, a))
    P = (2, 9)
    F.dashed(P, (2, 0))
    F.pt((0, 0), "O", "rt", -6, 6)
    F.pt(P, "P", "lt", 10, 6)
    F.lab((2, 0), "k", "ct", 0, 8)
    F.lab((1 + math.log(10.8, a), 10.8), "y=a^{x-1}", "rc", -10, 0)
    F.lab((math.log(13.2, 3), 13.2), "y=3^{x}", "lc", 6, 0)
    return F.render()


def GM_107():                       # 곡선 T: y=(√3/2)x², 원 C(중심 P, H 지남), Q, R
    s3 = math.sqrt(3)
    f = lambda x: s3 / 2 * x * x
    C, r = (2, 2 * s3), 2 * s3
    on = lambda t: (C[0] + r * math.cos(math.radians(t)), C[1] + r * math.sin(math.radians(t)))
    tq = -114.0378
    Q = on(tq); H = (2, 0); P = C; R = on(-150)
    xq = Q[0]
    F = Frame((-1.9, 6.4), (-1.0, 7.6), 70, 70, (20, 16, 20, 80))
    # f(n): 호 QH, 선분 HP, 곡선 PQ / g(n): 선분 OR, 호 RQ, 곡선 QO
    F.poly([on(tq + (-90 - tq) * i / 40) for i in range(41)] + [P] + pts(f, 2, xq, 60)[1:], PINK)
    F.poly([(0, 0), R] + [on(-150 + (tq + 150) * i / 40) for i in range(41)] + pts(f, xq, 0, 40)[1:], SKY)
    F.axes()
    graph(F, f, 0, math.sqrt(7.3 * 2 / s3))
    circle(F, C, r)
    F.seg((0, 0), R); F.seg(P, H)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.pt(P, "P_{1}", "lc", 8, 0)
    F.pt(H, "H_{1}", "lt", 6, 6)
    F.pt(Q, "", "cc", 0, 0)
    qx, qy = F.P(0.95, -1.0)
    F.lab((0.95, -1.0), r"\mathrm{Q}_{1}", "ct", 0, 0)
    pointer(F, (qx, qy - 2), Q, 0.25)
    F.pt(R, "R_{1}", "rt", -8, 8)
    F.lab((math.sqrt(7.3 * 2 / s3), 7.3), "T_{1}", "rc", -8, 0)
    F.lab((C[0] + r * 0.72, C[1] + r * 0.72), "C_{1}", "lb", 4, -4)
    return F.render()


# ================================================================ 2단원 급수
def G12_192():                      # 정삼각형의 각 변의 중점을 이어 만든 정삼각형
    B1, C1, A1 = (0, 0), (4, 0), (2, 2 * math.sqrt(3))
    A2, B2, C2 = mid(B1, C1), mid(A1, C1), mid(A1, B1)
    A3, B3, C3 = mid(B2, C2), mid(C2, A2), mid(A2, B2)
    A4, B4, C4 = mid(B3, C3), mid(C3, A3), mid(A3, B3)
    F = frame([A1, B1, C1], L=430, m=(50, 44, 50, 76))
    tri(F, A1, B1, C1, STROKE); tri(F, A2, B2, C2); tri(F, A3, B3, C3); tri(F, A4, B4, C4)
    hdots(F, (A4[0] - 0.12, A4[1] + 0.22), 0.12, 1.8)
    F.pt(A1, "A_{1}", "cb", 0, -8); F.pt(B1, "B_{1}", "rt", -6, 4); F.pt(C1, "C_{1}", "lt", 6, 4)
    F.pt(A2, "A_{2}", "ct", 0, 8); F.pt(B2, "B_{2}", "lb", 8, -2); F.pt(C2, "C_{2}", "rb", -8, -2)
    F.pt(A3, "A_{3}", "cb", 0, -6); F.pt(B3, "B_{3}", "rc", -10, 4); F.pt(C3, "C_{3}", "lc", 10, 4)
    return F.render()


def G12_195():                      # 넓이 2인 정삼각형 4등분, 가운데 색칠 반복
    L, R, T = (0, 0), (8, 0), (4, 4 * math.sqrt(3))
    F = frame([L, R, T], L=430, m=(20, 20, 20, 16))
    cur = (L, R, T)
    for k in range(4):
        l, r, t = cur
        ml, mr, mb = mid(l, t), mid(r, t), mid(l, r)
        F.poly([ml, mr, mb], PINK)
        tri(F, ml, mr, mb)
        cur = (ml, mr, t)
    l, r, t = cur
    tri(F, l, r, t)
    vdots(F, (t[0], t[1] - 0.12), (t[1] - l[1]) * 0.22, 1.6)
    tri(F, L, R, T, STROKE)
    return F.render()


def G12_264():                      # ∠XOY=30°, 수선의 발 P1, P2, …
    th = math.radians(30)
    ux = (math.cos(th), math.sin(th))
    P = (6 * ux[0], 6 * ux[1])
    pts_ = [P]
    for k in range(1, 7):
        q = pts_[-1]
        if k % 2 == 1:
            pts_.append((q[0], 0))
        else:
            d = q[0] * ux[0]
            pts_.append((d * ux[0], d * ux[1]))
    F = frame([(0, 0), (7.4, 0), (7.4 * ux[0], 7.4 * ux[1])], L=480, m=(40, 44, 40, 76))
    arrow(F, (0, 0), (7.4, 0)); arrow(F, (0, 0), (7.4 * ux[0], 7.4 * ux[1]))
    for a, b in zip(pts_[:6], pts_[1:6]):
        F.seg(a, b)
    for k in range(1, 6):
        v = pts_[k]
        right_mark(F, v, (0, 0), pts_[k - 1], 0.22)
    F.pt((0, 0), "O", "rc", -8, 0)
    F.pt((7.4, 0), "Y", "lc", 8, 0); F.pt((7.4 * ux[0], 7.4 * ux[1]), "X", "lc", 8, 0)
    F.pt(P, "P", "cb", 0, -8)
    for k in (1, 3):
        F.pt(pts_[k], "P_{%d}" % k, "ct", 0, 8)
    for k in (2, 4):
        F.pt(pts_[k], "P_{%d}" % k, "cb", -2, -10)
    ang(F, (0, 0), (1, 0), ux, r"30^{\circ}", r=44, far=34)
    hdots(F, (2.2, 0.45), 0.17, 1.8)
    return F.render()


def G12_265():                      # 직각삼각형 ABC에 내접하는 정사각형 반복
    A, B, C = (0, 10), (0, 0), (40, 0)
    xs, b0 = [8 * 0.8 ** k for k in range(4)], 0
    F = frame([A, B, C, (0, -9.5), (-4, 0)], L=600, m=(30, 50, 50, 16))
    tri(F, A, B, C, STROKE)
    x0 = 0
    for k, s in enumerate(xs[:3], 1):
        Bk, Ak, Ck = (x0 + s, 0), (x0 + s, s), (x0, s)
        lines(F, Ck, Ak, Bk)
        right_mark(F, Bk, (x0, 0), Ak, 0.9)
        F.pt(Ak, "A_{%d}" % k, "cb", 2, -8)
        F.pt(Bk, "B_{%d}" % k, "ct", 0, 8)
        if k < 3:
            F.pt(Ck, "C_{%d}" % k, "lt", 4, 4)
        x0 += s
    right_mark(F, B, C, A, 0.9)
    hdots(F, (x0 + 1.6, 1.8), 0.9, 1.8)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -6, 4); F.pt(C, "C", "lc", 8, 0)
    dims(F, B, A, "10", C)
    dims(F, B, C, "40", A, 0.05)
    return F.render()


def G12_268():                      # 중심각 π/4인 부채꼴 반복
    s = math.sqrt(2) / 2
    A0, R = (0, 0), 4
    B1, A1 = (4, 0), (4 * s, 4 * s)
    B2 = (A1[0], 0)
    r2 = 4 * s
    A2 = (A1[0] - r2 * s, A1[1] - r2 * s)
    B3 = (A1[0], A2[1])
    r3 = r2 * s
    A3 = (A2[0] + r3 * s, A2[1] + r3 * s)
    B4 = (A3[0], A2[1])
    F = frame([A0, B1, A1, (4.1, 3.0)], L=430, m=(60, 44, 40, 76))
    F.seg(A0, B1, STROKE); F.seg(A0, A1, STROKE); arc(F, A0, R, 0, 45)
    F.seg(A1, B2); arc(F, A1, r2, -90, -135)
    F.seg(A2, B3); arc(F, A2, r3, 0, 45)
    F.seg(A3, B4)
    right_mark(F, B2, A0, A1, 0.22); right_mark(F, B3, A2, A1, 0.22); right_mark(F, B4, A2, A3, 0.22)
    ang(F, A0, B1, A1, r"45^{\circ}", r=44, far=34)
    F.pt(A0, "A_{0}", "rt", -6, 4); F.pt(B1, "B_{1}", "lt", 2, 6); F.pt(B2, "B_{2}", "ct", 0, 8)
    F.pt(A1, "A_{1}", "lb", 4, -4); F.pt(A2, "A_{2}", "rb", -8, -2); F.pt(A3, "A_{3}", "rb", -8, -4)
    F.pt(B3, "B_{3}", "lc", 8, 0); F.pt(B4, "B_{4}", "ct", 0, 8)
    return F.render()


def G12_271():                      # 사분원과 현, 색칠한 S_n
    O_ = (0, 0)
    rs = [6 / math.sqrt(2) ** k for k in range(5)]
    A = [(-r * math.sqrt(0.5), r * math.sqrt(0.5)) for r in rs]
    B = [(r * math.sqrt(0.5), r * math.sqrt(0.5)) for r in rs]
    F = frame([(-4.3, 0), (4.3, 6.1)], L=430, m=(50, 20, 50, 50))
    for k in range(3):
        F.poly([A[k], B[k]] + arcpts(O_, rs[k + 1], 45, 135), PINK)   # 현 A_kB_k 아래, 호 A_{k+1}B_{k+1} 위
    for k in range(4):
        arc(F, O_, rs[k], 45, 135)
        F.seg(A[k], B[k])
    lines(F, A[0], O_, B[0], wd=STROKE)
    right_mark(F, O_, A[0], B[0], 0.28)
    vdots(F, (0, A[3][1] - 0.45), 0.22, 1.8)
    F.pt(O_, "O", "ct", 0, 8)
    for k in range(4):
        F.pt(A[k], "A_{%d}" % (k + 1), "rc", -8, 0); F.pt(B[k], "B_{%d}" % (k + 1), "lc", 8, 0)
    return F.render()


def G12_274():                      # 원 C_n, 내접하는 정사각형 R_n
    F = frame([(-3, -3), (3, 3)], L=520, m=(90, 20, 110, 20))
    r, hs = 3.0, []
    for k in range(1, 4):
        circle(F, (0, 0), r)
        h = r / math.sqrt(2)
        if k < 3:
            lines(F, (-h, -h), (h, -h), (h, h), (-h, h), (-h, -h))
        hs.append(h)
        r = h
    F.lab((3 * math.cos(math.radians(32)), 3 * math.sin(math.radians(32))), "C_{1}", "lb", 6, -4)
    for k, (ag, ly) in ((2, (-12, -0.55)), (3, (-30, -1.45))):      # C_2, C_3: 오른쪽 바깥 글자에서 지시선
        rr = 3 / math.sqrt(2) ** (k - 1)
        q = (rr * math.cos(math.radians(ag)), rr * math.sin(math.radians(ag)))
        s = F.P(3.35, ly)
        F.lab((3.35, ly), "C_{%d}" % k, "lc", 0, 0)
        pointer(F, (s[0] - 2, s[1]), q, 0.25)
    F.lab((0, hs[0] + 0.42), "R_{1}", "cc")
    s = F.P(-3.35, 1.05)
    F.lab((-3.35, 1.05), "R_{2}", "rc", 0, 0)
    pointer(F, (s[0] + 2, s[1]), (-1.5, 0.55), -0.25)
    hdots(F, (-0.25, 0), 0.25, 2.0)
    return F.render()


def G12_276():                      # 정삼각형 종이에서 가운데 삼각형 오려내기 반복(1, 2, 3단계)
    s3 = math.sqrt(3)
    def cut(F, l, r, t, d):
        if d == 0:
            return
        ml, mr, mb = mid(l, t), mid(r, t), mid(l, r)
        F.svg.append('<polygon points="%s" fill="#fff" stroke="#000" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % F.P(*q) for q in (ml, mr, mb)), LN))
        cut(F, l, mb, ml, d - 1); cut(F, mb, r, mr, d - 1); cut(F, ml, mr, t, d - 1)
    F = frame([(0, 0), (12.4, 0), (0, 1.5 * s3)], L=600, m=(16, 16, 16, 16))
    for i in range(3):
        x = i * 4.7
        L, R, T = (x, 0), (x + 3, 0), (x + 1.5, 1.5 * s3)
        F.poly([L, R, T], PINK)
        tri(F, L, R, T, STROKE)
        cut(F, L, R, T, i + 1)
        if i < 2:
            arrow(F, (x + 3.35, 1.3), (x + 4.35, 1.3))
    return F.render()


def SN_37():                        # 부채꼴과 삼각형, 색칠 반복(R1, R2)
    s3 = math.sqrt(3)
    A1, B, C1 = (0, 0), (2 * s3, 0), (s3, 1)
    def step(A, C):                 # A_k, C_k → A_{k+1}, C_{k+1}
        r = math.dist(A, C)
        An = (A[0] + r, 0)
        # A_n에서 30° 방향 직선과 BC1의 교점. BC1: y = (B[0]-x)/s3 ; 직선: y = (x-An[0])/s3 → x = (B[0]+An[0])/2
        x = (B[0] + An[0]) / 2
        return An, (x, (B[0] - x) / s3)
    A2, C2 = step(A1, C1)
    A3, C3 = step(A2, C2)
    off = -3.1
    sh = lambda p, k: (p[0], p[1] + off * k)
    F = frame([(0, 1.1), (2 * s3, 1.1), (0, off - 0.5), (2 * s3, off - 0.5)], L=430, m=(56, 40, 40, 70))
    for k, steps in ((0, [(A1, C1, A2, C2)]), (1, [(A1, C1, A2, C2), (A2, C2, A3, C3)])):
        for (A, C, An, Cn) in steps:
            r = math.dist(A, C)
            F.poly([sh(q, k) for q in arcpts(A, r, 0, 30)] + [sh(Cn, k)], PINK)
            arc(F, sh(A, k), r, 0, 30, LN)
            F.seg(sh(An, k), sh(Cn, k))
        tri(F, sh(A1, k), sh(B, k), sh(C1, k), STROKE)
        F.pt(sh(A1, k), "A_{1}", "rc", -6, 4); F.pt(sh(B, k), "B", "lc", 6, 4); F.pt(sh(C1, k), "C_{1}", "cb", 0, -8)
        F.pt(sh(A2, k), "A_{2}", "ct", 0, 6); F.pt(sh(C2, k), "C_{2}", "lb", 4, -4)
        F.lab((s3, off * k - 0.75), "R_{%d}" % (k + 1), "ct", 0, 0)
    F.pt(sh(A3, 1), "A_{3}", "ct", 0, 6); F.pt(sh(C3, 1), "C_{3}", "lb", 4, -4)
    vdots(F, (s3, off - 1.35), 0.13, 1.8)
    return F.render()


def SN_39():                        # A1(2, 4)에서 y=x 대칭, y=2x 위로 반복
    A = [(2, 4), (4, 2), (1, 2), (2, 1), (0.5, 1), (1, 0.5)]
    F = Frame((-1.0, 5.0), (-1.5, 5.0), 70, 70, (20, 16, 120, 12)); F.axes()
    F.seg((-0.7, -1.4), (2.4, 4.8), STROKE); F.seg((-1.0, -1.0), (4.8, 4.8), STROKE)
    for i in (0, 2, 4):
        F.seg(A[i], A[i + 1])
    F.dashed(A[1], A[2]); F.dashed(A[3], A[4])
    for p in A:
        dot(F, p, 4.2)
    F.pt((0, 0), "O", "lt", 6, 6)
    F.pt(A[0], "A_{1}", "rb", -8, -4); F.pt(A[1], "A_{2}", "lc", 8, 0); F.pt(A[2], "A_{3}", "rb", -8, -4)
    F.pt(A[3], "A_{4}", "lc", 8, 0)
    s = F.P(-0.55, 1.7)
    F.lab((-0.55, 1.7), r"\mathrm{A}_{5}", "rc", 0, 0)
    pointer(F, (s[0] + 2, s[1] + 4), A[4], -0.3)
    F.pt(A[5], "A_{6}", "lc", 10, 0)
    F.lab((2.4, 4.8), "y=2x", "lc", 6, 0); F.lab((4.8, 4.8), "y=x", "lc", 6, 0)
    return F.render()


def GM_74():                        # y=3x(x-1)과 직선 y=(1/2)^{n-1}(x-1), n=1, 2
    f = lambda x: 3 * x * (x - 1)
    F = Frame((-0.4, 1.45), (-1.0, 1.15), 380, 380, (20, 16, 20, 12)); F.axes()
    graph(F, f, -0.22, 1.27)
    for n in (1, 2):
        k = 0.5 ** (n - 1)
        F.seg((-0.12, k * (-0.12 - 1)), (1.42, k * 0.42))
        xp = k / 3
        P = (xp, f(xp))
        F.seg(P, (xp, 0))
        dot(F, P, 3.5)
        F.pt((xp, 0), "H_{%d}" % n, "cb", 10 if n == 1 else -10, -6)
    F.pt((1 / 3, f(1 / 3)), "P_{1}", "lt", 4, 6)
    s = F.P(-0.25, -0.3)
    F.lab((-0.25, -0.3), r"\mathrm{P}_{2}", "cc")
    pointer(F, (s[0] + 14, s[1] + 8), (1 / 6, f(1 / 6)), 0.3)
    dot(F, (1, 0), 3.5)
    F.pt((1, 0), "A", "lt", 6, 6)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((1.27, f(1.27)), "y=3x(x-1)", "rc", -10, 6)
    return F.render()

PROB = {
    "mi2p_G11_126.png": G11_126, "mi2p_GM_107.png": GM_107,
    "mi2p_G12_192.png": G12_192, "mi2p_G12_195.png": G12_195, "mi2p_G12_264.png": G12_264, "mi2p_G12_265.png": G12_265,
    "mi2p_G12_268.png": G12_268, "mi2p_G12_271.png": G12_271, "mi2p_G12_274.png": G12_274, "mi2p_G12_276.png": G12_276,
    "mi2p_SN_37.png": SN_37, "mi2p_SN_39.png": SN_39, "mi2p_GM_74.png": GM_74,
}
FIGS = {k: bold(v) for k, v in PROB.items()}

if __name__ == "__main__":
    wf = os.path.join(HERE, "mi2p_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        W[name_] = M.fit_shoot(name_, FIGS[name_], None, HERE)
        print(name_, W[name_])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
