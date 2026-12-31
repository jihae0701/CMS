# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 추가 문항(2026-12-31, 목록 NB) 문제 그림. draw_mi2m.py가 불러 쓴다.
값(문자로만 주어진 것은 보기 좋은 값으로, 답이 드러나지 않게):
- NB_554  t=0.7   - NB_718  k=16 (답 20으로 그리지 않음)   - NB_1442  PQ=2.6 (답 3으로 그리지 않음)
"""
import math
from mathfig import Frame, SKY, PINK, STROKE, LN, DASH, dot
from extras import graph
from draw_alg7 import lines, frame, ang, dims, lerp

S3 = math.sqrt(3)


def _box(F, x, y, s, wd=LN):
    lines(F, (x, y), (x + s, y), (x + s, y + s), (x, y + s), (x, y), wd=wd)


def NB_185():                       # 정사각형 9등분, 네 변 가운데 칸만 남기기(1·2단계)
    F = frame([(0, 0), (6.9, 3)], L=560, m=(16, 16, 60, 76))
    keep = [(1, 0), (0, 1), (2, 1), (1, 2)]
    for k, x0 in enumerate((0, 3.9)):
        for i, j in keep:
            if k == 0:
                F.poly([(x0 + i, j), (x0 + i + 1, j), (x0 + i + 1, j + 1), (x0 + i, j + 1)], PINK)
            else:
                for a, b in keep:
                    x, y, t = x0 + i + a / 3, j + b / 3, 1 / 3
                    F.poly([(x, y), (x + t, y), (x + t, y + t), (x, y + t)], PINK)
                for u in (1 / 3, 2 / 3):
                    F.seg((x0 + i + u, j), (x0 + i + u, j + 1), 1.4)
                    F.seg((x0 + i, j + u), (x0 + i + 1, j + u), 1.4)
        for u in (1, 2):
            F.seg((x0 + u, 0), (x0 + u, 3)); F.seg((x0, u), (x0 + 3, u))
        _box(F, x0, 0, 3, STROKE)
        F.lab((x0 + 1.5, 0), r"\text{[%d단계]}" % (k + 1), "ct", 0, 12)
    for i in range(3):
        dot(F, (7.15 + 0.16 * i, 1.5), 2.0)
    return F.render()


def NB_366():                       # 정삼각형을 이어 만든 점 A_n, B_n
    A = [(10.0, 0.0), (5.0, 5 * S3)]
    d, L = [(1.0, 0.0), (-0.5, S3 / 2)], 10.0
    for k in range(2, 7):
        L *= 2 / 3
        u = d[k % 2]
        A.append((A[-1][0] + u[0] * L, A[-1][1] + u[1] * L))
    B = [None] + [lerp(A[k - 1], A[k], 1 / 3) for k in range(1, 6)]
    F = Frame((-1.4, 15.6), (-1.6, 16.4), 34, 34, (20, 20, 20, 20)); F.axes()
    lines(F, (0, 0), A[0], A[1], (0, 0))
    for k in range(1, 5):
        lines(F, A[k], A[k + 1], B[k])
    for i in range(3):
        dot(F, (A[5][0] + 0.75 + 0.42 * i, A[5][1] + 0.25 + 0.42 * i), 2.0)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.pt(A[0], "A_{0}", "lb", 8, -6); F.lab(A[0], "10", "ct", 0, 8)
    F.pt(A[1], "A_{1}", "rc", -8, -6); F.pt(A[2], "A_{2}", "lc", 8, 4)
    F.pt(A[3], "A_{3}", "rc", -8, -4); F.pt(A[4], "A_{4}", "lc", 8, 4)
    F.pt(B[1], "B_{1}", "rt", -8, 0); F.pt(B[2], "B_{2}", "ct", 0, 8); F.pt(B[3], "B_{3}", "rc", -9, 3)
    return F.render()


def NB_373():                       # 정사각형 ABCD, 2:1 내분점과 중점 반복
    C, B, A, D = (0, 0), (0, 3), (3, 3), (3, 0)
    F = frame([A, B, C, D], L=400, m=(62, 46, 62, 112))
    _box(F, 0, 0, 3, STROKE)
    s = 3.0
    for k in (1, 2, 3):
        P, Q = (s / 3, s), (s, s / 3)
        F.seg(P, Q)
        n = s * 2 / 3
        F.pt(P, "P_{%d}" % k, "cb", 0, -8)
        F.pt(Q, "Q_{%d}" % k, "lc", 8, 2)
        if k < 3:
            lines(F, (0, n), (n, n), (n, 0))
            F.pt((n, n), "A_{%d}" % k, "lb", 6, -4)
            F.pt((0, n), "B_{%d}" % k, "rc", -10, 0)
            F.pt((n, 0), "D_{%d}" % k, "ct", 0, 8)
        s = n
    for i in range(3):
        dot(F, (0.42 + 0.12 * i, 0.55), 2.0)
    F.pt(B, "B", "rb", -8, 2); F.pt(A, "A", "lb", 8, 2); F.pt(C, "C", "rt", -8, -2); F.pt(D, "D", "lt", 8, -2)
    dims(F, C, D, "3", A, 0.2, extra=50)
    return F.render()


def NB_382():                       # 정사각형 안 정삼각형, 정삼각형에 내접하는 정사각형 반복
    F = frame([(0, 0), (4, 4)], L=400, m=(62, 40, 62, 122))
    _box(F, 0, 0, 4, STROKE)
    x0, s, r = 0.0, 4.0, 2 * S3 - 3
    for k in (1, 2):
        T = (2, s * S3 / 2)
        lines(F, (x0, 0), T, (x0 + s, 0))
        F.pt(T, "P_{%d}" % k, "cb", 0, -6) if k == 1 else F.pt(T, "P_{2}", "lc", 8, -4)
        n = s * r
        x1 = 2 - n / 2
        lines(F, (x1, 0), (x1, n), (x1 + n, n), (x1 + n, 0))
        if k == 1:
            F.pt((x1, n), "A_{2}", "rb", -6, -2); F.pt((x1 + n, n), "D_{2}", "lb", 6, -2)
            F.pt((x1, 0), "B_{2}", "ct", 0, 8); F.pt((x1 + n, 0), "C_{2}", "ct", 0, 8)
        x0, s = x1, n
    for i in range(3):
        dot(F, (2, 0.22 + 0.2 * i), 2.0)
    F.pt((0, 4), "A_{1}", "rc", -8, 0); F.pt((4, 4), "D_{1}", "lc", 8, 0)
    F.pt((0, 0), "B_{1}", "rc", -8, 0); F.pt((4, 0), "C_{1}", "lc", 8, 0)
    dims(F, (0, 0), (4, 0), "4", (2, 4), 0.2, extra=62)
    return F.render()


def NB_554():                       # y=3^{x-t}, y=(1/3)^{x-t}
    t = 0.7
    f, g = (lambda x: 3 ** (x - t)), (lambda x: 3 ** (t - x))
    F = Frame((-1.25, 2.35), (-0.55, 3.75), 112, 84, (170, 30, 90, 20)); F.axes()
    e = math.log(3.4, 3)
    graph(F, f, -1.2, t + e); graph(F, g, t - e, 2.2)
    F.pt((0, 0), "O", "rt", -6, 6)
    F.pt((0, f(0)), "A", "rb", -8, -2); F.pt((0, g(0)), "B", "rt", -10, 2); F.pt((t, 1), "C", "cb", 0, -14)
    F.lab((t + e, 3.4), r"y=3^{x-t}", "cb", 0, -8)
    F.lab((t - e, 3.4), r"y=\left(\dfrac{1}{3}\right)^{x-t}", "rc", -10, 0)
    return F.render()


def NB_718():                       # A(10,0), B(40,0), P(0,k)
    k = 16
    A, B, P = (10, 0), (40, 0), (0, k)
    F = Frame((-6, 47), (-5, 25), 10.5, 10.5, (20, 20, 20, 20)); F.axes()
    lines(F, A, P, B)
    ang(F, P, A, B, r"\theta", r=40, far=30)
    F.pt((0, 0), "O", "rt", -6, 6); F.pt(P, "P", "rc", -10, 0)
    F.pt(A, "A", "ct", 0, 8); F.pt(B, "B", "ct", 0, 8)
    return F.render()


def NB_1442():                      # 직사각형 종이 접기
    x = 2.6
    ap = math.sqrt(8 * x - 16)
    A, B, C, D = (0, 4), (0, 0), (10, 0), (10, 4)
    Q, P, R = (0, x), (ap, 4), (4 * x / ap, 0)
    F = frame([A, B, C, D], L=460, m=(90, 122, 50, 50))
    F.poly([Q, P, R], "#b9dcf5")
    F.poly([A, Q, R, C, D], SKY)
    lines(F, Q, A, D, C, R, Q, P, R, wd=STROKE)
    F.dashed(Q, B); F.dashed(B, R)
    F.pt(A, "A", "rb", -6, 0); F.pt(D, "D", "lb", 8, 4); F.pt(B, "B", "rt", -6, 0); F.pt(C, "C", "lt", 8, -4)
    F.pt(P, "P", "cb", 0, -8); F.pt(Q, "Q", "rc", -8, 0); F.pt(R, "R", "ct", 0, 8)
    dims(F, A, D, "10", B, 0.2, extra=62); dims(F, A, B, "4", D, 0.2, extra=34)
    return F.render()


PROB_NB = {"mi2p_NB_%d.png" % n: globals()["NB_%d" % n] for n in (185, 366, 373, 382, 554, 718, 1442)}
