# -*- coding: utf-8 -*-
"""mathfig에 더해 쓰는 도우미 (CLIMATH(c) 공통수학2 2~11단원 작업에서 정한 약속, 2026-12-04).
- bold(fn): 문제 그림용 — 글씨 1.6배, 선 굵기·점선 무늬 1.4배(화살촉은 선 굵기를 따라 커짐)
- graph(F, f, x0, x1, dashed): 보이는 y 범위 안만 그리는 곡선(점근선 근처에서 끊김)
- sq(F, a, b, p, q, x0, x1, dashed): 무리함수 y=a√(b(x−p))+q (끝점 근처를 고르게)
- pointer(F, s, t, bend): 글자에서 점까지 굽은 지시선(굵기 1.2, 작은 화살촉)
- O(F, anc, dx, dy): 원점 O (기본 3사분면 = 왼쪽 아래)
- R_END=4.2 (그래프 끝점·지나는 점), R_POINT=8.4 (점으로 된 그래프의 점)
"""
import math, re
import mathfig as M
from mathfig import Frame, DASH

R_END, R_POINT = 4.2, 8.4
PROB_FS, PROB_KW = 1.6, 1.4
POINT_ARROW = ('<marker id="ap" viewBox="0 0 13 10" refX="12" refY="5" markerWidth="5.2" markerHeight="4" orient="auto">'
               '<path d="M13,5 L0.5,0.3 L2.5,5 L0.5,9.7 z" fill="#000"/></marker>')


def O(F, anc="rt", dx=-5, dy=5):
    F.pt((0, 0), "O", anc, dx, dy)


def bold(fn, fs=PROB_FS, kw=PROB_KW):
    """그림 함수 fn을 감싸 글씨 fs배, 선 kw배로. FIGS에 bold(fig)처럼 넣는다(해설 그림에는 쓰지 않음)"""
    def wd(m):
        return 'stroke-width="%g"' % round(float(m.group(1)) * kw, 2)

    def da(m):
        return 'stroke-dasharray="%s"' % ",".join("%g" % round(float(t) * kw, 2) for t in m.group(1).split(","))

    def g():
        orig, oinit = Frame.render, Frame.__init__

        def init(self, xr, yr, sx, sy, m):
            oinit(self, xr, yr, sx, sy, (m[0], m[1] + 10, m[2], m[3]))      # 커진 y 글자가 위로 넘치지 않게 위 여백 +10px

        def r(self):
            self.svg = [re.sub(r'stroke-dasharray="([\d.,]+)"', da, re.sub(r'stroke-width="([\d.]+)"', wd, e)) for e in self.svg]
            out = []
            for l in self.labels:
                x, y = l[0], l[1]
                if l[2] == "y" and l[4] == "rc":     # 축 이름 y: 굵어진 화살촉만큼 왼쪽으로, 글자 윗끝 = 화살표 끝 유지
                    x -= 3.5 * M.AX * (kw - 1); y += 3.7 * (fs - 1)
                out.append((x, y, l[2], l[3] * fs) + tuple(l[4:]))
            self.labels = out
            return orig(self)
        odim = M.dim_arc

        def dim(F, p, q, label, side, bulge=16, size=M.FONT, gap=6, cut=True, clear=0, lab_scale=1.0):
            # 글자가 fs배로 커지므로 점선을 끊는 길이·겹침 검사도 커진 글자로 잰다(점선이 글자에 붙지 않게)
            n = len(F.labels)
            odim(F, p, q, label, side, bulge, size * fs, gap, cut, clear, lab_scale * fs)
            F.labels[n:] = [(l[0], l[1], l[2], l[3] / fs) + tuple(l[4:]) for l in F.labels[n:]]
        ocirc = M.dim_circ

        def circ(F, O, R, p, q, label, ref, size=M.FONT, lab_scale=1.0, near=14):
            n = len(F.labels)
            ocirc(F, O, R, p, q, label, ref, size * fs, lab_scale * fs, near)
            F.labels[n:] = [(l[0], l[1], l[2], l[3] / fs) + tuple(l[4:]) for l in F.labels[n:]]
        Frame.render, Frame.__init__, M.dim_arc, M.dim_circ = r, init, dim, circ
        try:
            return fn()
        finally:
            Frame.render, Frame.__init__, M.dim_arc, M.dim_circ = orig, oinit, odim, ocirc
    g.__name__ = fn.__name__
    return g


def graph(F, f, x0, x1, dashed=False, n=400):
    """y=f(x)를 x0~x1에서, 보이는 y 범위 안만 그린다(곡선 굵기). dashed면 점선"""
    lo, hi = F.yr
    run, runs = [], []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; y = f(x)
        if lo <= y <= hi:
            run.append((x, y))
        elif run:
            runs.append(run); run = []
    if run:
        runs.append(run)
    for r in runs:
        if len(r) > 1:
            F.polyline(r, DASH if dashed else "")


def sq(F, a, b, p, q, x0, x1, dashed=False, n=600):
    """y=a√(b(x−p))+q 를 x0~x1(정의역 안)에서. s=√(b(x−p))로 나눠 끝점 근처도 매끈하게"""
    s0, s1 = math.sqrt(max(0.0, b * (x0 - p))), math.sqrt(max(0.0, b * (x1 - p)))
    lo, hi = F.yr
    run, runs = [], []
    for i in range(n + 1):
        s = s0 + (s1 - s0) * i / n
        x, y = p + s * s / b, a * s + q
        if lo <= y <= hi:
            run.append((x, y))
        elif run:
            runs.append(run); run = []
    if run:
        runs.append(run)
    for r in runs:
        if len(r) > 1:
            F.polyline(r, DASH if dashed else "")


def pointer(F, s, t, bend=0.3, gap=4):
    """굽은 지시선: 글자 쪽 s(화면 px)에서 점 t(수학 좌표)까지, 끝에 작은 화살촉"""
    if not any('id="ap"' in e for e in F.svg):
        F.svg.append("<defs>%s</defs>" % POINT_ARROW)
    (x0, y0), (x1, y1) = s, F.P(*t)
    d = math.hypot(x1 - x0, y1 - y0)
    x1, y1 = x1 - (x1 - x0) / d * gap, y1 - (y1 - y0) / d * gap
    cx, cy = (x0 + x1) / 2 - (y1 - y0) * bend, (y0 + y1) / 2 + (x1 - x0) * bend
    F.svg.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.2" marker-end="url(#ap)"/>'
                 % (x0, y0, cx, cy, x1, y1))
