# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 5단원 '집합의 연산' — 사용자 파일의 스캔(BMP) 벤 다이어그램 6개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c05.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c05_*.png, 문서 폭은 c2c05_widths.json
값은 해설의 값을 따름.
- c2c05_s03.png (image2): U={3, …, 8}, A−B={4}, A∩B={3, 8}, B−A={7}, (A∪B)ᶜ={5, 6}
- c2c05_s04.png (image3): U={1, …, 12}, A={1, 2, 3, 4, 6, 12}, B={3, 6, 9, 12}
- c2c05_s07.png (image4): A⊂B
- c2c05_s08.png (image5): B⊂A
- c2c05_s30.png (image6): A⊂B (원)
- c2c05_s42.png (image8): n(U)=52, n(A)=25, n(B)=40, 영역 (5)·(20)·(20)·(7)
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
import mathfig as M
from mathfig import Frame, venn_set, venn_universe


def two(xr, yr, d, nums, ua=None):
    """전체집합 U와 겹친 두 원 A(중심 −d), B(중심 d), 반지름 1. nums: [(점, 글자)]"""
    F = Frame(xr, yr, 100, 100, (10, 10, 10, 10))
    venn_universe(F, xr[0] + 0.12, yr[0] + 0.12, xr[1] - 0.12, yr[1] - 0.12, size=M.FONT)
    venn_set(F, -d, 0, 1, 1, "A", ang=112, size=M.FONT)
    venn_set(F, d, 0, 1, 1, "B", ang=68, size=M.FONT)
    for p, t in nums:
        F.lab(p, t, "cc")
    return F.render()


def s03():
    return two((-1.95, 2.55), (-1.3, 1.42), 0.58,
               [((-1.0, 0), "4"), ((0, 0.32), "3"), ((0, -0.32), "8"), ((1.0, 0), "7"),
                ((1.95, 0.95), "5"), ((2.05, 0.2), "6")])


def s04():
    return two((-1.95, 2.75), (-1.3, 1.42), 0.55,
               [((-1.0, 0.48), "1"), ((-1.25, 0), "4"), ((-1.0, -0.48), "2"),
                ((0, 0.5), "3"), ((0, 0.0), "6"), ((0, -0.48), "12"), ((1.05, 0), "9"),
                ((1.95, 1.0), "5"), ((2.3, 0.6), "7"), ((1.95, 0.15), "8"), ((2.3, -0.3), "10"), ((1.95, -0.8), "11")])


def nest(big, small, dx):
    """전체집합 U 안에 타원 big ⊃ small"""
    F = Frame((-2.15, 2.15), (-1.55, 1.55), 100, 100, (10, 10, 10, 10))
    venn_universe(F, -2.03, -1.43, 2.03, 1.43, size=M.FONT)
    venn_set(F, 0, -0.12, 1.55, 1.0, big, ang=95, size=M.FONT)
    venn_set(F, dx, -0.22, 0.85, 0.55, small, ang=100, size=M.FONT)
    return F.render()


def s07(): return nest("B", "A", 0.0)
def s08(): return nest("A", "B", -0.3)


def s30():
    F = Frame((-1.75, 1.75), (-1.4, 1.45), 100, 100, (10, 10, 10, 10))
    venn_universe(F, -1.63, -1.28, 1.63, 1.33, lx=-1.0, size=M.FONT)
    venn_set(F, 0, -0.05, 1.0, 1.0, "B", ang=95, size=M.FONT)
    venn_set(F, 0, -0.22, 0.66, 0.66, "A", ang=95, size=M.FONT)
    return F.render()


def s42():
    F = Frame((-2.1, 2.2), (-1.45, 1.6), 100, 100, (10, 10, 10, 10))
    venn_universe(F, -1.98, -1.33, 2.08, 1.48, name="U(52)", lx=-1.0, gap=44, size=M.FONT)
    venn_set(F, -0.52, 0, 1, 1, "A(25)", ang=107, gap=40, size=M.FONT)
    venn_set(F, 0.52, 0, 1, 1, "B(40)", ang=73, gap=40, size=M.FONT)
    for p, t in (((-0.95, 0), "(5)"), ((0, 0), "(20)"), ((0.95, 0), "(20)"), ((1.7, -1.05), "(7)")):
        F.lab(p, t, "cc")
    return F.render()


FIGS = {"c2c05_s03.png": (s03, None), "c2c05_s04.png": (s04, None), "c2c05_s07.png": (s07, None),
        "c2c05_s08.png": (s08, None), "c2c05_s30.png": (s30, None), "c2c05_s42.png": (s42, None)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c05_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
