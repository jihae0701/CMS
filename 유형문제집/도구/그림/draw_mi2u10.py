# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 10단원 '정적분의 활용' 개념 상자 그림 (2026-12-15).
SKY 미적분 10단원 개념 그림(스캔)을 그림 약속대로 다시 그려 개념 상자 안에 넣는다(개념 그림 = 해설 크기 22px).
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_mi2u10.py → 도구/그림/mi2u10_*.png, 폭은 mi2u10_widths.json
값(문자로만 주어진 개형):
- c01a  y=f(x)=0.16(x+0.4)(x−3.2)(x−6.2), a=1, c=3.2, b=4.9 (a~c는 x축 위, c~b는 아래) — 두 부분 한 색(하늘)
- c01b  x=g(y)=−1.5 sin(π(y−e)/4.2)−0.12(y−e), c=1.7, e=4.5, d=7.3 (c~e는 y축 오른쪽, e~d는 왼쪽) — 한 색(하늘)
- c02   y=f(x)=2.2−0.8cos(π(x−a)/1.6), y=g(x)=2.2+0.8cos(π(x−a)/1.6), a=1, b=3.9 — 한 색(하늘)
- c03a  f−g=0.6(x−a)(x−c)(x−b), a=1, c=2.5, b=4 (c가 가운데라 S₁=S₂), 가운데 선 y=1.75+0.12(x−2.5)
        x축만(원본에 y축 없음). S₁·S₂는 구분하므로 비슷한 색(하늘+연두)
- c03b  y=f(x)=0.3(x−2.4)³−1.2(x−2.4)+2, x=a=1.6에서의 접선이 x=b=4.0(=3·2.4−2·1.6)에서 다시 만남 — 연분홍
- c04   회전타원체(가로 반지름 3.2, 세로 1.3)를 x축에 수직인 평면 셋(a, x, b)으로 자른 모양(사영: 깊이 방향 (0.42, 0.3)).
        원본처럼 x축은 입체 아래에 긋고 a, x, b는 평면 아래. 입체 하늘, 평면 연노랑(반투명), 단면 S(x) 연분홍.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame, DASH, SKY, GREEN, PINK, YELLOW, STROKE, LN, dot
from extras import graph


def pts(f, a, b, n=120):
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]


# ---------------------------------------------------------------- 10-01 ⑴
def c01a():
    f = lambda x: 0.16 * (x + 0.4) * (x - 3.2) * (x - 6.2)
    a, c, b = 1.0, 3.2, 4.9
    F = Frame((-1.3, 6.9), (-2.4, 3.6), 44, 44, (20, 14, 14, 12))
    F.poly([(a, 0)] + pts(f, a, c) + [(c, 0)], SKY)
    F.poly([(c, 0)] + pts(f, c, b) + [(b, 0)], SKY)
    F.axes()
    graph(F, f, -1.3, 6.6)
    F.seg((a, 0), (a, f(a))); F.seg((b, 0), (b, f(b)))
    F.pt((0, 0), "O", "lt", 4, 4)
    F.lab((a, 0), "a", "lt", 5, 4); F.lab((c, 0), "c", "rt", -4, 4); F.lab((b, 0), "b", "cb", 0, -6)
    F.lab((1.6, f(1.6)), "y=f(x)", "cb", 10, -12)
    return F.render()


# ---------------------------------------------------------------- 10-01 ⑵
def c01b():
    e = 4.5
    g = lambda y: -1.5 * math.sin(math.pi * (y - e) / 4.2) - 0.12 * (y - e)
    c, d = 1.7, 7.3
    F = Frame((-2.6, 3.4), (-1.2, 8.8), 44, 44, (20, 14, 14, 12))
    ys = lambda y0, y1: [(g(y0 + (y1 - y0) * i / 120), y0 + (y1 - y0) * i / 120) for i in range(121)]
    F.poly([(0, c)] + ys(c, e), SKY)
    F.poly([(0, e)] + ys(e, d) + [(0, d)], SKY)
    F.axes()
    F.polyline(ys(-1.0, 8.6))
    F.seg((0, c), (g(c), c)); F.seg((0, d), (g(d), d))
    F.pt((0, 0), "O", "rt", -4, 4)
    F.lab((0, c), "c", "rc", -6, 0); F.lab((0, e), "e", "lb", 6, -4); F.lab((0, d), "d", "lc", 6, 0)
    ym = 2.4
    F.lab((g(ym), ym), "x=g(y)", "lc", 10, 0)
    return F.render()


# ---------------------------------------------------------------- 10-02 ⑴
def c02():
    a, b, L = 1.0, 3.9, 1.6
    f = lambda x: 2.2 - 0.8 * math.cos(math.pi * (x - a) / L)
    g = lambda x: 2.2 + 0.8 * math.cos(math.pi * (x - a) / L)
    F = Frame((-0.9, 5.4), (-0.6, 3.6), 44, 44, (20, 14, 96, 12))
    F.poly(pts(f, a, b) + pts(g, b, a), SKY)
    F.axes()
    graph(F, f, -0.6, 4.7); graph(F, g, -0.6, 4.7)
    F.seg((a, f(a)), (a, g(a))); F.seg((b, f(b)), (b, g(b)))
    F.dashed((a, 0), (a, f(a))); F.dashed((b, 0), (b, min(f(b), g(b))))
    F.pt((0, 0), "O", "rt", -4, 4)
    F.lab((a, 0), "a", "ct", 0, 6); F.lab((b, 0), "b", "ct", 0, 6)
    F.lab((4.7, g(4.7)), "y=g(x)", "lc", 6, -2); F.lab((4.7, f(4.7)), "y=f(x)", "lc", 6, 2)
    return F.render()


# ---------------------------------------------------------------- 10-03 ⑴
def c03a():
    a, c, b = 1.0, 2.5, 4.0
    m = lambda x: 1.75 + 0.12 * (x - c)
    h = lambda x: 0.6 * (x - a) * (x - c) * (x - b)
    f = lambda x: m(x) + h(x) / 2
    g = lambda x: m(x) - h(x) / 2
    F = Frame((-0.2, 5.4), (-0.3, 3.6), 44, 44, (60, 30, 60, 12))
    F.poly(pts(f, a, c) + pts(g, c, a), SKY)
    F.poly(pts(g, c, b) + pts(f, b, c), GREEN)
    F.xaxis(-0.2, 5.4)
    graph(F, f, 0.3, 4.8); graph(F, g, 0.2, 4.7)
    for t, s in ((a, "a"), (c, "c"), (b, "b")):
        F.dashed((t, 0), (t, m(t)))
        F.lab((t, 0), s, "ct", 0, 6)
    F.lab(((a + c) / 2, m((a + c) / 2)), "S_1", "cc")
    F.lab(((c + b) / 2, m((c + b) / 2)), "S_2", "cc")
    x0 = 0.4; F.lab((x0, g(x0)), "y=g(x)", "rc", -8, 0)
    x1 = 4.75; F.lab((x1, f(x1)), "y=f(x)", "lc", 8, 0)
    return F.render()


# ---------------------------------------------------------------- 10-03 ⑵
def c03b():
    s, a = 2.4, 1.6
    b = 3 * s - 2 * a
    f = lambda x: 0.3 * (x - s) ** 3 - 1.2 * (x - s) + 2.0
    df = lambda x: 0.9 * (x - s) ** 2 - 1.2
    T = lambda x: df(a) * (x - a) + f(a)
    F = Frame((-0.7, 5.6), (-0.6, 4.4), 44, 44, (20, 14, 14, 12))
    F.poly(pts(T, a, b, 2) + pts(f, b, a), PINK)
    F.axes()
    graph(F, f, 0.15, 5.0)
    F.seg((-0.6, T(-0.6)), (5.3, T(5.3)))
    F.dashed((a, 0), (a, f(a))); F.dashed((b, 0), (b, f(b)))
    F.pt((0, 0), "O", "rt", -4, 4)
    F.lab((a, 0), "a", "ct", 0, 6); F.lab((b, 0), "b", "ct", 0, 6)
    F.lab((4.85, f(4.85)), "y=f(x)", "rc", -10, 0)
    return F.render()


# ---------------------------------------------------------------- 10-04 ⑴
def c04():
    RX, R = 3.2, 1.3
    D = (0.42, 0.30)                      # 깊이 방향(사영)
    H = 1.75                              # 평면 반높이
    F = Frame((-4.4, 5.0), (-2.6, 2.6), 46, 46, (14, 30, 14, 12))
    P = F.P
    rr = lambda u: R * math.sqrt(max(0.0, 1 - (u / RX) ** 2))

    def poly(ps, fill, extra=""):
        F.svg.append('<polygon points="%s" fill="%s" stroke="none" %s/>' % (" ".join("%.1f,%.1f" % P(*p) for p in ps), fill, extra))

    def path(ps, wd, extra=""):
        F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>'
                     % (" ".join("%.1f,%.1f" % P(*p) for p in ps), wd, extra))

    def sec(u, t0, t1, n=80):            # 단면 원(사영): u + r(cosθ·D + sinθ·(0,1))
        r = rr(u)
        return [(u + r * math.cos(t) * D[0], r * math.cos(t) * D[1] + r * math.sin(t))
                for t in (t0 + (t1 - t0) * i / n for i in range(n + 1))]

    def plane(u):
        k = 1.9
        return [(u - k * D[0], -H - k * D[1]), (u + k * D[0], -H + k * D[1]), (u + k * D[0], H + k * D[1]), (u - k * D[0], H - k * D[1])]

    body = [(RX * math.cos(2 * math.pi * i / 160), R * math.sin(2 * math.pi * i / 160)) for i in range(161)]
    poly(body, SKY)
    ua, ux, ub = -2.2, 0.6, 2.45
    for u in (ua, ux, ub):
        poly(plane(u), YELLOW, 'fill-opacity="0.75"')
    poly(sec(ux, 0, 2 * math.pi), PINK)
    path(body, STROKE)
    for u in (ua, ub):                     # 끝 단면: 보이는 앞쪽 반은 실선, 뒤쪽 반은 점선
        path(sec(u, math.pi / 2, 3 * math.pi / 2), 1.5, DASH)
        path(sec(u, -math.pi / 2, math.pi / 2), LN)
    path(sec(ux, 0, 2 * math.pi), LN)
    for u in (ua, ux, ub):
        q = plane(u)
        path(q + q[:1], LN)
    # x축(원본처럼 입체 아래)
    ya = -H - 0.35
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="2" marker-end="url(#ar)"/>'
                 % (P(-4.3, ya) + P(4.9, ya)))
    F.labels.append((P(4.9, ya)[0] + 0.3, P(4.9, ya)[1] + 1.1, "x", 22, "rt"))
    for u, s in ((ua, "a"), (ux, "x"), (ub, "b")):
        F.lab((u + 0.25, ya), s, "lt", 0, 5)
    top = (ux + 0.05, rr(ux) * 0.75)
    F.lab((ux - 0.9, 2.35), "S(x)", "cc")
    F.leader((ux - 0.62, 2.12), top)
    return F.render()


FIGS = {
    "mi2u10_c01a.png": c01a,
    "mi2u10_c01b.png": c01b,
    "mi2u10_c02.png": c02,
    "mi2u10_c03a.png": c03a,
    "mi2u10_c03b.png": c03b,
    "mi2u10_c04.png": c04,
}

if __name__ == "__main__":
    wf = os.path.join(HERE, "mi2u10_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        W[name_] = M.fit_shoot(name_, FIGS[name_], None, HERE)
        print(name_, W[name_])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
