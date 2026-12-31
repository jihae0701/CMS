# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 문제 그림 (2026-12-15).
내신고쟁이(G..)·수능특강(SN)·기출의 미래(GM) 문제 그림을 그림 약속(그림규칙/math-figure-rules)대로 다시 그림. 해설 그림은 그대로 둠.
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_mi2m.py [파일 …] → 도구/그림/mi2p_<목록>_<번호>.png, 폭 mi2p_widths.json
문제 그림이라 글씨 1.6배·선 1.4배(extras.bold). 그림 긴 변은 약속(LONG_SIDE)의 1.2배, 글씨 크기는 그대로. x축 왼쪽·y축 아래쪽 끝은 약속보다 AX_MORE(30px) 더 길게. mi2_fill.py가 문항 그림 자리에 이 PNG를 넣는다.
값(문자로만 주어진 것은 보기 좋은 값으로):
- G11_126  a=9 (P(2, 9), k=2) — y축은 0.2배로 줄여 그림
- G23_728  a=5 (k=ln5/ln(5/2)) — 답(a=8)으로 그리면 B가 O에 너무 붙어 보기 좋은 값으로
- G23_759  원본 그래프 모양대로(높이 1, x=2에서 위 1.7·아래 −0.9 끊김)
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
    F = frame([A, B, C, (0, -7), (-4, 0)], L=600, m=(30, 50, 50, 16))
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
    dims(F, B, C, "40", A, 0.05, extra=90)        # B₁·B₂ 이름 밑으로 지나가게 더 휘게(글자 피해 점선이 끊기지 않게)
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


# ================================================================ 3단원 지수함수와 로그함수의 미분
def odot(F, p, r=4.2):
    X, Y = F.P(*p)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (X, Y, r))


def G21_315():                      # y=3^x, y=6^x, 직선 x=a 위 P(a, 0), Q, R
    a = 0.7
    F = Frame((-1.6, 2.8), (-0.5, 7.3), 140, 46, (20, 50, 60, 12)); F.axes()
    graph(F, lambda x: 3 ** x, -1.55, math.log(7.1, 3))
    graph(F, lambda x: 6 ** x, -1.55, math.log(7.1, 6))
    F.seg((a, -0.4), (a, 7.1))
    dot(F, (a, 3 ** a)); F.pt((a, 3 ** a), "Q", "lt", 6, 4)
    dot(F, (a, 6 ** a)); F.pt((a, 6 ** a), "R", "rb", -6, -4)
    F.pt((a, 0), r"P(\mathit{a},~0)", "lt", 6, 6)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((math.log(7.1, 6), 7.1), "y=6^{x}", "rb", -2, -4)
    F.lab((math.log(7.1, 3), 7.1), "y=3^{x}", "lb", 2, -4)
    return F.render()


def G21_364():                      # y=g(x) 그래프
    F = Frame((-1.6, 3.6), (-1.3, 3.2), 95, 95, (20, 16, 20, 12)); F.axes()
    graph(F, lambda x: -math.sqrt(-x) * 0.85, -1.5, -0.0005)
    F.seg((0, 2), (2, 0), STROKE)
    graph(F, lambda x: 2 + math.sqrt(x - 2) * 0.85, 2.0005, 3.4)
    F.dashed((0, 2), (2, 2)); F.dashed((2, 2), (2, 0))
    odot(F, (0, 2)); odot(F, (2, 0)); dot(F, (0, 0), 4.2); dot(F, (2, 2), 4.2)
    F.lab((0, 2), "2", "rc", -8, 0); F.lab((2, 0), "2", "ct", 0, 8)
    F.pt((0, 0), "O", "lt", 6, 6)
    F.lab((3.4, 2 + math.sqrt(1.4) * 0.85), "y=g(x)", "rc", -4, -16)
    return F.render()


def G21_389():                      # f=log2(x+1), g=2^{-x}-1, 직선 x=t, A, B, H
    t = 1.3
    f = lambda x: math.log2(x + 1); g = lambda x: 2 ** (-x) - 1
    F = Frame((-0.9, 4.3), (-1.9, 2.5), 125, 125, (20, 60, 20, 12)); F.axes()
    graph(F, f, -0.6, 4.2); graph(F, g, -0.85, 4.2)
    F.seg((t, -1.5), (t, 2.4))
    A, B, H = (t, f(t)), (t, g(t)), (0, f(t))
    F.seg(H, A); right_mark(F, H, A, (0, 0), 0.1)
    for p in (A, B): dot(F, p)
    F.pt(A, "A", "rb", -6, -4); F.pt(B, "B", "rt", -6, 4); F.pt(H, "H", "rc", -8, 0)
    F.pt((0, 0), "O", "rt", -14, 4)
    F.lab((t, -1.5), "x=t", "rt", -4, 2)
    F.lab((4.2, 2.45), r"f(x)=\log_{2}(x+1)", "rb", 0, 0)
    F.lab((4.2, -1.05), r"g(x)=2^{-x}-1", "rt", 0, 0)
    return F.render()


def G21_390():                      # y=e^x 위 P, A(0, e), B(0, 1), C(2, 1), 삼각형 PAB·PBC
    t = 1.05
    P, A, B, C = (t, math.exp(t)), (0, math.e), (0, 1), (2, 1)
    F = Frame((-1.3, 2.6), (-0.4, 3.3), 130, 130, (20, 16, 20, 12))
    F.poly([P, A, B], SKY); F.poly([P, B, C], YELLOW)
    F.axes()
    graph(F, math.exp, -1.25, math.log(3.2))
    tri(F, P, A, B); tri(F, P, B, C)
    for p in (P, A, B, C): dot(F, p)
    F.pt(P, "P", "lc", 8, 0); F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "rc", -8, -4); F.pt(C, "C", "lc", 8, 0)
    F.lab(cen(P, A, B), "S_{1}", "cc", -4, 2); F.lab(cen(P, B, C), "S_{2}", "cc", 6, 4)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((math.log(3.2), 3.2), "y=e^{x}", "lc", 8, 6)
    return F.render()


def G21_392():                      # f=e^{2x}-1, g=-ln(x+1), 직선 y=t, P, Q, R
    t = 1.2
    f = lambda x: math.exp(2 * x) - 1; g = lambda x: -math.log(x + 1)
    F = Frame((-0.95, 2.6), (-1.25, 2.3), 150, 120, (20, 26, 110, 60)); F.axes()
    graph(F, f, -0.9, math.log(3.2) / 2); graph(F, g, -0.88, 2.5)
    F.seg((-0.9, t), (2.4, t))
    P, Q, R = (math.log(1 + t) / 2, t), (math.exp(-t) - 1, t), (0, t)
    for p in (P, Q, R): dot(F, p)
    F.pt(P, "P", "lt", 6, 4); F.pt(Q, "Q", "rt", -6, 4); F.pt(R, "R", "lb", 6, -4)
    F.pt((0, 0), "O", "lt", 3, 22)
    F.lab((2.4, t), "y=t", "lc", 6, 0)
    F.lab((0.62, 1.85), "f(x)=e^{2x}-1", "lc", 0, 0)
    F.lab((0.25, -1.3), r"g(x)=-\ln(x+1)", "lt", 0, 4)
    return F.render()


def ticks(F, p, q, n=1, h=0.07):     # 선분 pq 가운데 길이 같음 표시(짧은 금 n개)
    m = mid(p, q); dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    for i in range(n):
        o = (i - (n - 1) / 2) * 0.05
        c = (m[0] + ux * o, m[1] + uy * o)
        F.seg((c[0] - uy * h, c[1] + ux * h), (c[0] + uy * h, c[1] - ux * h), 1.5)


def G21_393():                      # y=ln(x+1) 위 P, Q, OR=OP인 R
    a = 1.5
    P = (a, math.log(a + 1)); Q = (a, 0); r = math.hypot(*P); R = (0, r)
    F = Frame((-0.6, 3.4), (-0.9, 2.45), 130, 130, (20, 16, 20, 12)); F.axes()
    graph(F, lambda x: math.log(x + 1), -0.55, 3.3)
    F.seg((0, 0), P); F.seg(P, R); F.seg(P, Q)
    right_mark(F, Q, P, (0, 0), 0.1)
    ticks(F, (0, 0), P, 2); ticks(F, (0, 0), R, 2)
    for p in (P, Q, R): dot(F, p)
    F.pt(P, "P", "lb", 4, -6); F.pt(Q, "Q", "ct", 0, 8); F.pt(R, "R", "rc", -8, 0)
    F.pt((0, 0), "O", "lt", 4, 6)
    F.lab((3.3, math.log(4.3)), r"y=\ln(x+1)", "rb", 0, -8)
    return F.render()


def G21_394():                      # y=ln(1+x)-ln x, 직선 x=n, A_n, B_n
    f = lambda x: math.log(1 + x) - math.log(x)
    n = 1.0
    F = Frame((-0.6, 5.6), (-0.5, 2.6), 110, 120, (20, 44, 140, 12)); F.axes()
    graph(F, f, 0.085, 5.5)
    F.seg((n, -0.4), (n, 2.5))
    A, B = (n, f(n)), (n, 0)
    for p in (A, B): dot(F, p)
    F.pt(A, "A_{\\mathit{n}}", "lb", 6, -4); F.pt(B, "B_{\\mathit{n}}", "lt", 6, 6)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((n, 2.5), "x=n", "lb", 6, 0)
    F.lab((1.4, 1.75), r"y=\ln(1+x)-\ln x", "lc", 0, 0)
    s0 = F.P(2.6, 1.55)
    pointer(F, s0, (3.0, f(3.0)), -0.25)
    return F.render()


def G21_395():                      # y=ln√x 위 P(2, ·), Q, 직선 PQ
    f = lambda x: 0.5 * math.log(x)
    P, Q = (2, f(2)), (6, f(6))
    k = (Q[1] - P[1]) / (Q[0] - P[0])
    F = Frame((-0.6, 7.2), (-0.7, 1.3), 75, 150, (20, 30, 30, 40)); F.axes()
    graph(F, f, 0.27, 7.1)
    F.seg((0.2, P[1] + k * (0.2 - 2)), (7.1, P[1] + k * 5.1))
    F.dashed(P, (2, 0))
    for p in (P, Q): dot(F, p)
    F.pt(P, "P", "rb", -4, -6); F.pt(Q, "Q", "cb", 0, -14)
    F.lab((2, 0), "2", "ct", 0, 8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((7.1, f(7.1)), r"y=\ln\sqrt{x}", "rt", 0, 40)
    return F.render()


def SN_76():                        # y=e^{x^2}-1 (x≥0), y=t, y=5t, A, B, C
    t = 0.35
    f = lambda x: math.exp(x * x) - 1
    A, B = (math.sqrt(math.log(1 + t)), t), (math.sqrt(math.log(1 + 5 * t)), 5 * t)
    C = (B[0], 0)
    F = Frame((-0.25, 1.5), (-0.3, 2.2), 280, 190, (20, 16, 20, 12))
    F.poly([A, B, C], SKY)
    F.axes()
    graph(F, f, 0, 1.12)
    F.seg((-0.2, t), (1.45, t)); F.seg((-0.2, 5 * t), (1.45, 5 * t))
    tri(F, A, B, C)
    right_mark(F, C, B, (0, 0), 0.06)
    for p in (A, B, C): dot(F, p)
    F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "lb", 6, -6); F.pt(C, "C", "ct", 0, 8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((1.45, t), "y=t", "rt", 0, 8); F.lab((1.45, 5 * t), "y=5t", "rt", 0, 8)
    F.lab((1.06, 2.1), "y=e^{x^{2}}-1", "rc", -14, 4)
    return F.render()


def GM_131():                       # y=ln x, y=-ln x, 직선 x=t, A, B, P(t, 0), Q
    t = 3.0
    A, B, P = (t, math.log(t)), (t, -math.log(t)), (t, 0)
    Q = (t - 1 / math.log(t), 0)
    F = Frame((-0.5, 4.4), (-1.5, 1.6), 120, 120, (20, 40, 170, 30))
    F.poly([A, Q, B], SKY)
    F.axes()
    graph(F, math.log, 0.23, 3.7); graph(F, lambda x: -math.log(x), 0.23, 3.7)
    F.seg((t, -1.45), (t, 1.55))
    tri(F, A, Q, B)
    for p in (A, B, P, Q): dot(F, p)
    F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "rt", -6, 6); F.pt(P, "P", "lt", 6, 4); F.pt(Q, "Q", "rt", -6, 6)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((t, 1.55), "x=t", "lb", 6, 0)
    F.lab((3.7, math.log(3.7)), r"y=\ln x", "lc", 8, 0); F.lab((3.7, -math.log(3.7)), r"y=-\ln x", "lc", 8, 0)
    return F.render()


def GM_132():                       # y=e^{x/2}, y=e^{x/2+3t}, 직선 x=k, P, Q, R (PQ=QR)
    t = 0.25
    k = 2 * math.log(6 * t / (math.exp(3 * t) - 1))
    f = lambda x: math.exp(x / 2); g = lambda x: math.exp(x / 2 + 3 * t)
    P, Q, R = (k, f(k)), (k, g(k)), (k + 6 * t, g(k))
    F = Frame((-2.6, 3.2), (-0.4, 4.6), 95, 95, (230, 44, 20, 12)); F.axes()
    graph(F, f, -2.55, 2.9); graph(F, g, -2.55, 2 * (math.log(4.5) - 3 * t))
    F.seg((k, -0.3), (k, 4.5)); F.seg((-0.2, Q[1]), (3.1, Q[1]))
    for p in (P, Q, R): dot(F, p)
    F.pt(P, "P", "lt", 6, 4); F.pt(Q, "Q", "rb", -6, -4); F.pt(R, "R", "lt", 6, 4)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((k, 4.5), "x=k", "lb", 6, 0)
    F.lab((-2.55, f(-2.55)), r"y=e^{\tfrac{x}{2}}", "rt", -4, 2)
    F.lab((-2.55, g(-2.55)), r"y=e^{\tfrac{x}{2}+3t}", "rb", -4, -2)
    return F.render()


def GM_133():                       # y=ln x와 x+y=t의 교점 P, H, y=e^x 위 Q, 삼각형 OHQ
    t = 0.6
    a = 1.0
    for _ in range(60):
        a -= (a + math.log(a) - t) / (1 + 1 / a)
    P, H, Q = (a, math.log(a)), (a, 0), (a, math.exp(a))
    F = Frame((-1.3, 3.0), (-1.4, 2.8), 120, 120, (20, 16, 20, 50))
    F.poly([(0, 0), H, Q], SKY)
    F.axes()
    graph(F, math.exp, -1.25, math.log(2.7)); graph(F, math.log, 0.26, 2.95)
    F.seg((t + 1.3, -1.3), (-1.25, t + 1.25))
    tri(F, (0, 0), H, Q); F.seg(H, P)
    right_mark(F, H, Q, (0, 0), 0.1)
    for p in (P, H, Q): dot(F, p)
    F.pt(P, "P", "lc", 18, -4); F.pt(H, "H", "lb", 6, -4); F.pt(Q, "Q", "lt", 8, 4)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((t + 1.3, -1.3), "x+y=t", "ct", 10, 6)
    F.lab((math.log(2.7), 2.7), "y=e^{x}", "lc", 8, 0); F.lab((2.95, math.log(2.95)), r"y=\ln x", "rb", 0, -10)
    return F.render()


# ================================================================ 4단원 삼각함수의 미분
def angdot(F, v, p, q, r=24):
    """꼭짓점 v의 각 v->p, v->q 가운데에 작은 점(같은 각 표시)"""
    X, Y = F.P(*v)
    a1 = math.atan2(-(p[1] - v[1]) * F.sy, (p[0] - v[0]) * F.sx)
    a2 = math.atan2(-(q[1] - v[1]) * F.sy, (q[0] - v[0]) * F.sx)
    d = (a2 - a1) % (2 * PI)
    if d > PI:
        a1, d = a2, 2 * PI - d
    a = a1 + d / 2
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="3" fill="#000"/>' % (X + r * math.cos(a), Y + r * math.sin(a)))


def cross(p1, p2, q1, q2):
    """직선 p1p2와 q1q2의 교점"""
    d1, d2 = (p2[0] - p1[0], p2[1] - p1[1]), (q2[0] - q1[0], q2[1] - q1[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((q1[0] - p1[0]) * d2[1] - (q1[1] - p1[1]) * d2[0]) / den
    return (p1[0] + d1[0] * t, p1[1] + d1[1] * t)


def G21_343():                      # ∠A=90°, AB=4, 꼭짓점 A에서 빗변에 내린 수선의 발 H, ∠B=θ
    th = math.radians(36)
    A, B = (0, 0), (4, 0)
    C = (0, 4 * math.tan(th))
    H = foot(A, B, C)
    F = frame([A, B, C, (2, -1.0)], L=420, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE); F.seg(A, H)
    right_mark(F, A, B, C, 0.25); right_mark(F, H, A, B, 0.25)
    ang(F, B, A, C, r"\theta", r=36, far=34)
    F.pt(A, "A", "rt", -6, 4); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "cb", 0, -8); F.pt(H, "H", "lb", 6, -6)
    dims(F, A, B, "4", C)
    return F.render()


def G21_344():                      # ∠B=θ, ∠C=2θ, A에서 BC에 내린 수선의 발 H
    t = math.radians(24)
    B, C = (0, 0), (6, 0)
    A = cross(B, (math.cos(t), math.sin(t)), C, (C[0] - math.cos(2 * t), math.sin(2 * t)))
    H = (A[0], 0)
    F = frame([A, B, C], L=460, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE); F.seg(A, H)
    right_mark(F, H, C, A, 0.3)
    ang(F, B, C, A, r"\theta", r=40, far=34)
    ang(F, C, A, B, r"2\theta", r=30, far=34)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(H, "H", "ct", 0, 8)
    return F.render()


def G21_345():                      # ∠B=90°, BC=1, ∠A=θ
    th = math.radians(30)
    A, B = (0, 0), (1 / math.tan(th), 0)
    C = (B[0], 1)
    F = frame([A, B, C, (B[0] + 0.3, 0.5)], L=420, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE)
    right_mark(F, B, A, C, 0.1)
    ang(F, A, B, C, r"\theta", r=40, far=34)
    F.pt(A, "A", "rt", -6, 4); F.pt(B, "B", "lt", 6, 4); F.pt(C, "C", "cb", 0, -8)
    dims(F, B, C, "1", A)
    return F.render()


def G21_444():                      # 원 O 위의 A, B, C, AC=4, BC=3, ∠AOB=θ
    c = math.asin(1 / 3)
    AB = math.sqrt(25 - 24 * math.cos(c))
    R = AB / (2 * math.sin(c))
    O_ = (0, 0)
    a0 = -80
    A = (R * math.cos(math.radians(a0)), R * math.sin(math.radians(a0)))
    aB = a0 + math.degrees(2 * c)
    B = (R * math.cos(math.radians(aB)), R * math.sin(math.radians(aB)))
    aC = a0 + math.degrees(2 * math.asin(4 / (2 * R)))
    C = (R * math.cos(math.radians(aC)), R * math.sin(math.radians(aC)))
    F = frame([(-R, -R), (R, R)], L=440, m=(56, 56, 56, 56))
    circle(F, O_, R); tri(F, A, B, C, LN); lines(F, A, O_, B)
    dot(F, O_)
    ang(F, O_, A, B, r"\theta", r=34, far=20)
    F.pt(O_, "O", "rc", -10, 0); F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "lt", 6, 2); F.pt(C, "C", "lb", 4, -6)
    dims(F, A, C, "4", O_, 0.06)
    dims(F, B, C, "3", A, 0.08)
    return F.render()


def G21_442():                      # 지름 AB=2인 반원, 호 위의 P, ∠PAB=θ
    th = math.radians(33)
    A, B, O_ = (-1, 0), (1, 0), (0, 0)
    P = (-1 + 2 * math.cos(th) ** 2, 2 * math.cos(th) * math.sin(th))
    F = frame([(-1, 0), (1, 1), (0, -0.35)], L=440, m=(56, 56, 56, 56))
    arc(F, O_, 1, 0, 180); F.seg(A, B, STROKE)
    lines(F, A, P, B)
    dot(F, O_)
    ang(F, A, B, P, r"\theta", r=40, far=34)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(P, "P", "lb", 4, -6); F.pt(O_, "O", "ct", 0, 8)
    dims(F, A, B, "2", P, 0.4)
    return F.render()


def G21_473():                      # 지름 AB=6인 원, P, Q(PQ⊥AB), ∠PAB=θ, 삼각형 BPQ
    th = math.radians(26)
    A, B, O_ = (-3, 0), (3, 0), (0, 0)
    P = (-3 + 6 * math.cos(th) ** 2, 6 * math.cos(th) * math.sin(th))
    Q, H = (P[0], -P[1]), (P[0], 0)
    F = frame([(-3, -3), (3, 3)], L=440, m=(56, 56, 56, 56))
    F.poly([B, P, Q], SKY)
    circle(F, O_, 3); F.seg(A, B, LN)
    lines(F, A, P, Q, B, P)
    right_mark(F, H, A, P, 0.32)
    dot(F, O_)
    ang(F, A, B, P, r"\theta", r=40, far=34)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(P, "P", "lb", 4, -6); F.pt(Q, "Q", "lt", 4, 6)
    dims(F, A, B, "6", P, 0.12)
    return F.render()


def G21_478():                      # ∠B=90°, AC=4, 수선의 발 D, BD를 지름으로 하는 원과 AB, BC의 교점 P, Q
    th = math.radians(30)
    A, C = (0, 0), (4, 0)
    ab = 4 * math.cos(th)
    B = (ab * math.cos(th), ab * math.sin(th))
    D = (B[0], 0)
    P, Q = foot(D, A, B), foot(D, B, C)
    Oc = mid(B, D)
    F = frame([A, C, B, (2, -0.8)], L=460, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE); F.seg(B, D); F.seg(P, Q)
    circle(F, Oc, B[1] / 2, LN)
    right_mark(F, B, A, C, 0.22); right_mark(F, D, C, B, 0.22)
    ang(F, A, C, B, r"\theta", r=40, far=34)
    F.pt(A, "A", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(B, "B", "cb", 0, -8); F.pt(D, "D", "ct", 0, 8)
    F.pt(P, "P", "rb", -6, -4); F.pt(Q, "Q", "lb", 6, -2)
    dims(F, A, C, "4", B)
    return F.render()


def G21_492():                      # 직사각형 OABC를 A 중심으로 시계방향 θ 회전, B → B'
    th = math.radians(35)
    O_, A, B, C = (0, 0), (1, 0), (1, 2), (0, 2)
    u, v = (-math.cos(th), math.sin(th)), (2 * math.sin(th), 2 * math.cos(th))
    O2 = (A[0] + u[0], A[1] + u[1]); B2 = (A[0] + v[0], A[1] + v[1]); C2 = (O2[0] + v[0], O2[1] + v[1])
    F = Frame((-0.6, 2.6), (-0.6, 2.6), 150, 150, (20, 16, 20, 12)); F.axes()
    lines(F, O_, A, B, C, O_, wd=STROKE)
    for p, q in ((A, O2), (O2, C2), (C2, B2), (B2, A)):
        F.seg(p, q, 1.8, DASH)
    ang(F, A, O_, O2, r"\theta", r=44, far=18)
    F.pt(O_, "O", "rt", -6, 6); F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "lb", 6, -2); F.pt(C, "C", "rc", -8, 0)
    F.pt(B2, "B'", "lc", 8, 0)
    return F.render()


def SN_69():                        # 원 x²+y²=1, A(-1, 0), B(1, 0), P, Q, BP의 중점 M, ∠PBA=θ
    th = math.radians(62)
    A, B = (-1, 0), (1, 0)
    P = (math.cos(PI - 2 * th), math.sin(PI - 2 * th))
    Q = (0, P[1] / (P[0] + 1))
    Mm = mid(B, P)
    F = Frame((-1.45, 1.6), (-1.25, 1.35), 150, 150, (20, 16, 20, 12)); F.axes()
    circle(F, (0, 0), 1, LN)
    lines(F, A, P, B)
    dot(F, Mm)
    ang(F, B, A, P, r"\theta", r=30, far=12)
    F.pt(A, "A", "rt", -6, 4); F.pt(B, "B", "lt", 6, 4); F.pt(P, "P", "cb", 0, -8); F.pt(Q, "Q", "rb", -6, -2)
    F.pt(Mm, "M", "lb", 16, -8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((-1.4, 1.05), "x^{2}+y^{2}=1", "lb", 0, 0)
    return F.render()


def SN_70():                        # AB=BC=1, ∠ABC=θ, BC의 연장선 위 D, ∠CAD=θ, 삼각형 ACD
    th = math.radians(28)
    B, C = (0, 0), (1, 0)
    A = (math.cos(th), math.sin(th))
    def g(d):
        u, w = (C[0] - A[0], C[1] - A[1]), (d - A[0], -A[1])
        return math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))) - th
    lo, hi = 1.0001, 5.0
    for _ in range(80):
        md = (lo + hi) / 2
        lo, hi = (md, hi) if g(md) < 0 else (lo, md)
    D = (lo, 0)
    F = frame([A, B, D, (0, -0.05)], L=460, m=(56, 56, 56, 56))
    F.poly([A, C, D], SKY)
    tri(F, A, B, D, STROKE); F.seg(A, C)
    ang(F, B, C, A, r"\theta", r=46, far=14)
    ang(F, A, C, D, r"\theta", r=40, far=40)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "ct", 0, 8); F.pt(D, "D", "lc", 8, 0)
    Lp = lerp(A, D, 0.3)
    F.lab(Lp, r"f(\theta)", "lb", 36, -10)
    X1, Y1 = F.P(*Lp); X2, Y2 = F.P(*cen(A, C, D))
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"/>' % (X1 + 36, Y1 - 8, X2 + 4, Y2 - 4))
    return F.render()


def SN_75():                        # AB=2, AC=1, ∠CAB의 이등분선 AD, DE∥AC, F=AD∩CE
    th = math.radians(70)
    A, B = (0, 0), (2, 0)
    C = (math.cos(th), math.sin(th))
    D = ((B[0] + 2 * C[0]) / 3, (B[1] + 2 * C[1]) / 3)
    E = (2 / 3, 0)
    Fp = cross(A, D, C, E)
    F = frame([A, B, C], L=460, m=(56, 56, 56, 96))
    F.poly([B, D, E], SKY); F.poly([C, Fp, D], SKY)
    tri(F, A, B, C, STROKE); lines(F, A, D); lines(F, C, E); lines(F, E, D)
    angdot(F, A, B, D, 30); angdot(F, A, D, C, 30)
    F.pt(A, "A", "rt", -6, 4); F.pt(B, "B", "lc", 8, 0); F.pt(C, "C", "cb", 0, -8); F.pt(D, "D", "lb", 6, -4)
    F.pt(E, "E", "ct", 0, 8); F.pt(Fp, "F", "rc", -8, -2)
    from draw2_1 import angle_arc
    angle_arc(F, A, B, C, 46)
    F.lab(A, r"\theta", "ct", 66, 36)
    X, Y = F.P(*A)
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"/>'
                 % (X + 62, Y + 36, X + 46 * math.cos(math.radians(28)), Y - 46 * math.sin(math.radians(28))))
    F.lab(cen(B, D, E), r"f(\theta)", "cc", 0, 0); F.lab(cen(C, Fp, D), r"g(\theta)", "cc", 4, 0)
    return F.render()


def GM_152():                       # y=1-x² (0<x<1) 위의 P, H, A(0, 1), ∠APH=θ₁, ∠HPO=θ₂
    t = 0.5
    P, H, A = (t, 1 - t * t), (0, 1 - t * t), (0, 1)
    F = Frame((-0.3, 1.5), (-0.25, 1.2), 300, 300, (20, 16, 20, 12)); F.axes()
    graph(F, lambda x: 1 - x * x, 0, 1, dashed=False)
    lines(F, A, P, (0, 0)); F.seg(H, P)
    right_mark(F, H, P, (0, 0), 0.05)
    for q in (P, A, H): dot(F, q)
    ang(F, P, A, H, r"\theta_{1}", r=40, far=52)
    ang(F, P, H, (0, 0), r"\theta_{2}", r=56, far=20)
    F.pt(P, "P", "lb", 6, -4); F.pt(A, "A", "rc", -8, 0); F.pt(H, "H", "rc", -8, 0)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((0.88, 1 - 0.88 ** 2), "y=1-x^{2}", "lb", 14, -6)
    return F.render()


def GM_155():                       # AB=5, AC=2√5, AD⊥BC, AE:ED=3:1, EC=√5, ∠ABD=α, ∠DCE=β
    B, D, C, A, E = (-3, 0), (0, 0), (2, 0), (0, 4), (0, 1)
    F = frame([A, B, C], L=400, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE); lines(F, A, D); lines(F, E, C)
    right_mark(F, D, C, A, 0.3)
    ang(F, B, C, A, r"\alpha", r=40, far=14)
    ang(F, C, B, E, r"\beta", r=40, far=14)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(D, "D", "ct", 0, 8)
    F.pt(E, "E", "rc", -8, 0)
    return F.render()


def GM_166():                       # 사분원 OAB, 호 위 P, 수선의 발 H, Q=PH∩AB, 삼각형 AQH
    th = math.radians(50)
    O_, A, B = (0, 0), (1, 0), (0, 1)
    P = (math.cos(th), math.sin(th)); H = (P[0], 0); Q = (P[0], 1 - P[0])
    F = frame([(-0.05, -0.05), (1, 1)], L=400, m=(56, 56, 56, 56))
    F.poly([A, Q, H], SKY)
    arc(F, O_, 1, 0, 90); lines(F, B, O_, A, wd=STROKE)
    lines(F, O_, P, H); lines(F, A, B)
    right_mark(F, H, A, P, 0.06)
    ang(F, O_, A, P, r"\theta", r=34, far=14)
    F.pt(O_, "O", "rt", -6, 6); F.pt(A, "A", "lt", 4, 4); F.pt(B, "B", "rc", -8, 0); F.pt(P, "P", "lb", 6, -6)
    F.pt(H, "H", "ct", 0, 8); F.pt(Q, "Q", "lc", 8, 0)
    return F.render()


def GM_179():                       # 지름 AB=1인 반원 위 P, ∠ABP 삼등분선과 AP의 교점 Q, R, 삼각형 BRQ
    th = math.radians(26)
    A, B, O_ = (0, 0), (1, 0), (0.5, 0)
    P = (math.cos(th) ** 2, math.cos(th) * math.sin(th))
    b = PI / 2 - th                                  # ∠ABP
    def on_ap(k):                                    # B에서 BA 쪽으로 k·b/3 돌린 직선과 AP의 교점
        a = PI - k * b / 3
        return cross(A, P, B, (B[0] + math.cos(a), math.sin(a)))
    Q, R = on_ap(1), on_ap(2)
    F = frame([(0, 0), (1, 0.5)], L=440, m=(56, 56, 56, 56))
    F.poly([B, R, Q], SKY)
    arc(F, O_, 0.5, 0, 180); F.seg(A, B, STROKE)
    lines(F, A, P, B); lines(F, B, Q); lines(F, B, R)
    ang(F, A, B, P, r"\theta", r=40, far=34)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(P, "P", "lb", 4, -6)
    F.pt(Q, "Q", "cb", -2, -8); F.pt(R, "R", "cb", -2, -8)
    return F.render()


# ================================================================ 5단원 여러 가지 미분법
def ellipse(F, c, rx, ry, a0=0, a1=360, dashed=False, wd=STROKE):
    q = [(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * i / 90)), c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * i / 90))) for i in range(91)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"%s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*u) for u in q), wd, ' stroke-dasharray="%s"' % DASH if dashed else ""))


def G22_577():                      # 지름 AB(반지름 1)인 반원, P, AP의 중점 M, 직선 OM과 P에서의 접선의 교점 Q, ∠PAO=θ
    th = math.radians(27)
    A, B, O_ = (-1, 0), (1, 0), (0, 0)
    P = (math.cos(2 * th), math.sin(2 * th))
    Mm = mid(A, P)
    Q = cross(O_, Mm, P, (P[0] - P[1], P[1] + P[0]))
    T = (P[0] + 0.45 * P[1], P[1] - 0.45 * P[0])
    F = frame([A, B, Q, T, (0, -0.25)], L=440, m=(56, 56, 56, 56))
    arc(F, O_, 1, 0, 180); F.seg(A, B, STROKE)
    lines(F, A, P, B); lines(F, O_, Q); lines(F, Q, T)
    ticks(F, A, Mm, 2); ticks(F, Mm, P, 2)
    dot(F, O_)
    ang(F, A, B, P, r"\theta", r=40, far=30)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(O_, "O", "ct", 0, 8); F.pt(P, "P", "lb", 6, -6)
    F.pt(Mm, "M", "rb", -12, -2); F.pt(Q, "Q", "rc", -8, 0)
    dims(F, A, O_, "1", P, 0.25)
    return F.render()


def G22_605():                      # f: (2, 0)에서 꺾인 직선, g: (4, 3/2)에서 꺾인 직선
    f = lambda x: 1.1 * (2 - x) if x < 2 else 2 * (x - 2)
    g = lambda x: 3.5 - x / 2 if x < 4 else 1.5 + (x - 4)
    F = Frame((-1.7, 6.3), (-0.7, 4.4), 80, 80, (20, 16, 20, 12)); F.axes()
    F.polyline([(-0.35, f(-0.35)), (2, 0), (3.95, f(3.95))])
    F.polyline([(-0.35, g(-0.35)), (4, 1.5), (5.0, g(5.0))])
    F.dashed((0, 3), (1, 3)); F.dashed((1, 3), (1, 0))
    F.dashed((0, 2), (3, 2)); F.dashed((3, 2), (3, 0))
    F.dashed((0, 1.5), (4, 1.5)); F.dashed((4, 1.5), (4, 0))
    for k in (1, 2, 3, 4):
        F.lab((k, 0), str(k), "ct", 0, 8)
    F.lab((0, 3), "3", "rc", -8, 0); F.lab((0, 2), "2", "rc", -8, 0)
    F.lab((0, 3.5), r"\frac{7}{2}", "rc", -52, -4)
    pointer(F, (F.P(0, 3.5)[0] - 50, F.P(0, 3.5)[1] - 4), (0, 3.5), 0.25)
    F.lab((0, 1.5), r"\frac{3}{2}", "rc", -52, 16)
    pointer(F, (F.P(0, 1.5)[0] - 50, F.P(0, 1.5)[1] + 8), (0, 1.5), -0.25)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((3.95, f(3.95)), "y=f(x)", "rb", -6, 0)
    F.lab((5.0, g(5.0)), "y=g(x)", "cb", -10, -6)
    return F.render()


def G22_608():                      # y=2√x, A(1, 0), B(t, 2√t), C(t, 0), 직선 l, 삼각형 BAC
    t = 4.0
    A, B, C = (1, 0), (t, 2 * math.sqrt(t)), (t, 0)
    k = B[1] / (B[0] - A[0])
    F = Frame((-0.7, 8.4), (-1.0, 6.0), 70, 70, (20, 16, 20, 12))
    F.poly([A, B, C], SKY)
    F.axes()
    graph(F, lambda x: 2 * math.sqrt(max(x, 0)), 0, 5.8)
    F.seg((0.4, -0.6 * k), (5.2, 4.2 * k))
    F.dashed(B, C)
    right_mark(F, C, A, B, 0.22)
    dot(F, B)
    F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "rb", -6, -4); F.pt(C, "C", "ct", 0, 8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((5.2, k * 4.2), "l", "lb", 4, -2)
    F.lab((5.8, 2 * math.sqrt(5.8)), r"y=2\sqrt{x}", "lt", 6, 6)
    return F.render()


def G22_613():                      # y=x^{3/2} 위의 점 P, 선분 OP
    x0 = 1.3
    P = (x0, x0 ** 1.5)
    F = Frame((-0.5, 3.9), (-0.5, 3.6), 120, 120, (20, 16, 20, 12)); F.axes()
    graph(F, lambda x: max(x, 0) ** 1.5, 0, 2.3)
    F.seg((0, 0), P)
    dot(F, P)
    F.lab(P, r"\mathrm{P}(x,\ x^{\tfrac{3}{2}})", "lc", 10, 4)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((2.3, 2.3 ** 1.5), r"y=x^{\tfrac{3}{2}}", "lc", 8, 14)
    return F.render()


def G22_618():                      # 원뿔 모양 유리잔(반지름 2π, 높이 10), 수면 반지름 3
    R, Hh = 2 * PI, 10.0
    h = Hh * 3 / R
    ry = 1.1
    F = frame([(-R, Hh + ry), (R, Hh), (0, -4.2), (-3.4, -3.6), (R + 2.5, 0)], L=420, m=(56, 56, 56, 56))
    water = [(3 * math.cos(math.radians(a)), h + ry * 3 / R * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    F.poly([(0, 0)] + water, SKY)
    ellipse(F, (0, Hh), R, ry)
    lines(F, (-R, Hh), (0, 0), (R, Hh), wd=STROKE)
    ellipse(F, (0, h), 3, ry * 3 / R, 180, 360, wd=LN)
    ellipse(F, (0, h), 3, ry * 3 / R, 0, 180, dashed=True, wd=LN)
    F.dashed((0, Hh), (R, Hh)); F.dashed((0, h), (3, h)); F.dashed((0, Hh), (0, 0))
    lines(F, (-0.18, 0), (-0.18, -3.2)); lines(F, (0.18, 0), (0.18, -3.2))
    ellipse(F, (0, -3.6), 3.2, 0.55)
    F.lab((R / 2, Hh + ry), r"2\pi\ \mathrm{cm}", "cb", 0, -4)
    F.lab((0, Hh / 2 + 1.5), r"10\ \mathrm{cm}", "rc", -8, 0)
    F.lab((3, h), r"3\ \mathrm{cm}", "lc", 34, -14)
    pointer(F, (F.P(3, h)[0] + 30, F.P(3, h)[1] - 14), (1.6, h), 0.3)
    return F.render()


def G22_629():                      # y=f(x)(아래로 볼록, 증가), y=x, f(b)=a, f(c)=b
    f = lambda x: 0.758 + 0.02195 * math.exp(1.6 * x)
    a, b, c = 1.0, 1.5, 2.2
    F = Frame((-0.9, 4.6), (-0.6, 3.6), 110, 110, (20, 16, 20, 12)); F.axes()
    graph(F, f, -0.85, 3.0)
    F.seg((-0.5, -0.5), (3.45, 3.45))
    F.dashed((a, 0), (a, a)); F.dashed((0, a), (b, a))
    F.dashed((b, 0), (b, b)); F.dashed((0, b), (c, b))
    F.dashed((c, 0), (c, c)); F.dashed((0, c), (c, c))
    F.lab((a, 0), "a", "ct", 0, 8); F.lab((b, 0), "b", "ct", 0, 8); F.lab((c, 0), "c", "ct", 0, 8)
    F.pt((0, 0), "O", "lt", 6, 6)
    F.lab((3.0, f(3.0)), "y=f(x)", "rc", -14, 4)
    F.lab((3.45, 3.45), "y=x", "lc", 6, 0)
    return F.render()


def SN_103():                       # 부채꼴 OAB(반지름 1, 중심각 π/2), 호 위 P, ∠POA=x, OB 위 중심, B 지나고 OP에 접하는 원
    x = math.radians(37)
    O_, A, B = (0, 0), (1, 0), (0, 1)
    P = (math.cos(x), math.sin(x))
    r = math.cos(x) / (1 + math.cos(x))
    F = frame([(-r, 0), (1, 1)], L=420, m=(56, 56, 56, 56))
    arc(F, O_, 1, 0, 90); lines(F, B, O_, A, wd=STROKE); lines(F, O_, P)
    circle(F, (0, 1 - r), r, LN)
    ang(F, O_, A, P, "x", r=36, far=14)
    F.pt(O_, "O", "rt", -6, 6); F.pt(A, "A", "lt", 4, 6); F.pt(B, "B", "cb", 0, -8); F.pt(P, "P", "lb", 6, -6)
    return F.render()


def GM_231():                       # BC=1, ∠ABC=π/3, ∠ACB=2θ인 삼각형 ABC와 내접원
    c2 = math.radians(40)
    B, C = (0, 0), (1, 0)
    A = cross(B, (math.cos(PI / 3), math.sin(PI / 3)), C, (1 + math.cos(PI - c2), math.sin(PI - c2)))
    a, b, c = 1, math.dist(A, C), math.dist(A, B)
    I = ((a * A[0] + b * B[0] + c * C[0]) / (a + b + c), (a * A[1] + b * B[1] + c * C[1]) / (a + b + c))
    F = frame([A, B, C, (0.5, -0.2)], L=400, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE)
    circle(F, I, I[1], LN)
    ang(F, B, C, A, r"\frac{\pi}{3}", r=30, far=34)
    ang(F, C, A, B, r"2\theta", r=34, far=30)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0)
    dims(F, B, C, "1", A, 0.2)
    return F.render()


def SN_109():                       # 정삼각형 OAB, 반원 (x-1)²+y²=1 (y≥0) 위 P, 직선 OP와 AB의 교점 Q, 각 θ
    th = math.radians(33)
    O_, A, B = (0, 0), (-2, 0), (-1, -math.sqrt(3))
    P = (2 * math.cos(th) ** 2, 2 * math.cos(th) * math.sin(th))
    Q = cross(O_, P, A, B)
    E = (P[0] * 1.3, P[1] * 1.3); S = (Q[0] * 1.25, Q[1] * 1.25)
    F = Frame((-2.5, 3.9), (-2.0, 1.6), 100, 100, (20, 16, 20, 12)); F.axes()
    arc(F, (1, 0), 1, 0, 180)
    tri(F, O_, A, B, STROKE)
    F.seg(S, E)
    dot(F, P); dot(F, Q)
    ang(F, O_, (1, 0), P, r"\theta", r=34, far=14)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "ct", 0, 8); F.pt(Q, "Q", "rt", -8, 2); F.pt(P, "P", "cb", -2, -8)
    F.pt(O_, "O", "lt", 6, 6)
    F.lab((0.3, -0.85), r"(x-1)^{2}+y^{2}=1", "lc", 0, 0)
    F.lab((0.3, -1.4), r"(y\ge 0)", "lc", 0, 0)
    return F.render()


# ================================================================ 6단원 도함수의 활용 (1)
def G23_728():                      # y=a^{x-1}(a=5로 그림), y=2^x의 교점 P(k, ·), 두 접선과 x축의 교점 A, B, C(k, 0)
    a = 5.0
    k = math.log(a) / (math.log(a) - math.log(2))
    f = lambda x: 2 ** x
    P = (k, f(k))
    eps = 0.16                       # 사용자 요청: 곡선이 x축에 닿아 보이면 안 됨 → y=a^{x-1}을 점근선 위로 조금 띄워 그림(P는 지남)
    g = lambda x: eps + (P[1] - eps) * a ** (x - k)
    mB, mA = f(k) * math.log(2), (P[1] - eps) * math.log(a)
    B, A, C = (k - P[1] / mB, 0), (k - P[1] / mA, 0), (k, 0)
    F = Frame((-2.0, 3.5), (-0.45, 4.6), 80, 70, (20, 16, 20, 12)); F.axes()
    top = 3.95
    graph(F, f, -1.75, math.log(top, 2))
    graph(F, g, -1.75, k + math.log((top - eps) / (P[1] - eps), a))
    y0 = -0.38
    F.seg((k + (y0 - P[1]) / mB, y0), (k + (top - P[1]) / mB, top))
    F.seg((k + (y0 - P[1]) / mA, y0), (k + (top - 0.1 - P[1]) / mA, top - 0.1))
    F.dashed(P, C)
    dot(F, P)
    F.pt(P, "P", "lc", 8, 4)
    F.pt(B, "B", "ct", 8, 8); F.pt(A, "A", "ct", -22, 8); F.pt(C, "C", "ct", 7, 8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((k + math.log((top - eps) / (P[1] - eps), a), top), r"y=a^{x-1}", "rb", -10, -2)
    F.lab((math.log(top, 2), top), r"y=2^{x}", "lb", 6, -2)
    return F.render()


def G23_759():                      # y=f'(x): x<-5/3 직선(-2에서 0), -5/3~0 상수, 0~2 (1에서 접함), x=2 끊김, 2~ (3에서 접함)
    h, d, e = 1.0, 1.7, -0.9
    s = h / (2 - 5 / 3)
    F = Frame((-2.6, 4.6), (-1.45, 2.25), 85, 85, (20, 16, 20, 12)); F.axes()
    F.polyline([(-2 - 1.3 / s, -1.3), (-5 / 3, h), (0, h)])
    graph(F, lambda x: (x - 1) ** 2 * (1 + 0.35 * x), 0, 1.985)
    graph(F, lambda x: -0.9 * (x - 3) ** 2, 2.015, 4.2)
    F.dashed((-1, 0), (-1, h))
    F.dashed((0, d), (2, d)); F.dashed((2, d), (2, e))
    odot(F, (2, d)); odot(F, (2, e))
    F.lab((-2, 0), "-2", "rb", -4, -6)
    F.lab((-1, 0), "-1", "ct", 0, 8)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "ct", -14, 8); F.lab((3, 0), "3", "ct", 0, 8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((2, d), r"y=f'(x)", "cb", 0, -10)
    return F.render()


# ================================================================ 7단원 도함수의 활용 (2)
def G23_766():                      # 5차 다항함수 f의 도함수 y=f'(x): 0 근처 근, x=1 극대, x=4에서 x축에 접함, x=6 극대 (f''(1)=f''(4)=f''(6)=0이 되도록 만든 식)
    r, s_ = -0.194, 6.861            # f'(x) = -(x-r)(x-4)²(x-s) 꼴에서 f''의 근이 1, 4, 6이 되게 고른 값
    fp = lambda x: -(x - r) * (x - 4) ** 2 * (x - s_) / 30
    F = Frame((-0.9, 8.0), (-0.75, 2.45), 52, 85, (20, 16, 20, 12)); F.axes()
    graph(F, fp, -0.42, 7.08)
    F.dashed((1, 0), (1, fp(1))); F.dashed((6, 0), (6, fp(6)))
    F.pt((0, 0), "O", "lt", 3, 6)
    F.lab((1, 0), "1", "ct", 2, 8); F.lab((4, 0), "4", "ct", 0, 8); F.lab((6, 0), "6", "ct", 0, 8)
    F.lab((1, fp(1)), r"y=f'(x)", "lb", 14, 10)
    return F.render()


def G23_776():                      # 다항함수 f의 도함수 y=f'(x): a에서 x축을 지남, b 극대, O에서 x축에 접함, c 극대, d에서 지남, e 극소, f에서 지남
    a_, d_, f_ = -2.0, 3.0, 4.3
    fp = lambda x: (x - a_) * x * x * (x - d_) * (x - f_) / 16
    def crit(lo, hi):                # 구간 안 극점(수치)
        h = 1e-5; g = lambda x: (fp(x + h) - fp(x - h)) / (2 * h)
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(lo) * g(m) > 0 else (lo, m)
        return (lo + hi) / 2
    b_, c_, e_ = crit(a_, -0.05), crit(0.05, d_), crit(d_, f_)
    F = Frame((-2.9, 5.6), (-2.45, 2.6), 58, 58, (20, 16, 20, 12)); F.axes()
    graph(F, fp, -2.32, 4.9)
    F.dashed((b_, 0), (b_, fp(b_))); F.dashed((c_, 0), (c_, fp(c_))); F.dashed((e_, 0), (e_, fp(e_)))
    F.pt((0, 0), "O", "ct", 7, 8)
    for x, t, dx in ((b_, "b", 0), (c_, "c", 0), (d_, "d", -9), (f_, "f", 9)):
        F.lab((x, 0), t, "ct", dx, 8)
    F.lab((a_, 0), "a", "cb", -9, -4)              # a 오른쪽 아래는 b 글자 자리라 왼쪽 위에
    F.lab((e_, 0), "e", "cb", 0, -6)
    F.lab((4.9, fp(4.9)), r"y=f'(x)", "rc", -10, 6)
    return F.render()


def G23_785():                      # 반지름 1인 반원, 지름 AB를 한 변으로 하는 내접 사다리꼴 ABCD, ∠AOD=θ
    th = math.radians(58)
    O_, A, B = (0, 0), (-1, 0), (1, 0)
    D, C = (-math.cos(th), math.sin(th)), (math.cos(th), math.sin(th))
    F = frame([(-1, 0), (1, 1), (0, -0.3)], L=440, m=(56, 56, 56, 56))
    F.poly([A, B, C, D], SKY)
    arc(F, O_, 1, 0, 180); F.seg(A, B, STROKE)
    lines(F, A, D, C, B); F.seg(O_, D)
    dot(F, O_)
    ang(F, O_, A, D, r"\theta", r=30, far=16)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(C, "C", "lb", 4, -6); F.pt(D, "D", "rb", -4, -6)
    F.pt(O_, "O", "ct", 0, 8)
    dims(F, O_, B, "1", C, 0.3)
    return F.render()


def G23_787():                      # ∠B=90°, AB=2, BC=5인 직각삼각형 ABC, 빗변 AC 위의 P, P에서 BC에 내린 수선의 발 Q
    A, B, C = (0, 2), (0, 0), (5, 0)
    Q = (1.7, 0); P = (1.7, 2 * (1 - 1.7 / 5))
    F = frame([(-0.5, -0.6), (5, 2)], L=440, m=(56, 56, 56, 56))
    tri(F, A, B, C, STROKE)
    lines(F, A, Q, P)
    right_mark(F, B, C, A, 0.16); right_mark(F, Q, C, P, 0.16)
    F.pt(A, "A", "rb", -4, -4); F.pt(B, "B", "rt", -6, 6); F.pt(C, "C", "lc", 8, 0)
    F.pt(P, "P", "lb", 4, -6); F.pt(Q, "Q", "ct", 0, 8)
    dims(F, A, B, "2", C, 0.2)
    dims(F, B, C, "5", A, 0.28)
    return F.render()


def G23_816():                      # 원점 중심 반지름 1인 원 위의 점 P(시계 반대 방향으로 회전)
    th = math.radians(118)
    P = (math.cos(th), math.sin(th))
    F = Frame((-1.45, 1.6), (-1.4, 1.5), 120, 120, (20, 16, 20, 12)); F.axes()
    circle(F, (0, 0), 1)
    F.seg((0, 0), P)
    dot(F, P)
    F.pt(P, "P", "rb", -4, -6)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((1, 0), "1", "lt", 4, 6); F.lab((-1, 0), "-1", "rt", -4, 6)
    F.lab((0, 1), "1", "lb", 6, -4); F.lab((0, -1), "-1", "lt", 6, 6)
    return F.render()


def G23_818():                      # 원점을 지나고 기울어진 각 θ인 직선 l, x축과 l에 접하는 반지름 1인 원(중심 C)
    th = math.radians(56)
    C = (1 / math.tan(th / 2), 1)
    T = (C[0], 0)
    L_ = 3.25
    F = Frame((-0.45, 3.6), (-0.45, 2.95), 95, 95, (20, 16, 20, 12)); F.axes()
    circle(F, C, 1)
    F.seg((0, 0), (L_ * math.cos(th), L_ * math.sin(th)))
    F.seg(C, T)
    dot(F, C)
    ang(F, (0, 0), (1, 0), (math.cos(th), math.sin(th)), r"\theta", r=26, far=14)
    F.pt(C, "C", "rb", -6, -4)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((L_ * math.cos(th), L_ * math.sin(th)), "l", "lb", 4, -2)
    dims(F, C, T, "1", (0, 0), 0.25)
    return F.render()


def G23_819():                      # 직선 도로 위 A 지점, 도로에 수직으로 800 m 떨어진 P 지점, 초속 100 m로 달리는 자동차
    A, P = (0, 0), (0, -8)
    w = 0.55
    F = frame([(-1.9, 1.9), (8.2, -8)], L=400, m=(56, 56, 56, 56))
    F.poly([(-1.9, w), (8.2, w), (8.2, -w), (-1.9, -w)], "#e6e6e6")
    F.seg((-1.9, w), (8.2, w)); F.seg((-1.9, -w), (8.2, -w))
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" stroke-dasharray="7,5"/>'
                 % (F.P(-1.9, 0) + F.P(8.2, 0) + (LN,)))
    F.seg(A, P, STROKE)
    right_mark(F, A, (1, 0), P, 0.45)
    dot(F, A); dot(F, P)
    F.pt(A, "A", "rb", -4, -6); F.pt(P, "P", "ct", 0, 8)
    dims(F, A, P, r"800\,\mathrm{m}", (3, -4), 0.3)
    arrow(F, (1.2, 1.25), (4.4, 1.25))
    F.lab((2.8, 1.25), r"100\,\mathrm{m}/\text{초}", "cb", 0, -6)
    return F.render()


def GM_259():                       # y=2e^{-x} 위 P(t, 2e^{-t}), y축에 내린 수선의 발 A, P에서의 접선과 y축의 교점 B, 삼각형 APB
    t = 1.0
    f = lambda x: 2 * math.exp(-x)
    P = (t, f(t)); A = (0, f(t)); m = -f(t); B = (0, f(t) - m * t)
    F = Frame((-0.55, 3.2), (-0.5, 2.75), 105, 105, (20, 16, 20, 12))
    F.poly([A, P, B], SKY)
    F.axes()
    graph(F, f, -0.3, math.log(2 / 0.23))      # 사용자 요청: 지수함수 그래프가 x축에 닿아 보이지 않게 끝을 띄움
    F.seg((-0.35, P[1] + m * (-0.35 - t)), (2.45, P[1] + m * (2.45 - t)))
    F.seg(A, P)
    right_mark(F, A, P, B, 0.1)
    dot(F, P)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "rc", -8, 0); F.pt(P, "P", "lb", 6, -6)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((math.log(2 / 0.23), 0.23), r"y=2e^{-x}", "lb", -30, -14)
    return F.render()


def GM_269():                       # y=f(x)=x²e^{-x+2}: O에서 x축에 접함, x=2에서 극댓값 4, x→∞일 때 0으로
    f = lambda x: x * x * math.exp(-x + 2)
    F = Frame((-1.1, 7.6), (-0.55, 4.6), 46, 62, (20, 16, 20, 12)); F.axes()
    graph(F, f, -0.5, 6.6)                   # 오른쪽 끝을 x축에서 띄움(닿아 보이지 않게)
    F.dashed((2, 0), (2, 4)); F.dashed((0, 4), (2, 4))
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((2, 0), "2", "ct", 0, 8); F.lab((0, 4), "4", "rc", -6, 0)
    F.lab((4.2, f(4.2)), r"y=f(x)", "lb", 8, -4)
    return F.render()


def GM_273():                       # 중심 A(1, 0), 반지름 1인 원, 원 위의 Q, ∠AOQ=θ, 선분 OQ 위 PQ=1인 P
    th = math.radians(30)
    A = (1, 0); Q = (2 * math.cos(th) ** 2, 2 * math.cos(th) * math.sin(th))
    op = 2 * math.cos(th) - 1; P = (op * math.cos(th), op * math.sin(th))
    F = Frame((-0.45, 2.45), (-1.25, 1.3), 120, 120, (20, 16, 20, 12)); F.axes()
    circle(F, A, 1)
    F.seg((0, 0), Q)
    dot(F, A); dot(F, P); dot(F, Q)
    ang(F, (0, 0), (1, 0), Q, r"\theta", r=40, far=16)
    F.pt(A, "A", "ct", 0, 8); F.pt(P, "P", "rb", -2, -6); F.pt(Q, "Q", "lb", 4, -4)
    F.pt((0, 0), "O", "rt", -6, 6)
    dims(F, P, Q, "1", A, 0.3)
    return F.render()


def GM_287():                       # 사분원 AB(중심 O, 반지름 1), 호 위를 움직이는 P, 선분 OP와 AB의 교점 Q
    th = math.radians(34)
    A, B = (1, 0), (0, 1); P = (math.cos(th), math.sin(th))
    k = 1 / (math.cos(th) + math.sin(th)); Q = (k * math.cos(th), k * math.sin(th))
    F = Frame((-0.3, 1.32), (-0.3, 1.25), 260, 260, (20, 16, 20, 12)); F.axes()
    arc(F, (0, 0), 1, 0, 90, STROKE * 1.4)
    lines(F, A, B); F.seg((0, 0), P)
    dot(F, P); dot(F, Q)
    a1, a2 = th + math.radians(6), th + math.radians(17)     # 호 바깥쪽에 호를 따라 B 쪽으로 가는 화살표
    arrow(F, (1.07 * math.cos(a1), 1.07 * math.sin(a1)), (1.07 * math.cos(a2), 1.07 * math.sin(a2)))
    v = (-1 / math.sqrt(2), 1 / math.sqrt(2)); nO = (-1 / math.sqrt(2), -1 / math.sqrt(2))   # AB를 따라 B 쪽, O 쪽으로 띄움
    q0 = (Q[0] + 0.05 * v[0] + 0.06 * nO[0], Q[1] + 0.05 * v[1] + 0.06 * nO[1])
    arrow(F, q0, (q0[0] + 0.11 * v[0], q0[1] + 0.11 * v[1]))
    F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "rc", -8, 0); F.pt(P, "P", "cc", 34, 8); F.pt(Q, "Q", "ct", 0, 14)
    F.pt((0, 0), "O", "rt", -6, 6)
    return F.render()


def GM_300():                       # y=f(x)=e^x+x (y절편 1)
    f = lambda x: math.exp(x) + x
    F = Frame((-1.75, 3.1), (-1.5, 4.4), 95, 70, (20, 16, 20, 12)); F.axes()
    graph(F, f, -1.65, 1.2)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((0, 1), "1", "rb", -4, -2)
    F.lab((0.75, 2.6), r"f(x)=e^{x}+x", "lc", 14, 0)
    return F.render()


# ---- 9단원 정적분
def G32_984():                      # y=f(x): (0,2)-(1,2)-(2,3)-(4,1)-(5,1)
    F = Frame((-0.9, 6.3), (-0.7, 4.3), 80, 80, (20, 16, 20, 12)); F.axes()
    V = [(0, 2), (1, 2), (2, 3), (4, 1), (5, 1)]
    F.dashed((0, 3), (2, 3)); F.dashed((0, 1), (4, 1))
    for p in V[1:]:
        F.dashed(p, (p[0], 0))
    F.polyline(V)
    for k in (1, 2, 4, 5):
        F.lab((k, 0), str(k), "ct", 0, 8)
    for k in (1, 2, 3):
        F.lab((0, k), str(k), "rc", -8, 0)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((2.6, 2.4), "y=f(x)", "lb", 8, -2)
    return F.render()


def G32_1026():                     # y=f(x): (0,1)-(1,1)-(2,3)-(4,3)
    F = Frame((-0.8, 5.2), (-0.7, 4.2), 90, 80, (20, 16, 20, 12)); F.axes()
    V = [(0, 1), (1, 1), (2, 3), (4, 3)]
    F.dashed((0, 3), (2, 3))
    for p in V[1:]:
        F.dashed(p, (p[0], 0))
    F.polyline(V)
    for k in (1, 2, 4):
        F.lab((k, 0), str(k), "ct", 0, 8)
    for k in (1, 3):
        F.lab((0, k), str(k), "rc", -8, 0)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((3.3, 3), "y=f(x)", "cb", 0, -8)
    return F.render()


def G32_1072():                     # f(x)=1 (x≤0), -x+1 (x>0)
    F = Frame((-1.35, 2.3), (-1.15, 1.85), 125, 125, (20, 16, 20, 12)); F.axes()
    F.polyline([(-1.3, 1), (0, 1), (1.95, -0.95)])
    F.lab((0, 1), "1", "lb", 6, -4)
    F.lab((1, 0), "1", "rt", -2, 8)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((0.5, 0.5), "y=f(x)", "lb", 10, -4)
    return F.render()


def GM_367():                       # 원 C(중심 O, 반지름 2), A(2, 0), B(0, -2), 원 위의 P(x<0), 직선 BP, 선분 PA, AB
    a = math.radians(164)
    A, B, P = (2, 0), (0, -2), (2 * math.cos(a), 2 * math.sin(a))
    F = Frame((-2.9, 2.9), (-2.75, 2.75), 90, 90, (20, 16, 20, 12)); F.axes()
    circle(F, (0, 0), 2, LN)
    lines(F, P, A, B)
    u = (P[0] - B[0], P[1] - B[1])
    F.seg((B[0] - 0.22 * u[0], B[1] - 0.22 * u[1]), (B[0] + 1.35 * u[0], B[1] + 1.35 * u[1]))
    F.pt(A, "A", "lt", 6, 6); F.pt(B, "B", "rt", -8, 4); F.pt(P, "P", "rc", -12, 2)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((2 * math.cos(math.radians(45)), 2 * math.sin(math.radians(45))), "C", "lb", 6, -4)
    return F.render()


PROB = {
    "mi2p_G11_126.png": G11_126, "mi2p_GM_107.png": GM_107,
    "mi2p_G12_192.png": G12_192, "mi2p_G12_195.png": G12_195, "mi2p_G12_264.png": G12_264, "mi2p_G12_265.png": G12_265,
    "mi2p_G12_268.png": G12_268, "mi2p_G12_271.png": G12_271, "mi2p_G12_274.png": G12_274, "mi2p_G12_276.png": G12_276,
    "mi2p_SN_37.png": SN_37, "mi2p_SN_39.png": SN_39, "mi2p_GM_74.png": GM_74,
    "mi2p_G21_315.png": G21_315, "mi2p_G21_364.png": G21_364, "mi2p_G21_389.png": G21_389, "mi2p_G21_390.png": G21_390,
    "mi2p_G21_392.png": G21_392, "mi2p_G21_393.png": G21_393, "mi2p_G21_394.png": G21_394, "mi2p_G21_395.png": G21_395,
    "mi2p_SN_76.png": SN_76, "mi2p_GM_131.png": GM_131, "mi2p_GM_132.png": GM_132, "mi2p_GM_133.png": GM_133,
    "mi2p_G21_343.png": G21_343, "mi2p_G21_344.png": G21_344, "mi2p_G21_345.png": G21_345, "mi2p_G21_444.png": G21_444,
    "mi2p_G21_442.png": G21_442, "mi2p_G21_473.png": G21_473, "mi2p_G21_478.png": G21_478, "mi2p_G21_492.png": G21_492,
    "mi2p_SN_69.png": SN_69, "mi2p_SN_70.png": SN_70, "mi2p_SN_75.png": SN_75,
    "mi2p_GM_152.png": GM_152, "mi2p_GM_155.png": GM_155, "mi2p_GM_166.png": GM_166, "mi2p_GM_179.png": GM_179,
    "mi2p_G22_577.png": G22_577, "mi2p_G22_605.png": G22_605, "mi2p_G22_608.png": G22_608, "mi2p_G22_613.png": G22_613,
    "mi2p_G22_618.png": G22_618, "mi2p_G22_629.png": G22_629, "mi2p_SN_103.png": SN_103, "mi2p_GM_231.png": GM_231,
    "mi2p_SN_109.png": SN_109, "mi2p_G23_728.png": G23_728, "mi2p_G23_759.png": G23_759,
    "mi2p_G23_766.png": G23_766, "mi2p_G23_776.png": G23_776, "mi2p_G23_785.png": G23_785, "mi2p_G23_787.png": G23_787, "mi2p_G23_816.png": G23_816, "mi2p_G23_818.png": G23_818, "mi2p_G23_819.png": G23_819, "mi2p_GM_259.png": GM_259, "mi2p_GM_269.png": GM_269, "mi2p_GM_273.png": GM_273, "mi2p_GM_287.png": GM_287, "mi2p_GM_300.png": GM_300,
    "mi2p_G32_984.png": G32_984, "mi2p_G32_1026.png": G32_1026, "mi2p_G32_1072.png": G32_1072, "mi2p_GM_367.png": GM_367,
}
from draw_mi2m10 import PROB10                 # 10단원 그림(따로 둔 파일)
PROB.update(PROB10)
from draw_mi2m_nb import PROB_NB               # 추가 문항(목록 NB) 그림
PROB.update(PROB_NB)
# m 교재(사용자 요청): x축 왼쪽 끝·y축 아래쪽 끝을 AX_MORE px 더 길게 — 보이는 범위로 정해진 끝도, O 글자로 정해진 끝도
AX_MORE = 30
_orig_ext = M.Frame._extend_axes


def _ext_more(self):
    ix, iy = getattr(self, "_axes", (None, None))
    if ix is not None:
        import re as _re
        self.svg[ix] = _re.sub(r'x1="([-\d.]+)"', lambda m: 'x1="%.1f"' % (float(m.group(1)) - AX_MORE), self.svg[ix], count=1)
        self.svg[iy] = _re.sub(r'y1="([-\d.]+)"', lambda m: 'y1="%.1f"' % (float(m.group(1)) + AX_MORE), self.svg[iy], count=1)
    _orig_ext(self)


M.Frame._extend_axes = _ext_more
# 그림 하나만 더 크게(사용자 요청): 2단원 50번(고쟁이 265)은 가로로 길어 글씨와 선이 너무 가까움 → 1.5배
BIG = {"mi2p_G12_265.png": 1.5, "mi2p_SN_203.png": 1.6, "mi2p_G33_1226.png": 1.6, "mi2p_SN_207.png": 1.4, "mi2p_GM_399.png": 1.5, "mi2p_GM_400.png": 1.5, "mi2p_GM_405.png": 1.5, "mi2p_G33_1140.png": 1.2, "mi2p_G33_1182.png": 1.3, "mi2p_SN_206.png": 1.2}
FIGS = {k: bold(v) for k, v in PROB.items()}
# 글자 자리를 손으로 정한 그림(자동 옮기기 끔)
HAND = {"mi2p_G21_315.png", "mi2p_G21_364.png", "mi2p_G21_389.png", "mi2p_G21_390.png", "mi2p_G21_392.png", "mi2p_G21_393.png",
        "mi2p_G21_394.png", "mi2p_G21_395.png", "mi2p_SN_76.png", "mi2p_GM_131.png", "mi2p_GM_132.png", "mi2p_GM_133.png",
        "mi2p_G21_343.png", "mi2p_G21_344.png", "mi2p_G21_345.png", "mi2p_G21_444.png", "mi2p_G21_442.png", "mi2p_G21_473.png",
        "mi2p_G21_478.png", "mi2p_G21_492.png", "mi2p_SN_69.png", "mi2p_SN_70.png", "mi2p_SN_75.png", "mi2p_GM_152.png",
        "mi2p_GM_155.png", "mi2p_GM_166.png", "mi2p_GM_179.png",
        "mi2p_G22_577.png", "mi2p_G22_605.png", "mi2p_G22_608.png", "mi2p_G22_613.png", "mi2p_G22_618.png", "mi2p_G22_629.png",
        "mi2p_SN_103.png", "mi2p_GM_231.png", "mi2p_SN_109.png", "mi2p_G23_728.png", "mi2p_G23_759.png",
        "mi2p_G23_766.png", "mi2p_G23_776.png", "mi2p_G23_785.png", "mi2p_G23_787.png", "mi2p_G23_816.png", "mi2p_G23_818.png", "mi2p_G23_819.png", "mi2p_GM_259.png", "mi2p_GM_269.png", "mi2p_GM_273.png", "mi2p_GM_287.png", "mi2p_GM_300.png",
        "mi2p_G32_984.png", "mi2p_G32_1026.png", "mi2p_G32_1072.png", "mi2p_GM_367.png"} | set(PROB10) | set(PROB_NB)

if __name__ == "__main__":
    M.LONG_SIDE = int(M.LONG_SIDE * 1.2)       # m 교재: 그림만 1.2배(글씨 크기는 그대로) — 사용자 요청
    M.AX_PAST = 22 + AX_MORE                    # m 교재: O 글자에 맞춰 늘인 끝도 AX_MORE만큼 더
    wf = os.path.join(HERE, "mi2p_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    BASE = M.LONG_SIDE
    for name_ in sys.argv[1:] or FIGS:
        M.LONG_SIDE = int(BASE * BIG.get(name_, 1))
        W[name_] = M.fit_shoot(name_, FIGS[name_], None, HERE, fix=name_ not in HAND)
        print(name_, W[name_])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
