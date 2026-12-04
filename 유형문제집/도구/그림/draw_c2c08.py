# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 8단원 '여러 가지 함수' — 사용자 파일의 스캔(TIF·BMP) 그림 14개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c08.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c08_*.png, 문서 폭은 c2c08_widths.json
값은 문제·해설의 값을 따름. 정의역 안의 그래프는 실선, 밖은 점선(원본과 같게). 문서의 PNG 그림 image12는 이미 같은 기준이라 그대로 둔다.\n- p8a~p8f (image8 → 각각의 파일): 8번 보기 ㄱ~ㅂ. 문서에는 7번 해설처럼 'ㄱ. [그림]' 꼴로 한 줄에 셋씩 넣는다(새 그림 이름 image8·image19~23).
- e7a~e7e (image3~7): 7번 해설 ㄱ y=x−1, ㄴ y=x, ㄷ y=x²−1, ㄹ y=|x|, ㅁ y=5. ㄷ·ㄹ은 x축에 평행한 직선(점선)을 함께.
  한 줄에 세 개씩 글자처럼 놓인 그림이라 문서 폭은 원본과 같은 4968(긴 변 10000의 예외).
- e11 (image9):  f(x)=2x+3, 1≤x≤3 → 5≤y≤9          - e12 (image10): f(x)=2x+2, −1≤x≤1 → 0≤y≤4
- e14 (image11): x≥0에서 y=2x+1, x<0에서 y=(2−a)x+1(기울기 양수), 점 (0, 1)
- e28 (image13): f(x)=3x+3, 0≤x≤2 → 3≤y≤9         - e29 (image14): 계속 증가 / 계속 감소하는 꺾인 직선 두 좌표평면
- e31 (image15): f(x)=(x−1)²+a−1 (a=4), x≥3 → y≥7, 꼭짓점 높이는 원본대로 a−1
- e34a (image16): f(x)=2(x+2)²−16, (−1, −14)~(1, 2)   - e34b (image17): f(x)=−2(x+2)²+4, (−1, 2)~(1, −14)
- e38 (image18): f(x)=|x−a|+|x−b| (a<b)의 모양
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, DASH, STROKE
from draw_c2c01 import O
from draw_c2c03 import axes_at


def graph(F, f, x0, x1, dashed=False, n=400):
    """y=f(x)를 x0~x1에서, 보이는 y 범위 안만 그린다(곡선 굵기). dashed면 점선"""
    lo, hi = F.yr
    run, runs = [], []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; y = f(x)
        if lo <= y <= hi:
            run.append((x, y))
        elif run:
            runs.append(run); run = []
    if run:
        runs.append(run)
    for r in runs:
        if len(r) > 1:
            F.polyline(r, DASH if dashed else "")


def piece(F, f, a, b, xr=None, n=400):
    """정의역 [a, b] 안은 실선, 보이는 범위의 나머지는 점선"""
    x0, x1 = xr or F.xr
    if x0 < a:
        graph(F, f, x0, a, True, n)
    graph(F, f, a, b, False, n)
    if b < x1:
        graph(F, f, b, x1, True, n)


def guide(F, p, xaxis=True, yaxis=True):
    """점 p에서 x축·y축으로 내린 점선"""
    if xaxis: F.dashed(p, (p[0], 0))
    if yaxis: F.dashed(p, (0, p[1]))


# ---------------------------------------------------------------- 7번 해설 (작은 그림 다섯)
def small():
    F = Frame((-1.75, 1.95), (-1.75, 1.95), 60, 60, (10, 10, 10, 10)); F.axes()
    return F


def e7a():
    F = small(); graph(F, lambda x: x - 1, -1.75, 1.95)
    O(F); F.lab((1, 0), "1", "lt", 5, 3); F.lab((0, -1), "-1", "lt", 5, 2)
    return F.render()


def e7b():
    F = small(); graph(F, lambda x: x, -1.75, 1.95)
    F.dashed((1, 1), (1, 0)); F.dashed((1, 1), (0, 1))
    O(F, "lt", 5, 5); F.lab((1, 0), "1", "ct", 0, 5); F.lab((0, 1), "1", "rc", -6, 0)
    return F.render()


def e7c():
    F = small(); graph(F, lambda x: x * x - 1, -1.75, 1.95)
    F.dashed((-1.75, 1.2), (1.95, 1.2))
    F.lab((0, 0), r"\mathrm{O}", "lt", 4, 4)
    F.lab((-1, 0), "-1", "rt", -2, 4); F.lab((1, 0), "1", "lt", 3, 4); F.lab((0, -1), "-1", "rt", -5, 4)
    return F.render()


def e7d():
    F = small(); graph(F, abs, -1.75, 1.95)
    F.dashed((-1.75, 1.0), (1.95, 1.0))
    O(F, "ct", 0, 6)
    return F.render()


def e7e():
    F = Frame((-1.75, 1.95), (-3.3, 8.4), 60, 60 * 3.7 / 11.7, (10, 10, 10, 10)); F.axes()
    graph(F, lambda x: 5, -1.75, 1.95)
    O(F); F.lab((0, 5), "5", "rb", -6, -5)
    return F.render()


# ---------------------------------------------------------------- 8번 문제 보기 (작은 그림 여섯, 2026-12-03 사용자 요청: 하나였던 image8을 각각의 파일로)
# y 글자는 y축 화살표 왼쪽, 윗끝 = 화살표 끝 높이(F.axes). 그래프는 y 글자보다 아래에서 끝나게 해 겹치지 않게 함.
def p8a():
    F = small(); F.polyline([(-1.6, 0.8), (-0.8, 0.8), (0.8, -0.8), (1.6, -0.8)]); O(F)
    return F.render()


def p8b():
    F = small(); graph(F, lambda x: 0.8 - 0.3 * 2.718281828 ** (1.1 * x), -1.65, 1.95); O(F)
    return F.render()


def p8c():
    F = small(); F.polyline([(0.75 * y * y - 1.1, y) for y in [-1.72 + 3.44 * i / 240 for i in range(241)]]); O(F)   # y축을 지나 1·4사분면 깊이까지(사용자 요청)
    return F.render()


def p8d():
    F = small(); graph(F, lambda x: -x, -1.3, 1.6); O(F)
    return F.render()


def p8e():
    a, b = 1.55, 1.05                           # 글씨를 키운 뒤(2026-12-04) O가 들어갈 자리를 위해 마름모를 조금 키움(1.5, 0.9 → 1.55, 1.05)
    F = small(); F.polyline([(-a, 0), (0, b), (a, 0), (0, -b), (-a, 0)])
    r = (a + b - (a * a + b * b) ** 0.5) / 2
    F.pt((-r, -r), "O", "cc", 0, 0)            # O는 3사분면 삼각형의 내심(축·변과 고르게 떨어짐)
    return F.render()


def p8f():
    F = small(); graph(F, lambda x: 0.8, -1.6, 1.6); O(F)
    return F.render()


# ---------------------------------------------------------------- 2번 문제 선지 (원본은 한글 그리기 개체 묶음 5개, 2026-12-03 사용자 요청으로 그림 파일로)
# 개체 좌표를 읽어 모양·위치를 그대로 옮김. ④(y=|x|)만 함수(답 ④).
U = 60


def opt(xr, yr):
    F = Frame(xr, yr, U, U, (12, 12, 12, 12)); F.axes()
    return F


def p2a():
    """① 점 (0, 0), (1, 1), (1, −2), (2, 2), (2, 0), (3, 1) — x=1, 2에 대응하는 y가 둘"""
    F = opt((-0.9, 4.0), (-2.8, 2.9))
    F.dashed((0, 2), (2, 2)); F.dashed((0, 1), (3, 1)); F.dashed((0, -2), (1, -2))
    F.dashed((1, 1), (1, -2)); F.dashed((2, 2), (2, 0)); F.dashed((3, 1), (3, 0))
    for p in ((0, 0), (1, 1), (1, -2), (2, 2), (2, 0), (3, 1)):
        dot(F, p, 8.4)                        # 점 그래프의 점은 반지름 8.4(2026-12-04 사용자 요청, 2배)
    O(F)
    return F.render()


def p2b():
    """② x축에 수직인 직선"""
    F = opt((-1.8, 3.0), (-2.6, 2.9)); F.polyline([(1.6, -2.4), (1.6, 2.4)]); O(F)
    return F.render()


def p2c():
    """③ 꼭짓점이 원점이고 오른쪽으로 열린 포물선(x=ky²)"""
    F = opt((-1.6, 3.2), (-2.6, 2.9))
    F.polyline([(0.45 * y * y, y) for y in [-2.3 + 4.6 * i / 200 for i in range(201)]]); O(F)
    return F.render()


def p2d():
    """④ y=|x|"""
    F = opt((-2.6, 2.8), (-1.2, 2.9)); graph(F, abs, -2.1, 2.1); O(F)   # 원점 글자는 3사분면(사용자 요청)
    return F.render()


def p2e():
    """⑤ 원점이 중심인 원"""
    import math
    F = opt((-2.3, 2.6), (-2.3, 2.6))
    F.polyline([(1.6 * math.cos(t), 1.6 * math.sin(t)) for t in [2 * math.pi * i / 240 for i in range(241)]]); O(F)
    return F.render()


# ---------------------------------------------------------------- 일대일대응이 될 조건(1): 일차함수
def e11():
    F = Frame((-1.5, 4.4), (-1.8, 11.0), 62, 22, (14, 12, 14, 12)); F.axes()
    f = lambda x: 2 * x + 3
    piece(F, f, 1, 3); A, B = (1, 5), (3, 9)
    guide(F, A); guide(F, B); dot(F, A, 4.2); dot(F, B, 4.2)
    O(F); F.lab((1, 0), "1", "ct", 0, 5); F.lab((3, 0), "3", "ct", 0, 5)
    F.lab((0, 5), "5", "rc", -6, 0); F.lab((0, 9), "9", "rc", -6, 0)
    return F.render()


def e12():
    F = Frame((-2.0, 2.6), (-1.2, 5.6), 70, 34, (14, 12, 14, 12)); F.axes()
    f = lambda x: 2 * x + 2
    piece(F, f, -1, 1); A, B = (-1, 0), (1, 4)
    guide(F, B); dot(F, A, 4.2); dot(F, B, 4.2)
    O(F, "lt", 5, 5); F.lab((-1, 0), "-1", "rb", -4, -6); F.lab((1, 0), "1", "ct", 0, 5)
    F.lab((0, 4), "4", "rc", -6, 0)
    return F.render()


def e14():
    F = Frame((-2.4, 2.6), (-1.6, 4.4), 66, 66, (14, 12, 70, 12)); F.axes()
    graph(F, lambda x: 0.75 * x + 1, -2.4, 0)
    graph(F, lambda x: 2 * x + 1, 0, 1.6)
    dot(F, (0, 1), 4.2); O(F)
    F.lab((1.6, 4.2), "y=2x+1", "lc", 8, 0)
    F.lab((-2.4, -0.8), "y=(2-a)x+1", "lt", 2, 10)
    return F.render()


def e28():
    F = Frame((-1.0, 3.6), (-1.6, 11.6), 74, 26, (14, 12, 14, 12)); F.axes()
    f = lambda x: 3 * x + 3
    piece(F, f, 0, 2); A, B = (0, 3), (2, 9)
    guide(F, B); dot(F, A, 4.2); dot(F, B, 4.2)
    O(F); F.lab((2, 0), "2", "ct", 0, 5)
    F.lab((0, 3), "3", "rc", -6, 0); F.lab((0, 9), "9", "rc", -6, 0)
    F.lab((2.6, 11.0), "y=f(x)", "lc", 10, 0)
    return F.render()


def e29():
    xr, yr = (-2.2, 2.4), (-1.4, 2.0)
    d = 5.6                                   # 오른쪽 좌표평면의 원점 x
    F = Frame((xr[0], d + xr[1]), yr, 66, 66, (14, 12, 14, 12))
    axes_at(F, 0, xr, yr); axes_at(F, d, xr, yr)
    F.polyline([(-2.2, -0.88), (0, 0), (1.9, 1.9)])
    F.polyline([(d - 1.9, 1.9), (d, 0), (d + 2.2, -0.88)])
    F.pt((0, 0), "O", "lt", 6, 6); F.pt((d, 0), "O", "rt", -6, 6)
    return F.render()


# ---------------------------------------------------------------- 일대일대응이 될 조건(2): 이차함수
def e31():
    F = Frame((-1.0, 4.4), (-1.2, 11.6), 74, 24, (14, 12, 14, 12)); F.axes()
    f = lambda x: (x - 1) ** 2 + 3
    graph(F, f, -1.0, 3, True); graph(F, f, 3, 4.4)
    V, A = (1, 3), (3, 7)
    guide(F, V); guide(F, A); dot(F, A, 4.2)
    O(F); F.lab((1, 0), "1", "ct", 0, 5); F.lab((3, 0), "3", "ct", 0, 5)
    F.lab((0, 3), "a-1", "rc", -6, 0); F.lab((0, 7), "7", "rc", -6, 0)
    F.lab((1 + 8 ** 0.5, 11.0), "y=f(x)", "rc", -16, 0)
    return F.render()


def e34a():
    F = Frame((-4.6, 1.9), (-17.6, 4.4), 60, 13, (14, 12, 14, 12)); F.axes()
    f = lambda x: 2 * (x + 2) ** 2 - 16
    piece(F, f, -1, 1)
    V, A, B = (-2, -16), (-1, -14), (1, 2)
    F.dashed(V, (-2, 0)); F.dashed(A, (-1, 0)); F.dashed(A, (0, -14)); guide(F, B)
    dot(F, A, 4.2); dot(F, B, 4.2)
    O(F)
    F.lab((-2, 0), "-2", "cb", 0, -6); F.lab((-1, 0), "-1", "cb", 0, -6); F.lab((1, 0), "1", "lt", 4, 5)
    F.lab((0, 2), "2", "rc", -6, 0); F.lab((0, -14), "-14", "lc", 6, 0)
    return F.render()


def e34b():
    F = Frame((-4.6, 1.9), (-16.4, 5.6), 60, 13, (14, 12, 14, 12)); F.axes()
    f = lambda x: -2 * (x + 2) ** 2 + 4
    piece(F, f, -1, 1)
    V, A, B = (-2, 4), (-1, 2), (1, -14)
    F.dashed(V, (-2, 0)); F.dashed(A, (-1, 0)); F.dashed(A, (0, 2)); guide(F, B)
    dot(F, A, 4.2); dot(F, B, 4.2)
    O(F, "lt", 5, 5)
    F.lab((-2, 0), "-2", "ct", 0, 5); F.lab((-1, 0), "-1", "ct", 0, 5); F.lab((1, 0), "1", "cb", 0, -6)
    F.lab((0, 2), "2", "lc", 6, 0); F.lab((0, -14), "-14", "rc", -6, 0)
    return F.render()


# ---------------------------------------------------------------- 38번 해설
def e38():
    a, b = 1.0, 3.4
    F = Frame((-0.9, 5.2), (-0.9, 5.6), 64, 64, (14, 12, 14, 12)); F.axes()
    f = lambda x: abs(x - a) + abs(x - b)
    graph(F, f, -0.5, 4.9)
    F.dashed((a, b - a), (a, 0)); F.dashed((b, b - a), (b, 0))
    O(F); F.lab((a, 0), "a", "ct", 0, 5); F.lab((b, 0), "b", "ct", 0, 5)
    return F.render()


# ---------------------------------------------------------------- 문제 그림 굵게(2026-12-04 사용자 요청)
# 문제(2번 선지 ①~⑤, 8번 보기 ㄱ~ㅂ)의 함수 그래프만: 글씨 크기 1.6배, 선 굵기 1.4배(축·그래프·점선, 점선 무늬 간격도 같은 비율).
# 화살촉은 선 굵기를 따라 같이 커진다. 점 그래프의 점 크기는 그대로. 해설 그림(e*)은 손대지 않음.
PROB_FS, PROB_KW = 1.6, 1.4


def bold(fn, fs=PROB_FS, kw=PROB_KW):
    import re
    def wd(m):
        return 'stroke-width="%g"' % round(float(m.group(1)) * kw, 2)
    def da(m):
        return 'stroke-dasharray="%s"' % ",".join("%g" % round(float(t) * kw, 2) for t in m.group(1).split(","))
    def g():
        orig, oinit = Frame.render, Frame.__init__
        def init(self, xr, yr, sx, sy, m):
            oinit(self, xr, yr, sx, sy, (m[0], m[1] + 10, m[2], m[3]))      # 커진 y 글자가 위로 넘치지 않게 위 여백 +10px
        def r(self):
            self.svg = [re.sub(r'stroke-dasharray="([\d.,]+)"', da, re.sub(r'stroke-width="([\d.]+)"', wd, e)) for e in self.svg]
            out = []
            for l in self.labels:
                x, y = l[0], l[1]
                if l[2] == "y" and l[4] == "rc":     # 축 이름 y: 굵어진 화살촉만큼 왼쪽으로, 글자 윗끝 = 화살표 끝 유지
                    x -= 3.5 * M.AX * (kw - 1); y += 3.7 * (fs - 1)
                out.append((x, y, l[2], l[3] * fs) + tuple(l[4:]))
            self.labels = out
            return orig(self)
        Frame.render, Frame.__init__ = r, init
        try:
            return fn()
        finally:
            Frame.render, Frame.__init__ = orig, oinit
    g.__name__ = fn.__name__
    return g


SMALL = 4968
FIGS = {"c2c08_e7a.png": (e7a, SMALL, "image3"), "c2c08_e7b.png": (e7b, SMALL, "image4"),
        "c2c08_e7c.png": (e7c, SMALL, "image5"), "c2c08_e7d.png": (e7d, SMALL, "image6"),
        "c2c08_e7e.png": (e7e, SMALL, "image7"),
        # 2번 선지: 다섯 그림이 같은 배율(한 칸 크기)이 되도록, 가장 큰 ①의 긴 변을 10000으로 두고 나머지는 틀 크기에 비례한 폭
        "c2c08_p2a.png": (bold(p2a), 8700, "image24"), "c2c08_p2b.png": (bold(p2b), 8500, "image25"),
        "c2c08_p2c.png": (bold(p2c), 8500, "image26"), "c2c08_p2d.png": (bold(p2d), 9500, "image27"),
        "c2c08_p2e.png": (bold(p2e), 8700, "image28"),
        "c2c08_p8a.png": (bold(p8a), SMALL, "image8"), "c2c08_p8b.png": (bold(p8b), SMALL, "image19"),
        "c2c08_p8c.png": (bold(p8c), SMALL, "image20"), "c2c08_p8d.png": (bold(p8d), SMALL, "image21"),
        "c2c08_p8e.png": (bold(p8e), SMALL, "image22"), "c2c08_p8f.png": (bold(p8f), SMALL, "image23"),
        "c2c08_e11.png": (e11, None, "image9"), "c2c08_e12.png": (e12, None, "image10"),
        "c2c08_e14.png": (e14, None, "image11"), "c2c08_e28.png": (e28, None, "image13"),
        "c2c08_e29.png": (e29, 14400, "image14"), "c2c08_e31.png": (e31, None, "image15"),
        "c2c08_e34a.png": (e34a, None, "image16"), "c2c08_e34b.png": (e34b, None, "image17"),
        "c2c08_e38.png": (e38, None, "image18")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c08_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w, img = FIGS[name]
        W[name] = {"image": img, "doc": M.fit_shoot(name, fn, w, HERE)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
