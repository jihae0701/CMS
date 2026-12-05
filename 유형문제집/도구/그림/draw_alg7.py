# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 7단원 '삼각함수의 활용' 그림 (2026-12-05).
올림포스 고난도 대수 04의 스캔 그림, 유형ON 07단원 PART B·C, 수능완성 02강, STEP3 내신 변형·모의고사 그림을
그림 규칙(그림규칙/math-figure-rules)대로 다시 그림.
python 도구/그림/draw_alg7.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/alg7_*.png, 문서 폭은 alg7_widths.json
- 값은 문제·해설의 값을 따름(길이·각이 주어진 도형은 그 값으로). 답에 해당하는 점(고난도 30번 P 등)은 답과 다른 자리에.
- 문제 그림은 글씨 1.6배·선 1.4배(extras.bold, 그림 규칙 8), 해설 그림(…s)은 기본 크기.
- 원은 도형 테두리 굵기(3.2), 선분은 2.0, 길이는 휜 점선 호(dim_arc), 각은 호(angle_arc)와 글자.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, right_mark, DASH
from extras import bold
from draw2_1 import angle_arc, tick

PI = math.pi
D2R = PI / 180
PINK, GREEN, SKY, PURPLE, YEL = "#ffd9e6", "#dcf3d2", "#d6ecfb", "#e8defa", "#fff3bf"


# ---------------------------------------------------------------- 기하 도우미
def add(p, q, k=1):
    return (p[0] + k * q[0], p[1] + k * q[1])


def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def polar(c, r, deg):
    return (c[0] + r * math.cos(deg * D2R), c[1] + r * math.sin(deg * D2R))


def apex(B, C, c, b, up=1):
    """BC 위(up=1: 진행 방향 왼쪽)에 AB=c, AC=b인 점 A"""
    a = dist(B, C)
    x = (c * c - b * b + a * a) / (2 * a)
    h = math.sqrt(max(0.0, c * c - x * x))
    ux, uy = (C[0] - B[0]) / a, (C[1] - B[1]) / a
    return (B[0] + ux * x - uy * h * up, B[1] + uy * x + ux * h * up)


def circum(A, B, C):
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy), dist((ux, uy), A)


def foot(P, A, B):
    """점 P에서 직선 AB에 내린 수선의 발"""
    dx, dy = B[0] - A[0], B[1] - A[1]
    t = ((P[0] - A[0]) * dx + (P[1] - A[1]) * dy) / (dx * dx + dy * dy)
    return (A[0] + t * dx, A[1] + t * dy)


def solve(f, lo, hi, n=200):
    """f(x)=0의 근(부호 바뀜)을 [lo, hi]에서 하나"""
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        if f(a) * f(b) <= 0:
            for _ in range(80):
                m = (a + b) / 2
                if f(a) * f(m) <= 0:
                    b = m
                else:
                    a = m
            return (a + b) / 2
    raise ValueError("no root")


def ang_at(v, p, q):
    a = math.atan2(p[1] - v[1], p[0] - v[0]); b = math.atan2(q[1] - v[1], q[0] - v[0])
    d = abs(a - b) % (2 * PI)
    return min(d, 2 * PI - d)


# ---------------------------------------------------------------- 그리기 도우미
def dim_ratio(n_px, k):
    """길이 호의 휘는 정도(선분 길이에 대한 비). k>0: 기본(mathfig.dim_bulge)의 k/0.2배.
    k<0: 원의 현(ck) — 호가 원과 겹치지 않을 만큼만(꼭대기·양 끝 기울기 모두 원 바깥) + 10px"""
    if k < 0:
        th = -k
        sag = math.tan(th / 4) / 2                   # 원호가 현에서 떨어진 정도(비)
        tang = math.tan(th / 2) / 4 if th < 2.6 else 9.0   # 양 끝에서도 원 바깥이려면
        return min(max(sag + 14 / n_px, tang + 6 / n_px), sag + 0.15)    # 지름에 가까운 현은 끝이 조금 겹쳐도 멀리 돌지 않게
    return M.dim_bulge(n_px) * (k / 0.2) / n_px


def dim_apex(p, q, c, k, s0):
    if isinstance(k, tuple):                         # 원을 따라 도는 호: 해당 원호 가운데에서 지름 방향으로 바깥
        O, R = k[1], k[2]
        a1, a2 = math.atan2(p[1] - O[1], p[0] - O[0]), math.atan2(q[1] - O[1], q[0] - O[0])
        d = (a2 - a1) % (2 * math.pi)
        nx, ny = -(q[1] - p[1]), q[0] - p[0]
        am = a1 + d / 2
        m = (O[0] + R * math.cos(am), O[1] + R * math.sin(am))
        if (nx * (m[0] - p[0]) + ny * (m[1] - p[1])) * (nx * (c[0] - p[0]) + ny * (c[1] - p[1])) > 0:
            am += math.pi
        return (O[0] + (R + 48 / s0) * math.cos(am), O[1] + (R + 48 / s0) * math.sin(am))
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n, dx / n
    if nx * (mx - c[0]) + ny * (my - c[1]) < 0:
        nx, ny = -nx, -ny
    r = dim_ratio(n * s0, k) + 0.06
    return (mx + nx * r * n, my + ny * r * n)


def frame(pts, L=470, m=(52, 52, 52, 56), pad=0.0, dl=()):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    s0 = L / max(max(xs) - min(xs), max(ys) - min(ys))          # 호 크기를 px로 어림하기 위한 배율
    pts = list(pts) + [dim_apex(d[0], d[1], d[3], d[4] if len(d) > 4 else 0.2, s0) for d in dl]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    s = L / max(x1 - x0, y1 - y0)
    return Frame((x0, x1), (y0, y1), s, s, m)


def circle(F, c, r, wd=None, extra=""):
    n = 360
    pts = [polar(c, r, 360 * i / n) for i in range(n + 1)]
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in pts), wd or M.STROKE, extra))


def disk(F, c, r, color):
    F.poly([polar(c, r, 360 * i / 120) for i in range(121)], color)


def lines(F, *pts, wd=M.LN):
    for p, q in zip(pts, pts[1:]):
        F.seg(p, q, wd)


def scr_dir(F, c, p):
    (x0, y0), (x1, y1) = F.P(*c), F.P(*p)
    d = math.hypot(x1 - x0, y1 - y0) or 1
    return (x1 - x0) / d, (y1 - y0) / d


def name(F, p, n, c, d=5, sub=None):
    """점 p의 이름을 기준점 c의 반대쪽(바깥)에. sub가 있으면 아래 첨자"""
    ux, uy = scr_dir(F, c, p)
    anc = ("l" if ux > 0.38 else "r" if ux < -0.38 else "c") + ("t" if uy > 0.38 else "b" if uy < -0.38 else "c")
    tex = r"\mathrm{%s}" % n if sub is None else r"\mathrm{%s}_{%s}" % (n, sub)
    F.lab(p, tex, anc, ux * d, uy * d)


def names(F, c, *L):
    for p, n in L:
        name(F, p, n, c)


def ck(O, R):
    """원의 현의 길이 표시: 원 바깥에서 원을 따라 도는 점선 호(mathfig.dim_circ)로 그리라는 표시"""
    return ("circ", O, R)


def dall(F, dl):
    for d in dl:
        k = d[4] if len(d) > 4 else 0.2
        if isinstance(k, tuple):
            M.dim_circ(F, k[1], k[2], d[0], d[1], d[2], d[3])
        else:
            dims(F, d[0], d[1], d[2], d[3], k, d[5] if len(d) > 5 else 0)


def dims(F, p, q, lab, c, k=0.2, extra=0):
    """선분 pq의 길이 표시(휜 점선 호)를 점 c의 반대쪽으로. k: 기본 휨의 k/0.2배, 음수면 원의 현(ck)"""
    (x1, y1), (x2, y2), (cx, cy) = F.P(*p), F.P(*q), F.P(*c)
    dx, dy = x2 - x1, y2 - y1
    nx, ny = -dy, dx                                  # side=+1일 때의 휘는 방향
    side = 1 if nx * ((x1 + x2) / 2 - cx) + ny * ((y1 + y2) / 2 - cy) > 0 else -1
    n = math.hypot(dx, dy)
    if k < 0:                                        # 원의 현: 원호의 처짐(clear) 바깥으로 글자까지
        th = -k
        M.dim_arc(F, p, q, lab, side, dim_ratio(n, k) * n + extra, clear=n * math.tan(th / 4) / 2)
    else:
        M.dim_arc(F, p, q, lab, side, dim_ratio(n, k) * n + extra)


def ang(F, v, p, q, tex=None, r=22, n=1, far=18):
    """꼭짓점 v의 각 표시(호), tex가 있으면 이등분 방향 r+far px 자리에 글자"""
    angle_arc(F, v, p, q, r, n)
    if tex:
        a, b = scr_dir(F, v, p), scr_dir(F, v, q)
        bx, by = a[0] + b[0], a[1] + b[1]
        nb = math.hypot(bx, by) or 1
        X, Y = F.P(*v)
        F.labels.append((X + bx / nb * (r + far), Y + by / nb * (r + far), tex, M.FONT, "cc"))


def deg(x):
    return r"%d^{\circ}" % x


# ================================================================ 고난도 04
# 5번 (image1): 원에 내접하는 삼각형 ABC, BC=6, ∠A=60° (원의 반지름 2√3)
def k05():
    O_, R = (0, 0), 2 * math.sqrt(3)
    A, B, C = polar(O_, R, 80), polar(O_, R, 200), polar(O_, R, 320)
    dl = [(B, C, "6", O_, ck(O_, R))]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, A)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"))
    dall(F, dl)
    return F.render()


# 9번 (image2): 원에 내접하는 ABCD, AB=7, BC=CD=3(∠CAB=∠DAC), DA=5
def k09():
    def tot(R):
        return sum(2 * math.asin(min(1, c / (2 * R))) for c in (7, 3, 3, 5)) - 2 * PI
    R = solve(tot, 3.51, 20)
    O_ = (0, 0); a = 92
    A = polar(O_, R, a)
    D = polar(O_, R, a - 2 * math.asin(5 / (2 * R)) / D2R)
    C = polar(O_, R, a - (2 * math.asin(5 / (2 * R)) + 2 * math.asin(3 / (2 * R))) / D2R)
    B = polar(O_, R, a + 2 * math.asin(7 / (2 * R)) / D2R)
    dl = [(A, B, "7", D, ck(O_, R)), (B, C, "3", O_, ck(O_, R)), (D, A, "5", O_, ck(O_, R))]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A); lines(F, A, C)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    return F.render()


# 10번 (image3): 원에 내접하는 ABCD, BC=6, AB=CD=DA (개형: 같은 호 68°)
def k10():
    O_, R = (0, 0), 3 / math.sin(78 * D2R)
    B, A, D, C = polar(O_, R, 192), polar(O_, R, 124), polar(O_, R, 56), polar(O_, R, -12)
    dl = [(B, C, "6", O_, ck(O_, R))]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    return F.render()


# 14번 (image4): AB=6, BC=7, CA=8, ∠A의 이등분선 AD
def k14():
    B, C = (0, 0), (7, 0)
    A = apex(B, C, 6, 8)
    D = lerp(B, C, 6 / 14)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    dl = [(A, B, "6", G), (A, C, "8", G), (B, C, "7", G)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, A, D)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    F.lab(D, r"\mathrm{D}", "lb", 8, -6)            # D는 BC 위(AD 오른쪽): BC 길이 점선과 겹치지 않게
    ang(F, A, B, D, r=22); ang(F, A, D, C, r=22)      # 각 표시 호는 모두 같은 크기(사용자 '각도 원호 크기 다른 거 싫어')
    dall(F, dl)
    return F.render()


# 17번 (image5): AB=6, AC=4, ∠A=2π/3, 이등분선 AD
def k17():
    B, C = (0, 0), (math.sqrt(76), 0)
    A = apex(B, C, 6, 4)
    D = lerp(B, C, 6 / 10)
    dl = [(A, B, "6", D), (A, C, "4", D)]
    F = frame([A, B, C, (D[0], -1.2)], dl=dl)
    lines(F, A, B, C, A); lines(F, A, D)
    names(F, D, (A, "A"))
    name(F, B, "B", C); name(F, C, "C", B); name(F, D, "D", A, 6)
    ang(F, A, B, D, r=22); ang(F, A, D, C, r=22)      # 각 표시 호는 모두 같은 크기(사용자 '각도 원호 크기 다른 거 싫어')
    dall(F, dl)
    return F.render()


# 21번 (image7): 원에 내접하는 ABCD, AB=7, BC=8, ∠B=π/3, CD=DA=√19
def k21():
    B, C = (0, 0), (8, 0)
    A = polar(B, 7, 60)
    O_, R = circum(A, B, C)
    D = polar(O_, R, math.atan2(A[1] - O_[1], A[0] - O_[0]) / D2R - 60)
    dl = [(A, B, "7", O_, ck(O_, R)), (B, C, "8", O_, ck(O_, R))]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    ang(F, B, C, A, r"\dfrac{\pi}{3}", 44, far=34)   # 호를 크게, 글자는 호 바로 바깥(사용자 '각 크기 숫자와 너무 떨어졌어')
    dall(F, dl)
    return F.render()


# 24번 (image9): AB=5, BC=6, CD=2√2, DA=3√2, cos B=1/5 (AC=7)
def k24():
    B, C = (0, 0), (6, 0)
    A = polar(B, 5, math.acos(1 / 5) / D2R)
    D = apex(A, C, 3 * math.sqrt(2), 2 * math.sqrt(2), -1)
    G = ((A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4)
    dl = [(A, B, "5", G), (B, C, "6", G), (A, D, r"3\sqrt{2}", G), (D, C, r"2\sqrt{2}", G)]
    F = frame([A, B, C, D], dl=dl)
    lines(F, A, B, C, D, A)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    F.lab(D, r"\mathrm{D}", "rt", -8, 8)               # 두 길이 호 사이가 아니라 안쪽(왼쪽 아래)에
    dall(F, dl)
    return F.render()


# 25번 (image10): 원에 내접하는 ABCD, ∠ABC=75°, BC=3, 호 AB : 호 BC = 3 : 4 (∠ACB=45°, ∠BAC=60°)
def k25():
    O_, R = (0, 0), 3 / (2 * math.sin(60 * D2R))
    B = polar(O_, R, 228)
    A = polar(O_, R, 228 - 90)
    C = polar(O_, R, 228 + 120)
    D = polar(O_, R, 40)
    dl = [(B, C, "3", O_, ck(O_, R))]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    ang(F, B, A, C, deg(75), 22, far=30)
    dall(F, dl)
    return F.render()


# 27번 (image13 문제 / image12 해설): AB=5, BC=6, cos B=1/5, ∠ADB=∠ABC (AD=5, BD=2)
def _k27(sol):
    B, C = (0, 0), (6, 0)
    A = polar(B, 5, math.acos(1 / 5) / D2R)
    D = (2, 0); H = (1, 0)
    dl = [(A, B, "5", C), (B, C, "6", A, 0.24)] + ([(A, D, "5", B, 0.18)] if sol else [])
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, A, D)
    names(F, (3, 1.5), (A, "A"), (B, "B"), (C, "C"))
    name(F, D, "D", A, 6)
    ang(F, B, C, A, r=22); ang(F, D, B, A, r=22)
    if sol:
        lines(F, A, H); right_mark(F, H, A, D, 0.22)
        name(F, H, "H", A, 6)
    dall(F, dl)
    return F.render()


def k27():
    return _k27(False)


def k27s():
    return _k27(True)


# 29번 (image14): AB=6, AC=9, cos B=-1/3 (BC=5), PQ∥AC (그림은 BP:BA=0.62)
def k29():
    B, C = (0, 0), (5, 0)
    A = polar(B, 6, math.acos(-1 / 3) / D2R)
    t = 0.62
    P, Q = lerp(B, A, t), lerp(B, C, t)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    dl = [(A, B, "6", G), (A, C, "9", G)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, P, Q)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    F.lab(P, r"\mathrm{P}", "lc", 10, -6); name(F, Q, "Q", A, 6)   # P는 AB의 길이 호와 겹치지 않게 오른쪽에
    dall(F, dl)
    return F.render()


# 30번 (image15): AB=3, BC=6, cos B=2/3, AB 위의 점 P(그림은 BP=2.4), 선분 PC
def k30():
    B, C = (0, 0), (6, 0)
    A = polar(B, 3, math.acos(2 / 3) / D2R)
    P = lerp(B, A, 0.8)
    dl = [(A, B, "3", C), (B, C, "6", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, P, C)
    names(F, (3, 0.7), (B, "B"), (C, "C"))
    name(F, A, "A", (A[0], 0)); name(F, P, "P", C, 6)
    dall(F, dl)
    return F.render()


# 31번 해설 (image16): sin A : sin B : sin C = √10 : 3 : 2인 삼각형과 외심 O, 선분 OB, OC
def k31s():
    k = math.sqrt(6)
    a, b, c = math.sqrt(10) * k, 3 * k, 2 * k
    B, C = (0, 0), (a, 0)
    A = apex(B, C, c, b)
    O_, R = circum(A, B, C)
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], m=(34, 32, 34, 30))
    circle(F, O_, R); lines(F, A, B, C, A); lines(F, B, O_, C)
    dot(F, O_); F.pt(O_, "O", "cb", 0, -8)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"))
    return F.render()


# 32번 (image17): 원 위의 A, B, C, D, BC=3, cos∠DAB=3/5, cos∠CDB=4/5 (R=5/2)
def k32():
    O_, R = (0, 0), 2.5
    dD = math.acos(0.8) / D2R; dC = 180 - math.acos(0.6) / D2R; dB = 180 - dD - dC
    B = polar(O_, R, 205); C = polar(O_, R, 205 + 2 * dD); D = polar(O_, R, 205 + 2 * dD + 2 * dB)
    A = polar(O_, R, 102)
    dl = [(B, C, "3", O_, ck(O_, R))]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A); lines(F, B, D)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    return F.render()


# 38번 (image25 문제 / image24 해설): AB=3, BC=2, cos B=-1/4, ∠B의 이등분선과 외접원의 교점 D
def _k38(sol):
    B = (0, 0)
    C = polar(B, 2, -62)
    A = polar(B, 3, -62 + math.acos(-0.25) / D2R)
    O_, R = circum(A, B, C)
    bis = math.atan2(A[1] + C[1] * 1.5, A[0] + C[0] * 1.5)
    u = (math.cos(bis), math.sin(bis))
    t = 2 * ((O_[0] - B[0]) * u[0] + (O_[1] - B[1]) * u[1])
    D = (B[0] + u[0] * t, B[1] + u[1] * t)
    dl = [(B, A, "3", O_, ck(O_, R)), (B, C, "2", O_, ck(O_, R))]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C); lines(F, A, C); lines(F, B, D)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    ang(F, B, A, D, r=22); ang(F, B, D, C, r=22)      # 각 표시 호는 모두 같은 크기
    if sol:
        lines(F, A, D, C)
        ang(F, A, C, D, r=22); ang(F, C, D, A, r=22)
    dall(F, dl)
    return F.render()


def k38():
    return _k38(False)


def k38s():
    return _k38(True)


# 39번 (image27 문제 / image26 해설): BD=5, CD=√19, ∠ABD=30°, ∠DBC=60° (BC=3), 직선 AB 위의 점 P
def _k39(sol):
    B, C = (0, 0), (3, 0)
    D = polar(B, 5, 60)
    A = (0, 5.0)
    P = (0, 3.0)
    D2 = (-D[0], D[1])
    if sol:
        P = (0, D2[1] * C[0] / (C[0] - D2[0]))
    dl = [(D, C, r"\sqrt{19}", B, 0.26), (B, D, "5", A, 0.2)]
    F = frame([A, B, C, D] + ([D2] if sol else []), dl=dl)
    lines(F, A, B, C, D, A); lines(F, B, D); lines(F, P, C); lines(F, P, D)
    names(F, (1.4, 2.4), (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    name(F, P, "P", (1, P[1]), 6)
    # 사용자 그림(2026-12-05): 30°·60° 호를 크게, 30°는 호 바로 위, 60°는 길이 점선 바깥(BC 쪽)
    ra = rb = 46 if sol else 62                         # 30°와 60°의 호는 같은 크기(사용자 '각도 원호 크기 다른 거 싫어')
    ang(F, B, D, A, deg(30), ra, far=58 if sol else 78)
    angle_arc(F, B, C, D, rb)
    dd = 100 if sol else 135
    F.lab(B, deg(60), "cc", dd * math.cos(25 * D2R), -dd * math.sin(25 * D2R))
    if sol:
        lines(F, A, D2, B); lines(F, D2, P)
        F.lab(D2, r"\mathrm{D'}", "rb", -4, -4)
    dall(F, dl)
    return F.render()


def k39():
    return _k39(False)


def k39s():
    return _k39(True)


# 43번 해설 (image31): cos A=2/3, BC=2√5, AC=BD, 외접원의 넓이 차 15π/4 (AD<CD)
def k43s():
    cA = 2 / 3; sA = math.sqrt(5) / 3

    def cval(x):
        return (4 / 3 * x + math.sqrt(16 / 9 * x * x - 4 * (x * x - 20))) / 2

    def g(x):
        c = cval(x)
        return x * x + (c - x) ** 2 - 4 / 3 * x * (c - x) - 7 * x * x / 12
    x = solve(g, 0.5, 4.4)
    c = cval(x)
    A, B = (0, 0), (c, 0)
    C = (x * cA, x * sA)
    D = (c - x, 0)
    O_, R = circum(A, B, C)
    dl = [(C, B, r"2\sqrt{5}", D, ck(O_, R))]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, A); lines(F, C, D)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"))
    name(F, D, "D", C, 6)
    dall(F, dl)
    return F.render()


# 45번 (image32): 넓이 25π인 원(R=5), cos A=-3/5 (BC=8), 호 BC 위의 점 P
def k45():
    O_, R = (0, 0), 5
    B = polar(O_, R, 165); C = polar(O_, R, 165 - 2 * (180 - math.acos(-0.6) / D2R))
    A = polar(O_, R, 122); P = polar(O_, R, 278)
    F = frame([(-R, -R), (R, R)])
    circle(F, O_, R); lines(F, A, B, C, A); lines(F, B, P, C)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (P, "P"))
    return F.render()


# 53번 (image42): AB=2, P, Q는 BC의 삼등분점, AP=√19/2, cos∠QAP=4√19/19
def k53():
    def pos(t):
        cb = (4 + t * t - 19 / 4) / (4 * t)
        if abs(cb) > 1:
            return None
        return (2 * cb, 2 * math.sqrt(1 - cb * cb))

    def g(t):
        A = pos(t)
        if A is None:
            return 1.0
        P, Q = (t, 0), (2 * t, 0)
        return math.cos(ang_at(A, P, Q)) - 4 / math.sqrt(19)
    t = solve(g, 0.6, 3.5, 2000)
    A = pos(t); B = (0, 0); P, Q, C = (t, 0), (2 * t, 0), (3 * t, 0)
    dl = [(B, A, "2", C, 0.3)]                   # AP=√19/2는 문제 글에 있음
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, A, P); lines(F, A, Q)
    names(F, (t, 0.6), (A, "A"))
    name(F, B, "B", C); name(F, C, "C", B); name(F, P, "P", A, 6); name(F, Q, "Q", A, 6)
    dall(F, dl)
    return F.render()


# ================================================================ 유형ON 07단원
# 0773: ∠B=30°, ∠C=45°, AB=4√2
def on773():
    B = (0, 0); A = polar(B, 4 * math.sqrt(2), 30); C = (A[0] + A[1], 0)
    dl = [(A, B, r"4\sqrt{2}", C)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A)
    names(F, (A[0], 1), (A, "A"), (B, "B"), (C, "C"))
    ang(F, B, C, A, deg(30), 40, far=80); ang(F, C, A, B, deg(45), 40, far=40)
    dall(F, dl)
    return F.render()


# 0781: 반지름 3인 원에 내접, 호 AB : 호 BC : 호 CA = 3 : 4 : 5
def on781():
    O_, R = (0, 0), 3
    A, B, C = polar(O_, R, 132), polar(O_, R, 222), polar(O_, R, 342)
    F = frame([(-R, -R), (R, R)])
    F.poly([A, B, C], GREEN)
    circle(F, O_, R); lines(F, A, B, C, A)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"))
    return F.render()


# 0788: BC=12, CD=6, ∠B=75°, ∠C=60°, ∠OAD=60° (∠ODA=75°)
def on788():
    B, C = (0, 0), (12, 0)
    dB, dC = (math.cos(75 * D2R), math.sin(75 * D2R)), (math.cos(120 * D2R), math.sin(120 * D2R))
    t = (C[0] * dC[1]) / (dB[0] * dC[1] - dB[1] * dC[0])
    O_ = (t * dB[0], t * dB[1])
    D = add(C, dC, 6)
    OA = dist(O_, D) * math.sin(75 * D2R) / math.sin(60 * D2R)
    A = lerp(O_, B, OA / dist(O_, B))
    G = ((A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4)
    dl = [(B, C, "12", G), (D, C, "6", G, 0.14)]
    F = frame([O_, B, C], dl=dl)
    F.poly([A, B, C, D], YEL)
    lines(F, O_, B, C, O_); lines(F, A, D)
    name(F, O_, "O", G); names(F, G, (B, "B"), (C, "C"))
    name(F, A, "A", D, 6); F.lab(D, r"\mathrm{D}", "lb", 12, -4)   # D는 CD의 길이 호 위쪽에
    ang(F, A, O_, D, deg(60), 22, far=26); ang(F, D, A, O_, deg(75), 22, far=26)
    ang(F, B, C, A, deg(75), 22, far=32); ang(F, C, D, B, deg(60), 22, far=32)
    dall(F, dl)
    return F.render()


# 0780: AB=3, AD=5, A=120°인 평행사변형, 삼각형 BCD의 내접원
def on780():
    B = (0, 0); C = (5, 0); A = polar(B, 3, 60); D = add(A, (5, 0))
    a, b, c = 3.0, 7.0, 5.0
    I = ((a * B[0] + b * C[0] + c * D[0]) / 15, (a * B[1] + b * C[1] + c * D[1]) / 15)
    r = math.sqrt(3) / 2
    G = (4, 1.3)
    dl = [(A, B, "3", G), (A, D, "5", G)]
    F = frame([A, B, C, D], dl=dl)
    disk(F, I, r, SKY); circle(F, I, r)
    lines(F, A, B, C, D, A); lines(F, B, D)
    names(F, G, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    ang(F, A, B, D, deg(120), 22, far=32)
    dall(F, dl)
    return F.render()


# 0792: 한 변의 길이가 2인 정십이각형의 꼭짓점 A1~A5와 외접원의 중심 O
def on792():
    R = 1 / math.sin(PI / 12)
    O_ = (0, 0)
    P = [polar(O_, R, 150 - 30 * k) for k in range(5)]
    F = frame(P + [O_], m=(64, 56, 64, 56))
    F.poly(P, SKY)
    lines(F, *P); lines(F, P[4], P[0]); lines(F, P[0], O_, P[4]); lines(F, P[1], O_)
    for k, p in enumerate(P):
        name(F, p, "A", O_, 5, k + 1)
    F.pt(O_, "O", "ct", 0, 8)
    return F.render()


# 0789: AB=9, ∠B=60°, BD=CD=3
def on789():
    B, D, C = (0, 0), (3, 0), (6, 0)
    A = polar(B, 9, 60)
    dl = [(A, B, "9", C), (B, D, "3", A, 0.28), (D, C, "3", A, 0.28)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, A, D)
    name(F, A, "A", (3, 0)); name(F, B, "B", C); name(F, C, "C", B)
    name(F, D, "D", A, 6)
    ang(F, B, C, A, deg(60), 22, far=30)
    dall(F, dl)
    return F.render()


# 0787: 정사각뿔 O-ABCD, ∠AOB=…=30°, 모서리 2, A에서 OB, OC, OD를 지나 OA의 중점 P까지(펼치면 120°)
def on787():
    h, H = 0.78, 2.3                           # 보기 좋게 그린 개형(옆모서리 위 비율은 실제 펼친 그림의 값)
    P3 = {"A": (-h, -h, 0), "B": (h, -h, 0), "C": (h, h, 0), "D": (-h, h, 0), "O": (0, 0, H)}

    def pr(p):
        return (p[0] + 0.55 * p[1], p[2] + 0.32 * p[1])
    V = {k: pr(v) for k, v in P3.items()}
    # 펼친 그림: O 중심, A(0°, 2), P(120°, 1) — 선분 AP와 각 30°·60°·90° 반직선의 교점까지의 거리
    A2, P2 = (2, 0), polar((0, 0), 1, 120)

    def r_at(phi):
        u = (math.cos(phi * D2R), math.sin(phi * D2R))
        d = (P2[0] - A2[0], P2[1] - A2[1])
        den = u[0] * d[1] - u[1] * d[0]
        s = (A2[0] * d[1] - A2[1] * d[0]) / den
        return s
    E = {k: lerp(V["O"], V[k], r_at(phi) / 2) for k, phi in (("B", 30), ("C", 60), ("D", 90))}
    Pp = lerp(V["O"], V["A"], 0.5)
    F = frame(list(V.values()))
    for a, b in (("O", "A"), ("O", "B"), ("O", "C"), ("A", "B"), ("B", "C")):
        F.seg(V[a], V[b])
    for a, b in (("O", "D"), ("A", "D"), ("D", "C")):
        F.seg(V[a], V[b], M.LN, DASH)
    F.seg(V["A"], E["B"]); F.seg(E["B"], E["C"])
    F.seg(E["C"], E["D"], M.LN, DASH); F.seg(E["D"], Pp, M.LN, DASH)
    dot(F, Pp)
    cen = (0.2, 0.9)
    for k in "ABCDO":
        name(F, V[k], k, cen)
    name(F, Pp, "P", (1, 1.5), 6)
    return F.render()


# 0791: AB=AC, BC=4, ∠A=120°, AB 위를 움직이는 점 P
def on791():
    B, C = (0, 0), (4, 0)
    A = (2, 2 / math.sqrt(3))
    P = lerp(B, A, 0.42)
    dl = [(B, C, "4", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, P, C)
    names(F, (2, 0.4), (A, "A"), (B, "B"), (C, "C"))
    name(F, P, "P", (2, 0), 6)
    ang(F, A, B, C, deg(120), 22, far=20)
    dall(F, dl)
    return F.render()


# 0799: AB=7, BC=8, CA=13 (B=120°), AB 위의 점 D, BC 위의 점 E
def on799():
    B, C = (0, 0), (8, 0)
    A = polar(B, 7, 120)
    D, E = lerp(B, A, 0.62), lerp(B, C, 0.66)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    dl = [(A, B, "7", G), (B, C, "8", G), (A, C, "13", G)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, D, E)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    F.lab(D, r"\mathrm{D}", "cc", 24, -16); name(F, E, "E", A, 6)
    dall(F, dl)
    return F.render()


# 0794: AB=4, AC=5, cos A=1/8, ∠BAC=∠BDA=∠BED
def on794():
    al = math.acos(1 / 8)
    B, C = (0, 0), (6, 0)
    A = apex(B, C, 4, 5)
    D = lerp(A, C, 1 / 5)

    def g(s):
        E = lerp(B, C, s)
        return ang_at(E, B, D) - al
    E = lerp(B, C, solve(g, 0.05, 0.95))
    dl = [(A, B, "4", C), (A, C, "5", B, 0.34)]      # D 이름(오른쪽 아래)과 점선이 겹치지 않게 조금 더 휘게
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, B, D, E)
    names(F, (3, 1), (A, "A"), (B, "B"), (C, "C"))
    F.lab(D, r"\mathrm{D}", "lt", 22, 6); name(F, E, "E", A, 6)
    ang(F, A, B, C, r=22); ang(F, D, B, A, r=22); ang(F, E, B, D, r=22)
    dall(F, dl)
    return F.render()


# 0784: 반지름 2√7인 원에 내접, ∠A=π/3, 호 BC 위의 점 D
def on784():
    O_, R = (0, 0), 2 * math.sqrt(7)
    B, C = polar(O_, R, 210), polar(O_, R, 330)
    A = polar(O_, R, 118)
    D = polar(O_, R, 300)
    F = frame([(-R, -R), (R, R)])
    circle(F, O_, R); lines(F, A, B, C, A); lines(F, B, D, C)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    ang(F, A, B, C, r"\dfrac{\pi}{3}", 44, far=40)   # 호를 크게, 글자는 호 바로 바깥
    return F.render()


# ================================================================ 수능완성 02강
# 18번: 지름 6인 원, BC=5, AB=DE, AB∥DE (ABDE는 직사각형, AD·BE는 지름), cos∠ACB=1/3
def sn18():
    O_, R = (0, 0), 3
    hab = math.asin(4 * math.sqrt(2) / 6) / D2R
    A, B = polar(O_, R, 165), polar(O_, R, 165 - 2 * hab)
    D, E = (-A[0], -A[1]), (-B[0], -B[1])
    hbc = math.asin(5 / 6) / D2R
    C = polar(O_, R, 165 - 2 * hab - 2 * hbc)
    if ang_at(C, A, B) > PI / 2:
        C = polar(O_, R, 165 - 2 * hab + 2 * hbc)
    dl = [(B, C, "5", O_, ck(O_, R))]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, A); lines(F, B, D, E, A); lines(F, A, D); lines(F, B, E)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (E, "E"))
    name(F, D, "D", O_, 11)                              # D는 원 옆에, BC의 길이 호는 그 바깥으로(dim_circ가 띄움)
    dall(F, dl)
    return F.render()


# 21번: AB : AC = 2 : 3, D는 BC를 3 : 2로 내분 (AB=2, AC=3, BC=5√(2/5))
def sn21():
    t = math.sqrt(2 / 5)
    B, C = (0, 0), (5 * t, 0)
    A = apex(B, C, 2, 3)
    D = (3 * t, 0)
    F = frame([A, B, C, (D[0], -0.25)])
    lines(F, A, B, C, A); lines(F, A, D)
    names(F, (D[0], 0.5), (A, "A"), (B, "B"), (C, "C"))
    name(F, D, "D", A, 6)
    return F.render()


# ================================================================ STEP3
# 2025 과천중앙고 기말 21 변형: 원에 내접하는 ABCD, AB=5, AD=3, CD=8, ∠ADC=60° (AC=7, BC=3)
def s_gc21():
    D, C = (0, 0), (8, 0)
    A = polar(D, 3, 60)
    O_, R = circum(A, D, C)
    B = apex(A, C, 5, 3, 1)
    if (B[0] - O_[0]) * 0 + 1 and ((C[0] - A[0]) * (B[1] - A[1]) - (C[1] - A[1]) * (B[0] - A[0])) * \
            ((C[0] - A[0]) * (D[1] - A[1]) - (C[1] - A[1]) * (D[0] - A[0])) > 0:
        B = apex(A, C, 5, 3, -1)                 # B는 직선 AC에 대하여 D의 반대쪽
    dl = [(A, B, "5", O_, ck(O_, R)), (D, A, "3", O_, ck(O_, R)), (D, C, "8", A, 0.2)]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    ang(F, D, C, A, deg(60), 22, far=30)
    dall(F, dl)
    return F.render()


# 모의 2024년 6월 고2 16번: 원에 내접하는 ABCD, AB=4, AD=5, BD=√33 (그림의 BC=2, CD=5)
def s_m2406_16():
    B, D = (0, 0), (math.sqrt(33), 0)
    A = apex(B, D, 4, 5, 1)
    C = apex(B, D, 2, 5, -1)
    O_, R = circum(A, B, D)
    dl = [(A, B, "4", O_, ck(O_, R)), (A, D, "5", O_, ck(O_, R)), (B, D, r"\sqrt{33}", C, 0.2)]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A); lines(F, B, D)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    return F.render()


# 2026 과천여고 기말 8 변형: 밑면의 지름 AB=6, 모선 9인 원뿔, OA를 1:2로 내분하는 점 P, A에서 옆면을 한 바퀴 돌아 P까지
def s_cone():
    r, L = 3.0, 9.0
    Hh = math.sqrt(L * L - r * r)
    k = 0.3                                     # 밑면 타원의 납작한 정도

    def P3(rho, psi, z):
        return (rho * math.cos(psi), z + k * rho * math.sin(psi))
    O_ = (0, Hh); A = (-r, 0); B = (r, 0)
    P = lerp(O_, A, 1 / 3)
    # 펼친 그림: 중심각 2π/3, A(0, 9) → P(2π/3, 3). 선분 위의 점 → 원뿔 위의 점(밑면 각 = 펼친 각 × 3)
    A2, P2 = (L, 0.0), polar((0, 0), 3, 120)
    n = 240
    F = frame([O_, A, B, (0, -k * r), (0, k * r)], m=(52, 60, 52, 52))
    ell_f = [P3(r, PI + PI * i / 120, 0) for i in range(121)]
    ell_b = [P3(r, PI * i / 120, 0) for i in range(121)]
    F.polyline(ell_f); F.polyline(ell_b, DASH)
    lines(F, O_, A); lines(F, O_, B); F.seg(A, B, M.LN, DASH)
    # 실(앞면 실선, 뒷면 점선)을 이어진 조각으로
    pts = []
    for i in range(n + 1):
        q = lerp(A2, P2, i / n)
        dd, phi = math.hypot(*q), math.atan2(q[1], q[0])
        psi = PI + phi * (L / r)
        z = Hh * (1 - dd / L)
        pts.append((P3(r * dd / L, psi, z), math.sin(psi) <= 1e-9))
    runs, cur = [], [pts[0]]
    for p in pts[1:]:
        if p[1] == cur[-1][1]:
            cur.append(p)
        else:
            cur.append(p); runs.append(cur); cur = [p]
    runs.append(cur)
    for rn in runs:
        F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>'
                     % (" ".join("%.1f,%.1f" % F.P(*p[0]) for p in rn), M.LN, "" if rn[0][1] else DASH))
    dot(F, P)
    name(F, O_, "O", (0, 0)); name(F, A, "A", (0, 0)); name(F, B, "B", (0, 0))
    F.pt(P, "P", "rc", -8, 0)
    return F.render()


# 2025 부흥고 기말 13 변형: AB=4, AC=2√10 (BC=6, cos B=1/4), 내부의 점 P, 수선의 발 Q(AB 위), R(BC 위)
def s_bh13():
    B, C = (0, 0), (6, 0)
    A = polar(B, 4, math.acos(0.25) / D2R)
    P = (2.6, 1.3)
    Q, R_ = foot(P, B, A), foot(P, B, C)
    G = (2.8, 1.6)
    dl = [(A, B, "4", G, 0.4), (A, C, r"2\sqrt{10}", G)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, Q, P, R_); lines(F, B, P); lines(F, Q, R_)
    right_mark(F, Q, A, P, 0.24); right_mark(F, R_, C, P, 0.24)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    name(F, Q, "Q", P, 4); name(F, R_, "R", A, 6); F.pt(P, "P", "lc", 8, -4)
    dot(F, P)
    dall(F, dl)
    return F.render()


# 모의 2024년 6월 고2 29번: CD=2√7, cos∠BDA=√7/4 (그림의 BD=12, BC=16, AD=12)
def s_m2406_29():
    D = (0, 0); C = (2 * math.sqrt(7), 0); A = (-10, 0)
    B = polar(D, 12, 180 - math.acos(math.sqrt(7) / 4) / D2R)
    dl = [(D, C, r"2\sqrt{7}", B, 0.6)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, B, D)
    G = (-3, 3)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    F.lab(D, r"\mathrm{D}", "rt", -4, 6)
    dall(F, dl)
    return F.render()


# 2025 군포고 기말 15 변형: R=3√6/2, BC=4√3, 호 BC 위의 점 D, BD=3CD
def s_gp15():
    O_, R = (0, 0), 3 * math.sqrt(6) / 2
    hb = math.asin(4 * math.sqrt(3) / (2 * R)) / D2R
    B, C = polar(O_, R, 270 - hb), polar(O_, R, 270 + hb)
    D = apex(B, C, 6, 2, -1)
    A = polar(O_, R, 112)
    dl = [(B, C, r"4\sqrt{3}", D, 0.24)]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, D, C, A); lines(F, B, C)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    return F.render()


PROB = {"alg7_k05.png": k05, "alg7_k09.png": k09, "alg7_k10.png": k10, "alg7_k14.png": k14, "alg7_k17.png": k17,
        "alg7_k21.png": k21, "alg7_k24.png": k24, "alg7_k25.png": k25, "alg7_k27.png": k27, "alg7_k29.png": k29,
        "alg7_k30.png": k30, "alg7_k32.png": k32, "alg7_k38.png": k38, "alg7_k39.png": k39, "alg7_k45.png": k45,
        "alg7_k53.png": k53,
        "alg7_on773.png": on773, "alg7_on781.png": on781, "alg7_on788.png": on788, "alg7_on780.png": on780,
        "alg7_on792.png": on792, "alg7_on789.png": on789, "alg7_on787.png": on787, "alg7_on791.png": on791,
        "alg7_on799.png": on799, "alg7_on794.png": on794, "alg7_on784.png": on784,
        "alg7_sn18.png": sn18, "alg7_sn21.png": sn21,
        "alg7_gc21v.png": s_gc21, "alg7_m2406_16.png": s_m2406_16, "alg7_cone8v.png": s_cone, "alg7_bh13v.png": s_bh13,
        "alg7_m2406_29.png": s_m2406_29, "alg7_gp15v.png": s_gp15}
SOLS = {"alg7_k27s.png": k27s, "alg7_k31s.png": k31s, "alg7_k38s.png": k38s, "alg7_k39s.png": k39s, "alg7_k43s.png": k43s}
FIGS = dict({k: bold(v) for k, v in PROB.items()}, **SOLS)

if __name__ == "__main__":
    wf = os.path.join(HERE, "alg7_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        fn, w = FIGS[name_] if isinstance(FIGS[name_], tuple) else (FIGS[name_], None)
        W[name_] = M.fit_shoot(name_, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
