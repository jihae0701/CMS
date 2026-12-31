# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 7단원 해설 그림 가운데 물음과 짝이 없던 것 넷을 새로 그림 (2026-12-31).
KATEX_DIR=도구/npmk/node_modules/katex/dist python3 도구/그림/draw_mi2u7.py → 도구/그림/mi2u7_*.png, 폭은 mi2u7_widths.json (해설 크기 22px)
- s01  f(x)=3/(x²+3) (1번)
- s04  f(x)=x+2sin x, 0≤x≤2π (4번)
- s07  f(x)=(x²−3x+2)eˣ (7번), α=(1−√5)/2, β=(1+√5)/2
- s34  y=sin x(−π≤x≤π)와 직선 y=kx, 원점에서의 접선 y=x (34번: 풀이에 '그림과 같이'라고 했는데 그림이 없었음)
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame, dot
from extras import graph
PI, E, Q = math.pi, math.e, math.sqrt(5)


def s01():
    f = lambda x: 3 / (x * x + 3)
    F = Frame((-5.0, 5.0), (-0.35, 1.45), 38, 120, (14, 14, 14, 14)); F.axes()
    graph(F, f, -4.8, 4.8)
    for s in (-1, 1):
        F.dashed((s, 0), (s, .75))
    F.dashed((-1, .75), (1, .75))
    F.pt((0, 0), "O", "rt", -4, 4)
    F.lab((-1, 0), "-1", "ct", -4, 6); F.lab((1, 0), "1", "ct", 0, 6)
    F.lab((0, 1), "1", "lb", 6, -4); F.lab((1, .75), r"\frac{3}{4}", "lb", 6, -2)
    F.lab((2.4, f(2.4)), "y=f(x)", "lb", 6, -8)
    return F.render()


def s04():
    f = lambda x: x + 2 * math.sin(x)
    F = Frame((-0.9, 7.3), (-0.9, 7.2), 42, 42, (104, 14, 14, 44)); F.axes()
    graph(F, f, 0, 2 * PI)
    a, b = 2 * PI / 3, 4 * PI / 3
    for x in (a, PI, b, 2 * PI):
        F.dashed((x, 0), (x, f(x))); F.dashed((0, f(x)), (x, f(x)))
    dot(F, (0, 0)); dot(F, (2 * PI, 2 * PI))
    F.pt((0, 0), "O", "rt", -4, 4)
    F.lab((a, 0), r"\frac{2}{3}\pi", "ct", -4, 6); F.lab((PI, 0), r"\pi", "ct", 0, 6); F.lab((b, 0), r"\frac{4}{3}\pi", "ct", 4, 6); F.lab((2 * PI, 0), r"2\pi", "ct", 0, 6)
    F.lab((0, f(a)), r"\frac{2}{3}\pi+\sqrt{3}", "rb", -6, 6); F.lab((0, PI), r"\pi", "rc", -6, 0)
    F.lab((0, f(b)), r"\frac{4}{3}\pi-\sqrt{3}", "rt", -6, -6); F.lab((0, 2 * PI), r"2\pi", "rc", -6, 0)
    F.lab((5.75, f(5.75)), "y=f(x)", "rb", -8, -6)
    return F.render()


def s07():
    f = lambda x: (x * x - 3 * x + 2) * math.exp(x)
    a, b = (1 - Q) / 2, (1 + Q) / 2
    F = Frame((-6.0, 3.3), (-1.75, 3.2), 46, 70, (14, 34, 80, 14)); F.axes()
    graph(F, f, -5.8, 2.27)
    F.dashed((-2, 0), (-2, f(-2))); F.dashed((a, 0), (a, f(a))); F.dashed((a, f(a)), (0, f(a)))
    F.dashed((b, 0), (b, f(b))); F.dashed((0, f(b)), (b, f(b)))
    F.pt((0, 0), "O", "lt", 4, 4)
    F.lab((-2, 0), "-2", "ct", -4, 6); F.lab((a, 0), r"\alpha", "ct", 0, 6)
    F.lab((1, 0), "1", "rt", -2, 6); F.lab((2, 0), "2", "lt", 8, 6); F.lab((b, 0), r"\beta", "cb", 0, -6)
    F.lab((0, f(a)), r"f(\alpha)", "lb", 6, -4); F.lab((0, 2), "2", "rt", -5, 4); F.lab((0, f(b)), r"f(\beta)", "rc", -6, 0)
    dot(F, (-2, f(-2))); F.lab((-2, f(-2)), r"\left(-2,\ \frac{12}{e^{2}}\right)", "rb", -8, -4)
    F.lab((2.27, f(2.27)), "y=f(x)", "lb", 4, 4)
    return F.render()


def s34():
    k = .45
    F = Frame((-4.1, 4.1), (-2.3, 2.3), 42, 52, (14, 14, 70, 14)); F.axes()
    graph(F, math.sin, -PI, PI)
    F.seg((-2.1, -2.1), (2.1, 2.1)); F.seg((-3.9, -3.9 * k), (3.9, 3.9 * k))
    F.pt((0, 0), "O", "lt", 6, 4)
    F.lab((-PI, 0), r"-\pi", "cb", -2, -6); F.lab((PI, 0), r"\pi", "ct", 2, 6)
    F.lab((2.1, 2.1), "y=x", "lc", 6, 0); F.lab((3.9, 3.9 * k), "y=kx", "lc", 4, 2); F.lab((2.75, math.sin(2.75)), r"y=\sin x", "lb", 8, -2)
    return F.render()


FIGS = {"mi2u7_" + g.__name__ + ".png": g for g in (s01, s04, s07, s34)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "mi2u7_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        W[name_] = M.fit_shoot(name_, FIGS[name_], None, HERE)
        print(name_, W[name_])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
