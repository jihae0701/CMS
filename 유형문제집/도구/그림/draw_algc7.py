# -*- coding: utf-8 -*-
"""CLIMATH(c) 대수 7단원 '삼각함수의 활용' 그림 다시 그리기 (2026-12-05).
문서 속 그림 34개(image2~35, 로고 image1 제외)를 그림 규칙(그림규칙/math-figure-rules)대로 다시 그림.
python 도구/그림/draw_algc7.py [파일 …]   (KATEX_DIR 필요) → 도구/그림/algc7_iNN.png, 문서 폭·그림 이름은 algc7_widths.json
- 값은 문제·해설의 값을 따름. 원본 그림의 배치(꼭짓점 위치·색칠)를 따르되 길이는 휜 점선 호, 원의 현은 원 바깥의 원호(dim_circ),
  한 그림의 각 표시 호는 같은 반지름, 각 글자는 호 바로 바깥. 문제 그림은 글씨 1.6배·선 1.4배(extras.bold), 해설 그림은 기본 크기.
- 원본의 회색 색칠은 연한 색으로.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import draw_alg7 as _A
import re
from draw_alg7 import (M, Frame, dot, right_mark, DASH, bold, angle_arc, tick, PI, D2R, PINK, GREEN, SKY, PURPLE, YEL,
                       add, lerp, dist, polar, apex, circum, foot, frame, name, names, ck, dims, ang, deg)


def _obs(F):
    if not hasattr(F, "obs"):
        F.obs = []
    return F.obs


def lines(F, *pts, wd=M.LN):
    _A.lines(F, *pts, wd=wd)
    _obs(F).extend((F.P(*p), F.P(*q)) for p, q in zip(pts, pts[1:]))


def seg(F, p, q, wd=M.LN, extra=""):
    F.seg(p, q, wd, extra)
    _obs(F).append((F.P(p[0], p[1]), F.P(q[0], q[1])))


def circle(F, c, r, wd=None, extra=""):
    _A.circle(F, c, r, wd, extra)
    pts = [F.P(*polar(c, r, 3 * i)) for i in range(121)]
    _obs(F).extend(zip(pts, pts[1:]))


def dall(F, dl):
    """길이 점선 호를 긋고, 그 호도 장애물로 기록(뒤에 두는 각 글자가 호를 피하게)"""
    n = len(F.svg)
    for d in dl:
        k = d[4] if len(d) > 4 else 0.2
        if isinstance(k, (int, float)) and 0 < k < 0.2:
            # 기본보다 덜 휘게(엇갈린 대각선이 다른 변에 붙지 않게): mathfig의 최소 휨(dim_bulge)도 k/0.2배로
            ob = M.dim_bulge
            M.dim_bulge = lambda m, ob=ob, k=k: ob(m) * k / 0.2
            try:
                _A.dall(F, [d[:4] + (0.2,) + tuple(d[5:])])
            finally:
                M.dim_bulge = ob
        else:
            _A.dall(F, [d])
    for e in F.svg[n:]:
        m = re.search(r'points="([^"]+)"', e)
        if m:
            pp = [tuple(map(float, t.split(","))) for t in m.group(1).split()]
            _obs(F).extend(zip(pp, pp[1:]))


def pl(F, pts, extra=""):
    F.polyline(pts, extra)
    pp = [F.P(*p) for p in pts]
    _obs(F).extend(zip(pp, pp[1:]))


def free(F, cx, cy, w, h, gap, skip=()):
    """화면 좌표 (cx, cy)에 w×h 글자를 두면 그린 선·글자와 gap px 넘게 떨어지는가"""
    def bd(x, y):
        return math.hypot(max(abs(x - cx) - w / 2, 0), max(abs(y - cy) - h / 2, 0))
    for (x1, y1), (x2, y2) in _obs(F):
        n = max(2, int(math.hypot(x2 - x1, y2 - y1) / 4))
        for i in range(n + 1):
            if bd(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n) < gap:
                return False
    for l in F.labels:
        if l in skip:
            continue
        b = M.label_box(l, SC)
        if not (cx + w / 2 + gap < b[0] or b[2] + gap < cx - w / 2 or cy + h / 2 + gap < b[1] or b[3] + gap < cy - h / 2):
            return False
    return True


def side_lab(F, p, q, t, tex, ref, gap=6, span=0.15):
    """선분 pq의 t 둘레(±span)에서 ref 반대쪽으로, 선·글자와 gap px 넘게 떨어지는 가장 가까운 곳에 글자(점선 호 없이 쓰는 길이)"""
    (x1, y1), (x2, y2), (rx, ry) = F.P(*p), F.P(*q), F.P(*ref)
    nx, ny = -(y2 - y1), x2 - x1
    nn = math.hypot(nx, ny); nx, ny = nx / nn, ny / nn
    w, h = M.vis_w(tex, M.FONT * SC), M.vis_h(tex, M.FONT * SC)
    best = None
    for k in range(-4, 5):
        tt = t + span * k / 4
        X, Y = x1 + (x2 - x1) * tt, y1 + (y2 - y1) * tt
        sx, sy = (nx, ny) if nx * (rx - X) + ny * (ry - Y) <= 0 else (-nx, -ny)
        for dd in range(4, 200):
            if free(F, X + sx * dd, Y + sy * dd, w, h, gap):
                if best is None or (dd, abs(k)) < best[0]:
                    best = ((dd, abs(k)), X + sx * dd, Y + sy * dd)
                break
    F.labels.append((best[1], best[2], tex, M.FONT, "cc"))


def apx(P, Q, c, b, ref):
    """PA=c, QA=b인 점 A 둘 중 ref에서 먼 것"""
    a1, a2 = apex(P, Q, c, b, 1), apex(P, Q, c, b, -1)
    return a1 if dist(a1, ref) > dist(a2, ref) else a2


def rot(p, t, c=(0, 0)):
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(t) - y * math.sin(t), c[1] + x * math.sin(t) + y * math.cos(t))


def level(B, C, *pts):
    """B→C가 가로가 되도록 모든 점을 돌린다"""
    t = -math.atan2(C[1] - B[1], C[0] - B[0])
    return [rot(p, t) for p in (B, C) + pts]


def cen(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def ring(F, p, r=4.2):
    """같은 길이 표시용 작은 빈 동그라미"""
    X, Y = F.P(*p)
    F.svg.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" stroke="#000" stroke-width="1.5"/>' % (X, Y, r))


SC = 1.0          # 지금 그리는 그림의 글씨 배율(문제 그림 1.6)


def angl(F, v, p, q, tex=None, r=22, n=1, gap=7):
    """각 표시 호(반지름 r)와 글자. 글자는 이등분선 위, 호 바깥에서 두 변과 호에 gap px 넘게 떨어지는 가장 가까운 자리"""
    angle_arc(F, v, p, q, r, n)
    if not tex:
        return
    X, Y = F.P(*v)
    (px, py), (qx, qy) = F.P(*p), F.P(*q)
    a, b = math.atan2(py - Y, px - X), math.atan2(qy - Y, qx - X)
    d = (b - a) % (2 * PI)
    if d > PI:
        a, d = b, 2 * PI - d
    am = a + d / 2
    ux, uy = math.cos(am), math.sin(am)
    w, h = M.vis_w(tex, M.FONT * SC), M.vis_h(tex, M.FONT * SC)
    if "frac" in tex:
        w, h = w / 2, h * 2

    arcpts = [(X + r * math.cos(a + d * i / 30), Y + r * math.sin(a + d * i / 30)) for i in range(31)]
    done = False
    for t in range(0, 400):
        D_ = r + 2 + t
        for f in [0.5] + [0.5 + sg * 0.03 * k for k in range(1, 14) for sg in (-1, 1)]:
            am_ = a + d * f
            cx, cy = X + math.cos(am_) * D_, Y + math.sin(am_) * D_
            if any(math.hypot(max(abs(x - cx) - w / 2, 0), max(abs(y - cy) - h / 2, 0)) < gap for x, y in arcpts):
                continue
            if free(F, cx, cy, w, h, gap):
                done = True
                break
        if done:
            break
    F.labels.append((cx, cy, tex, M.FONT, "cc"))


def arc_line(F, O, R, a0, a1, wd=None, extra=""):
    n = max(30, int(abs(a1 - a0) / 2))
    pts = [polar(O, R, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    F.polyline(pts, 'stroke-width="%s" %s' % (wd or M.STROKE, extra))
    pp = [F.P(*p) for p in pts]
    _obs(F).extend(zip(pp, pp[1:]))


# ================================================================ 01 사인법칙·코사인법칙
# image2 (해설): b=10, c=10√3, C=120° → B=30°, a=10
def i02():
    B, C = (0, 0), (10, 0)
    A = polar(C, 10, 60)
    G = cen(A, B, C)
    dl = [(B, A, r"10\sqrt{3}", C), (C, A, "10", B), (B, C, "a", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    dall(F, dl)
    angl(F, C, A, B, deg(120), 22); angl(F, B, C, A, r=22)
    return F.render()


# image35 (해설): 외접원 O, B=60°, C=45°, b=2√3 → R=2, c=2√2
def i35():
    O_, R = (0, 0), 2.0
    B, C, A = polar(O_, R, 195), polar(O_, R, 345), polar(O_, R, 105)
    dl = [(A, B, "c", C, ck(O_, R)), (A, C, r"2\sqrt{3}", B, ck(O_, R)), (B, O_, "R", C, 0.3)]
    F = frame([(-R, -R), (R, R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, A); lines(F, B, O_); dot(F, O_)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"))
    name(F, O_, "O", A, 6)
    dall(F, dl)
    angl(F, B, C, A, deg(60), 22); angl(F, C, A, B, deg(45), 22)
    return F.render()


# image3 (해설): B=60°, AB=4, AC=2√7 → a=6
def i03():
    B, C = (0, 0), (6, 0)
    A = polar(B, 4, 60)
    G = cen(A, B, C)
    dl = [(B, A, "4", C), (A, C, r"2\sqrt{7}", B), (B, C, "a", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    dall(F, dl)
    angl(F, B, C, A, deg(60), 22)
    return F.render()


# image4 (해설): AB=√3+1, AC=2, BC=√6 → A=60°
def i04():
    B, C = (0, 0), (math.sqrt(6), 0)
    A = apex(B, C, math.sqrt(3) + 1, 2)
    G = cen(A, B, C)
    dl = [(B, A, r"\sqrt{3}+1", C), (A, C, "2", B), (B, C, r"\sqrt{6}", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    dall(F, dl)
    return F.render()


# image5 (해설): AB=6, AC=4, 넓이 6√3 → A=60° (BC=2√7)
def i05():
    B, C = (0, 0), (2 * math.sqrt(7), 0)
    A = apex(B, C, 6, 4)
    G = cen(A, B, C)
    dl = [(B, A, "6", C), (A, C, "4", B)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    dall(F, dl)
    angl(F, A, B, C, r=22)
    return F.render()


# ================================================================ 02 넓이
# image6 (문제): AB=BC=3, AD=8, C=120°, CD=5 (BD=7, A=60°)
def i06():
    C, D = (0, 0), (5, 0)
    B = polar(C, 3, 120)
    A = apx(B, D, 3, 8, C)
    G = cen(A, B, C, D)
    dl = [(A, B, "3", D), (B, C, "3", D), (A, D, "8", B), (C, D, "5", A)]
    F = frame([A, B, C, D], dl=dl)
    F.poly([A, B, C, D], PINK)
    lines(F, A, B, C, D, A); lines(F, B, D)
    names(F, G, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, C, D, B, deg(120), 22)
    return F.render()


def _bis(left, right):
    """꼭짓점 V의 각이 120°, 두 변 left(왼쪽)·right(오른쪽), 이등분선이 밑변과 만나는 점 D. 밑변을 가로로 → (V, L, R, D)"""
    V = (0, 0)
    L, Rr = polar(V, left, 210), polar(V, right, 330)
    D = (0, -left * right / (left + right))          # 120° 이등분선의 길이 = ab/(a+b)
    L, Rr, V, D = level(L, Rr, V, D)
    return V, L, Rr, D


# image7 (문제): A=120°, AD는 ∠A의 이등분선, AD=4, AC=12 (AB=6)
def i07():
    A, B, C, D = _bis(6, 12)
    dl = [(A, C, "12", B), (A, D, "4", B, 0.25)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, A, D)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    name(F, D, "D", A, 6)
    dall(F, dl)
    RA = 50
    angl(F, A, B, D, r=RA); angl(F, A, D, C, r=RA)      # 사용자: 60° 글자는 지우고 두 각이 같음만(각 호 위에 짧은 선, '점대신 각도표시위에 선넣기')
    X, Y = F.P(*A)
    for p in (B, C):
        (x1, y1), (x2, y2) = F.P(*p), F.P(*D)
        a1, a2 = math.atan2(y1 - Y, x1 - X), math.atan2(y2 - Y, x2 - X)
        am = a2 + (a1 - a2) * 0.78                   # AD 옆 4의 점선과 떨어지게 조금 바깥쪽, 두 선은 AD에 대해 대칭
        c, s_ = math.cos(am), math.sin(am)
        F.svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.6"/>'
                     % (X + (RA - 8) * c, Y + (RA - 8) * s_, X + (RA + 8) * c, Y + (RA + 8) * s_))
    return F.render()


# image8 (문제): AB=4, BC=3, AD=2, A=60°, ∠CBD=30° (BD=2√3)
def i08():
    A, B = (0, 0), (4, 0)
    D = polar(A, 2, 60)
    C = polar(B, 3, 120)
    G = cen(A, B, C, D)
    dl = [(A, D, "2", B), (B, C, "3", A), (A, B, "4", C)]
    F = frame([A, B, C, D], dl=dl)
    F.poly([A, B, C, D], GREEN)
    lines(F, A, B, C, D, A); lines(F, B, D)
    names(F, G, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, A, B, D, deg(60), 40); angl(F, B, C, D, deg(30), 40)
    return F.render()


# image9 (해설): 원에 내접, AB=1, BC=2, CD=3, DA=4, B=θ, D=180°−θ (cos θ=−5/7)
def i09():
    c = -5 / 7
    ac = math.sqrt(5 - 4 * c)
    A, C = (0, 0), (ac, 0)
    B = apex(A, C, 1, 2, -1)
    D = apex(A, C, 4, 3, 1)
    O_, R = circum(A, B, C)
    # 원본처럼 A가 왼쪽 위, C가 아래에 오도록 돌림
    t = -55 * D2R
    A, B, C, D, O_ = (rot(p, t, O_) for p in (A, B, C, D, O_))
    dl = [(A, B, "1", C, ck(O_, R)), (B, C, "2", A, ck(O_, R)), (C, D, "3", A, ck(O_, R)), (D, A, "4", C, ck(O_, R))]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    F.poly([A, B, C, D], PURPLE)
    circle(F, O_, R); lines(F, A, B, C, D, A); lines(F, A, C)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, B, A, C, r"\theta", 22); angl(F, D, C, A, r"180^{\circ}-\theta", 22)
    return F.render()


def _c120(sol):
    C, A, B, D = _bis(10, 12)
    dl = [(C, A, "10", B), (C, B, "12", A)] + ([(C, D, "x", A, 0.2)] if sol else [])
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, C, D)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    name(F, D, "D", C, 6)
    dall(F, dl)                                      # 길이 호를 먼저(60° 글자가 x 호를 피하게)
    if sol:
        angl(F, C, A, D, deg(60), 22); angl(F, C, D, B, deg(60), 22)
    else:                                            # 같은 두 각(점 표시) + 120°
        angl(F, C, A, D, r=22); angl(F, C, D, B, r=22)
        X, Y = F.P(*C)
        for p in (A, B):                             # 같은 두 각: 호 안에 작은 점
            (x1, y1), (x2, y2) = F.P(*p), F.P(*D)
            a1, a2 = math.atan2(y1 - Y, x1 - X), math.atan2(y2 - Y, x2 - X)
            am = (a1 + a2) / 2
            F.svg.append('<circle cx="%.1f" cy="%.1f" r="2.4" fill="#000"/>' % (X + 13 * math.cos(am), Y + 13 * math.sin(am)))
        angl(F, C, D, B, deg(120), r=22)             # 120°는 오른쪽 반에(원본처럼)
    return F.render()


def i10():
    return _c120(True)


def i11():
    return _c120(False)


# image12 (해설): 평행사변형, B=60°, AB=a, BC=b, AC=√6, BD=2√3 (ab=3, a²+b²=9)
def i12():
    a, b = (math.sqrt(15) - math.sqrt(3)) / 2, (math.sqrt(15) + math.sqrt(3)) / 2
    B, C = (0, 0), (b, 0)
    A = polar(B, a, 60)
    D = add(A, (b, 0))
    dl = [(A, B, "a", C), (B, C, "b", A), (A, C, r"\sqrt{6}", B, 0.12), (B, D, r"2\sqrt{3}", A, 0.14)]
    F = frame([A, B, C, D], dl=dl)
    F.poly([A, B, C, D], PINK)
    lines(F, A, B, C, D, A); lines(F, A, C); lines(F, B, D)
    F.pt(A, "A", "cb", 0, -8); F.pt(B, "B", "rt", -4, 6); names(F, cen(A, B, C, D), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, B, C, A, deg(60), 22)
    return F.render()


# image13 (문제): 두 대각선 4, 6, 이루는 각 θ (cos θ=1/3)
def i13():
    th = math.acos(1 / 3) / D2R
    O_ = (0, 0)
    B, D = polar(O_, 3.4, 195), polar(O_, 2.6, 15)
    A, C = polar(O_, 1.6, 15 - th + 180), polar(O_, 2.4, 15 - th)
    dl = [(A, C, "4", B), (B, D, "6", A)]            # 두 대각선의 글자가 서로 다른 칸에(θ는 호·글자를 피해 둠)
    F = frame([A, B, C, D], dl=dl)
    F.poly([A, B, C, D], YEL)
    lines(F, A, B, C, D, A); lines(F, A, C); lines(F, B, D)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, O_, B, A, r"\theta", 22)                 # 맞꼭지각 ∠AOB(=θ)에: ∠DOC 쪽은 4의 호·글자가 차지
    return F.render()


def _cyc120(sol):
    """원에 내접, AB=1, AD=CD=3, A=120° (BD=√13, C=60°, BC=4)"""
    A = (0, 0)
    B, D = polar(A, 1, 250), polar(A, 3, 10)
    C = apx(B, D, 4, 3, A)
    O_, R = circum(A, B, D)
    dl = [(A, B, "1", C, ck(O_, R)), (A, D, "3", C, ck(O_, R)), (D, C, "3", A, ck(O_, R))]
    if sol:
        dl.append((B, C, "x", A, ck(O_, R)))
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A)
    if sol:
        lines(F, B, D)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, A, B, D, deg(120), 22)
    if sol:
        angl(F, C, D, B, deg(60), 22)
    return F.render()


def i14():
    return _cyc120(True)


def i15():
    return _cyc120(False)


def _cyc60(sol):
    """원에 내접, AB=AD=4, CD=2, B=60° (AC=2√7, BC=6)"""
    B = (0, 0)
    C = (6, 0)
    A = polar(B, 4, 60)
    D = apx(A, C, 4, 2, B)
    O_, R = circum(A, B, C)
    dl = [(A, B, "4", C, ck(O_, R)), (A, D, "4", B, ck(O_, R)), (D, C, "2", B, ck(O_, R))]
    F = frame([(O_[0] - R, O_[1] - R), (O_[0] + R, O_[1] + R)], dl=dl)
    circle(F, O_, R); lines(F, A, B, C, D, A)
    if sol:
        lines(F, A, C)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, dl)
    angl(F, B, C, A, deg(60), 22)
    return F.render()


def i16():
    return _cyc60(True)


def i17():
    return _cyc60(False)


# image18 (문제): 세 변 3, 5, 7인 삼각형, BC 위의 점 D (BD=2, DC=5)
def i18():
    B, C = (0, 0), (7, 0)
    A = apex(B, C, 3, 5)
    D = (2, 0)
    dl = [(B, A, "3", C), (A, C, "5", B), (B, D, "2", A), (D, C, "5", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, A, D)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    F.pt(D, "D", "lb", 8, -6)                        # BC 아래는 길이 호 자리라 D는 위쪽에
    dall(F, dl)
    return F.render()


# ================================================================ 03 최단 거리
# image19 (해설): 원뿔의 전개도. 모선 3, 밑면 반지름 1 → 중심각 2π/3, ∠AOB=π/3, OP=2, PB=1
def i19():
    O_, L = (0, 0), 3.0
    A, B, A2 = polar(O_, L, 210), polar(O_, L, 270), polar(O_, L, 330)
    P = polar(O_, 2, 270)
    Cc = (3.1, -3.3)
    dl = [(O_, A, "3", B, 0.2), (O_, P, "2", A, 0.2), (P, B, "1", A, 0.3)]
    F = frame([O_, A, B, A2, (Cc[0] + 1, Cc[1] - 1), (Cc[0] - 1, Cc[1] + 1), polar(O_, L + 0.5, 240)], dl=dl)
    lines(F, A, O_, A2); lines(F, O_, B); lines(F, A, P)
    arc_line(F, O_, L, 210, 330)
    circle(F, Cc, 1.0); lines(F, Cc, (Cc[0] + 1, Cc[1])); dot(F, Cc)
    names(F, O_, (A, "A"), (B, "B"))
    name(F, A2, "A'", O_); name(F, O_, "O", B, 6)
    F.pt(P, "P", "rt", -8, 6)
    dall(F, dl)
    angl(F, O_, A, B, r"\theta", 22)
    M.dim_circ(F, O_, L, A, B, r"\pi", O_)
    dims(F, Cc, (Cc[0] + 1, Cc[1]), "1", (Cc[0], Cc[1] - 1), 0.25)
    return F.render()


# image20 (문제): 모선 3, 밑면 반지름 1인 원뿔, OB 위의 점 P(PB=1), 옆면을 따라 A에서 P까지
def i20():
    r, L = 1.0, 3.0
    Hh = math.sqrt(L * L - r * r)
    k = 0.42

    def P3(rho, psi, z):
        return (rho * math.cos(psi), z + k * rho * math.sin(psi))
    O_ = (0, Hh); A = (-r, 0); B = (r, 0); Cb = (0, 0)
    P = lerp(B, O_, 1 / 3)
    A2, P2 = (L, 0.0), polar((0, 0), 2, 60)
    dl = [(A, O_, "3", B, 0.2), (Cb, B, "1", O_, 0.2)]
    F = frame([O_, A, B, (0, -k * r), (0, k * r)], m=(52, 60, 52, 52), dl=dl)
    F.poly([O_] + [P3(r, PI + PI * i / 60, 0) for i in range(61)], GREEN)
    pl(F, [P3(r, PI + PI * i / 120, 0) for i in range(121)])
    pl(F, [P3(r, PI * i / 120, 0) for i in range(121)], DASH)
    lines(F, O_, A); lines(F, O_, B); lines(F, Cb, B); dot(F, Cb)
    pts = []
    n = 240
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
        pp = [F.P(*p[0]) for p in rn]
        _obs(F).extend(zip(pp, pp[1:]))
    dot(F, P)
    name(F, O_, "O", (0, 0)); name(F, A, "A", (0, 0)); name(F, B, "B", (0, 0))
    F.pt(P, "P", "lc", 8, 0)
    dall(F, dl)
    return F.render()


def _sector(sol):
    R = 6 * math.sqrt(3)
    O_ = (0, 0)
    if not sol:                                     # 문제: 부채꼴 OAB(중심각 60°), 호 위의 P, OA 위의 Q, OB 위의 R
        A, B, P = polar(O_, R, 60), polar(O_, R, 0), polar(O_, R, 33)
        Q, Rr = lerp(O_, A, 0.45), lerp(O_, B, 0.55)
        dl = [(O_, B, r"6\sqrt{3}", A, 0.2)]
        F = frame([O_, A, B, polar(O_, R, 30)], dl=dl)
        lines(F, O_, A); lines(F, O_, B); arc_line(F, O_, R, 0, 60)
        lines(F, P, Q, Rr, P)
        name(F, O_, "O", P); names(F, O_, (A, "A"), (B, "B"), (P, "P"))
        name(F, Q, "Q", B, 6); F.pt(Rr, "R", "cb", 0, -10)
        angl(F, O_, B, A, deg(60), 22)
        dall(F, dl)
        return F.render()
    # 해설: P를 OA, OB에 대하여 접은 점 S, T(∠SOT=120°), ST와 OA, OB의 교점 Q, R
    a = 100
    A, B, P = polar(O_, R, a), polar(O_, R, a - 60), polar(O_, R, a - 20)
    S, T = polar(O_, R, 120), polar(O_, R, 0)

    def cross(p, q, d):                             # 직선 pq와 반직선 O→d의 교점
        ux, uy = math.cos(d * D2R), math.sin(d * D2R)
        dx, dy = q[0] - p[0], q[1] - p[1]
        den = ux * dy - uy * dx
        s = (p[0] * dy - p[1] * dx) / den
        return (s * ux, s * uy)
    Q, Rr = cross(S, T, a), cross(S, T, a - 60)
    dl = [(O_, S, r"6\sqrt{3}", T, 0.2), (O_, T, r"6\sqrt{3}", S, 0.2)]
    F = frame([O_, S, T, polar(O_, R + 2.2, 60), polar(O_, R + 2.2, 90), polar(O_, R + 2.2, 30)], dl=dl)
    arc_line(F, O_, R, 0, 120)
    lines(F, O_, S); lines(F, O_, A); lines(F, O_, P); lines(F, O_, B); lines(F, O_, T)
    lines(F, S, T); lines(F, P, Q); lines(F, P, Rr)
    for p, q in ((S, Q), (Q, P)):
        ring(F, lerp(p, q, 0.5))
    for p, q in ((P, Rr), (Rr, T)):
        tick(F, p, q, 1)
    names(F, O_, (S, "S"), (A, "A"), (P, "P"), (B, "B"), (T, "T"))
    name(F, O_, "O", P, 6)
    F.pt(Q, "Q", "rt", -6, 6); F.pt(Rr, "R", "ct", 0, 8)
    angl(F, O_, A, S, r"\alpha", 48); angl(F, O_, P, A, r"\alpha", 48)
    angl(F, O_, B, P, r"\beta", 48); angl(F, O_, T, B, r"\beta", 48)
    dall(F, dl)
    return F.render()


def i21():
    return _sector(True)


def i22():
    return _sector(False)


def _tetra(F, V, cen_, fill=None):
    """정삼각뿔 O-ABC: V는 이름→화면 좌표(수학 좌표). R(OA의 중점), P(OB 위), Q(OC 위)"""
    O_, A, B, C = V["O"], V["A"], V["B"], V["C"]
    Rm = lerp(O_, A, 0.5)
    P = lerp(O_, B, 0.38)
    Q = lerp(O_, C, 0.27)
    if fill:
        F.poly([O_, A, B, C], fill)
    lines(F, O_, A, B, C, O_); lines(F, O_, B)
    seg(F, A, C, M.LN, DASH)
    lines(F, A, P, Q); seg(F, Q, Rm, M.LN, DASH)
    tick(F, O_, Rm, 2); tick(F, Rm, A, 2)
    for k in "OABC":
        name(F, V[k], k, cen_)
    F.pt(Rm, "R", "rc", -8, 0); F.pt(P, "P", "lt", 6, 6); F.pt(Q, "Q", "lb", 8, -2)
    return P, Q, Rm


TET = {"O": (0.0, 5.0), "A": (-1.9, 0.0), "B": (-0.1, -1.9), "C": (1.6, 0.0)}


# image24 (문제): OA=OB=OC=8, ∠AOB=∠BOC=∠COA=40°인 정삼각뿔, OA의 중점 R
def i24():
    V = dict(TET)
    dl = [(V["O"], V["C"], "8", V["A"], 0.2)]
    F = frame(list(V.values()), dl=dl)
    _tetra(F, V, (0, 1.2), YEL)
    dall(F, dl)
    return F.render()


# image23 (해설): 정삼각뿔과 옆면의 전개도(∠AOB=∠BOC=∠COA'=40°), 최단 거리 AR
def i23():
    V = dict(TET)
    # 전개도: O를 (13, 5)에 두고 반지름 8을 그림 크기에 맞춰 5.5로
    Oc, s = (12.5, 4.6), 5.5
    A2 = polar(Oc, s, 210); B2 = polar(Oc, s, 250); C2 = polar(Oc, s, 290); A3 = polar(Oc, s, 330)
    R2 = lerp(Oc, A3, 0.5)

    def cross(p, q, a, b):
        x1, y1 = p; x2, y2 = q; x3, y3 = a; x4, y4 = b
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    P2, Q2 = cross(A2, R2, Oc, B2), cross(A2, R2, Oc, C2)
    dl = [(V["O"], V["C"], "8", V["A"], 0.2), (Oc, A2, "8", B2, 0.2)]
    F = frame(list(V.values()) + [Oc, A2, B2, C2, A3], L=760, dl=dl)
    _tetra(F, V, (0, 1.2))
    # 화살표
    ax0, ax1, ay = 3.1, 4.6, 2.2
    F.poly([(ax0, ay + 0.16), (ax1 - 0.45, ay + 0.16), (ax1 - 0.45, ay + 0.4), (ax1, ay), (ax1 - 0.45, ay - 0.4),
            (ax1 - 0.45, ay - 0.16), (ax0, ay - 0.16)], "#bdbdbd")
    lines(F, A2, Oc, A3); lines(F, Oc, B2); lines(F, Oc, C2); lines(F, A2, B2, C2, A3); lines(F, A2, R2)
    tick(F, Oc, R2, 2); tick(F, R2, A3, 2)
    for p, q, r in ((A2, B2, None), (B2, C2, None), (C2, A3, None)):
        pass
    dall(F, dl)
    angl(F, Oc, A2, B2, deg(40), 30); angl(F, Oc, B2, C2, deg(40), 30); angl(F, Oc, C2, A3, deg(40), 30)
    name(F, Oc, "O", B2, 6); name(F, A2, "A", Oc); name(F, B2, "B", Oc); name(F, C2, "C", Oc); name(F, A3, "A'", Oc)
    F.pt(P2, "P", "rt", -6, 8); F.pt(Q2, "Q", "lt", 6, 8); F.pt(R2, "R", "lb", 6, -6)
    return F.render()


# ================================================================ STEP 3
def _t75(sol):
    """A=75°, B=45°, AC=2√3 (C=60°, AB=3√2, BC=3+√3)"""
    B, C = (0, 0), (3 + math.sqrt(3), 0)
    A = (3, 3)
    H = (3, 0)
    G = cen(A, B, C)
    RA = 34 if sol else 44                           # 45°가 좁아 글자가 멀어지지 않게 호를 크게(한 그림 안은 같은 크기)
    dl = [(A, C, r"2\sqrt{3}", B)]
    if sol:
        dl = [(B, A, "c", C)] + dl + [(B, C, "a", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A)
    if sol:
        lines(F, A, H); right_mark(F, H, C, A, 0.28)
    names(F, G, (A, "A"), (B, "B"), (C, "C"))
    if sol:
        F.pt(H, "H", "rb", -4, -4)
    dall(F, dl)
    angl(F, A, B, C, deg(75), RA); angl(F, B, C, A, deg(45), RA)
    if sol:
        angl(F, C, A, B, deg(60), RA)
    return F.render()


def i25():
    return _t75(True)


def i26():
    return _t75(False)


# image27 (문제): 원에 내접, ∠ABD=50°, ∠ADB=40°(BD는 지름), ∠CBD=70°, BD=8√3
def i27():
    R = 4 * math.sqrt(3)
    O_ = (0, 0)
    B, D = polar(O_, R, 180), polar(O_, R, 0)
    A, C = polar(O_, R, 100), polar(O_, R, 220)
    F = frame([(-R, -R), (R, R)])
    circle(F, O_, R); lines(F, B, A, D, C, B); lines(F, A, C)
    seg(F, B, D, M.LN, DASH)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    dall(F, [(B, D, r"8\sqrt{3}", C, 0.1)])
    angl(F, B, A, D, deg(50), 24, gap=5); angl(F, B, D, C, deg(70), 24, gap=5); angl(F, D, B, A, deg(40), 24, gap=5)
    return F.render()


def _trap(sol):
    """사다리꼴 AD∥BC, AB=3, AD=DC=4, BC=8 (DE∥AB, BE=EC=4, DE=3)"""
    B, C, E = (0, 0), (8, 0), (4, 0)
    D = apex(E, C, 3, 4)
    A = add(D, (-4, 0))
    G = cen(A, B, C, D)
    dl = [(A, B, "3", C), (A, D, "4", B), (D, C, "4", B)]
    if sol:
        dl += [(D, E, "3", B, 0.25), (B, E, "4", A, 0.2), (E, C, "4", A, 0.2), (B, C, "8", A, 0.42)]
    else:
        dl += [(B, C, "8", A)]
    F = frame([A, B, C, D], dl=dl)
    lines(F, A, B, C, D, A); lines(F, B, D)
    if sol:
        lines(F, D, E)
    names(F, G, (A, "A"), (B, "B"), (C, "C"), (D, "D"))
    if sol:
        name(F, E, "E", D, 6)
        angl(F, A, B, D, r"\theta", 22); angl(F, E, D, B, r"\theta", 22)
    dall(F, dl)
    return F.render()


def i28():
    return _trap(False)


def i29():
    return _trap(True)


def _circ345(sol):
    """외접원의 반지름 2, 호 AB : 호 BC : 호 CA = 3 : 4 : 5 (∠AOB=90°, ∠BOC=120°, ∠COA=150°)"""
    O_, R = (0, 0), 2.0
    A, B, C = polar(O_, R, 90), polar(O_, R, 180), polar(O_, R, 300)
    dl = [] if sol else [(A, O_, "2", B, 0.25)]
    F = frame([(-R, -R), (R, R)], dl=dl)
    F.poly([A, B, C], PURPLE)
    circle(F, O_, R); lines(F, A, B, C, A); dot(F, O_)
    if sol:
        lines(F, O_, A); lines(F, O_, B); lines(F, O_, C)
        angl(F, O_, A, B, "x", 22); angl(F, O_, B, C, "y", 22); angl(F, O_, C, A, "z", 22)
        F.pt(O_, "O", "lb", 8, -24)
    else:
        lines(F, O_, A)
        F.pt(O_, "O", "ct", 0, 8)
    names(F, O_, (A, "A"), (B, "B"), (C, "C"))
    dall(F, dl)
    return F.render()


def i30():
    return _circ345(True)


def i31():
    return _circ345(False)


# image32 (문제): A=60°, AB=8, AC=3, AB 위의 P, AC 위의 Q
def i32():
    A = (0, 0)
    B, C = polar(A, 8, 240), polar(A, 3, 300)
    P, Q = lerp(A, B, 0.4), lerp(A, C, 0.7)
    dl = [(A, B, "8", C, 0.3), (A, C, "3", B)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, P, Q)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    name(F, P, "P", C, 6); F.pt(Q, "Q", "rt", -6, 6)
    dall(F, dl)
    angl(F, A, B, C, deg(60), 22)
    return F.render()


# image33 (해설): AB=c를 20% 줄이고(D), BC=a를 r% 늘인(E) 삼각형 DBE
def i33():
    B, C, A = (0, 0), (6, 0), (4.4, 6.6)
    D, E = lerp(B, A, 0.8), (7.5, 0)
    dl = [(B, A, "c", C), (B, C, "a", A)]
    F = frame([A, B, E], dl=dl)
    F.poly([A, B, C], SKY); F.poly([D, B, E], SKY)
    lines(F, A, B, E, D); lines(F, A, C)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    name(F, E, "E", A); F.pt(D, "D", "lc", 8, 2)
    dall(F, dl)
    return F.render()


# image34 (문제): AB=AC, A=120°, BC=8, AC 위를 움직이는 점 P
def i34():
    B, C = (0, 0), (8, 0)
    A = (4, 4 / math.sqrt(3))
    P = lerp(A, C, 0.5)
    dl = [(B, C, "8", A)]
    F = frame([A, B, C], dl=dl)
    lines(F, A, B, C, A); lines(F, B, P); dot(F, P)
    names(F, cen(A, B, C), (A, "A"), (B, "B"), (C, "C"))
    name(F, P, "P", B, 6)
    dall(F, dl)
    angl(F, A, B, C, deg(120), 22)
    return F.render()


PROB = ["i06", "i07", "i08", "i11", "i13", "i15", "i17", "i18", "i20", "i22", "i24", "i26", "i27", "i28", "i31", "i32", "i34"]
SOLS = ["i02", "i35", "i03", "i04", "i05", "i09", "i10", "i12", "i14", "i16", "i19", "i21", "i23", "i25", "i29", "i30", "i33"]
WIDE = {"i23": 17800, "i27": 14000, "i20": 8600, "i12": 14000, "i13": 12500, "i07": 16100, "i10": 12000}   # i27: 굵은 50°·70°가 B 둘레 좁은 삼각형에 들도록, i07·i10: 사용자 요청으로 도형만 1.4배·1.2배(글씨 그대로)
FIGS = {}


def scaled(fn, sc):
    def g():
        global SC
        SC = sc
        try:
            return fn()
        finally:
            SC = 1.0
    g.__name__ = fn.__name__
    return g


for k in PROB + SOLS:
    fn = globals()[k]
    FIGS["algc7_%s.png" % k] = (bold(scaled(fn, 1.6)) if k in PROB else fn, WIDE.get(k), "image%d" % int(k[1:]))

if __name__ == "__main__":
    wf = os.path.join(HERE, "algc7_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name_ in sys.argv[1:] or FIGS:
        fn, w, img = FIGS[name_]
        W[name_] = {"image": img, "doc": M.fit_shoot(name_, fn, w, HERE)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
