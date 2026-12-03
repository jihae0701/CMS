# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 6단원 '명제' — 사용자 파일의 스캔(BMP) 그림 11개를 그림 규칙대로 다시 그림 (2026-12-03).
python 도구/그림/draw_c2c06.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c06_*.png, 문서 폭은 c2c06_widths.json
값·속 찬 점(●, 같다 포함)·빈 점(○)은 해설의 진리집합을 따름. 수직선은 이 단원의 PNG 그림(image9)처럼 양쪽 화살표,
진리집합은 ㄷ자 선(위 변 가운데를 끊고 이름), 한쪽으로 끝없는 집합은 오른쪽 화살표. 여집합은 본문처럼 ∁.
- s09 (image3): U ⊃ Q ⊃ P              - s10 (image4): U 안에 서로소인 P, Q
- s11 (image5): (1) P=[3, 6] ⊂ Q=[a, a+4]  (2) P=[−2, a−1) ⊂ Q=(1−a, 3)  (위아래 두 수직선)
- s12 (image6): P=[−2, 5) ⊂ Q=(a−9, a)   - s13 (image7): P=(a, 3) ⊂ Q=[−4, ∞)
- s20 (image8): R=(b, ∞) ⊂ P=[−1, 3]∪[4, ∞) ⊂ Q=(a, ∞)
- s31 (image10): P=(1, 3] ⊂ Q=(a, a+3)   - s32 (image11): P=[−a+1, a+1] ⊂ Q∁=[−5, ∞)
- s37 (image12): U 안에 Q ⊃ P, 그리고 Q와 서로소인 R
- s40 (image13): Q=(a, ∞) ⊂ P=(−3, 1)∪(4, ∞) ⊂ R=[b, ∞)
- s41 (image14): P=(−2, a²−5) ⊂ Q∁=(3−2a, 3+2a)
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import Frame, dot, LN, AX, venn_set, venn_universe
from draw_c2c04 import odot

ARL = M.ARROW.replace('id="ar"', 'id="arl"').replace('orient="auto"', 'orient="auto-start-reverse"')
GAP = 17          # 이름을 넣으려고 끊는 반쪽 길이(px)


def numline(x0, x1, top, bottom=-0.62):
    F = Frame((x0, x1), (bottom, top), 60, 60, (12, 12, 12, 12))
    F.svg.append("<defs>%s</defs>" % ARL)
    return F


def axis(F, x0, x1, y=0.0):
    (a, Y), (b, _) = F.P(x0, y), F.P(x1, y)
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-start="url(#arl)" marker-end="url(#ar)"/>'
                 % (a, Y, b, Y, AX))
    F.labels.append((b + 0.3, Y + 1.1, "x", 22, "rt"))


def _poly(F, pts):
    F.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join("%.1f,%.1f" % p for p in pts), LN))


def bracket(F, x0, x1, h, name, y=0.0, at=None, gap=GAP):
    """x0~x1 위 높이 h의 ㄷ자 선, 위 변의 at(기본 가운데)을 끊고 이름"""
    X0, Yh = F.P(x0, y + h); X1, _ = F.P(x1, y + h); _, Yb = F.P(x0, y)
    xm = F.P(at, 0)[0] if at is not None else (X0 + X1) / 2
    _poly(F, [(X0, Yb), (X0, Yh), (xm - gap, Yh)])
    _poly(F, [(xm + gap, Yh), (X1, Yh), (X1, Yb)])
    F.labels.append((xm, Yh, name, M.FONT, "cc", "cut"))


def ray(F, x0, xe, h, name, at, y=0.0, gap=GAP):
    """x0에서 올라가 오른쪽 xe까지 화살표로 가는 선, at 자리를 끊고 이름"""
    X0, Yh = F.P(x0, y + h); Xe, _ = F.P(xe, y + h); _, Yb = F.P(x0, y)
    xm = F.P(at, 0)[0]
    _poly(F, [(X0, Yb), (X0, Yh), (xm - gap, Yh)])
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                 % (xm + gap, Yh, Xe, Yh, LN))
    F.labels.append((xm, Yh, name, M.FONT, "cc", "cut"))


def pts(F, items, y=0.0):
    """items: [(x, 글자, 속 찬 점이면 True)]"""
    for x, t, full in items:
        (dot(F, (x, y), 4.2) if full else odot(F, (x, y)))
        F.lab((x, y), t, "ct", 0, 10)


# ---------------------------------------------------------------- 벤 다이어그램
def venn_frame():
    return Frame((-2.15, 2.15), (-1.45, 1.5), 100, 100, (10, 10, 10, 10))


def s09():
    F = venn_frame(); venn_universe(F, -2.03, -1.33, 2.03, 1.38, size=M.FONT)
    venn_set(F, -0.2, -0.05, 1.05, 1.05, "Q", ang=70, size=M.FONT)
    venn_set(F, -0.38, -0.2, 0.62, 0.62, "P", ang=105, size=M.FONT)
    return F.render()


def s10():
    F = venn_frame(); venn_universe(F, -2.03, -1.33, 2.03, 1.38, size=M.FONT)
    venn_set(F, -0.95, -0.1, 0.82, 0.82, "P", ang=100, size=M.FONT)
    venn_set(F, 0.95, -0.1, 0.82, 0.82, "Q", ang=100, size=M.FONT)
    return F.render()


def s37():
    F = Frame((-2.45, 2.45), (-1.45, 1.5), 100, 100, (10, 10, 10, 10))
    venn_universe(F, -2.33, -1.33, 2.33, 1.38, size=M.FONT)
    venn_set(F, -1.0, -0.1, 1.0, 1.0, "Q", ang=105, size=M.FONT)
    venn_set(F, -1.0, -0.3, 0.6, 0.6, "P", ang=100, size=M.FONT)
    venn_set(F, 1.25, -0.1, 0.82, 0.82, "R", ang=100, size=M.FONT)
    return F.render()


# ---------------------------------------------------------------- 수직선
def s11():
    yb = -2.7                                            # 아래 수직선 (2)
    F = numline(-0.6, 7.6, 1.55, bottom=yb - 0.62); axis(F, -0.6, 7.6); axis(F, -0.6, 7.6, yb)
    bracket(F, 0.3, 6.3, 1.25, "Q"); bracket(F, 1.6, 5.0, 0.75, "P")
    pts(F, [(0.3, "a", True), (1.6, "3", True), (5.0, "6", True), (6.3, "a+4", True)])
    bracket(F, 0.3, 6.3, 1.25, "Q", y=yb); bracket(F, 1.5, 4.9, 0.75, "P", y=yb)
    pts(F, [(0.3, "1-a", False), (1.5, "-2", True), (4.9, "a-1", False), (6.3, "3", False)], y=yb)
    return F.render()


def s12():
    F = numline(-0.4, 7.4, 1.6); axis(F, -0.4, 7.4)
    bracket(F, 0.6, 6.0, 1.3, "Q"); bracket(F, 2.4, 4.9, 0.8, "P")
    pts(F, [(0.6, "a-9", False), (2.4, "-2", True), (4.9, "5", False), (6.0, "a", False)])
    return F.render()


def s13():
    F = numline(-0.4, 7.4, 1.6); axis(F, -0.4, 7.4)
    ray(F, 0.8, 7.2, 1.3, "Q", 4.5); bracket(F, 2.6, 5.6, 0.8, "P")
    pts(F, [(0.8, "-4", True), (2.6, "a", False), (5.6, "3", False)])
    return F.render()


def s20():
    F = numline(-0.4, 8.6, 1.75); axis(F, -0.4, 8.6)
    ray(F, 0.6, 8.4, 1.45, "Q", 4.4)
    bracket(F, 1.7, 4.0, 1.0, "P")
    ray(F, 4.9, 8.4, 1.0, "P", 6.6)
    ray(F, 5.9, 8.4, 0.55, "R", 7.2)
    pts(F, [(0.6, "a", False), (1.7, "-1", True), (4.0, "3", True), (4.9, "4", True), (5.9, "b", False)])
    return F.render()


def s31():
    F = numline(-0.4, 7.4, 1.6); axis(F, -0.4, 7.4)
    bracket(F, 0.6, 6.0, 1.3, "Q"); bracket(F, 1.9, 4.9, 0.8, "P")
    pts(F, [(0.6, "a", False), (1.9, "1", False), (4.9, "3", True), (6.0, "a+3", False)])
    return F.render()


def s32():
    F = numline(-0.4, 7.4, 1.65); axis(F, -0.4, 7.4)
    ray(F, 0.8, 7.2, 1.3, r"Q^{\complement}", 4.6, gap=25); bracket(F, 2.7, 5.9, 0.8, "P")
    pts(F, [(0.8, "-5", True), (2.7, "-a+1", True), (5.9, "a+1", True)])
    return F.render()


def s40():
    F = numline(-0.4, 8.6, 1.75); axis(F, -0.4, 8.6)
    ray(F, 0.6, 8.4, 1.45, "R", 3.6)
    bracket(F, 1.8, 3.9, 0.95, "P")
    ray(F, 5.0, 8.4, 0.95, "P", 6.6)
    ray(F, 6.2, 8.4, 0.5, "Q", 7.3)
    pts(F, [(0.6, "b", True), (1.8, "-3", False), (3.9, "1", False), (5.0, "4", False), (6.2, "a", False)])
    return F.render()


def s41():
    F = numline(-0.6, 8.2, 1.65); axis(F, -0.6, 8.2)
    bracket(F, 0.6, 7.0, 1.3, r"Q^{\complement}", gap=25); bracket(F, 2.6, 4.6, 0.8, "P")
    pts(F, [(0.6, "3-2a", False), (2.6, "-2", False), (4.6, "a^{2}-5", False), (7.0, "3+2a", False)])
    return F.render()


FIGS = {"c2c06_s09.png": (s09, None), "c2c06_s10.png": (s10, None), "c2c06_s11.png": (s11, None),
        "c2c06_s12.png": (s12, None), "c2c06_s13.png": (s13, None), "c2c06_s20.png": (s20, None),
        "c2c06_s31.png": (s31, None), "c2c06_s32.png": (s32, None), "c2c06_s37.png": (s37, None),
        "c2c06_s40.png": (s40, None), "c2c06_s41.png": (s41, None)}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c06_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w = FIGS[name]
        W[name] = M.fit_shoot(name, fn, w, HERE)
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
