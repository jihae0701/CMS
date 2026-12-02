# 수리고 1학년 공통수학2 2차 학습지[심화] 그림 (math-figure-rules 약속)
import math, json, sys
from mathfig import Frame, fit_shoot, roots, dot, DASH, SKY


# 8번: f(x)=x^2-2ax, g(x)=x/a (개형 a=0.8, 답 a=1/√3과 다른 값)
def fig08():
    a = 0.8
    f = lambda x: x * x - 2 * a * x
    g = lambda x: x / a
    xA = 2 * a + 1 / a
    F = Frame((-1.8, 4.2), (-1.4, 5.2), 52, 52, (14, 14, 120, 14))
    F.axes()
    F.curve(f, roots(f, -2, 0, 4.9)[0], roots(f, xA, 5, 4.9)[0])
    F.curve(g, -1.0, 4.9 * a)
    dot(F, (xA, g(xA)))
    F.pt((0, 0), "O", "rc", -14, -10)
    F.pt((xA, g(xA)), "A", "rb", -8, -4)
    F.lab((roots(f, xA, 5, 4.9)[0], 4.9), r"y=f(x)", "rc", -10, 0)
    F.lab((4.9 * a, 4.9), r"y=g(x)", "lc", 10, 0)
    return F.render()


# 12번: y=k/x, y=-x+6 (개형 k=4, 답 k=32/9와 다른 값), 삼각형 OPQ 색칠
def fig12():
    k = 4.0
    x1, x2 = 3 - math.sqrt(5), 3 + math.sqrt(5)
    Q, P = (x1, 6 - x1), (x2, 6 - x2)
    F = Frame((-0.8, 7.2), (-0.8, 7.2), 44, 44, (14, 14, 14, 14))
    F.poly([(0, 0), P, Q], SKY)
    F.axes()
    F.curve(lambda x: k / x, k / 7.0, 7.0)
    F.seg((-0.5, 6.5), (6.9, -0.9))
    F.seg((0, 0), P); F.seg((0, 0), Q)
    dot(F, P); dot(F, Q)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.pt(Q, "Q", "lb", 8, -4); F.pt(P, "P", "lb", 6, -6)
    F.lab((k / 6.6, 6.6), r"y=\dfrac{k}{x}", "lc", 10, 0)
    F.lab((6.9, -0.9), r"y=-x+6", "rc", -14, -6)
    return F.render()


# 15번: f(x)=√(x-2), 역함수 y=x^2+2 (x≥0), 기울기 -1인 직선 l (개형 x+y=7, 답 x+y=8과 다른 값)
def fig15():
    c = 7.0
    xp = (15 - math.sqrt(21)) / 2
    P, Q = (xp, c - xp), (c - xp, xp)
    f = lambda x: math.sqrt(x - 2)
    fi = lambda x: x * x + 2
    F = Frame((-0.8, 8.6), (-0.8, 8.6), 40, 40, (14, 14, 14, 14))
    F.axes()
    F.curve(f, 2, 8.4)
    F.curve(fi, 0, math.sqrt(8.4 - 2))
    F.seg((c - 8.4, 8.4), (8.4, c - 8.4))
    dot(F, P); dot(F, Q)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.pt(P, "P", "ct", 2, 10); F.pt(Q, "Q", "rc", -10, 0)
    F.lab((8.4, f(8.4)), r"y=f(x)", "rb", 0, -10)
    F.lab((math.sqrt(6.4), 8.4), r"y=f^{-1}(x)", "lc", 12, 0)
    F.lab((8.4, c - 8.4), r"l", "lc", 8, 0)
    return F.render()


FIGS = {"fig08": fig08, "fig12": fig12, "fig15": fig15}
if __name__ == "__main__":
    w = {k: fit_shoot(k + ".png", fn) for k, fn in FIGS.items()}
    json.dump(w, open("widths.json", "w"), indent=1); print(w)
