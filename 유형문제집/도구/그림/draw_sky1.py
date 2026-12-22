# -*- coding: utf-8 -*-
"""SKYMATH 대수 1단원 '지수' 문제 그림 (2026-12-22).
붙여 넣은 스캔 그림을 그림 약속(그림규칙/math-figure-rules)대로 다시 그림. 해설 그림은 그대로 둠.
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_sky1.py [파일 …] → 도구/그림/sky1_<번호>.png, 폭 sky_widths.json
문제 그림이라 글씨 1.6배·선 1.4배(extras.bold).
값:
- 16  직육면체 세 모서리 √10(높이), ∛(10²)(깊이), ⁶√(10⁵)(가로) — 실제 비율. 정육면체 두 개는 부피 3:1(모서리 ∛75, ∛25 비율)
- 27  f(x)=√(2x), A(√2, 2^(3/4)), B(2√2, 2^(5/4)), 수선의 발 C, D
- 51  한 변 90인 정사각형을 가로 0.38, 세로 0.27 자리에서 나눔(원본 꼴)
- 55  직선 l: 2x+y=5, P(a, b)는 a=1로 그림
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, DASH, STROKE, LN, right_mark, dot
from extras import bold, graph, sq, pointer, R_END

SKY_T, SKY_L, SKY_R = "#ebf6fd", "#d6ecfb", "#c1e1f7"


def O(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def box(F, o, a, b, c, k=(0.5, 0.42)):
    """직육면체: 앞 왼쪽 아래 꼭짓점 o, 가로 a, 높이 c, 깊이 b(비스듬히 k 비율로). 세 면 연한 하늘(명도만 다르게)"""
    dx, dy = b * k[0], b * k[1]
    x, y = o
    f = [(x, y), (x + a, y), (x + a, y + c), (x, y + c)]
    t = [(x, y + c), (x + a, y + c), (x + a + dx, y + c + dy), (x + dx, y + c + dy)]
    r = [(x + a, y), (x + a + dx, y + dy), (x + a + dx, y + c + dy), (x + a, y + c)]
    for pts, col in ((f, SKY_L), (t, SKY_T), (r, SKY_R)):
        F.poly(pts, col)
    for pts in (f, t, r):
        F.polyline(pts + pts[:1])
    return f, t, r


def p16():
    a, b, c = 10 ** (5 / 6), 10 ** (2 / 3), 10 ** 0.5
    big, small = 75 ** (1 / 3), 25 ** (1 / 3)
    F = Frame((-2.6, 24.6), (-0.4, 6.4), 30, 30, (20, 20, 20, 16))
    f, t, r = box(F, (0, 0), a, b, c)
    M.dim_arc(F, f[0], f[3], r"\sqrt{10}", -1)                      # 높이(왼쪽)
    M.dim_arc(F, t[0], t[3], r"\sqrt[3]{10^{2}}", -1)              # 깊이(왼쪽 위 비스듬한 모서리)
    M.dim_arc(F, t[3], t[2], r"\sqrt[6]{10^{5}}", -1)              # 가로(위 뒤 모서리)
    x0 = a + b * 0.5 + 0.9
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                 % (F.P(x0, c / 2 + 0.6) + F.P(x0 + 1.8, c / 2 + 0.6) + (M.AX,)))
    xb = x0 + 2.6
    box(F, (xb, 0), big, big, big)
    box(F, (xb + big + big * 0.5 + 0.9, 0), small, small, small)
    return F.render()


def p27():
    f = lambda x: math.sqrt(2 * x)
    xa, xb = math.sqrt(2), 2 * math.sqrt(2)
    A, B = (xa, f(xa)), (xb, f(xb))
    F = Frame((-0.7, 4.6), (-0.9, 3.4), 118, 118, (20, 16, 20, 12)); F.axes(); O(F)
    sq(F, 1, 2, 0, 0, 0, 4.4)
    F.seg(A, (xa, 0)); F.seg(B, (xb, 0))
    right_mark(F, (xa, 0), (xa + 1, 0), A, 0.13); right_mark(F, (xb, 0), (xb - 1, 0), B, 0.13)
    F.pt(A, "A", "rb", -6, -6); F.pt(B, "B", "rb", -6, -6)
    F.pt((xa, 0), "C", "rb", -6, -6); F.pt((xb, 0), "D", "lb", 6, -6)
    F.lab((xa, 0), r"\sqrt{2}", "ct", 0, 8); F.lab((xb, 0), r"2\sqrt{2}", "ct", 0, 8)
    F.lab((4.4, f(4.4)), "y=f(x)", "rb", 0, -8)
    return F.render()


def p51():
    s, vx, hy = 90, 90 * 0.38, 90 * (1 - 0.27)
    F = Frame((-26, 98), (-6, 118), 3.9, 3.9, (20, 20, 20, 16))
    for p, q in (((0, 0), (s, 0)), ((s, 0), (s, s)), ((s, s), (0, s)), ((0, s), (0, 0))):
        F.seg(p, q, STROKE)
    F.seg((vx, 0), (vx, s)); F.seg((0, hy), (s, hy))
    for x, y, n in ((vx / 2, (hy + s) / 2, "A"), ((vx + s) / 2, (hy + s) / 2, "B"), (vx / 2, hy / 2, "C"), ((vx + s) / 2, hy / 2, "D")):
        F.lab((x, y), n, "cc")
    M.dim_arc(F, (0, s), (s, s), "90", -1)
    M.dim_arc(F, (0, 0), (0, s), "90", -1)
    return F.render()


def p55():
    g = lambda x: 5 - 2 * x
    F = Frame((-1.0, 3.8), (-1.9, 6.6), 74, 74, (20, 16, 40, 30)); F.axes(); O(F)
    F.seg((-0.25, g(-0.25)), (3.1, g(3.1)))
    P = (1, g(1)); dot(F, P, R_END)
    F.lab(P, r"\mathrm{P}(a,\ b)", "lc", 10, 0)
    F.lab((0, 5), "5", "rc", -8, 0)
    F.lab((2.5, 0), r"\dfrac{5}{2}", "rt", -6, 6)
    F.lab((3.1, g(3.1)), "l", "lt", 6, 0)
    return F.render()


PROB = {"sky1_16.png": p16, "sky1_27.png": p27, "sky1_51.png": p51, "sky1_55.png": p55}
FIGS = {k: bold(v) for k, v in PROB.items()}
TW = {"sky1_16.png": 17000}          # 직육면체 → 정육면체 두 개를 가로로 늘어놓은 그림

if __name__ == "__main__":
    wf = os.path.join(HERE, "sky_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for n in sys.argv[1:] or FIGS:
        W[n] = M.fit_shoot(n, FIGS[n], TW.get(n), HERE)
        print(n, W[n])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
