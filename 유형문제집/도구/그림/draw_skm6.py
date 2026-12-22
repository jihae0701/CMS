# -*- coding: utf-8 -*-
"""SKYMATH 미적분Ⅰ 6단원(방정식·부등식, 속도와 변화율)·7단원(부정적분과 정적분)·8단원(정적분으로 정의된 함수) 문제 그림 (2026-12-22).
스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로). 글씨 1.6배·선 1.4배(extras.bold).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_skm6.py [파일 …] → skm6_*.png, skm7_*.png, skm8_*.png, 폭 sky_widths.json
값:
- 6-3(4번 문제의 그림) f′(x)=1.2x(x−2)(x−3)   - 6-13 f′(t)=(t−2)(t−4)   - 6-19 AB=12, AP=4(개형), 색칠은 연하늘
- 6-20 그릇 반지름 20, 높이 40, 물 높이 14(개형)   - 6-26 f′(x)=(x+1)(x−1/2)(x−3)/2 (x=2에서 극소)
- 6-27 α=−0.8, β=1.4, γ=2.6   - 6-38 v(t): t=1에서 2, t=3에서 −2, t=2·4에서 부호가 바뀌고 t=5에서 x축에 접함(해설과 맞춤)
- 6-42 P(3, 0), Q(0, 1.5) (속력 2:1)   - 6-44 AB=20, AP=7(개형)   - 6-45 한 변 4, BP=1.6, CQ=1.6(개형)
- 7-13 x<0에서 f′=−x+1, x>0에서 f′=a(x−2)²−1 (원본처럼 a=−1/2로 그림, 값은 적지 않음)
- 7-14 f′=0 (−1≤x≤1), 기울기 ∓2인 직선   - 7-24 f(x)=3 (x≤0), 3−x (x>0)   - 7-28 f′(x)=2x(x−2)
- 7-40(41번 문제의 그림) f′(x)=3−3x²/4   - 7-46 f(x)=(10/9)(x³/3−5x²/2+4x)−28/27 (x=1에서 1, x=4에서 −4)
- 8-25 f(x)=(x−1)(x−4)   - 8-43 y=|x(x+1)(x−2)|
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH, STROKE
from extras import bold, graph, O, pointer, R_END
from draw_skm1 import hollow, run
from draw_skm2 import lerp_curve
from draw_skm5 import ellipse
from draw2_1 import angle_arc

SKY = "#d6ecfb"


def fr(xr, yr, sx, sy=None, m=(20, 16, 20, 12), axes=True, xname="x"):
    F = Frame(xr, yr, sx, sy or sx, m)
    if axes:
        F.axes(xname)
    return F


def arrow(F, p, q, wd=1.6):
    """수학 좌표 p→q 작은 화살표(움직이는 방향)"""
    if not any('id="ap"' in e for e in F.svg):
        from extras import POINT_ARROW
        F.svg.append("<defs>%s</defs>" % POINT_ARROW)
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ap)"/>'
                 % (F.P(*p) + F.P(*q) + (wd,)))


def circ(F, c, r, fill="none", wd=STROKE):
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#000" stroke-width="%s"/>' % (F.P(*c) + (r * F.sx, fill, wd)))


# ================================================================ 6단원
def p6_03():
    g = lambda x: 1.2 * x * (x - 2) * (x - 3)
    F = fr((-0.7, 3.9), (-1.6, 3.6), 92); O(F, "lt", 6, 6)
    graph(F, g, -0.35, 3.55)
    F.lab((2, 0), "2", "rt", -4, 6); F.lab((3, 0), "3", "lt", 4, 6)
    F.lab((3.55, 3.5), "y=f'(x)", "rc", -16, 0)
    return F.render()


def p6_13():
    g = lambda t: (t - 2) * (t - 4)
    F = fr((-0.7, 6.2), (-1.8, 8.6), 64, 40, xname="t"); O(F)
    graph(F, g, 0, 5.85)
    F.lab((2, 0), "2", "rt", -4, 6); F.lab((4, 0), "4", "lt", 4, 6)
    F.lab((5.4, g(5.4)), "y=f'(t)", "rc", -12, 0)
    return F.render()


def p6_18():
    O_ = (0, 0)
    u = (math.cos(math.pi / 3), math.sin(math.pi / 3))
    A, P, Q, B = (4.0 * u[0], 4.0 * u[1]), (2.3 * u[0], 2.3 * u[1]), (2.7, 0), (4.2, 0)
    F = Frame((-0.6, 5.3), (-0.8, 4.2), 90, 90, (20, 16, 20, 12))
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (F.P(0, 0) + F.P(4.5 * u[0], 4.5 * u[1]) + (M.LN,)))
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (F.P(0, 0) + F.P(5.2, 0) + (M.LN,)))
    for p in (A, P, Q, B):
        dot(F, p, R_END)
    angle_arc(F, O_, (1, 0), u, 26)
    F.lab((0, 0), r"60^{\circ}", "lb", 30, -10)
    F.pt(O_, "O", "rt", -6, 6); F.pt(A, "A", "rc", -10, 0); F.pt(P, "P", "rc", -10, 0); F.pt(Q, "Q", "ct", 0, 8); F.pt(B, "B", "ct", 0, 8)
    return F.render()


def p6_19():
    R = 6.0; ap = 4.0
    A, B, P = (-R, 0), (R, 0), (-R + ap, 0)
    F = Frame((-6.8, 6.8), (-6.6, 6.9), 30, 30, (20, 16, 20, 12))
    n = 240
    big = [(R * math.cos(2 * math.pi * i / n), R * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    F.poly(big, SKY)
    c1, r1 = (-R + ap / 2, 0), ap / 2
    c2, r2 = ((P[0] + R) / 2, 0), (R - P[0]) / 2
    circ(F, (0, 0), R); circ(F, c1, r1, "#fff"); circ(F, c2, r2, "#fff")
    F.seg(A, B)
    M.dim_arc(F, A, B, r"12\,\mathrm{cm}", -1, bulge=44)
    F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "lc", 8, 0); F.pt(P, "P", "lt", 6, 6)
    return F.render()


def p6_20():
    R, H, h = 20.0, 40.0, 14.0
    ry = 5.0
    r = R * h / H
    F = Frame((-31, 24), (-3, 50), 9, 9, (20, 16, 20, 12))
    F.poly([(r * math.cos(t), h + 1.6 * math.sin(t)) for t in [math.pi + i * math.pi / 60 for i in range(61)]] + [(0, 0)], SKY)
    ellipse(F, (0, h), r, 1.6, "all", fill="#e6f3fc")
    ellipse(F, (0, H), R, ry)
    F.seg((-R, H), (0, 0), STROKE); F.seg((R, H), (0, 0), STROKE)
    F.seg((0, H), (0, 0), 1.4); F.seg((0, H), (R, H), 1.4)
    right_mark(F, (0, H), (1, H), (0, 0), 2.2)
    M.dim_arc(F, (0, H), (R, H), r"20\,\mathrm{cm}", -1, bulge=62)
    M.dim_arc(F, (0, H), (0, 0), r"40\,\mathrm{cm}", 1, bulge=150)
    return F.render()


def p6_26():
    k = 0.5
    g = lambda x: 0.5 * (x + 1) * (x - k) * (x - 3)
    F = fr((-1.9, 4.0), (-3.0, 2.0), 80); O(F, "rt", -6, 6)
    graph(F, g, -1.55, 3.6)
    F.dashed((2, g(2)), (2, 0)); F.dashed((2, g(2)), (0, g(2)))
    F.lab((-1, 0), "-1", "rb", -2, -6); F.lab((k, 0), "k", "lt", 4, 6); F.lab((2, 0), "2", "cb", 0, -8); F.lab((3, 0), "3", "lt", 4, 6)
    F.lab((3.6, 1.9), "y=f'(x)", "rc", -16, 0)
    return F.render()


def p6_27():
    al, be, ga = -0.8, 1.4, 2.6
    g = lambda x: 0.6 * (x - al) * (x - be) * (x - ga)
    F = fr((-1.6, 3.7), (-2.0, 3.6), 88); O(F, "rt", -6, 6)
    graph(F, g, -1.35, 3.35)
    F.lab((al, 0), r"\alpha", "rb", -4, -6); F.lab((be, 0), r"\beta", "rt", -4, 6); F.lab((ga, 0), r"\gamma", "lt", 4, 6)
    F.lab((3.35, 3.4), "y=f'(x)", "rc", -14, 0)
    return F.render()


def p6_37():
    F = Frame((-1.4, 1.3), (-1.2, 1.3), 160, 160, (20, 16, 20, 12))
    circ(F, (0, 0), 1)
    A = (0, 1)
    tp, tq = math.radians(145), math.radians(178)
    P, Q = (math.cos(tp), math.sin(tp)), (math.cos(tq), math.sin(tq))
    for p in (A, P, Q):
        dot(F, p, R_END)
    for t in (tp, tq):
        a0, a1 = t + 0.06, t + 0.34
        arrow(F, (0.85 * math.cos(a0), 0.85 * math.sin(a0)), (0.85 * math.cos(a1), 0.85 * math.sin(a1)), 2.0)
    F.pt(A, "A", "cb", 0, -10); F.pt(P, "P", "rb", -8, -2); F.pt(Q, "Q", "rc", -10, 0)
    return F.render()


def p6_38():
    pts = [(0, 0), (0.5, 1.6), (1, 2), (1.5, 1.6), (2, 0), (2.5, -1.6), (3, -2), (3.5, -1.6), (4, 0), (4.4, 0.45),
           (4.72, 0.3), (5, 0), (5.35, 0.3), (5.8, 1.1), (6.25, 2.1)]
    F = fr((-0.6, 7.0), (-2.6, 2.8), 70, 60, xname="t"); O(F)
    F.dashed((1, 2), (1, 0)); F.dashed((1, 2), (0, 2)); F.dashed((3, -2), (3, 0)); F.dashed((3, -2), (0, -2)); F.dashed((6, 1.73), (6, 0))
    lerp_curve(F, pts)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "lt", 4, 6); F.lab((3, 0), "3", "cb", 0, -8); F.lab((4, 0), "4", "rb", -4, -6)
    F.lab((5, 0), "5", "ct", 0, 8); F.lab((6, 0), "6", "ct", 0, 8)
    F.lab((0, 2), "2", "rc", -8, 0); F.lab((0, -2), "-2", "rc", -8, 0)
    F.lab((6.25, 2.1), "y=v(t)", "rb", -10, -2)
    return F.render()


def p6_42():
    P, Q = (3.0, 0), (0, 1.5)
    t = 3.0 / 5.0 * 1.0
    Rp = (0.6, 1.2)                                   # y=2x와 PQ: x/3+y/1.5=1
    F = fr((-0.8, 4.0), (-1.0, 3.4), 92); O(F, "lt", 6, 6)
    F.seg((-0.45, -0.9), (1.65, 3.3)); F.seg(Q, P)
    dot(F, P, R_END); dot(F, Q, R_END)
    arrow(F, (1.2, -0.28), (2.1, -0.28)); arrow(F, (-0.22, 0.45), (-0.22, 1.1))
    F.pt(P, "P", "ct", 0, 8); F.pt(Q, "Q", "rc", -10, 0); F.pt(Rp, "R", "lb", 8, -4)
    F.lab((1.65, 3.3), "y=2x", "lc", 8, 0)
    return F.render()


def p6_44():
    A, B = (0, 0), (20, 0)
    ap = 7.0
    P = (ap, 0)
    F = Frame((-1.5, 21.5), (-3.6, 13.8), 22, 22, (20, 16, 20, 12))
    F.polyline([A, (0, ap), (ap, ap), P]); F.polyline([P, (ap, 20 - ap), (20, 20 - ap), B]); F.seg(A, B, STROKE)
    M.dim_arc(F, A, B, r"20\,\mathrm{cm}", -1, bulge=20)
    arrow(F, (ap + 1.2, -1.7), (ap + 5.0, -1.7))
    F.pt(A, "A", "ct", 0, 8); F.pt(P, "P", "ct", 0, 8); F.pt(B, "B", "ct", 0, 8)
    return F.render()


def p6_45():
    s = 4.0
    B, C, A = (0, 0), (s, 0), (s / 2, s * math.sqrt(3) / 2)
    bp, cq = 1.6, 1.6
    P = (A[0] * bp / s, A[1] * bp / s); Q = (s - cq, 0)
    F = Frame((-0.6, 4.7), (-0.9, 3.9), 110, 110, (20, 16, 20, 12))
    F.polyline([A, B, C, A]); F.seg(P, Q, STROKE)
    dot(F, P, R_END); dot(F, Q, R_END)
    M.dim_arc(F, A, C, "4", -1)
    k = 0.28
    arrow(F, (0.2 * A[0] / 2 - k * 0.87, 0.2 * A[1] / 2 + k * 0.5), (P[0] * 0.95 - k * 0.87, P[1] * 0.95 + k * 0.5))
    arrow(F, (s - 0.15, -0.32), (Q[0] + 0.35, -0.32))
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rc", -8, 0); F.pt(C, "C", "lc", 8, 0); F.pt(P, "P", "rb", -8, -2); F.pt(Q, "Q", "ct", 0, 18)
    return F.render()


# ================================================================ 7단원
def p7_13():
    a = -0.5
    g = lambda x: a * (x - 2) ** 2 - 1
    F = fr((-2.7, 4.1), (-3.9, 3.0), 76); O(F, "lt", 6, 6)
    F.dashed((-1, 2), (-1, 0)); F.dashed((-1, 2), (0, 2)); F.dashed((2, -1), (2, 0)); F.dashed((2, -1), (0, -1))
    F.seg((-1.55, 2.55), (0, 1), STROKE); graph(F, g, 0, 3.9)
    hollow(F, (0, 1)); hollow(F, (0, g(0)))
    F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((2, 0), "2", "cb", 0, -8); F.lab((0, 2), "2", "lc", 8, 0); F.lab((0, 1), "1", "lc", 10, 0)
    F.lab((0, -1), "-1", "rc", -8, 0)
    F.lab((-2.6, -2.6), "y=f'(x)", "lc", 0, 0)
    return F.render()


def p7_14():
    F = fr((-3.3, 3.5), (-0.7, 4.5), 78); O(F, "lt", 6, 6)
    F.polyline([(-2.75, 3.5), (-1, 0), (1, 0), (2.75, 3.5)])
    F.dashed((-2, 2), (2, 2)); F.dashed((-2, 2), (-2, 0)); F.dashed((2, 2), (2, 0))
    F.lab((-2, 0), "-2", "ct", 0, 8); F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "ct", 0, 8)
    F.lab((0, 2), "2", "rb", -6, -6)
    F.lab((0.45, 4.05), "y=f'(x)", "lc", 0, 0)
    return F.render()


def p7_24():
    F = fr((-2.0, 4.3), (-1.2, 4.2), 82); O(F)
    F.polyline([(-1.95, 3), (0, 3), (4.1, -1.1)])
    F.lab((0, 3), "3", "rb", -6, -4); F.lab((3, 0), "3", "rt", -6, 6)
    F.lab((1.4, 1.6), "y=f(x)", "lb", 6, -4)
    return F.render()


def p7_28():
    g = lambda x: 2 * x * (x - 2)
    F = fr((-0.8, 5.0), (-2.7, 3.6), 92); O(F, "rt", -6, 6)
    graph(F, g, -0.6, 2.75)
    F.lab((2, 0), "2", "lt", 4, 6)
    F.lab((2.75, 3.1), "y=f'(x)", "lc", 6, 0)
    return F.render()


def p7_41():
    g = lambda x: 3 - 0.75 * x * x
    F = fr((-2.9, 3.0), (-1.4, 4.0), 80); O(F, "rt", -6, 6)
    graph(F, g, -2.55, 2.55)
    F.lab((-2, 0), "-2", "rb", -2, -6); F.lab((2, 0), "2", "lb", 2, -6); F.lab((0, 3), "3", "rb", -6, -4)
    F.lab((0.6, 3.5), "y=f'(x)", "lc", 0, 0)
    return F.render()


def p7_46():
    k = 10 / 9
    f = lambda x: k * (x ** 3 / 3 - 2.5 * x * x + 4 * x) - 28 / 27
    F = fr((-0.9, 6.0), (-4.9, 3.6), 70, 58); O(F, "rt", -6, 6)
    graph(F, f, -0.35, 5.75)
    F.dashed((1, 1), (1, 0)); F.dashed((1, 1), (0, 1)); F.dashed((4, -4), (4, 0)); F.dashed((4, -4), (0, -4))
    F.lab((1, 0), "1", "ct", 2, 8); F.lab((4, 0), "4", "cb", 0, -8); F.lab((0, 1), "1", "rc", -8, 0); F.lab((0, -4), "-4", "rc", -8, 0)
    F.lab((1.1, -1.9), r"-\dfrac{28}{27}", "lc", 0, 0)
    pointer(F, F.P(1.05, -1.55), (0, -28 / 27), 0.15)
    F.lab((5.75, 3.4), "y=f(x)", "rc", -16, 0)
    return F.render()


# ================================================================ 8단원
def p8_25():
    f = lambda x: (x - 1) * (x - 4)
    F = fr((-0.7, 5.6), (-3.0, 5.6), 70, 52); O(F)
    graph(F, f, -0.15, 5.35)
    F.lab((1, 0), "1", "rt", -4, 6); F.lab((4, 0), "4", "lt", 4, 6)
    F.lab((5.35, 5.4), "y=f(x)", "rc", -14, 0)
    return F.render()


def p8_43():
    g = lambda x: abs(x * (x + 1) * (x - 2))
    F = fr((-1.9, 3.3), (-0.6, 4.4), 92, 60); O(F, "lt", 6, 6)
    graph(F, g, -1.4, 2.6)
    F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((2, 0), "2", "ct", 0, 8)
    F.lab((2.6, 4.3), "y=|f'(x)|", "lc", 6, 0)
    return F.render()


PROB = {"skm6_03.png": p6_03, "skm6_13.png": p6_13, "skm6_18.png": p6_18, "skm6_19.png": p6_19, "skm6_20.png": p6_20,
        "skm6_26.png": p6_26, "skm6_27.png": p6_27, "skm6_37.png": p6_37, "skm6_38.png": p6_38, "skm6_42.png": p6_42,
        "skm6_44.png": p6_44, "skm6_45.png": p6_45,
        "skm7_13.png": p7_13, "skm7_14.png": p7_14, "skm7_24.png": p7_24, "skm7_28.png": p7_28, "skm7_41.png": p7_41,
        "skm7_46.png": p7_46, "skm8_25.png": p8_25, "skm8_43.png": p8_43}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {}
JOIN = {}
SWAP = {"06": {"image6": "skm6_03", "image9": "skm6_13", "image13": "skm6_18", "image14": "skm6_19", "image16": "skm6_20",
               "image26": "skm6_26", "image30": "skm6_27", "image34": "skm6_37", "image35": "skm6_38", "image36": "skm6_42",
               "image37": "skm6_44", "image38": "skm6_45"},
        "07": {"image6": "skm7_13", "image7": "skm7_14", "image9": "skm7_24", "image11": "skm7_28", "image12": "skm7_41",
               "image13": "skm7_46"},
        "08": {"image4": "skm8_25", "image8": "skm8_43"}}

if __name__ == "__main__":
    run(FIGS, TW, JOIN)
