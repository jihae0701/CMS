# -*- coding: utf-8 -*-
"""수학 문제 그림 도구 (SVG + KaTeX를 Chromium으로 찍어 PNG로 만든다)

그림 약속(SKILL.md)을 코드로 고정해 둔 것이다. 축·화살표·x, y 글자 위치, 선 굵기, 글자 크기, 연한 색,
1픽셀=6.4 HWPUNIT 맞춤이 모든 그림에서 같게 나온다.

필요: pip install playwright (Chromium). KaTeX는 KATEX_DIR(katex/dist 폴더)가 있으면 그것을, 없으면 CDN을 쓴다.
Chromium 경로는 CHROME 환경 변수로 바꿀 수 있다(없으면 playwright 기본).

예)
    from mathfig import Frame, fit_shoot, roots, dot, right_mark, dim_arc, SKY
    def fig():
        f = lambda t: 0.5 * (t + 2) * (t - 3)
        F = Frame((-3.6, 4.6), (-3.6, 2.6), 34, 34, (20, 12, 70, 12))
        F.axes()
        F.curve(f, roots(f, -6, 0.5, 2.3)[0], roots(f, 0.5, 7, 2.3)[0])
        F.pt((0, 0), "O", "rt", -4, 4)
        F.lab((-2, 0), "-2", "rt", -3, 4); F.lab((3, 0), "3", "lt", 3, 4)
        return F.render()
    fit_shoot("graph.png", fig, 9000, ".")      # 문서에 넣는 폭 9000 HWPUNIT
"""
import os, math, re
from html import escape

# ---------------------------------------------------------------- 약속된 값 (바꾸지 않는다)
FONT = 22          # 그림 안 글씨 크기(px). 모두 같게. 면을 채우는 큰 글씨(정육면체 면의 식)만 예외
STROKE = 3.2       # 곡선·도형 테두리 굵기
LN = 2.0           # 직선·선분 굵기
AX = 2.0           # 좌표축 굵기
AX_PAST = 22       # x축 왼쪽·y축 아래쪽 끝이 원점 글자 O보다 더 나가는 길이(px)
K_HWP = 6.4        # 문서에 넣을 때 PNG 1픽셀당 HWPUNIT (모든 그림 같게)
ZOOM = 1.0         # fit_shoot가 조정한다(그림 크기만 바뀌고 글자·화살표 크기는 그대로)
LONG_SIDE = 10000  # 그림의 긴 변(문서 HWPUNIT). 도형·그래프 그림은 모두 이 크기로 맞춰 도형과 글씨의 비율을 같게 한다
GAP = 8            # 글자(점 이름·숫자·식)와 선·곡선 사이 최소 간격(px). fit_shoot가 검사하고 글자를 옮긴다
REACH = 22         # 글자를 옮길 수 있는 최대 거리(px)
NUDGE = {}         # 그림 파일 -> {글자 번호: [dx, dy]} (fit_shoot가 채우고 out_dir/label_nudge.json에 적는다)
CURRENT = None     # 지금 그리는 그림 파일 이름
AXIS_LABELS = {"x", "y", r"\mathrm{O}"}   # 약속된 자리라 옮기지 않는 글자

DASH = 'stroke-dasharray="5,4"'                      # 점선(보조선·정의역 밖 곡선)
GRID = 'stroke-dasharray="3,3" stroke-opacity="0.55"'  # 모눈(연한 점선)

# 색칠은 회색 대신 연한 색
PINK, GREEN, SKY, LAVENDER, YELLOW = "#ffd9e6", "#dcf3d2", "#d6ecfb", "#e8defa", "#fff3bf"
# 정육면체 세 면: 연한 하늘색 한 색에 명도만 다르게
CUBE_TOP, CUBE_LEFT, CUBE_RIGHT = "#ebf6fd", "#d6ecfb", "#c1e1f7"

# 뒤가 오목하고 긴 화살표 머리(기준 그림 axes_example.png를 픽셀 단위로 재어 맞춤: 길이 24, 반폭 9, 오목 3픽셀)
ARROW = ('<marker id="ar" viewBox="0 0 13 10" refX="12" refY="5" markerWidth="9.1" markerHeight="7" orient="auto">'
         '<path d="M13,5 L0.5,0.3 L2.5,5 L0.5,9.7 z" fill="#000"/></marker>')

KATEX = os.environ.get("KATEX_DIR")
CHROME = os.environ.get("CHROME")


def _katex_links():
    if KATEX:
        base = "file://" + KATEX
    else:
        base = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist"
    return '<link rel="stylesheet" href="%s/katex.min.css"><script src="%s/katex.min.js"></script>' % (base, base)


def page(svg, labels, w, h):
    """labels: [(x, y, tex, size, anchor)]. anchor는 글자 상자의 기준점: 가로 l/c/r + 세로 t/c/b (예: 'rt')
    글씨 크기는 FONT로 통일한다(size가 FONT보다 훨씬 큰 경우만 그대로). 분수는 \\dfrac로 바꿔 숫자가 작아지지 않게 한다."""
    divs = []
    nudge = NUDGE.get(CURRENT, {})
    for i, lab in enumerate(labels):
        x, y, tex, size, anc = lab[:5]
        tag = lab[5] if len(lab) > 5 else ""
        fixed = {"dim": "1", "cut": "2"}.get(tag, "")    # dim: 길이 점선을 끊은 자리, cut: 곡선을 끊은 자리(벤 다이어그램 이름) — 옮기지 않음
        dx, dy = nudge.get(str(i), (0, 0))
        x, y = x + dx, y + dy
        size = size if size > FONT + 4 else FONT
        tex = tex.replace(r"\dfrac", r"\frac").replace(r"\frac", r"\dfrac")
        tx = {"c": "-50%", "l": "0", "r": "-100%"}[anc[0]]
        ty = {"c": "-50%", "t": "0", "b": "-100%"}[anc[1] if len(anc) > 1 else "c"]
        nrm = lab[6] if len(lab) > 6 else None          # 길이 글자를 옮겨도 되는 방향(호 바깥쪽)
        divs.append('<div class="lb" style="left:%.1fpx;top:%.1fpx;font-size:%dpx;transform:translate(%s,%s)" data-tex="%s" data-i="%d"%s%s></div>'
                    % (x, y, size, tx, ty, escape(tex, quote=True), i, ' data-fixed="%s"' % fixed if fixed else "",
                       ' data-n="%.3f,%.3f"' % nrm if nrm else ""))
    return """<!doctype html><html><head><meta charset="utf-8">%s
<style>body{margin:0;background:#fff}#fig{position:relative;width:%dpx;height:%dpx;background:#fff}
.lb{position:absolute;white-space:nowrap;line-height:1}</style></head><body>
<div id="fig">%s%s</div>
<script>document.querySelectorAll('.lb').forEach(e=>katex.render(e.dataset.tex,e,{throwOnError:true}))</script>
</body></html>""" % (_katex_links(), w, h, svg, "".join(divs))


def shoot(html, w, h, out, scale=3):
    """HTML을 3배 해상도 PNG로 찍는다"""
    from playwright.sync_api import sync_playwright
    path = os.path.abspath(out) + ".html"
    open(path, "w", encoding="utf-8").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        pg.goto("file://" + path)
        pg.wait_for_function("document.querySelectorAll('.lb .katex').length === document.querySelectorAll('.lb').length")
        pg.wait_for_timeout(200)
        pg.locator("#fig").screenshot(path=out)
        b.close()
    os.remove(path)
    print("->", out)


def curve(f, x0, x1, P, n=200, extra=""):
    pts = ["%.1f,%.1f" % P(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return '<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>' % (
        " ".join(pts), STROKE, extra)


class Frame:
    """수학 좌표 -> 화면 좌표. xr/yr: 보이는 범위, sx/sy: 한 칸 픽셀, m=(왼, 위, 오른, 아래) 여백(px)"""

    def __init__(self, xr, yr, sx, sy, m):
        sx, sy = sx * ZOOM, sy * ZOOM
        self.xr, self.yr, self.sx, self.sy, self.m = xr, yr, sx, sy, m
        self.w = int((xr[1] - xr[0]) * sx + m[0] + m[2])
        self.h = int((yr[1] - yr[0]) * sy + m[1] + m[3])
        self.svg, self.labels = ["<defs>%s</defs>" % ARROW], []

    def P(self, x, y):
        return (self.m[0] + (x - self.xr[0]) * self.sx, self.m[1] + (self.yr[1] - y) * self.sy)

    def axes(self, xname="x", yname="y"):
        """x축·y축(보이는 범위 끝까지)과 x, y 글자. y는 y축 화살표 왼쪽(글자 윗끝 = 화살표 끝 높이),
        x는 x축 아래(글자 오른쪽 끝 = 화살표 끝 바로 왼쪽). 가로축이 t이면 axes("t")"""
        self.xaxis(self.xr[0], self.xr[1], xname)
        (ox, yb), (_, yt) = self.P(0, self.yr[0]), self.P(0, self.yr[1])
        self._axes = (len(self.svg) - 1, len(self.svg))        # render에서 원점 쪽 끝을 O 글자 바깥까지 늘림
        self.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                        % (ox, yb, ox, yt, AX))
        self.labels.append((ox - 10, yt + 3.7, yname, 22, "rc"))

    def xaxis(self, x0, x1, xname="x"):
        """x축만(그래프와 x축의 위치 관계 그림, 원본에 y축이 없는 그림 등)"""
        (a, y), (b, _) = self.P(x0, 0), self.P(x1, 0)
        self.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" marker-end="url(#ar)"/>'
                        % (a, y, b, y, AX))
        self.labels.append((b + 0.3, y + 1.1, xname, 22, "rt"))

    def curve(self, f, x0, x1, extra=""):
        self.svg.append(curve(f, x0, x1, self.P, extra=extra))

    def seg(self, p, q, wd=LN, extra=""):
        self.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s" stroke-linecap="round" %s/>'
                        % (self.P(*p) + self.P(*q) + (wd, extra)))

    def dashed(self, p, q):
        self.seg(p, q, 1.5, DASH)

    def polyline(self, pts, extra=""):
        """꺾은선 그래프(곡선과 같은 굵기 3.2). extra=DASH면 점선"""
        self.svg.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" %s/>'
                        % (" ".join("%.1f,%.1f" % self.P(*p) for p in pts), STROKE, extra))

    def grid(self, xs, ys, x0=0, y0=0):
        """모눈: x=xs의 세로선, y=ys의 가로선을 연한 점선으로(굵기 1.2)"""
        for x in xs:
            self.seg((x, y0), (x, max(ys)), 1.2, GRID)
        for y in ys:
            self.seg((x0, y), (max(xs), y), 1.2, GRID)

    def leader(self, p, q):
        """글자에서 가리키는 곳까지의 짧은 지시선(굵기 1.2). 글자를 둘 자리가 마땅치 않을 때"""
        self.seg(p, q, 1.2)

    def poly(self, pts, fill):
        """색칠(테두리 없음, 맨 아래 층)"""
        self.svg.insert(1, '<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%.1f,%.1f" % self.P(*p) for p in pts), fill))

    def lab(self, p, tex, anc, dx=0, dy=0, size=FONT):
        X, Y = self.P(*p)
        self.labels.append((X + dx, Y + dy, tex, size, anc))

    def pt(self, p, name, anc, dx, dy):
        """점 이름은 로만체(\\mathrm)"""
        self.lab(p, r"\mathrm{%s}" % name, anc, dx, dy)

    def _extend_axes(self):
        """약속: x축 왼쪽 끝·y축 아래쪽 끝은 원점 글자 O보다 더 나가게(AX_PAST px). 그림 밖으로 나가면 그림을 넓힌다."""
        ix, iy = getattr(self, "_axes", (None, None))
        if ix is None:
            return
        ox, oy = self.P(0, 0)
        ob = None
        for l in self.labels:
            if l[2] in ("O", r"\mathrm{O}") and abs(l[0] - ox) < 60 and abs(l[1] - oy) < 60:
                size = l[3] if l[3] > FONT + 4 else FONT
                w, h = 0.85 * size, 1.0 * size                    # KaTeX O 글자 상자(어림)
                fx = {"l": 0, "c": 0.5, "r": 1}[l[4][0]]
                fy = {"t": 0, "c": 0.5, "b": 1}[l[4][1] if len(l[4]) > 1 else "c"]
                ob = (l[0] - fx * w, l[1] - fy * h, l[0] - fx * w + w, l[1] - fy * h + h)
                break
        if ob is None:
            return
        rx = re.compile(r'x1="([-\d.]+)"')
        ry = re.compile(r'y1="([-\d.]+)"')
        xl = min(float(rx.search(self.svg[ix]).group(1)), ob[0] - AX_PAST, ox - AX_PAST)
        yb = max(float(ry.search(self.svg[iy]).group(1)), ob[3] + AX_PAST, oy + AX_PAST)
        self.svg[ix] = rx.sub('x1="%.1f"' % xl, self.svg[ix], 1)
        self.svg[iy] = ry.sub('y1="%.1f"' % yb, self.svg[iy], 1)
        dx = max(0.0, 4 - xl)
        if yb > self.h - 4:
            self.h = int(yb + 4)
        if dx:
            self.w = int(self.w + dx)
            self.svg = [self.svg[0], '<g transform="translate(%.1f,0)">' % dx] + self.svg[1:] + ["</g>"]
            self.labels = [(l[0] + dx,) + tuple(l[1:]) for l in self.labels]
        self._axes = (None, None)

    def render(self):
        self._extend_axes()
        svg = '<svg width="%d" height="%d" style="position:absolute;left:0;top:0">%s</svg>' % (self.w, self.h, "".join(self.svg))
        return page(svg, self.labels, self.w, self.h), self.w, self.h


def _fit(fn, target_w):
    G = globals()
    G["ZOOM"] = 1.0
    want = target_w / K_HWP / 3
    for _ in range(10):
        doc, w, h = fn()
        if abs(w - want) < 1:
            break
        G["ZOOM"] *= want / w
    return fn()


def _measure(html, w, h):
    """(선만 찍은 검은 픽셀 지도, [(글자 번호, tex, 옮기지 않음, 글자 모양 범위)])"""
    import io
    import numpy as np
    from PIL import Image
    from playwright.sync_api import sync_playwright
    path = os.path.abspath("_measure.html")
    open(path, "w", encoding="utf-8").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        pg.goto("file://" + path)
        pg.wait_for_function("document.querySelectorAll('.lb .katex').length === document.querySelectorAll('.lb').length")
        pg.wait_for_timeout(150)
        labs = pg.evaluate("""() => [...document.querySelectorAll('.lb')].map(e => {
            const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom, e.dataset.tex, +e.dataset.i, e.dataset.fixed || '', e.dataset.n || '']})""")
        pg.evaluate("() => document.querySelectorAll('#fig > svg').forEach(e => e.style.visibility='hidden')")
        lab_png = pg.locator("#fig").screenshot()
        pg.evaluate("() => { document.querySelectorAll('#fig > svg').forEach(e => e.style.visibility='visible');"
                    " document.querySelectorAll('.lb').forEach(e => e.style.visibility='hidden') }")
        st_png = pg.locator("#fig").screenshot()
        b.close()
    os.remove(path)
    st = np.array(Image.open(io.BytesIO(st_png)).convert("L")) < 150
    lb = np.array(Image.open(io.BytesIO(lab_png)).convert("L")) < 150
    out = []
    for x0, y0, x1, y1, tex, i, fixed, nrm in labs:
        ys, xs = np.nonzero(lb[max(0, int(y0)):int(y1) + 1, max(0, int(x0)):int(x1) + 1])
        if len(xs):
            if nrm:
                fixed += "@" + nrm
            out.append((i, tex, fixed, (int(x0) + xs.min(), int(y0) + ys.min(), int(x0) + xs.max(), int(y0) + ys.max())))
    I = np.pad(st.astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    return I, out


def _count(I, x0, y0, x1, y1):
    H, W = I.shape[0] - 1, I.shape[1] - 1
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W - 1, x1), min(H - 1, y1)
    return 0 if x0 > x1 or y0 > y1 else int(I[y1 + 1, x1 + 1] - I[y0, x1 + 1] - I[y1 + 1, x0] + I[y0, x0])


def _gap(I, b, limit=GAP + 4):
    for d in range(limit + 1):
        if _count(I, b[0] - d, b[1] - d, b[2] + d, b[3] + d):
            return d
    return limit + 1


def check_and_nudge(name, html, w, h):
    """글자와 선 사이가 GAP보다 좁은 글자를 가장 가까운 빈자리로 옮긴다(NUDGE). 남은 문제 목록을 돌려준다."""
    I, labs = _measure(html, w, h)
    bad = [(i, tex, fixed, box) for i, tex, fixed, box in labs if tex not in AXIS_LABELS and fixed != "2" and _gap(I, box) < GAP]
    boxes = {i: box for i, tex, fixed, box in labs}
    nud = NUDGE.setdefault(name, {})
    cands = sorted(((dx, dy) for dx in range(-REACH, REACH + 1) for dy in range(-REACH, REACH + 1)),
                   key=lambda t: t[0] * t[0] + t[1] * t[1])
    left = [(tex, "그림 밖으로 나감: 그 쪽 여백을 늘린다") for i, tex, fixed, box in labs
            if box[0] < 2 or box[1] < 2 or box[2] > w - 3 or box[3] > h - 3]
    for i, tex, fixed, box in bad:
        others = [bx for j, bx in boxes.items() if j != i]
        if fixed:
            if "@" not in fixed:
                left.append((tex, "길이 점선 글자: 점선을 더 휘게 하거나 끊는 길이를 늘린다"))
                continue
            # 길이 글자는 호 바깥쪽(선분·원에서 멀어지는 쪽)으로만 옮긴다
            ux, uy = map(float, fixed.split("@")[1].split(","))
            mv = [(round(ux * t), round(uy * t)) for t in range(1, 11)]   # 점선에서 떨어져 보이지 않게 10px까지
        else:
            mv = cands
        for dx, dy in mv:
            nb = (box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy)
            if nb[0] < 2 or nb[1] < 2 or nb[2] > w - 3 or nb[3] > h - 3 or _gap(I, nb) < GAP:
                continue
            if any(not (nb[2] + 4 < o[0] or o[2] + 4 < nb[0] or nb[3] + 4 < o[1] or o[3] + 4 < nb[1]) for o in others):
                continue
            ox, oy = nud.get(str(i), (0, 0))
            nud[str(i)] = [ox + dx, oy + dy]
            boxes[i] = nb
            break
        else:
            left.append((tex, "옮길 자리가 없음: 그림 여백이나 글자 위치를 손으로 고친다"))
    return bad, left


def fit_shoot(name, fn, target_w=None, out_dir=".", fix=True):
    """문서 폭 target_w(HWPUNIT)일 때 PNG 1픽셀 = K_HWP가 되도록 ZOOM만 맞춰 찍는다.
    결과 PNG의 CSS 폭 = target_w / K_HWP / 3 (3배 해상도). 글자·화살표는 픽셀 크기 그대로라 모든 그림에서 같아 보인다.
    target_w를 주지 않으면 그림의 긴 변이 LONG_SIDE(약 10000 HWPUNIT)가 되도록 폭을 정한다(도형 크기와 글씨 비율 통일).
    fix=True이면 글자와 선 사이 간격(GAP)을 검사해 붙은 글자를 옮기고(out_dir/label_nudge.json에 저장) 찍는다.
    돌려주는 값: 문서에 넣을 폭(HWPUNIT)"""
    import json
    global CURRENT
    CURRENT = name
    nf = os.path.join(out_dir, "label_nudge.json")
    if os.path.exists(nf):
        NUDGE.update(json.load(open(nf, encoding="utf-8")))
    if target_w is None:                      # 긴 변을 LONG_SIDE로
        target_w = LONG_SIDE
        for _ in range(6):
            doc, w, h = _fit(fn, target_w)
            long_side = max(w, h) * 3 * K_HWP
            if abs(long_side - LONG_SIDE) < 60:
                break
            target_w *= LONG_SIDE / long_side
        target_w = int(round(target_w / 100.0) * 100)
    doc, w, h = _fit(fn, target_w)
    if fix:
        for _ in range(3):
            bad, left = check_and_nudge(name, doc, w, h)
            if not bad:
                break
            doc, w, h = _fit(fn, target_w)
        for tex, why in left:
            print("  [그림 검사] %s: %s — %s" % (name, tex, why))
        json.dump(NUDGE, open(nf, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    shoot(doc, w, h, os.path.join(out_dir, name))
    long_side = max(w, h) * 3 * K_HWP
    if not (0.89 * LONG_SIDE <= long_side <= 1.1 * LONG_SIDE):
        print("  [그림 검사] %s: 긴 변 %d HWPUNIT (약속 %d 안팎; 넓은 개념 그림 등만 예외)" % (name, long_side, LONG_SIDE))
    G = globals()
    G["ZOOM"] = 1.0
    CURRENT = None
    return target_w


def roots(f, lo, hi, v, n=4000):
    """f(x)=v인 x (구간 [lo, hi]에서 부호 바뀜으로 찾음). 곡선을 보이는 높이 v에서 끊을 때 쓴다"""
    out, xs = [], [lo + (hi - lo) * i / n for i in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        if (f(a) - v) * (f(b) - v) <= 0:
            for _ in range(60):
                c = (a + b) / 2
                if (f(a) - v) * (f(c) - v) <= 0:
                    b = c
                else:
                    a = c
            out.append((a + b) / 2)
    return out


def dot(F, p, r=3.5):
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="#000"/>' % (F.P(*p) + (r,)))


def right_mark(F, v, p, q, k=0.06):
    """꼭짓점 v에서 v->p, v->q 방향의 직각 표시 (k: 수학 좌표 길이)"""
    def u(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy)
        return dx / n, dy / n
    a, b = u(v, p), u(v, q)
    p1 = (v[0] + a[0] * k, v[1] + a[1] * k)
    p2 = (p1[0] + b[0] * k, p1[1] + b[1] * k)
    p3 = (v[0] + b[0] * k, v[1] + b[1] * k)
    F.svg.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.6"/>'
                 % (F.P(*p1) + F.P(*p2) + F.P(*p3)))


def vis_len(tex):
    """TeX 글자의 보이는 글자 수(√는 두 글자, 다른 TeX 명령은 한 글자)"""
    v = re.sub(r"\\sqrt", "xx", tex)
    v = re.sub(r"\\(pi|alpha|beta|theta|circ)", "x", v)
    v = re.sub(r"\\(mathrm|dfrac|frac)", "", v)
    return max(1, len(re.sub(r"\\[A-Za-z]+|[{}^_ ]", "", v)))


def vis_w(tex, size):
    """TeX 글자의 대략의 폭(px): 대문자 0.75, 그 밖 0.6 글자 크기"""
    v = re.sub(r"\\sqrt", "q", tex)
    v = re.sub(r"\\(pi|alpha|beta|theta|circ)", "x", v)
    v = re.sub(r"\\(mathrm|dfrac|frac)", "", v)
    v = re.sub(r"\\[A-Za-z]+|[{}^_ ]", "", v) or "x"
    return sum(0.75 if c.isupper() else 0.85 if c == "q" else 0.6 for c in v) * size


def vis_h(tex, size):
    """TeX 글자의 대략의 높이(px): √는 윗줄까지 더 높다"""
    return size * (1.1 if "sqrt" in tex else 0.85)


def label_box(l, k=1.0):
    """F.labels의 한 글자 (x, y, tex, size, anc, ...) → 대략의 상자 (x0, y0, x1, y1)"""
    x, y, tex, size = l[0], l[1], l[2], l[3] * k
    w, h = vis_w(tex, size), vis_h(tex, size)
    if "dfrac" in tex or "frac" in tex:
        w, h = w / 2, h * 2
    anc = l[4] if len(l) > 4 else "cc"
    x0 = {"l": x, "r": x - w}.get(anc[0], x - w / 2)
    y0 = {"t": y, "b": y - h}.get(anc[1] if len(anc) > 1 else "c", y - h / 2)
    return (x0, y0, x0 + w, y0 + h)


def dim_bulge(n):
    """길이 표시 호가 선분에서 떨어지는 기본 정도(px). 짧은 선분은 길이의 0.2배,
    길수록 덜 휘어 선분에서 너무 떨어지지 않게 2.2√n으로 묶는다(n≈121px부터; 2026-12-05 사용자
    '점선이 길어질수록 곡률이 작아야해 선과 너무 떨어지지 않게')."""
    return max(16.0, min(0.2 * n, 2.2 * math.sqrt(n)))


def dim_arc(F, p, q, label, side, bulge=16, size=FONT, gap=6, cut=True, clear=0, lab_scale=1.0):
    """선분 pq의 길이 표시: side 쪽(+1/-1)으로 휜 점선 호를 긋는다.
    약속: 점선의 가운데를 끊고 그 끊은 자리에 길이를 쓴다(cut=True, 기본).
    bulge는 호가 선분에서 떨어지는 정도(픽셀). 글자가 다른 점 이름·선과 붙으면 bulge를 키운다(보통 16~46).
    cut=False는 예전 모양(끊지 않은 호 바깥에 글자)으로, 새 그림에는 쓰지 않는다."""
    (x1, y1), (x2, y2) = F.P(*p), F.P(*q)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    nx, ny = -dy / n * side, dx / n * side
    nv = vis_len(label)
    lw, lh = vis_w(label, size), vis_h(label, size)
    ext = abs(nx) * lw / 2 + abs(ny) * lh / 2           # 글자 상자가 호의 법선 방향으로 차지하는 반쪽
    # 짧은 선분은 0.2배, 길수록 덜 휘게(dim_bulge). 다만 호 위의 글자가 선분(원의 현이면 원, clear)에 닿지 않게 띄운다
    bulge = max(bulge, dim_bulge(n), ext + 10, clear + ext + 8 if clear else 0)
    # 이미 놓인 점 이름 등과 글자·점선이 겹치면 겹치지 않을 때까지 조금씩 더 휘게(최대 +80px)
    boxes = [label_box(l, lab_scale) for l in F.labels if not (len(l) > 5 and l[5] == "dim")]

    def hit(bx, mg):
        return any(bx[0] - mg < b[2] and b[0] < bx[2] + mg and bx[1] - mg < b[3] and b[1] < bx[3] + mg for b in boxes)
    base = bulge
    lo = max(16.0, ext + 10, clear + ext + 8 if clear else 0)   # 이보다 덜 휘면 글자가 선분(원)에 닿음

    def cost(bg):                                    # 겹침 수(글자 3, 점선 점 1)
        ccx, ccy = mx + nx * 2 * bg, my + ny * 2 * bg
        ax, ay = mx + nx * bg, my + ny * bg
        c = 3 if hit((ax - lw / 2, ay - lh / 2, ax + lw / 2, ay + lh / 2), 6) else 0
        for i in range(4, 97, 2):
            t = i / 100
            px = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * ccx + t * t * x2
            py = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * ccy + t * t * y2
            if math.hypot(px - x1, py - y1) < 14 or math.hypot(px - x2, py - y2) < 14:
                continue
            if abs(px - ax) < lw / 2 + 12 and abs(py - ay) < lh / 2 + 12:   # 끊는 자리
                continue
            c += 1 if hit((px, py, px, py), 5) else 0
        return c
    # 기본 휨에서 가까운 것부터(덜 휘게 −40px ~ 더 휘게 +100px) 겹침이 없는 휨을, 없으면 겹침이 가장 적은 휨을
    cands = [base + e for e in sorted(range(-40, 104, 4), key=lambda e: (abs(e), e)) if base + e >= lo]
    best = None
    for bg in cands:
        c = cost(bg)
        if best is None or c < best[0]:
            best = (c, bg)
        if c == 0:
            break
    bulge = best[1] if best else base
    cx, cy = mx + nx * 2 * bulge, my + ny * 2 * bulge
    dash = 'fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5,4"'
    if not cut:
        F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" %s/>' % (x1, y1, cx, cy, x2, y2, dash))
        lx, ly = mx + nx * (bulge + gap), my + ny * (bulge + gap)
        anc = ("l" if nx > 0.5 else "r" if nx < -0.5 else "c") + ("t" if ny > 0.5 else "b" if ny < -0.5 else "c")
        F.labels.append((lx, ly, label, size, anc))
        return

    def B(t):
        return ((1 - t) ** 2 * x1 + 2 * t * (1 - t) * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * cy + t * t * y2)

    M = B(0.5)
    # 끊는 자리: 글자 상자(어림)에서 CUTGAP px 안에 드는 점선을 지운다(호가 비스듬해도 글자 모서리와 띄움)
    N = max(80, int(n / 2))
    _cut_runs(F, [B(i / N) for i in range(N + 1)], M, lw, lh, dash, boxes)
    F.labels.append((M[0], M[1], label, size, "cc", "dim", (nx, ny)))

CUTGAP = 12        # 길이 글자 상자와 끊은 점선 끝 사이(px)


def _cut_runs(F, pts, c, lw, lh, dash, others=()):
    """점들 pts를 이은 점선을 긋되, 가운데 c의 글자 상자(lw×lh)에서 CUTGAP 안에 드는 부분은 끊는다.
    others(이미 놓인 점 이름 등의 상자)에 CUTGAP−4 안으로 다가가는 부분도 끊는다(점선이 글자를 지나지 않게)"""
    def bd(x, y, b):
        return math.hypot(max(b[0] - x, 0, x - b[2]), max(b[1] - y, 0, y - b[3]))
    runs, cur = [], []
    for x, y in pts:
        ddx, ddy = max(abs(x - c[0]) - lw / 2, 0), max(abs(y - c[1]) - lh / 2, 0)
        if math.hypot(ddx, ddy) < CUTGAP or any(bd(x, y, b) < CUTGAP - 4 for b in others):
            if cur:
                runs.append(cur); cur = []
        else:
            cur.append((x, y))
    if cur:
        runs.append(cur)
    for r in runs:
        if len(r) > 1:
            F.svg.append('<polyline points="%s" %s/>' % (" ".join("%.1f,%.1f" % t for t in r), dash))


def dim_circ(F, O, R, p, q, label, ref, size=FONT, lab_scale=1.0, near=14):
    """원 위의 두 점 p, q 사이의 길이(현의 길이) 표시: 원 바깥의 매끈한 점선 원호 하나.
    p, q를 지나고, 직선 pq에 대하여 ref의 반대쪽 원호보다 조금 더 휘어 그 바깥을 지난다(울퉁불퉁하지 않게).
    꼭대기(원호 가운데에서 지름 방향 바깥)를 끊고 길이를 쓴다. 꼭대기와 원 사이는 글자가 원에 닿지 않을 만큼만
    (2026-12-05 사용자: 원을 따라 바깥에, 점선은 한 번에 휜 호로)."""
    ox, oy = F.P(*O)
    rr = abs(F.P(O[0] + R, O[1])[0] - ox)
    (x1, y1), (x2, y2), (rx, ry) = F.P(*p), F.P(*q), F.P(*ref)
    a1, a2 = math.atan2(y1 - oy, x1 - ox), math.atan2(y2 - oy, x2 - ox)
    d = (a2 - a1) % (2 * math.pi)
    nx, ny = -(y2 - y1), x2 - x1                     # 현 pq의 법선
    side_ref = nx * (rx - x1) + ny * (ry - y1)
    am = a1 + d / 2
    if (nx * (ox + rr * math.cos(am) - x1) + ny * (oy + rr * math.sin(am) - y1)) * side_ref > 0:
        d -= 2 * math.pi                             # 다른 쪽 원호로
    am = a1 + d / 2
    ux, uy = math.cos(am), math.sin(am)
    lw, lh = vis_w(label, size), vis_h(label, size)
    ext = abs(ux) * lw / 2 + abs(uy) * lh / 2        # 글자 상자의 지름 방향 반쪽
    boxes = [label_box(l, lab_scale) for l in F.labels if not (len(l) > 5 and l[5] == "dim")]

    def hit(bx, mg):
        return any(bx[0] - mg < b[2] and b[0] < bx[2] + mg and bx[1] - mg < b[3] and b[1] < bx[3] + mg for b in boxes)
    def arc_pts(Lx, Ly):                             # 세 점 p, (Lx, Ly), q를 지나는 원호
        ax_, ay_, bx_, by_, cx_, cy_ = x1, y1, Lx, Ly, x2, y2
        dd = 2 * (ax_ * (by_ - cy_) + bx_ * (cy_ - ay_) + cx_ * (ay_ - by_))
        if abs(dd) < 1e-9:
            return [(x1 + (x2 - x1) * i / 100, y1 + (y2 - y1) * i / 100) for i in range(101)]
        qx = ((ax_ ** 2 + ay_ ** 2) * (by_ - cy_) + (bx_ ** 2 + by_ ** 2) * (cy_ - ay_) + (cx_ ** 2 + cy_ ** 2) * (ay_ - by_)) / dd
        qy = ((ax_ ** 2 + ay_ ** 2) * (cx_ - bx_) + (bx_ ** 2 + by_ ** 2) * (ax_ - cx_) + (cx_ ** 2 + cy_ ** 2) * (bx_ - ax_)) / dd
        rq = math.hypot(x1 - qx, y1 - qy)
        b1, bm, b2 = (math.atan2(y - qy, x - qx) for x, y in ((x1, y1), (Lx, Ly), (x2, y2)))
        e = (b2 - b1) % (2 * math.pi)
        if (bm - b1) % (2 * math.pi) > e:            # 꼭대기를 지나는 쪽으로
            e -= 2 * math.pi
        N = max(80, int(abs(e) * rq / 2))
        return [(qx + rq * math.cos(b1 + e * i / N), qy + rq * math.sin(b1 + e * i / N)) for i in range(N + 1)]

    def arc_hits(pts):                               # 호가 (양 끝 30px 밖에서) 다른 글자 상자에 CUTGAP보다 가까이 가는가
        for x, y in pts:
            if math.hypot(x - x1, y - y1) < 30 or math.hypot(x - x2, y - y2) < 30:
                continue
            for b in boxes:
                if math.hypot(max(b[0] - x, 0, x - b[2]), max(b[1] - y, 0, y - b[3])) < CUTGAP:
                    return True
        return False
    # 꼭대기를 원에서 띄우는 거리: 글자가 원에 닿지 않을 만큼부터, 호가 원 옆의 점 이름 바깥을 돌 때까지 늘린다
    # (2026-12-05 사용자 'D를 원 옆에 하고 점선을 바깥쪽에 오게해')
    # 긴 호는 원과 가까운 구간이 길어 보이므로 원호 길이에 비례해 더 띄운다(사용자 '점선이 원과 너무 가까워', 고난도 9번 7)
    base = max(near, ext + GAP + 4, 0.075 * abs(d) * rr)
    lift = None
    for extra in range(0, 124, 4):
        Lx, Ly = ox + (rr + base + extra) * ux, oy + (rr + base + extra) * uy
        if hit((Lx - lw / 2, Ly - lh / 2, Lx + lw / 2, Ly + lh / 2), 6) or arc_hits(arc_pts(Lx, Ly)):
            continue
        lift = base + extra
        break
    if lift is None:                                 # 다 걸리면 글자만 피하고 걸리는 점선은 끊는다
        lift = base
        for extra in range(0, 44, 4):
            Lx, Ly = ox + (rr + base + extra) * ux, oy + (rr + base + extra) * uy
            if not hit((Lx - lw / 2, Ly - lh / 2, Lx + lw / 2, Ly + lh / 2), 6):
                lift = base + extra
                break
    Lx, Ly = ox + (rr + lift) * ux, oy + (rr + lift) * uy
    pts = arc_pts(Lx, Ly)
    dash = 'fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="5,4"'
    _cut_runs(F, pts, (Lx, Ly), lw, lh, dash, boxes)
    F.labels.append((Lx, Ly, label, size, "cc", "dim", (ux, uy)))


# ---------------------------------------------------------------- 대응 그림(화살표 그림)
MAP_ARROW = ('<marker id="am" viewBox="0 0 13 10" refX="12" refY="5" markerWidth="7.8" markerHeight="6" orient="auto">'
             '<path d="M13,5 L0.5,0.3 L2.5,5 L0.5,9.7 z" fill="#000"/></marker>')


def mapping(xs, ys, f, nameX="X", nameY="Y", fname="f", s=46):
    """집합 X에서 Y로의 대응 그림. xs, ys: 원소(글자) 목록, f: {x원소: y원소}.
    타원 테두리 2.0, 원소 글자는 타원 가운데, 화살표는 가는 선(1.5)과 작은 화살촉, 위에 X —f→ Y"""
    n = max(len(xs), len(ys))
    top = n - 1
    F = Frame((-0.9, 4.9), (-0.9, top + 1.9), s, s, (12, 12, 12, 12))
    F.svg.append("<defs>%s</defs>" % MAP_ARROW)
    for cx, items in ((0, xs), (4, ys)):
        X, Y = F.P(cx, top / 2)
        F.svg.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#000" stroke-width="2.0"/>'
                     % (X, Y, 0.75 * F.sx, (top / 2 + 0.75) * F.sy))
    yx = lambda items, k: top / 2 + (len(items) - 1) / 2 - k        # 원소가 적은 쪽은 가운데로 모은다
    for k, e in enumerate(xs):
        F.lab((0, yx(xs, k)), str(e), "cc")
    for k, e in enumerate(ys):
        F.lab((4, yx(ys, k)), str(e), "cc")
    for a_, b_ in f.items():
        (X0, Y0), (X1, Y1) = F.P(0.3, yx(xs, xs.index(a_))), F.P(3.7, yx(ys, ys.index(b_)))
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.5" marker-end="url(#am)"/>' % (X0, Y0, X1, Y1))
    yt = top + 1.3
    F.lab((0, yt), nameX, "cc", 0, 0, 23); F.lab((4, yt), nameY, "cc", 0, 0, 23)
    (X0, Y0), (X1, Y1) = F.P(0.7, yt), F.P(3.3, yt)
    F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.5" marker-end="url(#am)"/>' % (X0, Y0, X1, Y1))
    F.lab((2, yt), fname, "cb", 0, -6)
    return F.render()


# ---------------------------------------------------------------- 벤 다이어그램
VENN_GAP = 15      # 이름을 넣으려고 끊는 곡선의 반쪽 길이(px)


def _path(F, pts, wd=STROKE):
    d = "M" + " L".join("%.1f,%.1f" % F.P(*p) for p in pts)
    F.svg.append('<path d="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (d, wd))


def venn_set(F, cx, cy, rx, ry, name, ang=90, gap=VENN_GAP, size=21):
    """집합(원·타원). ang(도) 자리의 곡선을 끊고 그 자리에 이름을 쓴다. 이름은 이탤릭(그대로 A, B)"""
    n = 720
    pts = [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    lx, ly = cx + rx * math.cos(math.radians(ang)), cy + ry * math.sin(math.radians(ang))
    LX, LY = F.P(lx, ly)
    keep, segs = [], []
    for p in pts:
        X, Y = F.P(*p)
        if math.hypot(X - LX, Y - LY) < gap:
            if keep:
                segs.append(keep); keep = []
        else:
            keep.append(p)
    if keep:
        segs.append(keep)
    if len(segs) > 1 and segs[0][0] == pts[0] and segs[-1][-1] == pts[-1]:
        segs[0] = segs[-1] + segs[0]; segs.pop()
    for sg in segs:
        _path(F, sg)
    F.labels.append(F.P(lx, ly) + (name, size, "cc", "cut"))


def venn_universe(F, x0, y0, x1, y1, name="U", lx=None, r=0.35, gap=VENN_GAP, size=21):
    """전체집합: 모서리가 둥근 직사각형, 위 변 왼쪽을 끊고 그 자리에 U"""
    lx = x0 + 0.9 if lx is None else lx
    g = gap / F.sx
    pts = [(lx + g, y1), (x1 - r, y1)]
    for c0, c1, a0 in (((x1 - r), (y1 - r), 90), ((x1 - r), (y0 + r), 0), ((x0 + r), (y0 + r), -90), ((x0 + r), (y1 - r), 180)):
        for k in range(10):
            a = math.radians(a0 - 90 * k / 9)
            pts.append((c0 + r * math.cos(a), c1 + r * math.sin(a)))
    pts.append((lx - g, y1))
    _path(F, pts)
    F.labels.append(F.P(lx, y1) + (name, size, "cc", "cut"))


if __name__ == "__main__":
    # 시험: 두 점 (-2, 0), (3, 0)을 지나는 포물선과 직사각형 길이 표시
    def fig_graph():
        f = lambda t: 0.5 * (t + 2) * (t - 3)
        F = Frame((-3.6, 4.6), (-3.6, 2.6), 34, 34, (20, 12, 70, 12))
        F.axes()
        F.curve(f, roots(f, -6, 0.5, 2.3)[0], roots(f, 0.5, 7, 2.3)[0])
        F.pt((0, 0), "O", "rt", -4, 4)
        F.lab((-2, 0), "-2", "rt", -3, 4); F.lab((3, 0), "3", "lt", 3, 4)
        x1 = roots(f, 0.5, 7, 2.3)[0]
        F.lab((x1, 2.3), r"y=f(x)", "lc", 6, 4)
        return F.render()

    def fig_rect():
        F = Frame((-0.5, 8.5), (-0.5, 5.5), 30, 30, (90, 30, 40, 90))
        A, B, C, D = (0, 4), (0, 0), (7, 0), (7, 4)
        F.poly([A, B, C, D], SKY)
        for p, q in ((A, B), (B, C), (C, D), (D, A)):
            F.seg(p, q)
        right_mark(F, B, A, C, 0.45)
        F.pt(A, "A", "rb", -4, -4); F.pt(B, "B", "rt", -4, 4); F.pt(C, "C", "lt", 4, 4); F.pt(D, "D", "lb", 4, -4)
        dim_arc(F, B, C, "7", 1, 22)
        dim_arc(F, B, A, "4", -1, 22)
        return F.render()

    # 폭을 주지 않으면 긴 변이 LONG_SIDE(10000 HWPUNIT)가 되도록 맞추고, 글자-선 간격을 검사해 붙은 글자를 옮긴다
    print("문서 폭", fit_shoot("example_graph.png", fig_graph))
    print("문서 폭", fit_shoot("example_rect.png", fig_rect))

    def fig_venn():
        F = Frame((-0.3, 10.3), (-0.3, 7.5), 40, 40, (12, 12, 12, 12))
        venn_universe(F, 0, 0, 10, 7)
        venn_set(F, 3.8, 3.4, 2.2, 2.2, "A", 100)
        venn_set(F, 6.2, 3.4, 2.2, 2.2, "B", 80)
        return F.render()
    print("문서 폭", fit_shoot("example_venn.png", fig_venn))
    print("문서 폭", fit_shoot("example_map.png", lambda: mapping([1, 2, 3, 4], [1, 2, 3, 4], {1: 4, 2: 1, 3: 2, 4: 3}, "X", "X"), 7000))
