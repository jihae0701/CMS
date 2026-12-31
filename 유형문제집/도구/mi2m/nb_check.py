# -*- coding: utf-8 -*-
"""추가 39문항(NB) 답 검산: 해설과 다른 길(수치 계산)로 답을 구해 nb_items.py의 답과 맞춰 본다."""
import math, os, sys
from mpmath import mp, mpf, limit, diff, quad, findroot, nsum, inf, sqrt, log, exp, sin, cos, tan, pi, e, acot, root
mp.dps = 30
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_items import ITEMS
A = {}
def near0(f, h=mpf(10) ** -9): return (f(h) + f(-h)) / 2
def sup(f, a, b, n=20000): return max(f(a + (b - a) * i / n) for i in range(n + 1))
# 1단원
n = 10 ** 9; A[118] = mpf(3 * n * n + 1) / (n * (n + 1)); assert abs(A[118] - 3) < 1e-8
def f167(x): return 1 if abs(x) > 1 else (mpf(-1) / 3 if abs(x) == 1 else -1)
def cnt(m):
    from fractions import Fraction as Q
    y = lambda x: Q(m) * (x + 1) / 6 - Q(1, 3); c = 0
    for x in (-1, 1): c += y(x) == Q(-1, 3)
    if m:
        for v in (1, -1):
            x = (v + Q(1, 3)) * 6 / Q(m) - 1
            c += (abs(x) > 1) if v == 1 else (abs(x) < 1)
    return c
A[167] = sum(cnt(m) == 2 for m in range(-500, 501))
a = lambda n: 4 ** n * 4 * 2 / mpf(3) ** n; b = lambda n: 4 ** n * (2 / mpf(3) ** n) ** 2; A[185] = a(201) / (a(200) + b(200))
# 2단원
def alt(f):                                             # 부분합의 뒤쪽 이웃한 두 값의 차가 0으로 가는가
    return abs(f(10 ** 8)) < 1e-3
A[281] = ", ".join(j for j, f in zip("ㄱㄴㄷㄹ", (lambda n: 1 / mpf(n + 1), lambda n: n + 2, lambda n: sqrt(n + 2) - sqrt(n), lambda n: log(mpf(2 * n) / (2 * n + 1)))) if alt(f))
from mpmath import matrix, lu_solve
v = lu_solve(matrix([[1, 3], [3, -1]]), matrix([3, 4])); A[303] = v[0] - v[1]
def r321(n):
    p, q = mpf(3) ** n - mpf(2) ** n, -mpf(4) ** n; d = sqrt(p * p - 4 * q); return 2 / (-p + d) + 2 / (-p - d)
A[321] = sum(r321(n) for n in range(1, 60))+ 0
A[321] = mpf(round(A[321], 6))
A[322] = sum((0 if n % 2 == 0 else 1) / mpf(2) ** n for n in range(2, 90))
s, c = 5, mpf(0)
for n in range(1, 60): c += s / mpf(3) ** n; s = s * s % 7
A[323] = c
p, q = findroot(lambda p, q: [1 / (1 - p) + 1 / (1 - q) - mpf(25) / 8, 1 / (1 - p * q) - mpf(25) / 34], (0.5, -0.5)); assert abs(p) < 1 and abs(q) < 1
A[331] = 1 / (1 - p * p) + 1 / (1 - q * q)
P0, P1 = mp.mpc(10, 0), mp.mpc(5, 5 * sqrt(3))           # A0, A1 → 점을 차례로 돌려 구함
w = [mp.expjpi(mpf(1) / 3), mp.expjpi(-mpf(1) / 3)]
for k in range(1, 120):
    B = P0 + (P1 - P0) / 3; c1 = [P1 + (B - P1) * z for z in w]     # 정삼각형 A_k B_k A_{k+1}: 원점에서 먼 쪽(그림)
    P0, P1 = P1, max(c1, key=lambda z: z.real + z.imag)
A[366] = P1.real
s, t = mpf(3), mpf(0)
for k in range(200): t += sqrt(2) * s * 2 / 3; s = s - s / 3
A[373] = t
s, t = mpf(4), mpf(0)
for k in range(200): t += s * s; s = findroot(lambda x: (s - x) / 2 * sqrt(3) - x, s / 2)
A[382] = t
# 3단원
def slow(f, xs):                                        # 1/log x 꼴로 천천히 가는 극한: 두 점 외삽
    u, v = xs; return (f(u) * log(u) - f(v) * log(v)) / (log(u) - log(v))
A[475] = slow(lambda x: log(4 / x) / log(6 / x + 1), (mpf(10) ** -4000, mpf(10) ** -8000)); A[475] = mpf(round(A[475], 2))
mp.dps = 60
A[476] = log(mpf(10) ** 1000 * 1) and (log(mpf(10) ** 5000 + 3 * mpf(10) ** 3000) / log(mpf(10) ** 3000 + 2 * mpf(10) ** 2000))
g = lambda x, a, b: (3 + log(x) / log(a)) / (1 + log(x) / log(b)); big = mpf(10) ** (10 ** 9)
r1 = all(g(mpf(x), a, b) > 1 for a, b in ((1.5, 3), (2, 2.1), (1.01, 50)) for x in (1.001, 2, 1e6)); r2 = abs(g(big, mpf(2), mpf(5)) - log(5) / log(2)) < 1e-6
r3 = abs(g(1 / big, mpf(5), mpf(1) / 3) - log(5) / log(mpf(1) / 3)) < 1e-6
A[477] = ", ".join(j for j, r in zip("ㄱㄴㄷ", (r1, r2, r3)) if r)
mp.dps = 40
f = lambda x: (x / (x + 1)) ** x; X = mpf(10) ** 15; T = lambda u, v: abs(u - v) < 1e-9
A[497] = ", ".join(j for j, r in zip("ㄱㄴㄷㄹ", (T(f(X), 1 / e), T(f(X - 1), 1 / (e - 1)), T(f(X + 3), 1 / (e + 3)), T(f(7 * X), 1 / e))) if r)
A[537] = near0(lambda x: 2 / (2 ** x - 1) * log(1 + 3 * x))
aa = mpf(5); h = mpf(10) ** -8; A[548] = aa * ((8 ** (h * h) - 1) / (aa * h * h / 4)) / log(2)
h = mpf(10) ** -10; A[554] = (3 ** h - 3 ** -h) / findroot(lambda x: 3 ** (x - h) - 3 ** (h - x), 0.1 * h)
a_ = findroot(lambda a: log(2 + a) - 3, 18); b_ = diff(lambda x: log(x + a_), 2) - 2; A[568] = a_ - b_
A[586] = diff(lambda x: (-4 + (x - e) / e) * log(x), e)
# 4단원
A[690] = -sqrt(3); k = A[690]; m = min(2 * k * tan(x) - 3 + 1 / cos(x) ** 2 for x in [mpf(i) / 20000 * mpf('1.57') for i in range(20001)]); assert abs(m + 5) < 1e-6
f = lambda n: tan(mp.atan(n) - mp.atan(3)); A[697] = mpf(round(21 * (f(mpf(10) ** 12) - f(2)), 8))
A[718] = findroot(lambda k: diff(lambda k: tan(mp.atan(40 / k) - mp.atan(10 / k)), k), 17)
h = mpf(10) ** -6; A[773] = mpf(round(h * sin(h) * cos(h) / (1 - cos(h)), 6))
h = mpf(10) ** -8; x = pi / 2 + h; A[801] = mpf(round((mpf(1) / 4 * (2 * x - pi) * cos(x)) / (sin(x) - 1), 6))
c = -1 / log(pi); assert abs(diff(lambda x: c * (x - pi) * log(x), pi) - cos(pi)) < 1e-15; A[845] = (-1 - 0) / c
# 5단원
ff = lambda x: x * x - 2 * x + 3; assert abs(diff(lambda x: 1 / ff(x), 0) - mpf(2) / 9) < 1e-15 and ff(0) == 3; A[929] = ff(3)
fp = lambda x: diff(lambda x: (x - 1) * (x + 1) * (x ** 4 + x ** 2 + 1) / x ** 2, x); x0 = findroot(lambda x: 12 * x ** 2 - 6 / x ** 4, 0.9); assert fp(x0) < min(fp(x0 - .01), fp(x0 + .01)); A[945] = fp(x0)
F, G = (lambda x: 3 * x + sin(x - 1)), (lambda x: 1 - (x - 1) + (x - 1) ** 2); A[961] = diff(lambda x: F(1 / G(x)), 1); assert abs(diff(lambda x: F(G(x)), 1) + 4) < 1e-15
G = lambda x: -8 * x + (x - 1) ** 2; H = lambda u: G(1 / (3 * (u + 1) / 2 - 2) ** 2); A[975] = diff(H, 1)
A[998] = nsum(lambda n: 1 / mpf(n * (n + 2)), [1, inf])
f = lambda x: 1 / sqrt(cos(x) + mpf(7) / 4); A[1019] = log(diff(f, pi / 3) / f(pi / 3)) / log(3)
# 6~8단원
t = 3 * pi / 4; X, Y = (lambda t: cos(t) ** 3), (lambda t: sin(t) ** 3); m = diff(Y, t) / diff(X, t); yi = Y(t) - m * X(t); A[1209] = sqrt(yi ** 2 + (yi / m) ** 2)
k = mpf(7); f, g = (lambda x: exp(x) + k * exp(-x)), (lambda x: k * exp(x) + exp(-x)); al, be = findroot(lambda x: diff(f, x), 1), findroot(lambda x: diff(g, x), -1)
A[1254] = ", ".join(j for j, r in zip("ㄱㄴㄷ", (False, abs(f(al) - g(be)) < 1e-15, abs(al + be) < 1e-15)) if r)
hh = lambda x: (lambda t: (t - 1) / (t * t + 3))(2 * x * x * exp(2 - x)); v = [hh(mpf(2) * i / 40000) for i in range(40001)]; A[1438] = mpf(round(max(v) - min(v), 6))
def QR(ap):                                             # P=(ap, 4): 접는 선은 BP의 수직이등분선
    q = (ap * ap + 16) / 8; r = (ap * ap + 16) / (2 * ap); return q, r, sqrt(q * q + r * r)
best = min((QR(mpf(i) / 1000)[2], i) for i in range(900, 4001) if QR(mpf(i) / 1000)[1] <= 10); A[1442] = mpf(round(QR(findroot(lambda p: diff(lambda p: QR(p)[2], p), best[1] / 1000.))[0], 9))
f = lambda x: cos(2 * x) - sqrt(3) / 2; assert abs(f(pi / 12)) < 1e-15 and abs(diff(f, pi / 12) + 1) < 1e-15; A[1644] = -2 * f(pi / 4)
A[1658] = 2 * exp(quad(lambda x: 3 ** x * log(3) / (3 ** x + 1), [0, 2]))
EXP = {118: 3, 167: 6, 185: mpf(4) / 3, 281: "ㄱ, ㄷ, ㄹ", 303: 1, 321: 2, 322: mpf(1) / 6, 323: mpf(9) / 4, 331: mpf(25) / 8, 366: 13, 373: 6 * sqrt(2), 382: 10 + 6 * sqrt(3),
       475: 1, 476: mpf(5) / 3, 477: "ㄱ, ㄴ", 497: "ㄱ, ㄹ", 537: 6 / log(2), 548: 12, 554: 2 * log(3), 568: e ** 3 - e ** -3, 586: -3 / e, 690: -sqrt(3), 697: 10, 718: 20, 773: 2, 801: 1, 845: log(pi),
       929: 6, 945: 4 * sqrt(2), 961: 4, 975: 24, 998: mpf(3) / 4, 1019: -mpf(3) / 2, 1209: 1, 1254: "ㄴ, ㄷ", 1438: mpf(1) / 2, 1442: 3, 1644: sqrt(3), 1658: 10}
assert sorted(EXP) == sorted(ITEMS), set(EXP) ^ set(ITEMS)
bad = [k for k in EXP if (A[k] != EXP[k] if isinstance(EXP[k], str) else abs(A[k] - EXP[k]) > 1e-5)]
print("맞춰 본 문항", len(EXP), "어긋남", [(k, A[k]) for k in bad])
for k in sorted(ITEMS): print(k, "".join(g[1] for g in ITEMS[k]["ans"]), "|", EXP[k] if isinstance(EXP[k], str) else mp.nstr(mpf(EXP[k]), 6))
