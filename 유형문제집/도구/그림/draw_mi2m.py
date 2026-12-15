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
from draw_alg7 import lines, circle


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


PROB = {
    "mi2p_G11_126.png": G11_126, "mi2p_GM_107.png": GM_107,
}
FIGS = {k: bold(v) for k, v in PROB.items()}

if __name__ == "__main__":
    wf = os.path.join(HERE, "mi2p_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        W[name_] = M.fit_shoot(name_, FIGS[name_], None, HERE)
        print(name_, W[name_])
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
