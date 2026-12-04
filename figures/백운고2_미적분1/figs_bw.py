# 백운고 2학년 미적분Ⅰ 프린트 그림 (math-figure-rules 약속)
import math, json
from mathfig import Frame, fit_shoot, roots, dot, SKY

HATCH = ('<pattern id="hatch" patternUnits="userSpaceOnUse" width="9" height="9" patternTransform="rotate(45)">'
         '<rect width="9" height="9" fill="#dcf3d2"/><line x1="0" y1="0" x2="0" y2="9" stroke="#000" stroke-width="1"/></pattern>')


# 프린트 11번 4번: y=-x^4+2x^3, y=k(x-2) (개형 k=-0.6, 답 k=-3/10과 다른 값). A는 연한 하늘색, B는 연두 바탕에 빗금
def fig_area():
    k = -0.6
    c = lambda x: -x ** 4 + 2 * x ** 3
    L = lambda x: k * (x - 2)
    x0 = (-k) ** (1 / 3)
    F = Frame((-0.75, 2.85), (-0.85, 2.1), 110, 110, (14, 14, 150, 14))
    F.svg[0] = F.svg[0].replace("</defs>", HATCH + "</defs>")
    n = 60
    A = [(0, L(0))] + [(x0 * i / n, c(x0 * i / n)) for i in range(n + 1)]
    B = [(x0 + (2 - x0) * i / n, c(x0 + (2 - x0) * i / n)) for i in range(n + 1)]
    F.poly(A, SKY)
    F.poly(B, "url(#hatch)")
    F.axes()
    F.curve(c, roots(c, -1, 0, -0.8)[0], roots(c, 1.6, 2.2, -0.8)[0])
    F.seg((-0.6, L(-0.6)), (2.75, L(2.75)))
    F.pt((0, 0), "O", "rt", -6, 6)
    F.lab((2, 0), "2", "rt", -8, 6)
    F.lab((0.3, 0.75), "A", "cc")
    F.lab((1.55, 1.05), "B", "cc")
    F.lab((1.78, 1.55), r"y=-x^{4}+2x^{3}", "lc", 14, 0)
    F.lab((2.75, L(2.75)), r"y=k(x-2)", "lc", 8, 0)
    return F.render()


if __name__ == "__main__":
    w = {"fig_area": fit_shoot("fig_area.png", fig_area)}
    json.dump(w, open("widths.json", "w"), indent=1); print(w)
