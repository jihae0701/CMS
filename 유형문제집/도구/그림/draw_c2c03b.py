# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 3단원 '도형의 이동' 17·18·40·41번 그림 — 특수 크기판 (2026-12-03 사용자 요청)
"글씨 크기의 비율이 현재보다 2배, 선의 두께는 현재보다 1.8배"
python 도구/그림/draw_c2c03b.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/c2c03b_*.png, 그림 폭(1px=6.4 기준)은 c2c03b_widths.json

방법: 도형 크기는 지금 기준(긴 변 약 10000, 1px = 6.4 HWPUNIT) 그대로 두고
- 글씨 FONT 22 → 44px (도형에 대한 글씨 비율 2배), 글자와 선 사이 띄움·여백도 글씨에 맞춰 늘림
- 선 굵기(곡선·도형·직선·축·점선·눈금·직각 표시) ×1.8, 점(●) 반지름 ×1.8, 축 화살표 머리도 축 굵기를 따라 ×1.8, 점선 무늬 5,4 → 9,7
- 문서에 넣는 폭: 우리 그림은 돌려준 폭 그대로(1px = 6.4), 사용자가 문서에서 키우거나 줄인 그림(17번 문제·선택지)은 그 배율을 그대로 곱함
그림 목록(문서 그림 이름)
- 17번: c2c03b_p17(image6, f(x, y)=0: 중심 (1, 0) 반지름 1 왼쪽 반원), c2c03b_s17(image7, 해설 ⇒ 그림), c2c03b_k1~k5(image8~12, 선택지)
- 18번: c2c03b_p08(image13), c2c03b_s08a~c(image14~16), c2c03b_c1~c5(image17~21)  — draw_c2c03의 같은 그림
- 40번: c2c03b_p04a(image28, (0, 2)~(4, 0) 선분), c2c03b_s40(image29, 해설 마름모 (±4, 0), (0, ±2))
- 41번: c2c03b_p04b(image30), c2c03b_d1~d5(image31~35)  — draw_c2c03의 같은 그림
"""
import os, sys, json, math, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "그림규칙", "math-figure-rules"))
sys.path.insert(0, HERE)
import mathfig as M
from mathfig import dot, STROKE, LN, AX, SKY
import draw_c2c03 as C3
from draw_c2c01 import O
from draw_c2c02 import geo

TXT = 2.0      # 글씨(도형에 대한 비율)
LW = 1.8       # 선 굵기
OFF = 1.5      # 글자 띄움(px)도 글씨에 맞춰 늘림

# ---------------------------------------------------------------- 큰 글씨·굵은 선 모드(이 스크립트 안에서만)
M.FONT = int(22 * TXT)
M.REACH = 30
_init, _render = M.Frame.__init__, M.Frame.render


def _new_init(self, xr, yr, sx, sy, m):
    _init(self, xr, yr, sx, sy, tuple(v * TXT for v in m))


def _lab(self, p, tex, anc, dx=0, dy=0, size=None):
    size = M.FONT if size is None or size <= 26 else size * TXT      # ⇒ 같은 큰 글자도 2배
    X, Y = self.P(*p)
    self.labels.append((X + dx * OFF, Y + dy * OFF, tex, size, anc))


def _axis_labels(F, ox, yt, b, y):
    F.labels.append((b + 0.3, y + 5.0, "x", M.FONT, "rt"))
    F.labels.append((ox - 18, yt + 7.4, "y", M.FONT, "rc"))


def _axes(self, xname="x", yname="y"):
    (a, y), (b, _) = self.P(self.xr[0], 0), self.P(self.xr[1], 0)
    (ox, yb), (_, yt) = self.P(0, self.yr[0]), self.P(0, self.yr[1])
    for p in ((a, y, b, y), (ox, yb, ox, yt)):
        self.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (p + (AX,)))
    _axis_labels(self, ox, yt, b, y)


def _xaxis(self, x0, x1, xname="x"):
    (a, y), (b, _) = self.P(x0, 0), self.P(x1, 0)
    self.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (a, y, b, y, AX))
    self.labels.append((b + 0.3, y + 5.0, xname, M.FONT, "rt"))


def axes_at(F, ox, xr, yr, xname="x", yname="y"):
    (a, y0), (b, _) = F.P(ox + xr[0], 0), F.P(ox + xr[1], 0)
    (x0, yb), (_, yt) = F.P(ox, yr[0]), F.P(ox, yr[1])
    for p in ((a, y0, b, y0), (x0, yb, x0, yt)):
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>' % (p + (AX,)))
    _axis_labels(F, x0, yt, b, y0)


def _new_render(self):
    s = "".join(self.svg)
    s = re.sub(r'stroke-width="([\d.]+)"', lambda m: 'stroke-width="%g"' % (float(m.group(1)) * LW), s)
    s = re.sub(r'(<circle [^>]*\br=")([\d.]+)(" fill="#000")', lambda m: m.group(1) + "%g" % (float(m.group(2)) * LW) + m.group(3), s)
    s = s.replace('stroke-dasharray="5,4"', 'stroke-dasharray="9,7"')
    self.svg = [s]
    return _render(self)


M.Frame.__init__, M.Frame.lab, M.Frame.axes, M.Frame.xaxis, M.Frame.render = _new_init, _lab, _axes, _xaxis, _new_render
C3.axes_at = axes_at


# ---------------------------------------------------------------- 그리기 도움
def piece(F, c, r, a0, a1, wd=STROKE):
    """중심 c, 반지름 r, 각 a0→a1(도)의 호와 두 끝을 잇는 현(닫힌 반원)"""
    pts = [F.P(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / 180)),
               c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / 180))) for i in range(181)]
    F.svg.append('<polygon points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join("%.1f,%.1f" % p for p in pts), wd))


def piece_at(F, ox, c, r, a0, a1):
    piece(F, (c[0] + ox, c[1]), r, a0, a1)


# ---------------------------------------------------------------- 17번 대표문항: f(x, y)=0 (중심 (1, 0), 반지름 1인 원의 왼쪽 반, 현 x=1)
def p17():
    F = geo((-1.0, 2.1), (-1.7, 1.7), 60, (20, 16, 20, 16)); F.axes()
    piece(F, (1, 0), 1, 90, 270)
    F.dashed((0, 1), (1, 1)); F.dashed((0, -1), (1, -1))
    F.lab((0, 1), "1", "rc", -8, 0); F.lab((0, -1), "-1", "rc", -8, 0)
    F.lab((1, 0), "1", "lt", 6, 6)
    O(F, "rt", -5, 5)
    return F.render()


# ---------------------------------------------------------------- 17번 해설: f(x+1, y)=0 ⇒ f(x+1, −y)=0
def s17():
    xl, xr_, yr, sep = (-1.8, 2.5), (-1.8, 2.3), (-1.7, 1.7), 2.4
    F = geo((xl[0], xl[1] + sep + (xr_[1] - xr_[0])), (-2.6, yr[1] + 0.5), 46, (20, 16, 20, 16))
    ox = xl[1] + sep - xr_[0]
    # 왼쪽: 처음 도형 f(x, y)=0 과 x축 방향으로 -1만큼 옮긴 f(x+1, y)=0
    axes_at(F, 0, xl, yr)
    piece(F, (1, 0), 1, 90, 270); piece(F, (0, 0), 1, 90, 270)
    F.lab((0, 1), "1", "lb", 6, -4); F.lab((0, -1), "-1", "lt", 6, 4)
    F.lab((-1, 0), "-1", "rt", -4, 6); F.lab((1, 0), "1", "lt", 6, 6)
    F.pt((0, 0), "O", "rt", -3, 3)
    F.lab((1.0, 1.05), "f(x,\\ y)=0", "lb", 4, 0)
    F.lab((xl[0] - 0.1, -1.95), "f(x+1,\\ y)=0", "lt", 0, 0)
    # 오른쪽: x축 대칭 f(x+1, −y)=0
    axes_at(F, ox, xr_, yr)
    piece_at(F, ox, (0, 0), 1, 90, 270)
    F.lab((ox, 1), "1", "lb", 6, -4); F.lab((ox, -1), "-1", "lt", 6, 4)
    F.lab((ox - 1, 0), "-1", "rt", -4, 6); F.pt((ox, 0), "O", "lt", 5, 5)
    F.lab((ox + xr_[1] + 0.1, -1.95), "f(x+1,\\ -y)=0", "rt", 0, 0)
    F.lab((xl[1] + sep / 2, 0.35), r"\Rightarrow", "cc", 0, 0, 30)
    return F.render()


# ---------------------------------------------------------------- 17번 선택지 ①~⑤
def k1():
    F = geo((-1.7, 1.4), (-1.7, 1.7), 60, (20, 16, 20, 16)); F.axes()
    piece(F, (0, 0), 1, 90, 270)
    F.lab((0, 1), "1", "lc", 8, 0); F.lab((0, -1), "-1", "lc", 8, 0)
    F.lab((-1, 0), "-1", "rt", -4, 6); O(F, "rt", -5, 5)
    return F.render()


def k2():
    F = geo((-1.7, 1.4), (-1.7, 1.7), 60, (20, 16, 20, 16)); F.axes()
    piece(F, (-1, 0), 1, -90, 90)
    F.dashed((-1, 1), (0, 1)); F.dashed((-1, -1), (0, -1))
    F.lab((0, 1), "1", "lc", 8, 0); F.lab((0, -1), "-1", "lc", 8, 0)
    F.lab((-1, 0), "-1", "rt", -4, 6); O(F, "lt", 5, 5)
    return F.render()


def k3():
    F = geo((-1.8, 1.8), (-0.8, 2.1), 60, (20, 16, 20, 16)); F.axes()
    piece(F, (0, 0), 1, 0, 180)
    F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((1, 0), "1", "ct", 0, 8)
    F.lab((0, 1), "1", "rb", -8, -8); O(F, "rt", -5, 5)
    return F.render()


def k4():
    F = geo((-0.8, 2.8), (-0.8, 1.6), 60, (20, 16, 20, 16)); F.axes()
    piece(F, (1, 1), 1, 180, 360)
    F.dashed((2, 0), (2, 1))
    F.lab((0, 1), "1", "rc", -8, 0); F.lab((1, 0), "1", "ct", 0, 8); F.lab((2, 0), "2", "ct", 0, 8)
    O(F, "rt", -5, 5)
    return F.render()


def k5():
    F = geo((-2.8, 1.3), (-0.8, 1.6), 60, (20, 16, 20, 16)); F.axes()
    piece(F, (-1, 1), 1, 180, 360)
    F.dashed((-2, 0), (-2, 1))
    F.lab((0, 1), "1", "lc", 8, 0); F.lab((-1, 0), "-1", "ct", 0, 8); F.lab((-2, 0), "-2", "ct", 0, 8)
    O(F, "lt", 5, 5)
    return F.render()


# ---------------------------------------------------------------- 40번 해설: 네 도형으로 둘러싸인 마름모 (±4, 0), (0, ±2)
def s40():
    R = [(-4, 0), (0, 2), (4, 0), (0, -2)]
    F = geo((-5.4, 6.2), (-3.0, 3.0), 46, (20, 16, 20, 16))
    F.poly(R, SKY); F.axes()
    F.svg.append('<polygon points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join("%.1f,%.1f" % F.P(*p) for p in R), STROKE))
    F.lab((-4, 0), "-4", "rt", -2, 8); F.lab((4, 0), "4", "lt", 2, 8)
    F.lab((0, 2), "2", "lb", 6, -4); F.lab((0, -2), "-2", "lt", 6, 4)
    F.pt((0, 0), "O", "rt", -3, -2)
    return F.render()


# ---------------------------------------------------------------- 18·41번: draw_c2c03의 그림에서 원점 오른쪽(또는 위) 범위만 넓힘(큰 글씨 O·x가 겹치지 않게)
def s08a(): return C3.two((C3.T0, {}), ([(1, 1), (2, 1), (2, 2)], {}), (-0.7, 3.0), (-0.7, 3.0), (-0.7, 3.0), 1.4)
def s08b(): return C3.two(([(1, 1), (2, 1), (2, 2)], {}), ([(-1, 1), (-2, 1), (-2, 2)], {"ylab": "right", "olab": "lt"}),
                          (-0.7, 3.0), (-3.0, 1.6), (-0.7, 3.0), 1.4)
def s08c(): return C3.two(([(-1, 1), (-2, 1), (-2, 2)], {"ylab": "right", "olab": "lt"}), ([(-1, 2), (-2, 2), (-2, 3)], {"ylab": "right", "olab": "lt"}),
                          (-3.0, 1.6), (-3.0, 1.6), (-0.7, 3.8), 1.4)


C2 = C3.ch([(-2, 1), (-2, 2), (-1, 1)], (-3.2, 1.3), (-0.7, 3.1), ylab="right", olab="lt")
C3_ = C3.ch([(-2, 2), (-2, 3), (-1, 2)], (-3.2, 1.3), (-0.6, 3.8), ylab="right", olab="lt")
C4 = C3.ch([(-2, -1), (-1, -1), (-1, -2)], (-3.2, 1.3), (-3.1, 1.2), xlab="above", ylab="right", olab="lt")
D2 = C3.ch(C3.rect(-3, -1, 1, 2), (-3.6, 1.2), (-0.9, 3.1), ylab="right", olab="lt")
D3 = C3.ch(C3.rect(-2, -1, 0, 2), (-3.1, 1.3), (-0.9, 3.1), ys=[2], ylab="right", olab="lt")
D4 = C3.ch(C3.rect(-2, -1, -3, -1), (-3.1, 1.3), (-3.5, 1.1), xlab="above", ylab="right", olab="lt")
D5 = C3.ch(C3.rect(2, 3, -3, -1), (-0.9, 3.9), (-3.5, 0.5), xlab="above", olab="rt")


# 그림 이름 -> (그리는 함수, fit_shoot 폭(None=긴 변 10000), 문서 그림, 문서 배율(사용자가 문서에서 키우거나 줄인 비율))
FIGS = {
    "c2c03b_p17.png": (p17, None, "image6", 17799 / 1482 / 6.4),
    "c2c03b_s17.png": (s17, 18000, "image7", 1.0),
    "c2c03b_k1.png": (k1, None, "image8", 5959 / 1482 / 6.4),
    "c2c03b_k2.png": (k2, None, "image9", 6023 / 1482 / 6.4),
    "c2c03b_k3.png": (k3, None, "image10", 7386 / 1563 / 6.4),
    "c2c03b_k4.png": (k4, None, "image11", 7590 / 1563 / 6.4),
    "c2c03b_k5.png": (k5, None, "image12", 7569 / 1563 / 6.4),
    "c2c03b_p08.png": (C3.p08, None, "image13", 1.0),
    "c2c03b_s08a.png": (s08a, 16000, "image14", 1.0),
    "c2c03b_s08b.png": (s08b, 16000, "image15", 1.0),
    "c2c03b_s08c.png": (s08c, 16000, "image16", 1.0),
    "c2c03b_c1.png": (C3.C1, 10000, "image17", 1.0),
    "c2c03b_c2.png": (C2, 10000, "image18", 1.0),
    "c2c03b_c3.png": (C3_, 10000, "image19", 1.0),
    "c2c03b_c4.png": (C4, 10000, "image20", 1.0),
    "c2c03b_c5.png": (C3.C5, 10000, "image21", 1.0),
    "c2c03b_p04a.png": (C3.p04a, None, "image28", 1.0),
    "c2c03b_s40.png": (s40, 10000, "image29", 1.0),
    "c2c03b_p04b.png": (C3.p04b, None, "image30", 1.0),
    "c2c03b_d1.png": (C3.D1, 9200, "image31", 1.0),
    "c2c03b_d2.png": (D2, 9200, "image32", 1.0),
    "c2c03b_d3.png": (D3, 9200, "image33", 1.0),
    "c2c03b_d4.png": (D4, 9200, "image34", 1.0),
    "c2c03b_d5.png": (D5, 9200, "image35", 1.0),
}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c03b_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w, img, k = FIGS[name]
        nat = M.fit_shoot(name, fn, w, HERE)
        W[name] = {"image": img, "fit": nat, "doc": int(round(nat * k / 10.0) * 10)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
