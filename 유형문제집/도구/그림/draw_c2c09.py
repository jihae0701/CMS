# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 9단원 '합성함수와 역함수' — 사용자 파일의 스캔(BMP) 그림 12개를 그림 규칙대로 다시 그림 (2026-12-04).
python 도구/그림/draw_c2c09.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c09_*.png, 문서 폭은 c2c09_widths.json
값은 문제·해설의 값을 따름. image14('다른 풀이' 표지)는 그림이 아니라 글 '[다른 풀이]'로 바꾼다(2단원 완성본과 같게).
- q01 (image3, 1번 문제) / s01 (image2, 1번 해설): 아래로 볼록한 y=f(x)와 y=x, f(b)=a, f(c)=b, f(d)=c, f(e)=d (해설에만 y축 a~d)
  모양: f(x)=x|x|/6, e=5.5 → d≈5.04, c≈4.24, b≈2.99, a≈1.49
- q02 (image4, 2번 문제): X={−1, 0, 1, 2} —f→ Y={1, 2, 3, 4} —g→ Z={2, 4, 6, 8}
  f: −1→1, 0→1, 1→3, 2→2,  g: 1→4, 2→2, 3→8, 4→6 (해설의 값과 맞음)
- s11 (image5, 11번 해설 두 곳): y=(g∘f)(x)=|2x−1|      - q11 (image6, 11번 문제): y=f(x)=−2x+2, y=g(x)=|x−1| 두 좌표평면
- s12 (image7, 12번 해설 두 곳): y=(f∘f)(x) 꺾은선 0→(1/4, 1)→(1/2, 0)→(3/4, 1)→(1, 0)
- q12 (image8, 12번 문제): y=f(x) 꺾은선 (0, 0)→(1/2, 1)→(1, 0)
- q20 (image9, 20번 문제): f(1)=4, f(2)=1, f(3)=2, f(4)=5, f(5)=3 (모눈 점선)
- s21 (image10, 21번 해설) / q21 (image11, 21번 문제): 위로 볼록한 y=f(x)와 y=x, f(a)=b, f(b)=c, f(c)=d (해설에만 y축 a~d)
  모양: f(x)=2.4√x, a=0.8 → b≈2.15, c≈3.52, d≈4.50
- s22 (image12, 22번 해설): f(x)=x²+2x (x≥−1), 역함수 g(x)=−1+√(x+1), y=x, 교점 O, (−1, −1)
- q24 (image13, 24번 문제): f(1)=1, f(2)=4, f(3)=2, f(4)=3 / g(1)=2, g(2)=3, g(3)=1, g(4)=4 두 좌표평면
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, DASH, STROKE, LN, AX
from draw_c2c01 import O
from draw_c2c03 import axes_at
from draw_c2c08 import graph

H = r"\dfrac{1}{2}"


# ---------------------------------------------------------------- 1번: 아래로 볼록, f(x)<x
f1 = lambda x: x * abs(x) / 6
E1 = 5.5
D1 = f1(E1); C1 = f1(D1); B1 = f1(C1); A1 = f1(B1)
f1inv = lambda y: math.sqrt(6 * y)


def stair1(ylabels, big=False):
    """big: 문제 그림(글씨 1.6배, 2026-12-04) — 커진 y=x가 들어가게 오른쪽 여백을 넓히고, 붙은 d·e를 양옆으로 벌림"""
    lo = -1.15 if big else -0.9               # 문제 그림: 왼쪽·아래 축을 조금 더 길게(2026-12-04 사용자 요청)
    F = Frame((lo, 7.3), (lo, 6.9), 62, 62, (14, 12, 105 if big else 50, 12)); F.axes()
    for v in (A1, B1, C1, D1, E1):
        F.dashed((v, 0), (v, v))
    for v in (A1, B1, C1, D1):
        F.dashed((0, v), (f1inv(v), v))
    F.seg((-0.8, -0.8), (6.5, 6.5), LN)
    graph(F, f1, -0.9, 6.3)
    O(F, "lt", 5, 5)                          # 3사분면은 y=x·곡선이 지나므로 4사분면에
    for v, t in ((A1, "a"), (B1, "b"), (C1, "c"), (D1, "d")):
        F.lab((v, 0), t, "ct", -5 if big and t == "d" else 0, 5)
        if ylabels:
            F.lab((0, v), t, "rc", -6, 0)
    F.lab((E1, 0), "e", "ct", 5 if big else 0, 5)
    F.lab((6.5, 6.5), "y=x", "lc", 6, 0)
    F.lab((6.3, f1(6.3)), "y=f(x)", "rc", -14, 0)
    return F


def q01(): return stair1(False, True).render()
def s01(): return stair1(True).render()


# ---------------------------------------------------------------- 21번: 위로 볼록, f(x)>x
f21 = lambda x: 2.4 * math.sqrt(max(x, 0))
A21 = 0.8; B21 = f21(A21); C21 = f21(B21); D21 = f21(C21)


def stair21(ylabels, big=False):
    """big: 문제 그림(글씨 1.6배, 2026-12-04) — 커진 y=f(x)가 들어가게 오른쪽 여백을 넓히고,
    O가 바로 옆 a와 붙지 않게 비어 있는 2사분면에 둠"""
    lo = -1.15 if big else -0.9               # 문제 그림: 왼쪽·아래 축을 조금 더 길게(2026-12-04 사용자 요청)
    F = Frame((lo, 7.0), (lo, 6.9), 62, 62, (14, 34 if big else 12, 175 if big else 125, 12)); F.axes()
    for v in (A21, B21, C21, D21):
        F.dashed((v, 0), (v, f21(v)))
        F.dashed((0, v), (v, v))
    F.seg((-0.8, -0.8), (6.4, 6.4), LN)
    graph(F, f21, 0, 6.9)
    if big:
        O(F, "rb", -5, -5)
    else:
        O(F, "lt", 5, 5)
    for v, t in ((A21, "a"), (B21, "b"), (C21, "c"), (D21, "d")):
        F.lab((v, 0), t, "ct", 0, 5)
        if ylabels:
            F.lab((0, v), t, "rc", -6, 0)
    F.lab((6.4, 6.4), "y=x", "rb", -6, -4)
    F.lab((6.9, f21(6.9)), "y=f(x)", "lc", 8, 4)
    return F


def q21(): return stair21(False, True).render()
def s21(): return stair21(True).render()


# ---------------------------------------------------------------- 2번: 두 대응 그림
def q02():
    """집합 이름 X, Y, Z는 원본처럼 타원 꼭대기에 걸쳐 쓴다(그 자리의 타원 선을 끊음).
    2026-12-04 사용자 요청: 이름을 더 내려 타원에 더 걸치게, 끊은 틈을 넓게, 원 안 원소 간격을 이름 아래에 고르게."""
    s = 46
    F = Frame((-0.9, 8.9), (-0.95, 4.3), s, s, (12, 12, 12, 12))
    F.svg.append("<defs>%s</defs>" % M.MAP_ARROW)
    sets = ((0, ["-1", "0", "1", "2"]), (4, ["1", "2", "3", "4"]), (8, ["2", "4", "6", "8"]))
    cy, rx, ry = 1.5, 0.78, 2.3
    ny = cy + ry - 0.3                        # 이름 가운데 높이(타원 꼭대기보다 조금 아래)
    ys = [2.75, 1.85, 0.95, 0.05]             # 원소 높이(이름 아래에서 고르게)
    CUT = 20                                  # 이름 둘레에서 끊는 반지름(px)
    for cx, items in sets:
        n = 720
        LX, LY = F.P(cx, ny)
        keep, segs = [], []
        for k in range(n + 1):
            p = (cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n))
            X, Y = F.P(*p)
            if math.hypot(X - LX, Y - LY) < CUT:
                if keep:
                    segs.append(keep); keep = []
            else:
                keep.append(p)
        if keep:
            segs.append(keep)
        if len(segs) > 1:
            segs[0] = segs[-1] + segs[0]; segs.pop()
        for sg in segs:
            M._path(F, sg, 2.0)
        for e, y in zip(items, ys):
            F.lab((cx, y), e, "cc")
    yof = lambda items, e: ys[items.index(e)]
    X_, Y_, Z_ = sets[0][1], sets[1][1], sets[2][1]

    def arrow(p, q):
        (x0, y0), (x1, y1) = F.P(*p), F.P(*q)
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.5" marker-end="url(#am)"/>' % (x0, y0, x1, y1))
    for a, b in (("-1", "1"), ("0", "1"), ("1", "3"), ("2", "2")):
        arrow((0.5, yof(X_, a)), (3.65, yof(Y_, b)))         # −1 글자와 떨어지게 0.5에서 시작
    for a, b in (("1", "4"), ("2", "2"), ("3", "8"), ("4", "6")):
        arrow((4.35, yof(Y_, a)), (7.65, yof(Z_, b)))
    for cx, nm in ((0, "X"), (4, "Y"), (8, "Z")):
        F.labels.append(F.P(cx, ny) + (nm, 23, "cc", "cut"))
    yt = ny + 0.25
    arrow((0.8, yt), (3.2, yt)); arrow((4.8, yt), (7.2, yt))
    F.lab((2, yt), "f", "cb", 0, -6); F.lab((6, yt), "g", "cb", 0, -6)
    return F.render()


# ---------------------------------------------------------------- 11번
def s11():
    F = Frame((-0.55, 1.75), (-0.5, 1.85), 170, 170, (14, 12, 14, 12)); F.axes()
    F.dashed((0, 1), (1, 1)); F.dashed((1, 1), (1, 0))
    graph(F, lambda x: abs(2 * x - 1), -0.25, 1.25)
    O(F); F.lab((0, 1), "1", "rc", -6, 0)
    F.lab((0.5, 0), H, "ct", 0, 6); F.lab((1, 0), "1", "ct", 0, 6)
    F.lab((1.25, 1.5), r"y=(g \circ f)(x)", "rc", -12, -4)
    return F.render()


def q11():
    xr, yr = (-0.8, 2.2), (-0.9, 2.9)
    d = 3.9                                   # 오른쪽 좌표평면의 원점 x
    F = Frame((xr[0], d + 3.1), yr, 80, 80, (14, 12, 14, 12))
    axes_at(F, 0, xr, yr); axes_at(F, d, (-0.8, 3.1), yr)
    graph(F, lambda x: -2 * x + 2, -0.2, 1.4)       # 글씨를 키운 뒤(2026-12-04) y 글자와 닿지 않게 왼쪽 끝을 −0.4 → −0.2
    F.pt((0, 0), "O", "rt", -5, 5); F.lab((0, 2), "2", "rc", -6, 0); F.lab((1, 0), "1", "rt", -4, 5)
    F.lab((0.75, 0.5), "y=f(x)", "lc", 10, 0)
    graph(F, lambda x: abs(x - d - 1), d - 0.6, d + 2.6)
    F.dashed((d, 1), (d + 2, 1)); F.dashed((d + 2, 1), (d + 2, 0))
    F.pt((d, 0), "O", "rt", -5, 5); F.lab((d, 1), "1", "rc", -6, 0)
    F.lab((d + 1, 0), "1", "ct", 0, 6); F.lab((d + 2, 0), "2", "ct", 0, 6)
    F.lab((d + 2.6, 1.6), "y=g(x)", "rb", -4, -6)
    return F.render()


# ---------------------------------------------------------------- 12번
def tri_frame():
    F = Frame((-0.3, 1.35), (-0.4, 1.45), 240, 200, (14, 12, 14, 12)); F.axes()
    return F


def s12():
    F = tri_frame()
    F.dashed((0, 1), (0.75, 1)); F.dashed((0.25, 1), (0.25, 0)); F.dashed((0.75, 1), (0.75, 0))
    F.polyline([(0, 0), (0.25, 1), (0.5, 0), (0.75, 1), (1, 0)])
    O(F); F.lab((0, 1), "1", "rc", -6, 0)
    for x, t in ((0.25, r"\dfrac{1}{4}"), (0.5, H), (0.75, r"\dfrac{3}{4}"), (1, "1")):
        F.lab((x, 0), t, "ct", 0, 6)
    F.lab((0.5, 1.22), r"y=(f \circ f)(x)", "cc")
    return F.render()


def q12():
    F = tri_frame()
    F.dashed((0, 1), (0.5, 1)); F.dashed((0.5, 1), (0.5, 0))
    F.polyline([(0, 0), (0.5, 1), (1, 0)])
    O(F); F.lab((0, 1), "1", "rc", -6, 0)
    F.lab((0.5, 0), H, "ct", 0, 6); F.lab((1, 0), "1", "ct", 0, 6)
    F.lab((0.5, 1), "y=f(x)", "lb", 10, -6)
    return F.render()


# ---------------------------------------------------------------- 20번·24번: 점 그래프와 모눈
DOT = 8.4          # 점 그래프의 점 반지름(px). 2026-12-04 사용자 요청으로 4.2 → 8.4(2배)


def gridpts(F, n, pts, ox=0.0, r=None):
    for k in range(1, n + 1):
        F.dashed((ox + k, 0), (ox + k, n)); F.dashed((ox, k), (ox + n, k))
        F.lab((ox + k, 0), str(k), "ct", 0, 6); F.lab((ox, k), str(k), "rc", -6, 0)
    for x, y in pts:
        dot(F, (ox + x, y), r or DOT)


def q20(r=None):
    F = Frame((-0.95, 5.9), (-0.95, 5.9), 70, 70, (14, 12, 14, 12)); F.axes()   # 왼쪽·아래 축 −0.7 → −0.95(2026-12-04 사용자 요청)
    gridpts(F, 5, [(1, 4), (2, 1), (3, 2), (4, 5), (5, 3)], r=r)
    O(F)
    return F.render()


def q24():
    d = 6.3                                   # 왼쪽·아래 축을 −0.7 → −0.95로 늘리며(2026-12-04 사용자 요청) 두 평면 간격도 6.0 → 6.3
    xr, yr = (-0.95, 5.0), (-0.95, 5.3)
    F = Frame((xr[0], d + xr[1]), yr, 70, 70, (14, 12, 14, 12))
    axes_at(F, 0, xr, yr); axes_at(F, d, xr, yr)
    gridpts(F, 4, [(1, 1), (2, 4), (3, 2), (4, 3)])
    gridpts(F, 4, [(1, 2), (2, 3), (3, 1), (4, 4)], d)
    F.pt((0, 0), "O", "rt", -5, 5); F.pt((d, 0), "O", "rt", -5, 5)
    F.lab((2.5, 4.55), "y=f(x)", "cb"); F.lab((d + 2.5, 4.55), "y=g(x)", "cb")
    return F.render()


# ---------------------------------------------------------------- 22번
def s22():
    F = Frame((-1.7, 3.4), (-1.6, 3.4), 100, 100, (14, 12, 14, 12)); F.axes()
    F.dashed((-1, 0), (-1, -1)); F.dashed((-1, -1), (0, -1))
    F.seg((-1.5, -1.5), (2.7, 2.7), LN)
    graph(F, lambda x: x * x + 2 * x, -1, 1.05)
    graph(F, lambda x: -1 + math.sqrt(x + 1), -1, 3.2, n=800)
    F.pt((0, 0), "O", "lt", 6, 5)
    F.lab((-1, 0), "-1", "cb", 0, -6); F.lab((0, -1), "-1", "lc", 6, 0)
    F.lab((1.05, 3.2), "y=f(x)", "lc", 8, 0)
    F.lab((2.7, 2.7), "y=x", "rb", -6, -2)
    F.lab((3.2, -1 + math.sqrt(4.2)), "y=g(x)", "rt", 0, 10)
    return F.render()


# 문제 그림(2번 제외)은 글씨 1.6배·선 1.4배(2026-12-04 사용자 요청, 8단원 문제 그림과 같은 bold()). 해설 그림(s*)은 그대로.
from draw_c2c08 import bold
FIGS = {"c2c09_s01.png": (s01, None, "image2"), "c2c09_q01.png": (bold(q01), None, "image3"),
        "c2c09_q02.png": (q02, None, "image4"), "c2c09_s11.png": (s11, None, "image5"),
        "c2c09_q11.png": (bold(q11), 16000, "image6"), "c2c09_s12.png": (s12, None, "image7"),
        "c2c09_q12.png": (bold(q12), None, "image8"), "c2c09_q20.png": (bold(q20), None, "image9"),
        "c2c09_s21.png": (s21, None, "image10"), "c2c09_q21.png": (bold(q21), None, "image11"),
        "c2c09_s22.png": (s22, None, "image12"),
        "c2c09_q24.png": (bold(q24), 16000, "image13")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c09_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w, img = FIGS[name]
        W[name] = {"image": img, "doc": M.fit_shoot(name, fn, w, HERE)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
