# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 2~10단원 문제 그림 (2026-12-15).
라이트쎈·수학의 바이블 문제의 스캔 그림을 그림 약속(그림규칙/math-figure-rules)대로 다시 그림. 해설 그림은 그대로 둠.
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_mi2p.py [파일 …] → 도구/그림/mi2p_<목록>_<번호>.png, 폭 mi2p_widths.json
문제 그림이라 글씨 1.6배·선 1.4배(extras.bold). mi2_fill.py가 문항 그림 자리에 이 PNG를 넣는다.
값(문자로만 주어진 것·답이 드러나는 것은 답과 다른 개형):
- L02_218  P1(1,0), P2(1,2/3), P3(13/9,2/3), P4(13/9,26/27), … (문제의 비 2/3 그대로)
- L02_221  OQ=PQ=1, P_k·Q_k는 2:1 내분(2/3배씩) / L02_222 한 변 4 / L02_225 한 변 2 / L02_226 반지름 1, 1/2, 1/4, 1/8
- L03_342  P의 x좌표 2.2 / L04_477 θ=52° / L07_846 f''=−0.15(x+3)(x+1)(x−1)(x−3), f'(0)=0 (a,b,c,d=−3,−1,1,3)
- L07_865  직사각형 x=±0.3 (답 t=1/2과 다르게)
- L10_1235 k=40(답 36) / L10_1209 k=7.4(답 64/9) / L10_1210 k=0.55(답 2/π) / B12_50 a=1.6(답 2) / B12_51 f(x)=8x/(x+4)
- B12_62 a=0.55(답 1/(e−1)) / B12_66 a=1.3, b=1.6 / B12_68 k=0.9(답 1)
- U01_46   완성본 1단원 46번: 꼴만(세로 6, B1·B2·Bn의 x=2.8·5.6·9.4), Dn은 ACn과 B1C1의 교점(원본 그림은 D3·Dn 이름이 잘못 붙어 있었음)
- U05_68   완성본 5단원 68번(사용자 문항, 원래 스캔 bmp): B(0,0)·C(1,0), 그릴 때 θ=20°(답의 π/6과 다르게), 내심 O(√3r, r)
- U04_72·74·77 완성본 4단원(사용자 문항, 원래 스캔 bmp): 72 A(0,8)·B(−6,0)·C(6,0), tanθ=1/3, D(−3.6,3.2), F(0.4,28/15) / 74 P는 68° / 77 θ=40°
- U03_63   완성본 3단원 63번(사용자 문항, 원래 스캔 bmp): A(1,4), B(1,0), C(e,0), P(4, ln 4)
- U02_49   완성본 2단원 49번(사용자 문항, 원래 스캔 bmp): P1(1,0), P2(1,1/2), P3(3/4,1/2), P4(3/4,3/8), P5(13/16,3/8), … P8까지
- L10_1202L 글씨 크기는 그대로 두고 그래프만 1.4배로 키운 것(완성본 10단원 34번; 문서 폭 19710)
- L10_1221 단면 x=1.2 / L10_1222 P의 x좌표 0.9 (y 방향은 0.28배로 줄여 그림) / L10_1190 n=8, L10_1191 n=10으로 보이게
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, DASH, SKY, GREEN, PINK, YELLOW, STROKE, LN, AX, right_mark, dot
from extras import bold, graph, sq, pointer, R_END, PROB_FS
from draw_alg7 import lerp, foot, frame, lines, name, ang, dims, circle

PI = math.pi
BLEND = "#b9e1ce"          # 하늘+연두가 겹친 곳(B12_50)


def pts(f, a, b, n=120):
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]


def O(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def arrow(F, p, q, lab=None, anc="lc", dx=0, dy=0):
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                 % (F.P(*p) + F.P(*q) + (AX,)))
    if lab:
        F.lab(q, lab, anc, dx, dy)


def tri(F, a, b, c, wd=LN):
    lines(F, a, b, c, a, wd=wd)


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def cen(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


# ================================================================ 2단원 급수
def L02_173():                      # 정삼각형 4등분, 가운데 색칠 반복
    L, R, T = (0, 0), (8, 0), (4, 4 * math.sqrt(3))
    F = frame([L, R, T], L=470, m=(20, 20, 120, 16))
    cur = (L, R, T)
    labs = ["a_{1}", "a_{2}", "a_{3}"]
    for k in range(3):
        l, r, t = cur
        ml, mr, mb = mid(l, t), mid(r, t), mid(l, r)
        F.poly([ml, mr, mb], PINK)
        tri(F, ml, mr, mb)
        c = cen(ml, mr, mb)
        if k < 2:
            F.lab(c, labs[k], "cc")
        else:
            s = F.P(t[0] + 1.25, c[1] + 0.35)
            F.lab((t[0] + 1.25, c[1] + 0.35), labs[k], "lc", 4, 0)
            pointer(F, s, c, -0.3)
        cur = (ml, mr, t)
    l, r, t = cur
    tri(F, l, r, t)
    for i in range(3):                       # 이어지는 과정(⋮)
        dot(F, (t[0], l[1] + (t[1] - l[1]) * (0.22 + 0.2 * i)), 2.0)
    tri(F, L, R, T, STROKE)
    return F.render()


def L02_218():                      # 꺾은선 O P1 P2 P3 …
    r = 2 / 3
    P = [(0, 0), (1, 0)]
    for k in range(1, 6):
        x, y = P[-1]
        P.append((x, y + r ** k) if k % 2 == 1 else (x + r ** k, y))
    F = Frame((-0.35, 1.95), (-0.25, 1.3), 300, 300, (20, 16, 20, 12)); F.axes(); O(F)
    F.polyline(P)
    for i, (v, a, b) in enumerate([(P[1], P[0], P[2]), (P[2], P[1], P[3]), (P[3], P[2], P[4])]):
        right_mark(F, v, a, b, 0.07)
    F.pt(P[1], "P_{1}", "ct", 0, 8)
    F.pt(P[2], "P_{2}", "rb", -8, -4)
    F.pt(P[3], "P_{3}", "lt", 6, 6)
    F.pt(P[4], "P_{4}", "rb", -8, -4)
    return F.render()


def L02_221():                      # 직각이등변삼각형 POQ, 2:1 내분 반복
    r = 2 / 3
    Oo, Q, P = (0, 0), (1, 0), (1, 1)
    F = frame([Oo, Q, P], L=470, m=(40, 70, 40, 70))
    lines(F, Oo, Q, P, Oo, wd=STROKE)
    right_mark(F, Q, Oo, P, 0.05)
    F.pt(Oo, "O", "rt", -6, 6); F.pt(Q, "Q", "lt", 4, 6); F.pt(P, "P", "lb", 4, -4)
    for k in (1, 2, 3):
        t = r ** k
        F.seg((t, 0), (t, t))
        right_mark(F, (t, 0), Oo, (t, t), 0.05)
        F.pt((t, t), "P_{%d}" % k, "rb", -6, -4)
        F.pt((t, 0), "Q_{%d}" % k, "ct", 0, 8)
    return F.render()


def L02_222():                      # 정사각형의 각 변의 중점을 이어 만든 정사각형
    A, B, C, D = (0, 4), (0, 0), (4, 0), (4, 4)
    F = frame([A, B, C, D], L=470, m=(56, 50, 56, 50))
    lines(F, A, B, C, D, A, wd=STROKE)
    sq1 = [mid(A, D), mid(A, B), mid(B, C), mid(C, D)]        # A1 B1 C1 D1
    sq2 = [mid(sq1[0], sq1[1]), mid(sq1[1], sq1[2]), mid(sq1[2], sq1[3]), mid(sq1[3], sq1[0])]   # A2 B2 C2 D2
    sq3 = [mid(sq2[0], sq2[3]), mid(sq2[0], sq2[1]), mid(sq2[1], sq2[2]), mid(sq2[2], sq2[3])]   # A3 B3 C3 D3
    for s in (sq1, sq2, sq3):
        lines(F, *(s + s[:1]))
    for p, n, anc, dx, dy in ((A, "A", "rb", -6, -4), (B, "B", "rt", -6, 6), (C, "C", "lt", 6, 6), (D, "D", "lb", 6, -4)):
        F.pt(p, n, anc, dx, dy)
    for (p, anc, dx, dy), n in zip(((sq1[0], "cb", 0, -8), (sq1[1], "rc", -8, 0), (sq1[2], "ct", 0, 8), (sq1[3], "lc", 8, 0)), "ABCD"):
        F.pt(p, n + "_{1}", anc, dx, dy)
    for (p, anc, dx, dy), n in zip(((sq2[0], "rb", -4, -4), (sq2[1], "rt", -4, 4), (sq2[2], "lt", 4, 4), (sq2[3], "lb", 4, -4)), "ABCD"):
        F.pt(p, n + "_{2}", anc, dx, dy)
    for (p, anc, dx, dy), n in zip(((sq3[0], "cb", 0, -8), (sq3[1], "rc", -8, 0), (sq3[2], "ct", 0, 8), (sq3[3], "lc", 8, 0)), "ABCD"):
        F.pt(p, n + "_{3}", anc, dx, dy)
    return F.render()


def L02_225():                      # 정삼각형의 각 변의 중점을 이어 만든 정삼각형
    B, C = (0, 0), (2, 0)
    A = (1, math.sqrt(3))
    A1, B1, C1 = mid(A, B), mid(B, C), mid(C, A)
    A2, B2, C2 = mid(A1, C1), mid(A1, B1), mid(B1, C1)
    A3, B3, C3 = mid(A2, B2), mid(B2, C2), mid(C2, A2)
    G = cen(A, B, C)
    dl = [(A, B, "2", G)]
    F = frame([A, B, C], L=470, m=(64, 40, 40, 70), dl=[(A, B, "2", G, 0.2)])
    tri(F, A, B, C, STROKE)
    tri(F, A1, B1, C1); tri(F, A2, B2, C2); tri(F, A3, B3, C3)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -6, 6); F.pt(C, "C", "lt", 6, 6)
    F.pt(A1, "A_{1}", "rb", -8, -2); F.pt(B1, "B_{1}", "ct", 0, 8); F.pt(C1, "C_{1}", "lb", 8, -2)
    F.pt(A2, "A_{2}", "cb", 0, -8); F.pt(B2, "B_{2}", "rc", -10, 6); F.pt(C2, "C_{2}", "lc", 10, 6)
    for d in dl:
        dims(F, d[0], d[1], d[2], d[3])
    return F.render()


def L02_226():                      # 원 C1의 중심을 지나고 C1에 내접하는 원 C2, …
    F = frame([(-1, -1), (1, 1)], L=470, m=(70, 30, 70, 30))
    rads = [(1, 0), (0.5, 0.5), (0.25, 0.75), (0.125, 0.875)]
    for r, c in rads:
        circle(F, (0, c), r)
    F.seg((0, -1), (0, 1))
    dot(F, (0, 0), R_END); dot(F, (0, 0.5), R_END)
    dims(F, (0, -1), (0, 0), "1", (1, -0.5))
    for (r, c), n, ag in zip(rads[:3], ("C_{1}", "C_{2}", "C_{3}"), (-28, -38, -55)):
        x, y = r * math.cos(math.radians(ag)), c + r * math.sin(math.radians(ag))
        F.lab((x, y), n, "lt", 6, 4)
    return F.render()


def L02_229():                      # 진자(추가 움직인 거리)
    Lr, th = 4.0, math.radians(26)
    piv = (0, 0)
    b1 = (-Lr * math.sin(th), -Lr * math.cos(th)); b2 = (Lr * math.sin(th), -Lr * math.cos(th))
    rb = 0.34
    F = Frame((-3.0, 3.0), (-5.3, 0.45), 90, 90, (20, 16, 20, 16))
    F.poly([(-2.9, 0), (2.9, 0), (2.9, 0.4), (-2.9, 0.4)], YELLOW)
    F.seg((-2.9, 0), (2.9, 0), STROKE)
    for b in (b1, b2):
        u = (b[0] / Lr, b[1] / Lr)
        F.seg(piv, (b[0] - u[0] * rb, b[1] - u[1] * rb))
        F.poly([(b[0] + rb * math.cos(2 * PI * i / 60), b[1] + rb * math.sin(2 * PI * i / 60)) for i in range(61)], GREEN)
        circle(F, b, rb, LN)
    dl = rb / Lr * 1.15
    arc = [(Lr * math.sin(t), -Lr * math.cos(t)) for t in (-th + dl + 2 * (th - dl) * i / 80 for i in range(81))]
    F.polyline(arc, DASH)
    F.svg[-1] = F.svg[-1].replace('stroke-width="%s"' % STROKE, 'stroke-width="1.5"')
    M.dim_arc(F, (b2[0], b2[1] - rb - 0.12), (b1[0], b1[1] - rb - 0.12), r"10\,\mathrm{cm}", -1, 30)
    F.pt(b1, "A", "rc", -26, -4)
    return F.render()


# ================================================================ 3·4단원
def L03_342():
    f = lambda x: math.log2(x + 1)
    F = Frame((-0.6, 3.5), (-1.0, 2.5), 110, 110, (20, 16, 20, 12)); F.axes()
    graph(F, f, -0.45, 3.4)
    x0 = 2.2; P = (x0, f(x0)); Q = (x0, 0)
    F.seg(P, Q); right_mark(F, Q, (0, 0), P, 0.1)
    F.pt((0, 0), "O", "lt", 6, 6)
    F.pt(P, "P", "rb", -6, -6); F.pt(Q, "Q", "ct", 0, 8)
    F.lab((3.4, f(3.4)), r"y=\log_{2}(x+1)", "rb", 0, -14)
    return F.render()


def L04_477():
    B, C = (0, 0), (1, 0)
    A = (1, math.tan(math.radians(52)))
    H = foot(C, A, B)
    F = frame([A, B, C], L=470, m=(50, 40, 50, 70))
    lines(F, A, B, C, A, wd=STROKE); F.seg(C, H)
    right_mark(F, C, B, A, 0.07); right_mark(F, H, A, C, 0.07)
    ang(F, B, C, A, r"\theta", r=34, far=18)
    dims(F, B, C, "1", A)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -6, 6); F.pt(C, "C", "lt", 6, 6)
    F.pt(H, "H", "rb", -8, -4)
    return F.render()


# ================================================================ 7단원
def L07_846():                      # y=f'(x)의 그래프
    k = 0.15
    fp = lambda x: -k * (x ** 5 / 5 - 10 * x ** 3 / 3 + 9 * x)
    F = Frame((-4.6, 4.9), (-2.6, 3.3), 52, 60, (20, 16, 20, 12)); F.axes()
    graph(F, fp, -4.3, 4.3)
    for x, s, anc, dy in ((-3, "a", "cb", -6), (-1, "b", "ct", 6), (1, "c", "cb", -6), (3, "d", "ct", 6)):
        F.dashed((x, 0), (x, fp(x)))
        F.lab((x, 0), s, anc, 0, dy)
    O(F, "lb", 6, -6)
    F.lab((3, fp(3)), "y=f'(x)", "cb", 0, -10)
    return F.render()


def L07_865():                      # y=e^{2x}, y=e^{-2x}와 직사각형
    t = 0.3
    F = Frame((-1.75, 1.8), (-0.35, 3.5), 150, 110, (20, 16, 20, 44))
    h = math.exp(-2 * t)
    F.poly([(-t, 0), (t, 0), (t, h), (-t, h)], PINK)
    F.axes()
    graph(F, lambda x: math.exp(2 * x), -1.75, 0.62); graph(F, lambda x: math.exp(-2 * x), -0.62, 1.75)
    lines(F, (-t, 0), (-t, h), (t, h), (t, 0))
    O(F, "lt", 6, 6)
    F.lab((0, 1), "1", "rc", -10, 0)
    F.lab((-0.62, math.exp(1.24)), "y=e^{-2x}", "rc", -8, 6)
    F.lab((0.62, math.exp(1.24)), "y=e^{2x}", "lc", 8, 6)
    return F.render()


# ================================================================ 10단원
def L10_1190():                     # 직각이등변삼각형, 변 AB를 n등분
    B, C, A = (0, 0), (1, 0), (1, 1)
    F = frame([A, B, C], L=470, m=(90, 40, 130, 60))
    lines(F, A, B, C, A, wd=STROKE)
    right_mark(F, C, B, A, 0.05)
    n = 8
    for k, lab in ((1, "1"), (2, "2"), (3, "3"), (n - 1, "n-1")):
        Bk = lerp(A, B, k / n); Ck = (1, Bk[1])
        F.seg(Bk, Ck)
        F.lab(Bk, r"\mathrm{B}_{%s}" % lab, "rb", -6, -2)
        F.lab(Ck, r"\mathrm{C}_{%s}" % lab, "lc", 8, 0)
    ym = (1 - 4.6 / n)
    for x, anc, dx in ((1 - 4.6 / n - 0.1, "rc", 0), (0.83, "cc", 0), (1, "lc", 10)):
        F.lab((x, ym), r"\vdots", anc, dx, 0)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -6, 6); F.pt(C, "C", "lt", 6, 6)
    return F.render()


def L10_1191():                     # 사다리꼴 ABCD, 변 AB를 n등분
    A, B, C, D = (0, 4), (0, 0), (3, 0), (2, 4)
    F = frame([A, B, C, D], L=470, m=(130, 56, 130, 60))
    lines(F, A, B, C, D, A, wd=STROKE)
    right_mark(F, B, C, A, 0.18)
    n = 10
    xcd = lambda y: 3 - y / 4
    for k, lab in ((1, "1"), (2, "2"), (3, "3"), (n - 1, "n-1")):
        y = 4 - 4 * k / n
        F.seg((0, y), (xcd(y), y))
        F.lab((0, y), r"\mathrm{B}_{%s}" % lab, "rc", -8, 0)
        F.lab((xcd(y), y), r"\mathrm{C}_{%s}" % lab, "lc", 8, 0)
    ym = 4 - 4 * 5.6 / n
    for x, anc, dx in ((0, "rc", -14), (1.3, "cc", 0), (xcd(ym), "lc", 14)):
        F.lab((x, ym), r"\vdots", anc, dx, 0)
    F.pt(A, "A", "rb", -6, -4); F.pt(B, "B", "rt", -6, 6); F.pt(C, "C", "lt", 6, 6); F.pt(D, "D", "lb", 6, -4)
    return F.render()


def L10_1195():
    f = math.sin
    a, b = PI / 6, 1.5 * PI
    F = Frame((-0.5, 7.75), (-2.05, 1.6), 62, 80, (20, 16, 20, 44))
    F.poly([(a, 0)] + pts(f, a, b) + [(b, 0)], PINK)
    F.axes(); graph(F, f, 0, 2 * PI)
    F.seg((a, 0), (a, f(a))); F.seg((b, 0), (b, f(b)))
    O(F)
    F.lab((a, 0), r"\dfrac{\pi}{6}", "ct", 0, 6)
    F.lab((PI, 0), r"\pi", "rt", -4, 6)
    F.lab((b, -1), r"\dfrac{3}{2}\pi", "ct", 0, 8)
    F.lab((2 * PI, 0), r"2\pi", "lt", 4, 6)
    F.lab((2.45, 0.85), r"y=\sin x", "lb", 0, 0)
    return F.render()


def L10_1201():
    f = lambda x: x * math.exp(2 - x)
    g = lambda x: x / math.e
    F = Frame((-0.5, 5.4), (-0.6, 3.25), 82, 82, (20, 16, 20, 12))
    F.poly(pts(f, 0, 3) + pts(g, 3, 0), YELLOW)
    F.axes()
    graph(F, f, -0.2, 5.1); graph(F, g, -0.45, 5.1)
    O(F, "lt", 6, 6)
    F.lab((1, f(1)), "y=xe^{2-x}", "lb", 16, -2)
    F.lab((5.1, g(5.1)), r"y=\dfrac{1}{e}x", "rb", -4, -12)
    return F.render()


def L10_1202():
    f, g = math.cos, lambda x: math.cos(2 * x)
    c = 2 * PI / 3
    F = Frame((-0.4, 3.75), (-1.35, 1.3), 120, 110, (20, 16, 170, 12))
    F.poly(pts(f, 0, c) + pts(g, c, 0), SKY)
    F.axes()
    graph(F, f, 0, PI); graph(F, g, 0, PI)
    F.dashed((PI, -1), (PI, 1))
    O(F)
    F.lab((PI, 0), r"\pi", "rt", -6, 6)
    F.lab((PI, -1), r"y=\cos x", "lc", 10, 0)
    F.lab((PI, 1), r"y=\cos 2x", "lc", 10, 0)
    return F.render()


def L10_1204():
    F = Frame((-0.4, 3.45), (-0.4, 3.45), 120, 120, (20, 16, 130, 12))
    F.poly(pts(lambda x: 2 * x, 0, 1, 2) + pts(lambda x: 2 / x, 1, 2) + pts(lambda x: x / 2, 2, 0, 2), PINK)
    F.axes()
    graph(F, lambda x: 2 / x, 0.6, 3.3); graph(F, lambda x: 2 * x, -0.12, 1.68); graph(F, lambda x: x / 2, -0.25, 3.3)
    O(F, "lt", 6, 6)
    F.lab((1.68, 3.36), "y=2x", "lc", 8, 4)
    F.lab((3.3, 1.65), r"y=\dfrac{1}{2}x", "lc", 8, 0)
    F.lab((3.3, 2 / 3.3), r"y=\dfrac{2}{x}", "lc", 8, 0)
    return F.render()


def L10_1209():
    f = lambda x: -x + 2 * math.sqrt(x)
    k = 7.4
    F = Frame((-0.5, 8.9), (-2.45, 1.75), 55, 75, (20, 16, 20, 12))
    F.poly([(0, 0)] + pts(f, 0, 4) + [(4, 0)], GREEN)
    F.poly([(4, 0)] + pts(f, 4, k) + [(k, 0)], GREEN)
    F.axes()
    F.polyline([(x, f(x)) for x in [8.15 * (i / 400) ** 2 for i in range(401)]])
    F.seg((k, -2.4), (k, 1.4))
    O(F)
    F.lab((4, 0), "4", "rt", -4, 6)
    F.lab((k, -2.4), "x=k", "rb", -8, 0)
    F.lab((1, 1), r"y=-x+2\sqrt{x}", "lb", 18, -2)
    return F.render()


def L10_1210():
    f = lambda x: math.sin(PI * x / 4)
    k = 0.55
    x0 = 4 / PI * math.asin(k)
    F = Frame((-0.45, 5.0), (-0.45, 1.5), 80, 160, (20, 16, 20, 12))
    F.poly([(0, 0), (0, k), (x0, k)] + pts(f, x0, 0), YELLOW)
    F.poly(pts(f, x0, 2) + [(2, k)], YELLOW)
    F.axes()
    graph(F, f, -0.3, 4.45)
    F.seg((0, k), (4.7, k)); F.seg((2, k), (2, 1)); F.dashed((2, 0), (2, k))
    O(F, "lt", 6, 6)
    F.lab((2, 0), "2", "ct", 0, 6); F.lab((4, 0), "4", "rt", -4, 6)
    F.lab((4.7, k), "y=k", "rb", 0, -6)
    F.lab((2, 1), r"y=\sin\dfrac{\pi}{4}x", "lb", 14, -4)
    return F.render()


def L10_1235():
    f = lambda x: math.sqrt(x) - 4
    k = 40.0
    F = Frame((-3.5, 47), (-5.2, 3.5), 11, 52, (50, 16, 20, 12))
    F.poly([(0, 0)] + pts(f, 0, 16) + [(16, 0)], GREEN)
    F.poly([(16, 0)] + pts(f, 16, k) + [(k, 0)], GREEN)
    F.axes()
    sq(F, 1, 1, 0, -4, 0, 46)
    F.seg((k, -2.7), (k, 3.3))
    F.pt((0, 0), "O", "rb", -5, -5)
    F.lab((16, 0), "16", "lt", 4, 6)
    F.lab((0, -4), "-4", "rc", -8, 0)
    F.lab((k, -2.7), "x=k", "rt", -6, 2)
    s = F.P(21, 2.7); F.lab((21, 2.7), r"y=\sqrt{x}-4", "cb", 0, 0)
    pointer(F, (s[0] + 40, s[1] + 4), (31, f(31)), -0.35)
    return F.render()


def P3(x, y, z, ax=(0.62, -0.42), ay=(0.78, 0.36)):
    return (x * ax[0] + y * ay[0], x * ax[1] + y * ay[1] + z)


def L10_1221():                     # 밑면이 사분원, 단면이 정사각형인 입체도형
    s = lambda x: math.sqrt(max(0.0, 9 - x * x))
    xs = [3 * math.sin(PI / 2 * i / 120) for i in range(121)]
    front = [P3(x, 0, s(x)) for x in xs]
    back = [P3(x, s(x), s(x)) for x in xs]
    floor = [P3(x, s(x), 0) for x in xs]
    F = Frame((-0.9, 5.6), (-2.6, 4.6), 70, 70, (20, 16, 230, 50))
    F.poly([P3(0, 0, 0)] + front, PINK)
    F.poly(front + back[::-1], PINK)
    F.poly([P3(0, 0, 0), P3(0, 3, 0), P3(0, 3, 3), P3(0, 0, 3)], PINK)
    arrow(F, P3(-0.9, 0, 0), P3(4.6, 0, 0), "x", "rt", 2, 6)
    arrow(F, P3(0, -0.9, 0), P3(0, 4.9, 0), "y", "rb", -4, -2)
    F.polyline(front); F.polyline(back)
    F.polyline(floor, DASH); F.svg[-1] = F.svg[-1].replace('stroke-width="%s"' % STROKE, 'stroke-width="1.5"')
    F.seg(P3(0, 0, 0), P3(0, 0, 3), STROKE); F.seg(P3(0, 0, 3), P3(0, 3, 3), STROKE)
    F.dashed(P3(0, 3, 0), P3(0, 3, 3))
    x1 = 1.2; h = s(x1)
    F.seg(P3(x1, 0, 0), P3(x1, 0, h))
    F.dashed(P3(x1, 0, h), P3(x1, h, h)); F.dashed(P3(x1, h, h), P3(x1, h, 0)); F.dashed(P3(x1, h, 0), P3(x1, 0, 0))
    right_mark(F, P3(x1, 0, 0), P3(x1, 1, 0), P3(x1, 0, 1), 0.22)
    right_mark(F, P3(x1, h, h), P3(x1, 0, h), P3(x1, h, 0), 0.22)
    F.pt(P3(0, 0, 0), "O", "rt", -8, 2)
    F.lab(P3(3, 0, 0), "3", "rt", -4, 6)
    tgt = P3(2.55, s(2.55), 0)
    sp = F.P(4.0, -1.0); F.lab((4.0, -1.0), r"y=\sqrt{9-x^{2}}", "lc", 0, 0)
    pointer(F, (sp[0] - 6, sp[1] - 10), tgt, 0.3)
    return F.render()


def L10_1222():                     # y=3^x 위의 점 P, PH를 지름으로 하는 반원
    ky = 0.34
    Q = lambda x, y, z: P3(x, y * ky, z, (0.95, -0.5), (0.95, 0.46))
    f = lambda x: 3 ** x
    F = Frame((-0.9, 5.2), (-1.6, 3.0), 95, 95, (20, 16, 150, 12))
    x0 = 1.25; y0 = f(x0); H, Pp = Q(x0, 0, 0), Q(x0, y0, 0)
    r = y0 / 2
    semi = [Q(x0, r + r * math.cos(t), r * ky * 1.056 * math.sin(t)) for t in (PI * i / 80 for i in range(81))]
    F.poly(semi, GREEN)
    arrow(F, Q(-0.7, 0, 0), Q(3.0, 0, 0), "x", "rt", 2, 6)
    arrow(F, Q(0, -1.6, 0), Q(0, 9.6, 0), "y", "rb", -4, -2)
    cx = lambda a, b: [Q(a + (b - a) * i / 80, f(a + (b - a) * i / 80), 0) for i in range(81)]
    F.polyline(cx(-0.75, 0), DASH); F.polyline(cx(0, 2)); F.polyline(cx(2, 2.15), DASH)
    F.svg[-3] = F.svg[-3].replace('stroke-width="%s"' % STROKE, 'stroke-width="1.5"')
    F.svg[-1] = F.svg[-1].replace('stroke-width="%s"' % STROKE, 'stroke-width="1.5"')
    F.polyline(semi)
    F.seg(H, Pp)
    F.dashed(Q(2, 0, 0), Q(2, 9, 0))
    right_mark(F, H, Q(x0 + 1, 0, 0), Pp, 0.16)
    F.pt(Q(0, 0, 0), "O", "rt", -8, 2)
    F.lab(Q(0, 1, 0), "1", "rb", -6, -4)
    F.lab(Q(2, 0, 0), "2", "rt", -4, 6)
    F.pt(H, "H", "rt", -8, 4); F.pt(Pp, "P", "lb", 6, -4)
    F.lab(Q(2, 9, 0), "y=3^{x}", "lb", 4, -6)
    return F.render()


# ================================================================ 바이블 12 정적분의 활용
def B12_50():
    a = 1.6
    f, g = math.sin, lambda x: a * math.cos(x)
    c = math.atan(a)                                   # sin x = a cos x
    F = Frame((-0.45, 3.75), (-0.45, 2.15), 120, 120, (20, 40, 20, 50))
    F.poly([(0, 0)] + pts(f, 0, PI), GREEN)
    F.poly([(0, 0), (0, a)] + pts(g, 0, PI / 2), SKY)
    F.poly([(0, 0)] + pts(f, 0, c) + pts(g, c, PI / 2), BLEND)
    F.axes()
    graph(F, f, 0, PI); graph(F, g, 0, PI / 2)
    O(F)
    F.lab((0, a), "a", "rc", -8, 0)
    F.lab((PI / 2, 0), r"\dfrac{\pi}{2}", "ct", 0, 6); F.lab((PI, 0), r"\pi", "ct", 0, 6)
    s1 = F.P(0.62, 2.05); F.lab((0.62, 2.05), r"y=a\cos x", "lb", 4, 0)
    pointer(F, (s1[0] + 10, s1[1] + 14), (0.52, g(0.52)), 0.3)
    s2 = F.P(2.1, 1.55); F.lab((2.1, 1.55), r"y=\sin x", "lb", 4, 0)
    pointer(F, (s2[0] + 30, s2[1] + 14), (2.45, f(2.45)), -0.3)
    return F.render()


def B12_51():
    f = lambda x: 8 * x / (x + 4)
    F = Frame((-0.65, 5.6), (-1.25, 5.3), 78, 78, (20, 16, 20, 12)); F.axes()
    graph(F, f, -0.6, 5.4)
    F.dashed((4, 0), (4, 4)); F.dashed((0, 4), (4, 4))
    F.pt((0, 0), "O", "rb", -5, -5)
    F.lab((4, 0), "4", "ct", 0, 6); F.lab((0, 4), "4", "rc", -8, 0)
    F.lab((5.4, f(5.4)), "y=f(x)", "rb", 0, -10)
    return F.render()


def B12_62():
    f = lambda x: math.log(x + 1)
    a, e1 = 0.55, math.e - 1
    x0 = math.exp(a) - 1
    F = Frame((-0.6, 3.55), (-1.05, 1.75), 150, 150, (20, 44, 20, 56))
    F.poly([(0, 0), (0, a), (x0, a)] + pts(f, x0, 0), PINK)
    F.poly(pts(f, x0, e1) + [(e1, a)], PINK)
    F.axes()
    graph(F, f, -0.62, 3.4)
    F.seg((-0.55, a), (3.4, a)); F.seg((e1, -0.95), (e1, 1.45))
    O(F, "lt", 6, 6)
    F.lab((0, a), "a", "rb", -8, -6)
    F.lab((e1, 0), "e-1", "lt", 6, 6)
    F.lab((e1, -0.95), "x=e-1", "rt", -6, 0)
    F.lab((3.4, a), "y=a", "rb", 0, -6)
    F.lab((3.4, f(3.4)), r"y=\ln(x+1)", "rb", 0, -12)
    return F.render()


def B12_66():
    f = lambda x: x ** 3
    a, b = 1.3, 1.6
    F = Frame((-1.95, 2.25), (-3.1, 4.7), 120, 56, (20, 16, 20, 12))
    F.poly([(-a, 0)] + pts(f, -a, 0), SKY)
    F.poly(pts(f, 0, b) + [(b, 0)], SKY)
    F.axes()
    graph(F, f, -1.42, 1.66)
    F.seg((-a, 0), (-a, f(-a))); F.seg((b, 0), (b, f(b)))
    F.pt((0, 0), "O", "rb", -5, -5)
    F.lab((-a, 0), "-a", "cb", 0, -6); F.lab((b, 0), "b", "ct", 0, 6)
    sp = F.P(-1.72, -1.05); F.lab((-1.72, -1.05), "S_{1}", "cc"); pointer(F, (sp[0] + 14, sp[1] - 16), (-1.05, -0.45), -0.3); F.lab((1.26, 0.55), "S_{2}", "cc")
    F.lab((1.66, f(1.66)), "y=x^{3}", "rc", -12, 6)
    return F.render()


def B12_68():
    f = lambda x: math.exp(x) - 1
    k, e1 = 0.9, math.e - 1
    xk = math.log(1 + k)
    F = Frame((-0.45, 1.6), (-0.45, 2.55), 230, 150, (110, 16, 170, 44))
    F.poly(pts(f, 0, xk) + [(1, k), (1, 0)], GREEN)
    F.poly([(0, k)] + pts(f, xk, 1) + [(0, e1)], GREEN)
    F.axes()
    graph(F, f, -0.4, 1.2)
    F.seg((-0.35, k), (1.5, k)); F.seg((-0.35, e1), (1.5, e1)); F.seg((1, -0.3), (1, 2.45))
    O(F, "lt", 6, 6)
    F.lab((1, 0), "1", "lt", 6, 6)
    F.lab((-0.35, k), "k", "rc", -6, 0); F.lab((-0.35, e1), "e-1", "rc", -6, 0)
    F.lab((1.5, k), "y=k", "lc", 8, 0); F.lab((1.5, e1), "y=e-1", "lc", 8, 0)
    F.lab((1.2, f(1.2)), "y=e^{x}-1", "lc", 10, 0)
    F.lab((0.78, 0.32), "A", "cc"); F.lab((0.24, 1.42), "B", "cc")
    return F.render()


def U02_49():                       # (완성본 2단원 49번, 사용자가 넣은 문항) 직각으로 꺾이며 1/2배씩 줄어드는 꺾은선
    P = [(0, 0), (1, 0)]
    d = [(0, 1), (-1, 0), (0, -1), (1, 0)]          # P1에서 왼쪽으로(반시계) 꺾임
    for k in range(1, 9):
        x, y = P[-1]; ux, uy = d[(k - 1) % 4]
        P.append((x + ux * 0.5 ** k, y + uy * 0.5 ** k))
    F = Frame((-0.24, 1.34), (-0.3, 0.72), 560, 560, (20, 16, 20, 12)); F.axes(); O(F)
    F.seg((0, 0.5), P[3], LN, DASH)
    F.lab((0, 0.5), r"\frac{1}{2}", "rc", -8, 0)
    F.polyline(P)
    right_mark(F, P[1], P[0], P[2], 0.045); right_mark(F, P[2], P[1], P[3], 0.045)
    dims(F, (0, 0), (1, 0), "1", (0.5, 1))
    F.pt(P[1], "P_{1}", "lt", 6, 6)
    F.pt(P[2], "P_{2}", "lb", 6, -6)
    F.pt(P[3], "P_{3}", "rb", -4, -6)
    F.pt(P[4], "P_{4}", "rt", -4, 4)
    F.pt(P[5], "P_{5}", "lt", 4, 4)
    return F.render()


def U01_46():                       # (완성본 1단원 46번) 직사각형 OAB_nC_n, 대각선 AC_n과 B_1C_1의 교점 D_n
    H, X1, X2, XN = 6.0, 2.8, 5.6, 9.4              # 세로 48·가로 n은 꼴만(비례 아님): B1·B2·Bn의 x = 2.8·5.6·9.4
    O, A, B1, C1, B2, C2, BN, CN = (0, 0), (0, H), (X1, H), (X1, 0), (X2, H), (X2, 0), (XN, H), (XN, 0)
    D2, DN = (X1, H * (1 - X1 / X2)), (X1, H * (1 - X1 / XN))
    dl = [(A, B1, "1", (X1 / 2, 0), 0.2), (O, A, "48", (1, H / 2), 0.2)]
    F = frame([O, A, BN, CN], L=1100, m=(40, 40, 40, 60), dl=dl)
    lines(F, O, A, BN, CN, O, wd=STROKE)
    F.seg(B1, C1); F.seg(B2, C2)
    F.seg(A, C1); F.seg(A, C2); F.seg(A, CN)
    dims(F, A, B1, "1", (X1 / 2, 0))
    M.dim_arc(F, A, O, "48", 1, size=M.FONT * PROB_FS)   # 두 자리 글자: 끊는 자리·휨은 커진(1.6배) 글자 폭으로 재고
    F.labels[-1] = F.labels[-1][:3] + (M.FONT,) + F.labels[-1][4:]   # 글자 크기는 bold가 1.6배 하므로 원래대로
    F.pt(A, "A", "rb", -6, -6); F.pt(O, "O", "rt", -6, 6)
    F.pt(B1, "B_{1}", "cb", 0, -8); F.pt(B2, "B_{2}", "cb", 0, -8); F.pt(BN, "B_{\\mathit{n}}", "cb", 0, -8)
    F.pt(C1, "C_{1}(D_{1})", "ct", 0, 8); F.pt(C2, "C_{2}", "ct", 0, 8); F.pt(CN, "C_{\\mathit{n}}", "ct", 0, 8)
    F.pt(D2, "D_{2}", "rc", -6, 0)
    F.pt(DN, "D_{\\mathit{n}}", "lb", 8, -6)
    for i in range(3):                                # D_2와 D_n 사이(⋮), B1C1 오른쪽
        dot(F, (X1 + 0.18, D2[1] + 0.3 + 0.17 * i), 2.0)
    F.lab(((X2 + XN) / 2, H), r"\cdots", "cb", 0, -10); F.lab(((X2 + XN) / 2, 0), r"\cdots", "ct", 0, 12)
    return F.render()



def U03_63():                       # (완성본 3단원 63번, 사용자 문항) y=ln x 위의 점 P, 삼각형 PAB·PBC
    f, E, p = math.log, math.e, 4.0
    A, B, C, P = (1, 4), (1, 0), (E, 0), (p, f(p))
    F = Frame((-0.55, 5.0), (-1.3, 4.6), 90, 130, (20, 16, 200, 12))
    F.poly([P, A, B], SKY); F.poly([P, B, C], GREEN)
    F.axes()
    graph(F, f, math.exp(-1.25), 4.75)
    tri(F, P, A, B); tri(F, P, B, C)
    F.dashed((0, 4), A)
    O(F)
    F.lab((0, 4), "4", "rc", -8, 0)
    F.pt(A, "A", "cb", 0, -6)
    F.pt(B, "B", "rb", -6, -4); F.lab(B, "1", "ct", 0, 6)
    F.pt((E + 0.3, 0), "C", "lb", 0, -4); F.lab(C, "e", "ct", 0, 6)
    F.pt(P, "P", "rb", -4, -8)
    F.lab(cen(P, A, B), "S_{1}", "cc", -6, 0); sp = F.P(3.75, -0.5); F.lab((3.75, -0.5), "S_{2}", "cc")
    pointer(F, (sp[0] - 20, sp[1] - 18), (2.45, 0.2), 0.25)
    F.lab((4.75, f(4.75)), r"y=\ln x", "lc", 8, 0)
    return F.render()


def U04_72():                       # (완성본 4단원 72번) 이등변삼각형 ABC(10, 10, 12), tanθ=1/3, ∠EBA=2θ
    A, B, C = (0, 8), (-6, 0), (6, 0)
    D, E, Fp = (-3.6, 3.2), (50 / 13, (4 / 3) * (6 - 50 / 13)), (0.4, 28 / 15)
    H = (0.4, 0)
    F = frame([A, B, C], L=470, m=(70, 56, 56, 64))
    lines(F, A, B, C, A, wd=STROKE)
    F.seg(C, D); F.seg(B, E); F.seg(Fp, H, STROKE)
    right_mark(F, H, B, Fp, 0.45)                    # 직각 표시는 원본처럼 H의 왼쪽(B 쪽)

    def inv(X, Y):                                   # 화면 px → 수학 좌표
        return (F.xr[0] + (X - F.m[0]) / F.sx, F.yr[1] - (Y - F.m[1]) / F.sy)
    th, tb = math.atan(1 / 3), math.atan(7 / 24)     # ∠DCB, ∠EBC
    # 좁은 각이라 원본처럼 글자를 밖에 두고 굽은 화살표로 각의 호를 가리킴
    ang(F, C, B, D, None, r=60)                      # θ: 선분 CB와 CD 사이
    cx, cy = F.P(*C)
    F.labels.append((cx - 124, cy + 40, r"\theta", M.FONT, "cc"))
    pointer(F, (cx - 118, cy + 20), inv(cx - 60 * math.cos(th / 2), cy - 60 * math.sin(th / 2)), -0.45)
    mb = (math.atan2(8, 6) + tb) / 2
    ang(F, B, A, E, None, r=48)                      # 2θ: 선분 BA와 BE 사이
    bx, by = F.P(*B)
    F.labels.append((bx - 6, by - 84, r"2\theta", M.FONT, "rc"))
    pointer(F, (bx - 2, by - 78), inv(bx + 48 * math.cos(mb), by - 48 * math.sin(mb)), -0.45)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rc", -8, 4); F.pt(C, "C", "lc", 8, 4)
    F.pt(D, "D", "rc", -8, -6); F.pt(E, "E", "lc", 8, -6)
    F.pt(Fp, "F", "cb", 0, -8); F.pt(H, "H", "ct", 0, 6)
    return F.render()


def U04_74():                       # (완성본 4단원 74번) 지름 AB=10인 반원 위의 점 P
    O_, A, B = (0, 0), (-5, 0), (5, 0)
    t = math.radians(68); P = (5 * math.cos(t), 5 * math.sin(t))
    F = frame([A, B, (0, 5)], L=470, m=(40, 40, 40, 30), dl=[(A, B, "10", P, 0.3)])
    F.polyline([(5 * math.cos(math.pi * i / 360), 5 * math.sin(math.pi * i / 360)) for i in range(361)])   # 반원
    lines(F, A, B, wd=STROKE); lines(F, A, P, B)
    dot(F, O_)
    dims(F, A, B, "10", P, 0.3)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(O_, "O", "ct", 0, 4)
    F.pt(P, "P", "lb", 4, -6)
    return F.render()


def U04_77():                       # (완성본 4단원 77번) ∠A=90°인 직각삼각형, BC=2, ∠ABC=θ, AH⊥BC
    t = math.radians(40)
    B, C = (0, 0), (2, 0)
    A = (2 * math.cos(t) ** 2, 2 * math.cos(t) * math.sin(t)); H = (A[0], 0)
    F = frame([A, B, C], L=470, m=(50, 50, 50, 60), dl=[(B, C, "2", A, 0.36)])
    lines(F, A, B, C, A, wd=STROKE); F.seg(A, H)
    right_mark(F, A, B, C, 0.08); right_mark(F, H, C, A, 0.08)
    ang(F, B, C, A, r"\theta", r=38, far=18)
    dims(F, B, C, "2", A, 0.36)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(H, "H", "ct", 0, 8)
    return F.render()


def U05_68():                       # (완성본 5단원 68번) BC=1, ∠ABC=π/3, ∠ACB=2θ인 삼각형 ABC의 내접원(반지름 r(θ))
    t = math.radians(20)                         # 그릴 때 θ=20°(2θ=40°, 답의 θ=π/6과 다르게)
    B, C = (0, 0), (1, 0)
    c = math.sin(2 * t) / math.sin(math.pi - math.pi / 3 - 2 * t)          # AB
    A = (c * math.cos(math.pi / 3), c * math.sin(math.pi / 3))
    r = math.tan(t) / (1 + math.sqrt(3) * math.tan(t))
    O_, H = (math.sqrt(3) * r, r), (math.sqrt(3) * r, 0)
    F = frame([A, B, C], L=470, m=(50, 50, 50, 8), dl=[(B, C, "1", A, 0.3)])
    lines(F, A, B, C, A, wd=STROKE)
    circle(F, O_, r, wd=LN)
    F.seg(O_, H, STROKE); dot(F, O_)
    ang(F, B, C, A, r"\frac{\pi}{3}", r=30, far=40)          # 분수 글자가 커서 각 안쪽 깊이
    ang(F, C, A, B, r"2\theta", r=34, far=44)
    dims(F, O_, H, r"r(\theta)", B, 0.3)                      # 반지름 길이 표시는 원본처럼 OH의 C 쪽
    dims(F, B, C, "1", A, 0.3)
    F.pt(A, "A", "cb", 0, -6); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0)
    return F.render()


PROB = {
    "mi2p_L02_173.png": L02_173, "mi2p_L02_218.png": L02_218, "mi2p_L02_221.png": L02_221, "mi2p_L02_222.png": L02_222,
    "mi2p_L02_225.png": L02_225, "mi2p_L02_226.png": L02_226, "mi2p_L02_229.png": L02_229,
    "mi2p_L03_342.png": L03_342, "mi2p_L04_477.png": L04_477, "mi2p_L07_846.png": L07_846, "mi2p_L07_865.png": L07_865,
    "mi2p_L10_1190.png": L10_1190, "mi2p_L10_1191.png": L10_1191, "mi2p_L10_1195.png": L10_1195, "mi2p_L10_1201.png": L10_1201,
    "mi2p_L10_1202.png": L10_1202, "mi2p_L10_1202L.png": L10_1202, "mi2p_L10_1204.png": L10_1204, "mi2p_L10_1209.png": L10_1209, "mi2p_L10_1210.png": L10_1210,
    "mi2p_L10_1221.png": L10_1221, "mi2p_L10_1222.png": L10_1222, "mi2p_L10_1235.png": L10_1235,
    "mi2p_B12_50.png": B12_50, "mi2p_B12_51.png": B12_51, "mi2p_B12_62.png": B12_62, "mi2p_B12_66.png": B12_66, "mi2p_B12_68.png": B12_68,
    "mi2p_U02_49.png": U02_49, "mi2p_U01_46.png": U01_46, "mi2p_U03_63.png": U03_63,
    "mi2p_U04_72.png": U04_72, "mi2p_U04_74.png": U04_74, "mi2p_U04_77.png": U04_77, "mi2p_U05_68.png": U05_68,
}
FIGS = {k: bold(v) for k, v in PROB.items()}

if __name__ == "__main__":
    wf = os.path.join(HERE, "mi2p_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    TW = {"mi2p_U05_68.png": 13363, "mi2p_L10_1202L.png": 14000}      # 문서에 넣을 폭을 정해 찍는 그림(원래 그림 폭 그대로, 글씨 크기는 다른 그림과 같게)
    for name_ in sys.argv[1:] or FIGS:
        W[name_] = M.fit_shoot(name_, FIGS[name_], TW.get(name_), HERE)
        print(name_, W[name_])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
