# -*- coding: utf-8 -*-
"""고1 모의고사 특강 출처 바꾸기: python3 src_set.py '7=2023년 11월 고1 18번 [4점]' … → uNN.txt의 원래·변형 출처 줄을 함께 고침(그다음 make_v2.py, 두 버전 다시 만들기)"""
import re, sys
N = {int(k): v for k, v in (a.split("=", 1) for a in sys.argv[1:])}; done = set()
for u in range(1, 16):
    p = "u%02d.txt" % u; t = open(p, encoding="utf-8").read()
    def f(m):
        n = int(m[2])
        if n not in N: return m[0]
        done.add(n); print(m[0], "→", N[n]); return "%s%s%s %s%s" % (m[1], m[2], m[3] or "", N[n], " 변형" if m[0].endswith(" 변형") else "")
    open(p, "w", encoding="utf-8").write(re.sub(r"(?m)^(##?)(\d+)(-1)? .*$", f, t))
assert done == set(N), set(N) - done
