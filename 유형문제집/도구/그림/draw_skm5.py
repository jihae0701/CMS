# -*- coding: utf-8 -*-
"""SKYMATH 미적분Ⅰ 5단원(극대·극소, 최대·최소) 문제 그림 (2026-12-22). 스캔 그림을 그림 약속대로 다시 그림(해설 그림은 그대로).
KATEX_DIR=… CHROME=… python3 도구/그림/draw_skm5.py [파일 …] → skm5_*.png, 폭 sky_widths.json. 글씨 1.6배·선 1.4배(extras.bold).
값:
- 5-1  y=f(x): x<0에서 1.4(x+1.3)², x≥0에서 극소 b=0.6, 극대 c=2.6인 삼차식. 보기 ①~⑤는 a=−1, b=1, c=2인 꼴(정답 ④)
- 5-12 f′(x)=3(x+2)(x−1)/2(개형)   - 5-15 f(x)=0.092(x+2.2)(x−1.2)³ (b=−1.35에서 극소, c에서 접함)
- 5-29 P는 a=1(개형)   - 5-30 원뿔 반지름 4, 높이 8, 안쪽 원뿔 높이 4.5(개형)
- 5-41 f′(x)=−(x+1.2)(x−2.4)/2, b=1.5   - 5-52 P는 AP=0.42(개형)
- 5-53 정사면체를 비스듬히 본 꼴, 단면은 꼭짓점 쪽으로 0.45   - 5-54 구 반지름 5, 원뿔 밑면 반지름 3.67, 높이의 반 3.4
- 5-58 y=|x(x−1)(x−3)|
그림 자리: 51번 그림(정사각형)은 52번, 53번 두 번째 그림(구)은 54번 문제의 그림(앞 문항 문단에 붙어 옆에 뜸).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH, STROKE
from extras import bold, graph, O, R_END
from draw_skm1 import hollow, run

PINK, SKY = "#ffd9e6", "#d6ecfb"


def fr(xr, yr, sx, sy=None, m=(20, 16, 20, 12), axes=True):
    F = Frame(xr, yr, sx, sy or sx, m)
    if axes:
        F.axes()
    return F


def ellipse(F, c, rx, ry, part="all", dashed=False, fill=None):
    """수학 좌표 중심 c, 가로 반지름 rx, 세로 반지름 ry. part: all/front(아래 반)/back(위 반)"""
    a0, a1 = {"all": (0, 2 * math.pi), "front": (math.pi, 2 * math.pi), "back": (0, math.pi)}[part]
    pts = [(c[0] + rx * math.cos(a0 + (a1 - a0) * i / 120), c[1] + ry * math.sin(a0 + (a1 - a0) * i / 120)) for i in range(121)]
    if fill:
        F.poly(pts, fill)
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" %s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), 1.5 if dashed else M.LN, DASH if dashed else ""))


# ================================================================ 5-1
def p01():
    k, b, c = 1.78, 0.6, 2.6
    fl = lambda x: 1.4 * (x + 1.3) ** 2
    fr_ = lambda x: 2.366 - k * (x ** 3 / 3 - (b + c) / 2 * x * x + b * c * x)
    d = M.roots(fr_, c, 5, 0)[0]
    F = fr((-2.8, 4.4), (-1.0, 4.6), 66); O(F, "rt", -6, 6)
    graph(F, fl, -2.55, 0); graph(F, fr_, 0, d + 0.12)
    F.dashed((b, fr_(b)), (b, 0)); F.dashed((c, fr_(c)), (c, 0))
    F.lab((-1.3, 0), "a", "ct", 0, 8); F.lab((b, 0), "b", "ct", 0, 8); F.lab((c, 0), "c", "ct", 0, 8); F.lab((d, 0), "d", "rt", -6, 6)
    F.lab((-2.75, 3.5), "y=f(x)", "lc", 0, 0)
    return F.render()


def choice(left, right, holes=(), solid=None):
    def fn():
        F = fr((-1.9, 3.3), (-1.9, 2.1), 72); O(F, "rt", -6, 6)
        for x in (-1, 1, 2):
            F.dashed((x, -1.9), (x, 2.1))
        if solid:
            graph(F, solid, -1.6, 2.75)
        else:
            graph(F, left, -1.6, -0.0001); graph(F, right, 0.0001, 2.9)
        for p in holes:
            hollow(F, p)
        F.lab((-1, 0), "a", "rb", -4, -6); F.lab((1, 0), "b", "lt", 4, 6); F.lab((2, 0), "c", "lb", 4, -6)
        return F.render()
    return fn


L4 = lambda x: (x + 1) * (1.3 - 0.4 * x)
R3 = lambda x: -0.8 * (x - 1) * (x - 2) / (1 + 0.5 * (x - 1) ** 2)
c1 = choice(None, None, solid=lambda x: 0.6 * (x + 1) * (x - 1) * (x - 2))
c2 = choice(None, None, solid=lambda x: -0.6 * (x + 1) * (x - 1) * (x - 2))
c3 = choice(lambda x: 1.0 * (x + 1) ** 2, R3, holes=((0, 1.0), (0, R3(0))))
c4 = choice(L4, R3, holes=((0, 1.3), (0, R3(0))))
c5 = choice(L4, lambda x: 1.2 * x * (x - 1) * (x - 2), holes=((0, 1.3), (0, 0)))


# ================================================================ 5-12
def p12():
    g = lambda x: 0.75 * (x + 2) * (x - 1)
    F = fr((-3.0, 2.1), (-2.0, 2.6), 72); O(F, "lb", 6, -6)
    graph(F, g, -2.9, 1.95)
    F.lab((-2, 0), "-2", "rb", -4, -6); F.lab((1, 0), "1", "lb", 4, -6)
    F.lab((-2.9, g(-2.9)), "y=f'(x)", "lc", 10, -6)
    return F.render()


# ================================================================ 5-15
def p15():
    f = lambda x: 0.092 * (x + 2.2) * (x - 1.2) ** 3
    b = -1.35
    F = fr((-3.0, 3.1), (-1.8, 3.6), 72); O(F, "lt", 6, 6)
    graph(F, f, -2.95, 2.95)
    F.dashed((b, f(b)), (b, 0))
    F.lab((-2.2, 0), "a", "rt", -6, 6); F.lab((b, 0), "b", "cb", 0, -8); F.lab((1.2, 0), "c", "ct", 4, 8)
    F.lab((2.9, 3.4), "y=f(x)", "rc", -10, 0)
    return F.render()


# ================================================================ 5-29
def p29():
    f = lambda x: -x * x + 6 * x
    a = 1.0
    P, S, Q, R = (a, f(a)), (6 - a, f(a)), (a, 0), (6 - a, 0)
    F = fr((-0.7, 6.9), (-1.6, 10.2), 52, 30, axes=False)
    F.poly([P, S, R, Q], PINK); F.axes(); O(F, "rt", -6, 6)
    graph(F, f, -0.25, 6.25)
    F.polyline([Q, P, S, R])
    F.pt(P, "P", "rb", -6, -4); F.pt(S, "S", "lb", 6, -4); F.pt(Q, "Q", "lt", 4, 6); F.pt(R, "R", "rt", -4, 6)
    F.lab((3, 9), "y=-x^{2}+6x", "cb", 0, -10)
    return F.render()


# ================================================================ 5-30
def p30():
    R, H, h = 4.0, 8.0, 4.5
    ry = 0.95
    r = R * (1 - h / H)
    F = fr((-4.8, 6.4), (-1.6, 8.6), 52, axes=False)
    F.poly([(-r, h), (0, 0), (r, h)] + [(r * math.cos(t), h + 0.24 * math.sin(t)) for t in [i * math.pi / 60 for i in range(61)]], PINK)
    F.poly([(-R, 0), (0, H), (R, 0)] + [(R * math.cos(t), -ry * math.sin(t)) for t in [i * math.pi / 60 for i in range(61)]], SKY)
    ellipse(F, (0, 0), R, ry, "back", dashed=True); ellipse(F, (0, 0), R, ry, "front")
    F.seg((-R, 0), (0, H), STROKE); F.seg((R, 0), (0, H), STROKE)
    ellipse(F, (0, h), r, 0.24, "all", dashed=True)
    F.seg((-r, h), (0, 0)); F.seg((r, h), (0, 0))
    F.seg((0, 0), (R, 0)); dot(F, (0, 0), R_END)
    F.seg((0, H), (5.4, H), 1.2); F.seg((R, 0), (5.4, 0), 1.2)
    M.dim_arc(F, (5.2, H), (5.2, 0), "8", -1)
    M.dim_arc(F, (0, 0), (R, 0), "4", 1, bulge=12)
    return F.render()


# ================================================================ 5-41
def p41():
    fp = lambda x: -0.5 * (x + 1.2) * (x - 2.4)
    a, b, c = -1.2, 1.5, 2.4
    m = fp(b) / (b - a)
    F = fr((-1.9, 3.1), (-1.4, 2.6), 90); O(F, "rt", -6, 6)
    graph(F, fp, -1.45, 2.75)
    F.seg((-1.75, m * (-1.75 - a)), (2.9, m * (2.9 - a)))
    F.dashed((b, fp(b)), (b, 0))
    F.lab((a, 0), "a", "lt", 4, 6); F.lab((b, 0), "b", "ct", 0, 8); F.lab((c, 0), "c", "rb", 4, -6)
    F.lab((2.9, m * (2.9 - a)), "y=g'(x)", "rb", 0, -8); F.lab((2.85, -1.0), "y=f'(x)", "lc", 0, 0)
    return F.render()


# ================================================================ 5-52 (51번 문단의 그림)
def p52():
    A, B, C, D = (0, 1), (0, 0), (1, 0), (1, 1)
    P = (0.42, 1)
    F = Frame((-0.15, 1.15), (-0.15, 1.15), 330, 330, (20, 16, 20, 12))
    F.polyline([A, B, C, D, A]); F.seg(B, P); F.seg(C, P)
    dot(F, P, R_END)
    F.pt(A, "A", "rb", -6, -4); F.pt(B, "B", "rt", -6, 6); F.pt(C, "C", "lt", 6, 6); F.pt(D, "D", "lb", 6, -4); F.pt(P, "P", "cb", 0, -10)
    return F.render()


# ================================================================ 5-53 정사면체와 정삼각기둥
def p53():
    A, B, Cc = (0.0, 0.0), (2.6, -1.1), (3.6, 0.55)
    G = ((A[0] + B[0] + Cc[0]) / 3, (A[1] + B[1] + Cc[1]) / 3)
    Ov = (G[0], 3.7)
    k = 0.45
    top = [(V[0] + k * (Ov[0] - V[0]), V[1] + k * (Ov[1] - V[1])) for V in (A, B, Cc)]
    bot = [(V[0] + k * (G[0] - V[0]), V[1] + k * (G[1] - V[1])) for V in (A, B, Cc)]
    F = Frame((-0.6, 4.2), (-1.5, 4.2), 110, 110, (20, 16, 20, 12))
    F.poly([Ov, A, B], "#eef6fc"); F.poly([Ov, B, Cc], "#e3f0fa")
    F.poly([top[0], top[1], bot[1], bot[0]], "#cfe6f8"); F.poly([top[1], top[2], bot[2], bot[1]], "#bfdcf4"); F.poly(top, "#e1effa")
    F.dashed(A, Cc)
    for p, q in ((Ov, A), (Ov, B), (Ov, Cc), (A, B), (B, Cc)):
        F.seg(p, q, STROKE)
    F.dashed(bot[0], bot[2])
    for p, q in ((top[0], top[1]), (top[1], top[2]), (top[2], top[0]), (top[0], bot[0]), (top[1], bot[1]), (top[2], bot[2]),
                 (bot[0], bot[1]), (bot[1], bot[2])):
        F.seg(p, q)
    M.dim_arc(F, A, Ov, "6", -1)
    F.pt(Ov, "O", "cb", 0, -8); F.pt(A, "A", "rc", -8, 0); F.pt(B, "B", "ct", 0, 8); F.pt(Cc, "C", "lc", 8, 0)
    return F.render()


# ================================================================ 5-54 (53번 문단의 두 번째 그림)
def p54():
    Rs, hh = 5.0, 3.4
    r = math.sqrt(Rs * Rs - hh * hh)
    ry = 0.22 * r
    F = Frame((-5.6, 6.0), (-5.6, 5.8), 44, 44, (20, 16, 20, 12))
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#000" stroke-width="%s"/>' % (F.P(0, 0) + (Rs * F.sx, STROKE)))
    for y in (hh, -hh):
        ellipse(F, (0, y), r, ry, "back", dashed=True); ellipse(F, (0, y), r, ry, "front")
    F.seg((-r, hh), (r, -hh), STROKE); F.seg((r, hh), (-r, -hh), STROKE)
    F.seg((0, hh), (0, -hh), 1.4)
    F.seg((0, hh), (r, hh), 1.4)
    right_mark(F, (0, hh), (1, hh), (0, 0), 0.45); right_mark(F, (0, -hh), (1, -hh), (0, 0), 0.45)
    dot(F, (0, 0), R_END)
    M.dim_arc(F, (0, hh), (0, -hh), "h", 1, bulge=60)
    M.dim_arc(F, (0, hh), (r, hh), "r", -1, bulge=20)
    M.dim_arc(F, (0, 0), (r, hh), "5", 1)
    F.pt((0, 0), "O", "lt", 10, 8)
    return F.render()


# ================================================================ 5-58
def p58():
    g = lambda x: abs(x * (x - 1) * (x - 3))
    F = fr((-0.7, 4.3), (-0.8, 4.4), 95); O(F, "rt", -6, 6)
    graph(F, g, -0.45, 3.45)
    F.lab((1, 0), "1", "ct", 0, 8); F.lab((3, 0), "3", "ct", 0, 8)
    F.lab((0.3, 4.2), "y=|x(x-1)(x-3)|", "lc", 0, 0)
    return F.render()


PROB = {"skm5_01.png": p01, "skm5_01c1.png": c1, "skm5_01c2.png": c2, "skm5_01c3.png": c3, "skm5_01c4.png": c4,
        "skm5_01c5.png": c5, "skm5_12.png": p12, "skm5_15.png": p15, "skm5_29.png": p29, "skm5_30.png": p30,
        "skm5_41.png": p41, "skm5_52.png": p52, "skm5_53.png": p53, "skm5_54.png": p54, "skm5_58.png": p58}
for _k, _v in list(PROB.items()):
    _v.__name__ = _k[:-4]
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"skm5_01c%d.png" % i: 9400 for i in range(1, 6)}
TW["skm5_58.png"] = 11000
JOIN = {}
SWAP = {"image4": "skm5_01", "image5": "skm5_01c1", "image6": "skm5_01c2", "image7": "skm5_01c3", "image8": "skm5_01c4",
        "image9": "skm5_01c5", "image11": "skm5_12", "image12": "skm5_15", "image14": "skm5_29", "image16": "skm5_30",
        "image33": "skm5_41", "image44": "skm5_52", "image48": "skm5_53", "image49": "skm5_54", "image56": "skm5_58"}

if __name__ == "__main__":
    run(FIGS, TW, JOIN)
