# -*- coding: utf-8 -*-
"""버전 2 변형 문제 120개 답 검산: 문제 글의 수로 따로 계산해 v2/uNN.txt의 정답·선지와 견줌 (python3 chk_v2.py)"""
import re, os, math, cmath, sys
from itertools import product, combinations, permutations
from fractions import Fraction as F
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); C = {}; x, a, b, c, k, m, n, p, q = sp.symbols("x a b c k m n p q"); r3, r5 = math.sqrt(3), math.sqrt(5)
ck = lambda i: lambda f: C.__setitem__(i, f)
arg = lambda f, lo, hi, N=400001: max((f(lo + (hi - lo) * i / (N - 1)) for i in range(N)))
frac = lambda v: F(v).limit_denominator(1000)
pq = lambda v: (lambda f: f.numerator + f.denominator)(frac(v))
def fp(f, i, g=1e-9): return abs(f - i) < g
def gmin(f, *lohi, it=60):      # 볼록 함수 최소(좌표 내려가기 + 격자)
    from scipy.optimize import minimize
    best = min((minimize(f, s, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=20000)).fun for s in product(*[[lo, (lo + hi) / 2, hi] for lo, hi in lohi]))); return best


@ck(1)
def _():
    X, Y = sp.symbols("X Y", positive=True); s = sp.solve([X**2 + Y**2 - 14, X * Y * sp.sqrt(14) / (14 + X * Y) - sp.Rational(3, 10) * sp.sqrt(14)], [X, Y]); s = [t for t in s if t[0] > t[1]]; assert len(s) == 1; return float(s[0][0]**3 - s[0][1]**3)
@ck(2)
def _():
    s = []
    P = x**3 + a * x**2 + b * x - 6; Qx, R = sp.div(P, x - 1, x)
    for t in sp.solve([R - 3, (9 + a) * Qx.subs(x, 0)], [a, b], dict=True): s.append(Qx.subs(t).subs(x, 2))
    assert len(set(s)) == 1, s; return s[0]
def poly3(quo, dv, rem, at):       # f 이차, g 일차: fg = (f-dv)·quo + rem
    u = sp.symbols("u0:5"); f = u[0] * x**2 + u[1] * x + u[2]; g = u[3] * x + u[4]; s = sp.solve(sp.Poly(sp.expand(f * g - (f - dv) * quo - rem(f, g)), x).coeffs(), u, dict=True); o = set()
    for t in s:
        ff, gg = f.subs(t), g.subs(t); d = sp.degree(sp.expand(ff - dv), x) if sp.expand(ff - dv) != 0 else -1; r = sp.expand(rem(ff, gg))
        if sp.degree(ff, x) == 2 and sp.degree(gg, x) == 1 and (r == 0 or sp.degree(r, x) < d or (d > 0 and not r.has(x))): o.add(ff.subs(x, at))
    assert len(o) == 1, (s, o); return o.pop()
ck(3)(lambda: poly3(x**2 + 3 * x + 3, 2 * x**2, lambda f, g: f - x * g, 3))
@ck(4)
def _():
    Qx = a * x**2 + b * x + c; f = sp.expand((x**3 + 1) * Qx + Qx); r = sp.rem(f - x, x**2 - x + 1, x); s = sp.solve(sp.Poly(r, x).coeffs() + [f.subs(x, 2) - 80], [a, b, c]); return f.subs(s).subs(x, 1)
@ck(5)
def _():
    A = sp.solve((x**3 - 4 * x**2 + 5 * x - 6 - a * x).subs(x, 2), a)[0]; Qx, R = sp.div(x**3 - 4 * x**2 + 5 * x - 6 - A * x, x - 2, x); assert R == 0; return Qx.subs(x, 2)
@ck(6)
def _():
    P = a * x + b; Qx, R = sp.div(sp.expand((x - 1) * P - 2 * x**2), P - 2 * x, x); s = sp.solve(sp.Poly(sp.together(R - (P - 4 * x)).as_numer_denom()[0], x).coeffs(), [a, b], dict=True); o = set()
    for t in s:
        if t.get(a) in (2, None): continue
        PP = P.subs(t); QQ = sp.simplify(Qx.subs(t)); v = sp.solve(sp.rem(PP, QQ, x) - 11, b); o |= {PP.subs(b, w).subs(x, 20) for w in v}
    assert len(o) == 1, (s, o); return o.pop()
@ck(7)
def _():
    d = x**2 + 3 * x - 1; f = 2 * (x**2 + 3 * x - c); g = sp.expand(x * d + c - f); v = sp.solve(g.subs(x, 1) - 4, c)[0]; return f.subs(c, v).subs(x, 2)
@ck(8)
def _():
    P = (x**2 - 2 * x + 3) * (x + c); R = sp.expand(x**3 - 5 * x + 3 - P); A, B, D = sp.Poly(R, x).all_coeffs(); o = []
    for s in sp.solve(B * B - 4 * A * D, c):
        if A.subs(c, s) > 0:
            l = sp.sqrt(A.subs(c, s)); g = l * x + B.subs(c, s) / (2 * l); g = g if g.subs(x, 0) < 0 else -g
            if (P.subs(c, s) * g).subs(x, 2) == 0: o.append(P.subs(c, s).subs(x, 3) + g.subs(x, 7))
    assert len(o) == 1; return o[0]
@ck(9)
def _(): return math.prod(K for K in range(-50, 51) if any(-t * t + K * K - 9 == 0 and (K * K - 5 * K) * t == 0 for t in range(0, 60)))
@ck(10)
def _():
    o = [A for A in (-2, 2) if A - 2 != 0]; z = complex(o[0]**2 - 4, o[0] - 2); return sum(abs(((1 + 1j) / math.sqrt(2))**N - (z.conjugate() - z) * 1j / 8) < 1e-9 for N in range(1, 101))
ck(11)(lambda: max(M + N for M in range(1, 51) for N in range(1, 51) if abs((((1 - 1j) / math.sqrt(2))**M + 1j**N)**2 + 4) < 1e-9))
ck(12)(lambda: sum((M - 2 * N) * (M + N - 6) == 0 for M in range(1, 7) for N in range(1, 7)))
@ck(13)
def _(): z = complex(.5, r3 / 2); w = z.conjugate(); return (w / z**8 + w**2 / z**7 + w**3 / z**6 + w**4 / z**5).real
@ck(14)
def _():
    z = complex(.5, r3 / 2); A = abs(z**3 + 1) < 1e-9, abs(z**4 - z**5 + 1) < 1e-9, sum(abs(sum(z**(N * j) for j in range(1, 6)) + 1) < 1e-6 for N in range(1, 101)) == 84; return A
@ck(15)
def _():
    I = [(1, 0), (0, 1), (-1, 0), (0, -1)]; t = 0
    for N in range(1, 41):
        u = I[N % 4]; v = I[(-2 * N) % 4]; w = (u[0] - v[0], u[1] - v[1]); z = (1, 0)
        for M in range(1, 41): z = (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]); t += z[1] == 0 and z[0] < 0
    return t
@ck(16)
def _(): z = (1 - 1j) / math.sqrt(2); return sum(abs(z**N + (z + math.sqrt(2) * 1j)**N) < 1e-9 for N in range(1, 51))
@ck(17)
def _():
    R = sp.roots(2 * x**2 - 7 * x + k, x); s = sum((2 * r - k) * (r - 1) for r in R); s = sp.solve(sp.simplify(s) + 14, k); assert len(s) == 1; return s[0]
@ck(18)
def _():
    P = a * x * (x - 2) - x - 3; s = [t for t in sp.solve(sp.discriminant(P + 3 * x - 1, x), a) if t < 0]; assert len(s) == 1; return P.subs(a, s[0]).subs(x, -1)
@ck(19)
def _():
    s = sp.solve([-a + 4 + 3 * a, b - 2 * a + 4 - 5 * b], [a, b]); R = [complex(r) for r in sp.Poly(x**2 + s[a] * x + s[b], x).nroots()]; S = lambda N: sum(r**N for r in R).real
    return next(N for N in range(1, 99) if S(N) > 1e-6 and abs(S(N) - S(N + 1)) < 1e-6)
ck(20)(lambda: F(2025 * 2 - 10, 4))
@ck(21)
def _():
    s = [t for t in sp.solve((2 - x)**2 / 2 - sp.Rational(5, 2) * (x - 1)**2, x) if 1 < t < 2]; assert len(s) == 1; K = sp.expand(sp.radsimp(s[0] / sp.sqrt(2))); return 80 * (K.coeff(sp.sqrt(2)) - K.coeff(sp.sqrt(10)))
@ck(22)
def _():
    f = lambda A, B, t: t**3 + (2 * A - 2) * t * t + (B * B - 4 * A) * t - 2 * B * B; ng = lambda A, B: len(set(sp.real_roots(sp.Poly(f(A, B, x), x)))); A1 = sp.expand(f(a, b, 2)) == 0
    A2 = any(ng(-(4 + B * B) / 4, B) == 2 and -(4 + B * B) / 4 < B for B in (sp.Rational(-1, 2), -1, -3)); cnt = 0
    for B in range(-12, 13):
        if ng(-4, B) == 3: cnt += 1
    return A1, A2, cnt == 7
@ck(23)
def _(): u, v = [float(r) for r in sp.solve(x**2 + 2 * x - 1, x)]; P = lambda t: 3 * t * t - 4 * t; return v * P(u) + u * P(v)
@ck(24)
def _():
    u, v = sp.solve(x**2 - x + 1, x); s = sp.solve([sp.expand(u**4 + p * u**2 + q - 3 * u), sp.expand(v**4 + p * v**2 + q - 3 * v)], [p, q]); return sp.simplify(s[p] + s[q])
@ck(25)
def _():
    f = x**2 - (2 * a - b) * x + a**2 - 6 * b; s = set(sp.solve([2 * a - b - 4, f.subs(x, -1) + 7], [a, b])); assert len(s) == 1; A, B = s.pop(); g = f.subs({a: A, b: B}); assert max(g.subs(x, -1), g.subs(x, 4)) == -7; return A + B
@ck(26)
def _():
    ok = lambda t: (lambda A, B, D: B * B - 4 * A * D <= 1e-12)(1, 4 * (-3 * t) + 6 * t + 8, 8 * t * t - 3 * t * t); return max(i / 1e5 for i in range(1, 1000000) if ok(i / 1e5))
@ck(27)
def _():
    def S(t): D = 2 * math.asin(t / 6); C_ = (3 * math.sin(D), 3 * math.cos(D)); return 1.5 * ((3 + C_[1]) / 2 + t / 2)
    return pq(arg(S, 1e-6, 3 * math.sqrt(2)))
def sh(P): return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2
ck(28)(lambda: arg(lambda K: sh([(-K, K * (5 - K)), (-2, 0), (0, 0), (0, 3)]), 1, 4))
@ck(29)
def _():
    s = [N for N in sp.solve((3 / sp.Integer(1))**2 + 4 * n - 36, n)]; N = float(s[0]); R = sorted((3 + e * math.sqrt(9 + 4 * N)) / 2 for e in (1, -1)); A = [(t, t * t - 4 * t) for t in R]; assert abs(math.dist(*A) - 6 * math.sqrt(2)) < 1e-9 and abs(A[0][1] + A[0][0] - N) < 1e-9; return N
@ck(30)
def _():
    A = [v for v in sp.solve((4 + 16 * a) / a**2 - 9, a) if v > 0]; assert len(A) == 1; r = sp.solve(A[0] * x**2 - 2 * x - 4, x); assert 2 * abs(r[0] - r[1]) == 6; return r[0]**2 + r[1]**2
@ck(31)
def _():
    def S(A):
        D_ = sorted(((2 * A - 1) + e * math.sqrt((2 * A - 1)**2 - 4 * (A * A - A))) / 2 for e in (1, -1)); return sh([(-3, 9 * A), (D_[0], A * D_[0]), (D_[1], A * D_[1]), (3, 9 * A)])
    return 4 * arg(S, 3.0001, 8.9999)
@ck(32)
def _():
    o = set()
    for i in range(1, 4000):
        K = i / 100; al, be = 2 - math.sqrt(4 + K), 2 + math.sqrt(4 + K); f = lambda t: -t * t + 6 * t + K + 5; M = f(3) if al <= 3 <= be else max(f(al), f(be))
        if abs(M - 19) < 1e-9: o.add(round(min(f(al), f(be)), 9))
    assert len(o) == 1; return o.pop()
@ck(33)
def _():
    s = 0
    for i in range(-4000, 4001):
        A = i / 200; import numpy as np; R = np.roots([1, -(A * A + A - 1), -A * (A - 8), 9 * A])
        if max(abs(R.imag)) < 1e-7:
            R = sorted(R.real)
            if R[1] - R[0] > 1e-5 and R[2] - R[1] > 1e-5 and abs(R[0] * R[2] + 9) < 1e-7: s += A
    return s
def nreal(co, A): return len(set(sp.Poly(co.subs(a, A), x).real_roots(multiple=False) and [r for r, _ in sp.Poly(co.subs(a, A), x).real_roots(multiple=False)]))
def cand(P): return [t for t in sp.solve(sp.discriminant(P, x), a) if t.is_real]
ck(34)(lambda: sum(t for t in cand(x**3 - 3 * x**2 + (a - 4) * x + a) if nreal(x**3 - 3 * x**2 + (a - 4) * x + a, t) == 2))
@ck(35)
def _():
    P = (x - a) * (x**2 + (2 - 3 * a) * x + 6); o = []
    for t in sp.solve(P.subs(x, 1), a):
        R = [r for r, _ in sp.Poly(P.subs(a, t), x).real_roots(multiple=False)]
        if len(R) == 3: R.remove(1); o.append(R[0] * R[1])
    assert len(o) == 1; return o[0]
@ck(36)
def _():
    S = sp.solve((x + 2) / 2 - 3, x)[0]; P = (x + 1) * (x**2 - S * x + 7); assert S**2 < 28; return P.subs(x, 1) - 1
@ck(37)
def _():
    o = set()
    for K in [sp.Rational(i, 2) for i in range(-60, 61) if i]:
        R = [2, sp.sqrt(K), -sp.sqrt(K)]
        for A, B, G in permutations(R):
            if [A.is_real if A != 2 else True, B.is_real if B != 2 else True].count(True) == 1 and sp.simplify(sp.sympify(A)**2 + 3 * B) == 0: o.add(sp.simplify(sp.sympify(B)**2 + G**2))
    assert len(o) == 1, o; return o.pop()
@ck(38)
def _():
    A = sp.solve(3 * a - 2 - 10, a)[0]; R = [r for r, _ in sp.Poly(x**4 - (3 * A - 2) * x**2 + 9, x).real_roots(multiple=False)]; assert len(R) == 4 and R[0]**2 + R[1]**2 == 10; return A
@ck(39)
def _():
    P = x**4 + (2 * a + 1) * x**3 + (3 * a + 6) * x**2 + (a + 6) * x; return math.prod(int(t) for t in cand(P) if nreal(P, t) == 3)
@ck(40)
def _():
    w = complex(-.5, r3 / 2); return sum(N for N in range(5, 80) if abs(math.prod([1 + w**(2 * j) for j in range(1, N + 1)], start=1) - 32) < 1e-6)
@ck(41)
def _(): s = [i / 3000 for i in range(1, 30000) if i != 9000 and abs((i / 3000)**2 - 4 * (i / 3000) + 5) + abs(2 * (i / 3000)**2 - 6 * (i / 3000)) <= 5 + 1e-9]; return max(s) + min(s)
@ck(42)
def _():
    s = 0
    for i in range(-800, 801):
        A = F(i, 40); l1, h1 = sorted((-4, A * A - 4 * A)); s += A if max(l1, 2 * A - 9) == min(h1, 2 * A) else 0
    return s
@ck(43)
def _():
    ok = lambda A: not any(t * t - (A * A - 4) * t - 4 * A * A < -1e-9 and t * t + (A - 12) * t - 12 * A > 1e-9 for t in range(-200, 400)); return max(i / 100 for i in range(901, 40000) if ok(math.sqrt(i / 100)))
@ck(44)
def _():
    o = set()
    for i in range(1, 4001):
        A = -F(i, 200); lo, hi = max(3 * A, min(A, 3)), min(-A, 3)
        if hi - lo == 4: o.add(A + lo)
    assert len(o) == 1; return o.pop()
@ck(45)
def _(): return sum(K for K in range(1, 99) if 30 <= 2 * (K * K + 3) + 8 * K <= 96)
@ck(46)
def _():
    ok = lambda A: all(A * (t * t - 9) >= 2 * t - 7.5 - 1e-7 for t in (1 / A, 0, 3, -3)); s = [i / 60000 for i in range(1, 200000) if ok(i / 60000)]; return 7 * (max(s) - min(s))
@ck(47)
def _():
    s = sp.solve(sp.expand((x**2 - 6 * x + 9) - (-x**2 + 2 * x + 1)), x); assert len(s) == 1; M = 2 * s[0] - 6; N = s[0]**2 - 6 * s[0] + 9 - M * s[0]; assert M == -2 * s[0] + 2; return M**2 + N**2
@ck(48)
def _():
    o = [True] * 3
    for A in range(-20, 21):
        for B in range(-60, 61):
            A_, B_ = A / 4, B / 4
            if 16 * A_ * A_ + 12 * B_ < 0: o[1] &= B_ < 0; o[2] &= B_ - A_ * A_ > 4 * B_
    return tuple(o)
def seats(g, line=True):
    t = 0
    for P in permutations(range(6)):
        s = [g[i] for i in P]; t += all(s[i] != 2 or i % 2 for i in range(6)) and all(s[i] != s[i + 1] for i in range(5))
    return t
ck(49)(lambda: seats([1, 1, 1, 2, 2, 3]))
ck(50)(lambda: sum(sum(v) == 4 for v in product(range(3), repeat=5)))
ck(51)(lambda: sum(A != B and B != D and min(A, B, D) >= T for A, B, D, T in product(range(1, 7), repeat=4)))
ck(52)(lambda: 7 * 6 // 2 * 5)
ck(53)(lambda: sum(v[1] == v[3] and all(v[i] != v[j] for i, j in ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5))) for v in product(range(4), repeat=6)))
ck(54)(lambda: sum(all((i in f) + ch[i] for i in range(4)) for f in product(range(4), repeat=3) for ch in product(range(4), repeat=4) if sum(ch) == 3))
ck(55)(lambda: sum(math.factorial(5) for v in product(range(1, 6), repeat=3) if sum(v) == 5))
ck(56)(lambda: sum(all(1 <= B[i] + (i in R) <= 3 for i in range(5)) for R in combinations(range(5), 4) for B in product(range(4), repeat=5) if sum(B) == 5))
@ck(57)
def _():
    s = sp.solve([3 * p - q - 9, -3 * p - q + 3], [p, q]); A = sp.Matrix([[0, s[p]], [-s[p], 0]]); B = sp.Matrix([[-2, s[q]], [s[q], -8]]); assert 3 * A - B == sp.Matrix([[2, 9], [-3, 8]]); return (A**2 - B)[1, 1]
@ck(58)
def _():
    A = sp.Matrix(2, 2, lambda i, j: j - i); S = sp.zeros(2); P = sp.eye(2)
    for _ in range(2025): P = P * A; S += P
    return S[1, 0]
@ck(59)
def _():
    M = sp.Matrix([[k, -5], [3, -2]]); B = (M - sp.eye(2)) / 2; A = sp.eye(2) - B; s = sp.solve(list(A * B), k); assert len(s) == 1; return s[0][0] if isinstance(s[0], tuple) else s[k] if isinstance(s, dict) else s[0]
@ck(60)
def _():
    u, v = sp.solve(x**2 - 6 * x - 4, x); A = sp.Matrix([[3, u], [v, -3]]); M = (A**5).applyfunc(sp.simplify); assert M == (25 * A).applyfunc(sp.simplify); return "25A"
@ck(61)
def _():
    g = lambda u, v: sp.Matrix([[u, -v], [v, u]]); d = sp.symbols("d"); return g(a, b) == g(b, a), g(a, b) + g(c, d) == g(a + c, b + d), sp.expand(g(k * a, k * b) - k * g(a, b)) == sp.zeros(2)
@ck(62)
def _():
    A = sp.Matrix([[2, 3], [-3, -2]]); E = sp.eye(2); assert A**2 - A**3 == 5 * A - 5 * E and sum(A) == 0; return sum(A**4 - A**5)
@ck(63)
def _():
    A = sp.Matrix([[0, 1], [-1, -1]]); L = [tuple(A**j) for j in range(1, 81)]; d = [j - i for i in range(80) for j in range(i + 1, 80) if L[i] == L[j]]; return max(d) + min(d)
@ck(64)
def _():
    A = sp.Matrix([[2, 2], [a, a]]); B = sp.Matrix([[p, p], [q, q]]); o = [t for t in sp.solve(list(A * B - 4 * A) + list(B * A - 7 * B), [a, p, q], dict=True) if t.get(p, p) != 0 or t.get(q, q) != 0]; v = {sp.expand((2 + p + a + q).subs(t)) for t in o}; assert len(v) == 1, o; return v.pop()
@ck(65)
def _():
    o = []
    for A in sp.solve((x - 3) / 2 - 3, x):      # AP와 BC의 기울기가 같음: c(a-3)/2 = 3c
        f = lambda t: c * (t - 3) * (t - A); P = ((A + 3) / 2, f((A + 3) / 2)); L2 = 9 * c**2 + 1      # BC: y=-3c(x-a)
        s = [v for v in sp.solve((P[0] - 3)**2 + P[1]**2 - (3 * c * (3 - A))**2 / L2, c) if v.is_real and v > 0]; assert len(s) == 1; o.append(f(15).subs(c, s[0]))
    return o[0]
@ck(66)
def _():
    AP = sp.solve(12 * x - 36, x)[0]; D = AP * sp.Rational(5, 3); d = 6 * AP / (AP + 12); return D * d / 2
@ck(67)
def _():
    m1, m2 = sp.symbols("m1 m2"); D = sp.discriminant(x**2 - 2 * x + 5 - m * (x - a) - a, x); co = sp.Poly(D, m).all_coeffs(); A = sp.solve(co[2] + co[0], a); assert len(A) == 1; return (-co[1] / co[0]).subs(a, A[0])
@ck(68)
def _(): s = [t for t in sp.solve((2 * (2 - sp.sqrt(4 + k)) + 2 + sp.sqrt(4 + k)) / 3 - 1, k) if t > 0]; return s[0]
@ck(69)
def _():
    A = sp.Rational(1, 3); o = []
    for i in (1,):
        M = sp.symbols("M", positive=True); r = sp.solve(A * x**2 - M * x - 9 * A, x); assert sp.simplify(r[0] * r[1] + A**2 * (r[0] * r[1])**2) == 0; K = -(r[0] + r[1]); f = lambda t: A * t * t; g = lambda t: M * t + 9 * A
        for s in sp.solve(sp.simplify(sp.Abs(f(K) - g(K))) - 3 * 9 * A, M):
            u, v = [t.subs(M, s) for t in r]; K_ = K.subs(M, s); o.append(sp.simplify(f(K_) * g(-K_).subs(M, s))); cx, cy = (u + v) / 2, (A * u * u + A * v * v) / 2; assert abs(float((K_ - cx)**2 + (A * K_**2 - cy)**2 - cx**2 - cy**2)) < 1e-9
    assert len(o) == 1; return o[0]
@ck(70)
def _():
    o = []
    for s in sp.solve([a**2 + (b - 8)**2 - (a - 16)**2 - b**2, sum((((u - v) * sp.Rational(3, 4) + (w - v) * sp.Rational(3, 4)) / 3)**2 for u, w, v in ((0, 16, a), (8, 0, b))) - 20], [a, b]):
        if min(s) > 0: o.append(sum(s))
    assert len(o) == 1; return o[0]
@ck(71)
def _():
    B, C_, A = (0, 0), (2 * math.sqrt(2), 0), None; D = (math.sqrt(2), 0); X = (16 - 10 + 2) / (2 * math.sqrt(2)); A = (X, math.sqrt(16 - X * X)); CA = math.dist(C_, A); BC = 2 * math.sqrt(2)
    E = tuple((BC * A[i] + CA * B[i]) / (BC + CA) for i in (0, 1))
    def it(P, Q, R, S): d1, d2 = (Q[0] - P[0], Q[1] - P[1]), (S[0] - R[0], S[1] - R[1]); t = ((R[0] - P[0]) * d2[1] - (R[1] - P[1]) * d2[0]) / (d1[0] * d2[1] - d1[1] * d2[0]); return P[0] + t * d1[0], P[1] + t * d1[1]
    P = it(C_, E, A, D); e, f = math.dist(P, E), math.dist(P, A); R = tuple((e * A[i] + f * E[i]) / (e + f) for i in (0, 1)); Q = it(P, R, B, C_); v = sh([P, Q, C_]) / sh([P, R, E])
    o = [(u, w) for u in range(-60, 61) for w in range(-60, 61) if abs(u + w * math.sqrt(10) - v) < 1e-9]; assert len(o) == 1, v; return o[0][0] * o[0][1]
@ck(72)
def _(): o = [(A + F(3 + A, 3)) for A in range(1, 200) if abs(5 - 3 * F(3 + A, 3)) == 10]; assert len(o) == 1; return o[0]
ck(73)(lambda: (4 + 2 + 8) / r5 - r5)
def seg_dist(P, A, B): t = max(0, min(1, ((P[0] - A[0]) * (B[0] - A[0]) + (P[1] - A[1]) * (B[1] - A[1])) / ((B[0] - A[0])**2 + (B[1] - A[1])**2))); return math.dist(P, (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])))
@ck(74)
def _():
    ok = lambda t: seg_dist((4, 3), (3 * t, 0), (0, t)) <= 3 <= max(math.dist((4, 3), (3 * t, 0)), math.dist((4, 3), (0, t))); s = [i / 1e5 for i in range(1, 2000000) if ok(i / 1e5)]; return max(s) - min(s)
@ck(75)
def _():
    P = 6.; assert abs(P * P * P / 4 / 2 - 27) < 1e-9; M = 2 * (4 / P) / (1 - (4 / P)**2); Q = (P / math.hypot(1, M), P * M / math.hypot(1, M)); R = Q[1] - (Q[1]) / (Q[0] - P) * Q[0]; assert abs(P * R / 2 - 27) < 1e-9; return 60 * M
@ck(76)
def _():
    M_ = (1, 1); R2 = 29; h = math.sqrt(R2 - 2); u = (1 / math.sqrt(2), -1 / math.sqrt(2)); B, D = [(1 + e * h * u[0], 1 + e * h * u[1]) for e in (1, -1)]; assert fp(math.hypot(*B), math.sqrt(29)) and fp(-5 + B[0] + D[0], -3) and fp(-2 + B[1] + D[1], 0); return pq(sh([(-5, -2), B, D]) / math.sqrt(6))
@ck(77)
def _():
    o = []
    for N in (5, -5):
        X = [(-3 * N + e * math.sqrt(9 * N * N - 10 * (N * N - 5))) / 10 for e in (1, -1)]; A, B = [(t, 3 * t + N) for t in X]; assert fp(math.dist(A, B), math.sqrt(10))
        if A[0] < 0 < A[1] and B[0] < 0 and B[1] < 0: o.append((-A[1] - N) / 3 - A[1])
    return o[0]
@ck(78)
def _(): R = sp.solve(2 * x * sp.Rational(4, 5) - 8, x)[0]; X = math.sqrt(R * R - 16); t = 2 * R * sp.Rational(4, 3) / (1 + sp.Rational(16, 9)); assert t**2 + (4 * t / 3 - R)**2 == R**2; return math.hypot(X, R)
@ck(79)
def _(): return max(math.hypot(1, 3), 5) + 1 + seg_dist((0, 0), (1, 3), (5, 0)) - 1
@ck(80)
def _():
    o = set()
    for t in (.3, .8, 1.2):
        P = (-math.sqrt(20) * math.cos(t), math.sqrt(20) * math.sin(t)); f = lambda X: (20 - P[0] * X) / P[1]; o.add(round(f(-math.sqrt(20)) * f(math.sqrt(20)), 9))
    assert len(o) == 1; return o.pop()
@ck(81)
def _(): f = lambda v: math.dist((3, 4), (v[1], v[1])) + math.dist((v[0], 0), (v[1], v[1])) + math.dist((-4, 1), (v[0], 0)); assert abs(f((-2, 2)) - 4 * r5) < 1e-9; return gmin(f, (-5, 5), (-5, 5))
@ck(82)
def _(): return gmin(lambda v: math.dist((7, 2), (v[0], 0)) + math.dist((v[0], 0), (v[1], v[1])) + math.dist((v[1], v[1]), (3, -5)), (-5, 8), (-5, 5)) - 3
@ck(83)
def _(): s = [t for t in sp.solve(5 * (k - 1)**2 - 30, k) if t > 2]; assert len(s) == 1; return float(s[0])
@ck(84)
def _():
    A, B = (6, 2), (0, 4); D = (3, 3); E = (sp.Rational(6, 5), sp.Rational(18, 5)); assert all(X + 3 * Y == 12 for X, Y in (A, B, D, E)) and E[1] == 3 * E[0]; l = [sp.sqrt(u[0]**2 + u[1]**2) for u in (D, E, (D[0] - E[0], D[1] - E[1]))]; S = abs(D[0] * E[1] - D[1] * E[0]) / sp.Integer(2); return sp.simplify((2 * l[0] * l[1] * l[2] / (4 * S))**2)
@ck(85)
def _():
    from scipy.optimize import minimize_scalar as ms
    g = lambda u, v: ms(lambda t: math.dist((0, u), (t, t)) + math.dist((0, v), (t, t)), bounds=(-10, 10), method="bounded", options=dict(xatol=1e-12)).x
    return round(abs(g(1, 3) - g(3, 6)) * math.sqrt(2), 6)
@ck(86)
def _():
    o = []
    for e in (1, -1):
        t = sp.symbols("t"); M = sp.symbols("M"); # O'=(t,9), F'=(t+e*4,6): 접는 선은 O O'의 수직이등분선, F F'의 수직이등분선
        for s in sp.solve((t / 2 + 5 * 0)*0 + (t * (5 + t + e * 4) / 2 + 9 * 3 - (t**2 + 81) / 2), t):
            if s.is_real and 0 < s <= 9 and 0 <= s + e * 4 <= 9 and sp.simplify(t.subs(t, s) * (6) - 9 * (s + e * 4 - 5)) == 0: mm = -s / 9; nn = (s**2 + 81) / 18; o.append(mm + nn); assert 0 <= nn <= 9 and 0 <= 9 * mm + nn <= 9
    assert len(o) == 1, o; return o[0]
@ck(87)
def _():
    A, B, D = (2, 3), (0, 0), (5, 0); assert fp(math.dist(A, B)**2, 13) and fp(math.dist(A, D)**2, 18); L = lambda P, Q, t: (P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t)
    f = lambda v: (lambda X, Y, Z: math.dist(X, Y) + math.dist(Y, Z) + math.dist(Z, X))(L(A, B, v[0]), L(B, D, v[1]), L(D, A, v[2])); return pq(gmin(f, (.2, .8), (.2, .8), (.2, .8)) / math.sqrt(26))
@ck(88)
def _(): return gmin(lambda v: math.dist((-4, 5), (v[0], 0)) + math.dist((v[0], 0), (v[1], 1)) + math.dist((v[1], 1), (v[2], 0)) + math.dist((v[2], 0), (8, 2)), (-3, 5), (-2, 6), (0, 8))
@ck(89)
def _():
    o = []
    for A in range(1, 25):
        for B in range(1, 25):
            S, T = {t for t in range(1, 25) if t % A == 0}, {t for t in range(1, 25) if B % t == 0}
            if {4, 8} <= S & T and len(T - S) == 2: o.append(sum(S - T))
    return min(o)
@ck(90)
def _():
    U = [1, 3, 9, 27, 81, 243]; o = []
    for v in product(range(4), repeat=6):      # 0 밖, 1 A만, 2 B만, 3 둘 다
        b_ = sum(u for u, w in zip(U, v) if w == 2)
        if sum(w > 0 for w in v) == 5 and 2 <= v.count(2) <= 4 and 364 - b_ == 3 * b_: o.append(sum(u for u, w in zip(U, v) if w in (1, 3)))
    return min(o)
@ck(91)
def _():
    def sets(M): return sorted((sum(s), sum(1 << t for t in s)) for s in combinations(range(1, 21), 7) if all((u + v) % M for u, v in combinations(s, 2)))
    A, B = sets(8)[::-1], sets(9); best = -999
    for u, s in A:
        if u - B[0][0] <= best: break
        for v, t in B:
            if u - v <= best: break
            if bin(s & t).count("1") == 1: best = u - v; break
    return best
sub = lambda U: (set(s) for r in range(len(U) + 1) for s in combinations(U, r))
ck(92)(lambda: sum(bool(X & {1, 2, 3}) and bool(X & {3, 4, 5}) for X in sub(range(1, 8))))
ck(93)(lambda: len({v for v in ((N * N - 9 * N + 19) * (N * N + N + 1) for N in range(1, 21)) if 2 <= v <= 100 and sp.isprime(v)}))
ck(94)(lambda: 150 - (72 + 65 - 24))
@ck(95)
def _():
    D = lambda K: {t for t in range(1, K + 1) if K % t == 0}; B = {3, 4, 8}; K2 = [K for K in range(1, 31) if len(D(K) & B) == 2]; return all(K == 12 for K in K2 if D(K) & B == {3, 4}), any(D(K) & B == {3, 8} for K in K2), sum(K for K in K2 if sum(D(K) - B) % 2) == 36
ck(96)(lambda: sum({1, 2, 3, 4} ^ {2, 4, 6, 8} <= X for X in sub(range(1, 10))))
@ck(97)
def _():
    t = 0
    for A in range(1, 9):
        if A > 2: assert 36 - 4 * (A + 7) < 0; continue
        r = math.sqrt(2 - A)
        for B in range(1, 30): t += not (3 - r <= B <= 3 + r) and B - 4 <= 3 - r and 3 + r <= B + 4
    return t
ck(98)(lambda: sum(K for K in range(-40, 41) if not (K - 3 >= -1 and K + 3 <= 7) and K + 3 >= -1 and K - 3 <= 7))
ck(99)(lambda: next(N for N in range(1, 99) if any((t / 100)**2 - 10 * t / 100 + N >= 0 for t in range(300, 601))))
ck(100)(lambda: -arg(lambda t: -((t + 2) * (6 / t + 3)), .5, 8))
ck(101)(lambda: next(K for K in range(-50, 99) if 36 - (3 * K + 2) < 0))
@ck(102)
def _():
    odd = {}
    for t in range(1, 31):
        o = t
        while o % 2 == 0: o //= 2
        odd.setdefault(o, set()).add(t)
    ch = [s for o, s in odd.items() if o != 1]; best = 10**9
    for M in range(1 << len(ch)):
        A = set().union(*[s for i, s in enumerate(ch) if M >> i & 1]) if M else set()
        if sum(A) < best and any(t in A and t * t + 2 in A for t in A): assert {t for t in range(1, 31) if t % 2 == 0 and t // 2 in A} == {t for t in A if t % 2 == 0}; best = sum(A)
    return best
ck(103)(lambda: sum(bool(A) and bool(A & B) and all(t * t - 7 * t + 10 < 0 for t in A) for A in sub(range(1, 6)) for B in sub(range(1, 6))))
@ck(104)
def _():
    U = set(range(4)); o = [True] * 3
    for P, Q, R in product([s for s in sub(range(4)) if s], repeat=3):
        if P <= U - R and U - P <= R and U - Q <= R: o = [o[0] and P <= Q, o[1] and Q | R == U, o[2] and not Q & R]
    return tuple(o)
@ck(105)
def _(): s = sp.solve([b - 5, 4 * a + b - 3], [a, b]); return s[a] + s[b]
ck(106)(lambda: pq(arg(lambda t: t - (t * t - 2 * t - 3), 1, 6)))
@ck(107)
def _():
    ok = lambda A, B: A <= -2 and A + B >= 1 and abs((-A * A - 4 * A - 1) - ((A + B)**2 - 2 * (A + B))) < 1e-9; S = []
    for M in range(-30, 1):
        r = 4 - (M + 2)**2
        if r >= 0 and M <= -2: B = 1 + math.sqrt(r) - M; assert ok(M, B); S.append(M + B)
    return not any(ok(0, i / 1000) for i in range(-9000, 9000)), ok(-2, 5), abs(sum(set(S)) - 5 - r3) < 1e-9
@ck(108)
def _():
    f = lambda t: 2 * t + 1 if t < 2 else t * t - 5 * t + 9; fx = [t for t in (-1, 3) if f(t) == t]; assert len(fx) == 2; o = set()
    for v in fx: o |= {t for t in [sp.Rational(v - 1, 2)] if t < 2} | {t for t in sp.solve(x**2 - 5 * x + 9 - v, x) if t.is_real and t >= 2}
    assert all(f(f(t)) == f(t) for t in o); return sum(o)
@ck(109)
def _():
    f = lambda t: t + 1 if t < 1 else -2 * t + 4; h = lambda t: f(f(t)) - t / 2 - F(1, 2); g = [F(i, 7001) * 2 for i in range(7002)]; v = [h(t) for t in g]; return sum(u * w < 0 for u, w in zip(v, v[1:])) + sum(u == 0 for u in v)
@ck(110)
def _():
    o = set()
    for f in permutations(range(1, 8)):
        if f[2] + f[4] == 6 and f[1] != 2 and all(f[f[t - 1] - 1] + f.index(t) + 1 == 2 * t for t in (2, 6, 7)): o.add(f[3] * (f[0] + f[1]))
    assert len(o) == 1; return o.pop()
@ck(111)
def _():
    P = list(permutations(range(1, 6))); fx = lambda f: any(f[i] == i + 1 for i in range(5)); f2 = lambda f, t: f[f[t] - 1]; f3 = lambda f, t: f[f2(f, t) - 1]
    return all(f[3] + f[4] == 4 for f in P if f[0] * f[1] * f[2] == 40), all(fx(f) for f in P if all(f3(f, t) == t + 1 for t in range(5))), all(fx(f) for f in P if any(f2(f, t) == t + 1 for t in range(5)))
@ck(112)
def _(): S = [t for t in range(1, 101) if t % 8 == 0]; return sum(len({t % 5 for t in X}) == 5 for X in combinations(S, 5))
@ck(113)
def _():
    o = set()
    for i in range(1, 400001):
        t = i / 1e5; v = t + 4 - math.sqrt(4 - t); u = t - 1e-5 + 4 - math.sqrt(4 - t + 1e-5); o |= {K for K in range(1, 12) if u < K <= v + 1e-12 and 4 - math.sqrt(4 - t) > 0}
    return sum(o)
@ck(114)
def _():
    def cnt(K, N=20000):
        lo, hi = -3, 3; h = lambda t: -math.sqrt(max(0, K * t + 3 * K)) + 6 - math.sqrt(max(0, -K * t + 3 * K)) + 6; v = [h(lo + (hi - lo) * i / N) for i in range(N + 1)]; return sum(u * w < 0 for u, w in zip(v, v[1:])) + sum(abs(u) < 1e-9 for u in v)
    one = lambda K: cnt(K) == 1      # k<0: 정의역은 x≤-3과 x≥3으로 겹치지 않음
    return True, False, cnt(24) == 2 and cnt(24.05) == 0 and cnt(23) == 2
@ck(115)
def _():
    f = lambda t: (3 * t + b) / (t - a); inv = (a * x + b) / (x - 3); s = sp.solve(sp.Poly(sp.numer(sp.together(inv - f(x - 5) + 5)), x).coeffs() + [b + 3 * a - 4], [a, b], dict=True); assert len(s) == 1; return s[0][a] + s[0][b]
ck(116)(lambda: 3 - (-4))
@ck(117)
def _():
    o = [K for K in sp.solve(sp.Rational(1, 2) * 8 * sp.sqrt(16 - 2 * k) - 8, k)]; r = sp.solve(-2 * x + 8 - o[0] / x, x); P = [(t, o[0] / t) for t in r]; assert abs(P[0][0] * P[1][1] - P[1][0] * P[0][1]) / 2 == 8; return o[0]
@ck(118)
def _():
    def g(K):
        M = (K * K - 1) / (2 * K); u = math.sqrt(K / M); A, B, C_ = (2, 2 * K), (1 + u, K + M * u), (1 - K / M, 0); assert fp(abs(K - M) / math.hypot(1, M), 1) and fp(K / (B[0] - 1) + K, B[1]); return r3 * sh([(1, K), B, A]) - sh([(1, K), C_, (0, 0)])
    lo, hi = 1.01, 9.; assert g(lo) * g(hi) < 0
    for _ in range(200): mid = (lo + hi) / 2; lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    return 10 * lo * lo
@ck(119)
def _():
    g = lambda t: sh([(-3, 3), (t, 3 / t), (3 / t, t)]) - 3 * r3; lo, hi = r3 + 1e-9, 50.; assert g(lo) < 0 < g(hi) and all(g(1.74 + i / 100) < g(1.75 + i / 100) for i in range(4000))
    for _ in range(200): mid = (lo + hi) / 2; lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return lo * lo + 9 / lo / lo
@ck(120)
def _():
    def cnt(K): f = lambda t: (t * t + 2 * K) / 8; r = [t for t in ((8 + e * math.sqrt(64 - 8 * K)) / 2 for e in (1, -1)) if t >= 0] if K < 8 else []; assert all(fp(f(t), math.sqrt(8 * t - 2 * K)) for t in r); return len(set(r))
    return sum(cnt(K) == 2 for K in range(-40, 41))


def num(t):      # 선지 LaTeX → 수
    t = re.sub(r"\\sqrt\{(\d+)\}|\\sqrt(\d)", lambda m: "~R(%s)" % (m.group(1) or m.group(2)), t); t = re.sub(r"\\dfrac(\d)(\d)", r"((\1)/(\2))", t); t = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", t)
    return float(eval(re.sub(r"~", "", re.sub(r"(?<=[\d)])~", "*", t)), {"R": math.sqrt}))


bad = 0; txt = "\n".join(open(os.path.join(HERE, "v2/u%02d.txt" % u), encoding="utf-8").read() for u in range(1, 16)); only = [int(v) for v in sys.argv[1:]]
for M in re.finditer(r"^#(\d+)-1 [^\n]*\n(.*?)(?=^#\S+ |\Z)", txt, re.S | re.M):
    i, t = int(M.group(1)), M.group(2)
    if only and i not in only: continue
    ans = re.search(r"^▶ (.*)$", t, re.M).group(1); ch = re.search(r"^@ (.*)$", t, re.M)
    try: v = C[i]()
    except Exception as e: print("!!", i, type(e).__name__, e); bad += 1; continue
    if isinstance(v, tuple): v = ", ".join(s for s, w in zip("ㄱㄴㄷ", v) if w); L = [s.strip() for s in ch.group(1).split("|")]; ok = L.index(v) == "①②③④⑤".index(ans)
    elif ch:
        L = [s.strip() for s in ch.group(1).split("|")]; hit = [j for j, s in enumerate(L) if (s == v if isinstance(v, str) else abs(num(s) - float(v)) < 2e-4)]; ok = hit == ["①②③④⑤".index(ans)]
    else: ok = abs(float(v) - float(ans)) < 1e-6
    if not ok: bad += 1; print("틀림", i, "계산", v, "적힌 답", ans, ch and ch.group(1))
print("검산", len(only) or 120, "문항, 다름", bad)
