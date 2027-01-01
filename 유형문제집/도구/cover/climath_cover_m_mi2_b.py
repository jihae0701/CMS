# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 앞표지 새 시안 (2027-01-01): python climath_cover_m_mi2_b.py <표지 폴더> <물결|노을|달|발표회1|발표회2|발표회1그라1~3|나란히1|나란히2|위아래1~6|위아래5선1~7|막대1|막대2|막대주황|막대연두|원그라1|원그라2|반투명1|반투명2|남보라1|남보라2|확정|막대그라1|막대그라2|두호>
보내 주신 미리캔버스 화면 세 장은 분위기(색·원·결)만 참고하고 그림은 모두 새로 그림. 짜임·글자는 M 미적분Ⅰ과 같고 제목 줄 끝은 둥근 네모."""
import os, sys
HERE0 = os.path.dirname(os.path.abspath(__file__)); K = sys.argv[2]; sys.argv = sys.argv[:2] + ["_"]
exec(open(os.path.join(HERE0, "climath_cover_m_mi2.py"), encoding="utf-8").read().split("def title_lines(im)")[0].replace("__file__", repr(os.path.join(HERE0, "x"))))
X, Yb = xx[:h], yy[:h] + BY0; C = lambda *v: np.array(v, float); st = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); rng = np.random.default_rng(7)
def grad(stops, t): p, c = zip(*stops); return np.stack([np.interp(t, p, [q[i] for q in c]) for i in range(3)], -1)
def along(ang, x=W / 2, y=965, r=900): a = np.radians(ang); return ((X - x) * np.cos(a) + (Yb - y) * np.sin(a)) / r / 2 + .5      # 방향으로 0~1
def orb(im, x, y, r, col, al, soft=0.0, sang=180):                     # 원: col·al 은 수 또는 밭, soft: sang 쪽 가장자리를 번지게(px)
    d = np.hypot(X - x, Yb - y); k = .5 + .5 * np.cos(np.arctan2(Yb - y, X - x) - np.radians(sang)); s = .8 + soft * k ** 2; m = 1 - st(d, r - s * 1.0, r + s * .6)
    a = (m * al)[..., None]; return im * (1 - a) + col * a
def circ(im, x, y, r, w=1.4, a=.8, a0=0, a1=360):
    t = np.radians(np.linspace(a0, a1, 500)); return path(im, list(zip(x + r * np.cos(t), y + r * np.sin(t))), w, a)
def many(polys, w, Z=3):                                              # 선 여러 줄(살짝 비치게 쌓음)
    acc = np.zeros((h, W))
    for p in polys:
        m = Image.new("L", (W * Z, h * Z), 0); ImageDraw.Draw(m).line([(q[0] * Z, (q[1] - BY0) * Z) for q in p], fill=255, width=round(w * Z), joint="curve"); acc = np.maximum(acc, np.asarray(m.resize((W, h), Image.BOX)).astype(float) / 255)
    return acc
def dots(im, P, rad, al, col=(255, 255, 255), Z=3):                     # 점무늬
    m = np.zeros((h * Z, W * Z), np.float32)
    for (px, py), r_, a_ in zip(P, rad, al):
        if r_ > .25 and a_ > .02 and -5 < px < W + 5 and BY0 - 5 < py < BY1 + 5: cv2.circle(m, (round(px * Z * 8), round((py - BY0) * Z * 8)), round(r_ * Z * 8), float(a_), -1, cv2.LINE_8, 3)
    return over(im, cv2.resize(m, (W, h), interpolation=cv2.INTER_AREA), col)
def grain(im, a): n = rng.normal(0, 1, (h, W)); n = n * .75 + cv2.GaussianBlur(n, (0, 0), 1.0) * .9; return im + (n * a)[..., None]
def curtain(x0, y0, x1, y1, N, off, A, n, ph, dph, flip=False):           # 커튼 주름처럼 접히며 비스듬히 흘러내리는 가는 선들: 한 줄마다 off 만큼 옆으로, 물결은 조금씩 밀림
    s = np.linspace(-.12, 1.12, 900); D = np.array((x1 - x0, y1 - y0), float); ln = np.hypot(*D); d = D / ln; nn = np.array((-d[1], d[0])); out = []
    for i in range(N):
        t = i / 65; w = 2 * np.pi * (n * s + ph + dph * t + .05 * np.sin(2 * np.pi * (t * 1.3 + s * .7))); a = A * (1 - .35 * t) * (.72 + .28 * np.sin(2 * np.pi * (s * .8 + t * .5 + .1)))
        p = np.array((x0, y0)) + np.outer(s * ln, d) + np.outer(off * i + a * np.sin(w), nn) + np.outer(-a * .42 * np.sin(2 * w + .5), d)
        out.append([((W - q[0]) if flip else q[0], q[1]) for q in p])
    return many(out, 1.35)
def bars(im, cols, rows, al, col=(236, 190, 232), w=15, l=55):   # 대수 표지의 세로 막대 무늬(폭 15, 길이 55, 사이 66×89, 위가 둥글고 아래로 사라짐); al(x, y) = 진하기
    for cx in cols:
        for y0 in rows:
            a = al(cx, y0)
            if a > .01 and y0 + l < BY1: m = shape(lambda d, p: d.rounded_rectangle([*p(cx - w / 2, y0), *p(cx + w / 2, y0 + l + w)], radius=w / 2 * Q, fill=255)) * np.clip(1 - (Yb - y0) / l, 0, 1) ** .9; im = over(im, m * a, col)
    return im
def art(k):
    if k in ("원그라1", "원그라2", "반투명1", "반투명2", "남보라1", "남보라2", "확정", "막대그라1", "막대그라2", "두호"):                # 2027-01-01 물결 2 확정, 막대를 글자 뒤로, 두 원은 미적분Ⅰ처럼 스며드는 그라데이션(위 원은 위쪽이 주황빛)
        b = grad([(0, C(124, 152, 248)), (.42, C(96, 112, 230)), (1, C(64, 50, 162))], (Yb - BY0) / h) + rng.uniform(-.5, .5, (h, W, 1)); x0, yu, yd, r0, r1 = 737, 505, 1375, 315, 445
        b = orb(b, x0, yu, r0 + (120 if k == "두호" else 140), C(186, 139, 207), .12)
        t = np.clip((Yb - BY0) / (yu + r0 - BY0), 0, 1); b = orb(b, x0, yu, r0, grad([(0, C(255, 172, 92)), (.34, C(252, 160, 132)), (.68, C(222, 146, 190)), (1, C(160, 132, 232))], t), np.interp(t, (0, .45, 1), (1, .95, .12)))
        v = np.clip((Yb - (yd - r1)) / (BY1 - yd + r1), 0, 1)
        if k[:3] in ("남보라", "막대그") or k in ("확정", "두호"):      # 아래 원의 붉은기를 뺌
            b = orb(b, x0, yd, r1, grad([(0, C(138, 130, 242)), (.5, C(128, 106, 230)), (1, C(132, 98, 226))] if k == "남보라1" else [(0, C(144, 130, 240)), (.5, C(148, 110, 226)), (1, C(164, 108, 220))], v), np.interp(v, (0, .55, 1), (.22, .72, .95)))
        elif k != "원그라2": b = orb(b, x0, yd, r1, grad([(0, C(150, 130, 236)), (.5, C(190, 120, 212)), (1, C(232, 128, 186))], v), np.interp(v, (0, .55, 1), (.22, .72, .95)))      # 아래로 갈수록 진해짐(미적분Ⅰ 아래 원처럼)
        else: b = orb(b, x0, yd, r1, grad([(0, C(238, 156, 196)), (.5, C(196, 128, 212)), (1, C(128, 96, 214))], v), np.interp(v, (0, .5, 1), (.97, .85, .25)))                  # 위가 진하고 아래로 스며듦
        ins = (np.hypot(X - x0, Yb - yu) < r0)[..., None]
        hid = lambda x, y: (x in (898, 964) and y > 430) or (x == 832 and y > 740) or (x == 1030 and y > 1000)                                                                # 글자 틈에 조각만 비치는 것은 뺌
        if k in ("막대그라1", "막대그라2", "두호"):      # 막대 1(진하기 .42)을 글자의 오른쪽 위로: 대수 표지의 자리를 위아래로 뒤집은 자리(y 342~1143)에서 조금 아래(28px)·왼쪽(20px)
            cut = {(0, 3), (0, 4), (0, 6), (0, 1), (0, 2), (1, 5), (2, 8), (2, 9), (3, 6), (3, 9), (4, 9), (5, 8), (5, 9), (6, 8), (6, 9)}
            b = bars(b, [550 + 66 * i for i in range(9)], [370 + 89 * i for i in range(11 if k == "두호" else 10)], lambda x, y: 0 if ((x - 550) // 66, (y - 370) // 89) in cut or (y > 1200 and x < 870) else (.58 if k[-1] == "2" else .50) + (.24 if k[-1] == "2" else .14) * st(y, 560, 1000), (lambda o: o + (C(255, 240, 214) - o) * ins * np.clip((yu + r0 - Yb) / 150, 0, 1)[..., None])(grad([(0, C(255, 172, 84)), (.34, C(255, 190, 84)), (.66, C(226, 246, 96)), (1, C(176, 255, 112))], np.clip((Yb - 370) / 856, 0, 1))))
        elif k == "확정":      # 막대 1(진하기 .42)을 글자의 오른쪽 위로: 대수 표지의 자리를 위아래로 뒤집은 자리(y 342~1143)에서 조금 아래(28px)·왼쪽(20px)
            cut = {(0, 3), (0, 4), (0, 6), (0, 1), (0, 2), (1, 5), (2, 8), (2, 9), (3, 6), (3, 9), (4, 9), (5, 8), (5, 9), (6, 8), (6, 9)}
            b = bars(b, [550 + 66 * i for i in range(9)], [370 + 89 * i for i in range(10)], lambda x, y: 0 if ((x - 550) // 66, (y - 370) // 89) in cut else .46 * (1 - .30 * st(y, 700, 1150)), C(255, 200, 140) + (C(255, 240, 214) - C(255, 200, 140)) * ins * np.clip((yu + r0 - Yb) / 150, 0, 1)[..., None])
        elif k[:3] == "남보라":      # 막대 1(진하기 .42)을 글자의 오른쪽 위로: 대수 표지의 자리를 위아래로 뒤집은 자리(y 342~1143)
            cut = {(0, 2), (0, 3), (0, 5), (0, 6), (0, 9), (1, 2), (1, 4), (1, 5), (1, 9), (2, 6), (3, 6), (4, 6), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 8), (5, 9), (6, 6), (6, 9)}
            b = bars(b, [570 + 66 * i for i in range(9)], [342 + 89 * i for i in range(10)], lambda x, y: 0 if ((x - 570) // 66, (y - 342) // 89) in cut else .46 * (1 - .30 * st(y, 700, 1150)), C(255, 200, 140) + (C(255, 240, 214) - C(255, 200, 140)) * ins * np.clip((yu + r0 - Yb) / 150, 0, 1)[..., None])
        elif k[:3] == "반투명":      # 대수 표지와 같은 자리(9줄×10칸, x 570~1098, y 537~1338)에 반투명하게, 글자 뒤 전체에 겹침
            A = {"1": .42, "2": .60}[k[-1]]; cut = {(0, 0), (0, 2), (1, 3), (1, 6), (5, 0), (5, 1), (5, 2), (5, 3), (5, 6), (4, 7), (5, 7), (6, 7)}      # 글자에 거의 가려 조각만 비치거나 ⓜ 안에 얼룩지는 자리는 뺌
            b = bars(b, [570 + 66 * i for i in range(9)], [537 + 89 * i for i in range(10)], lambda x, y: 0 if ((x - 570) // 66, (y - 537) // 89) in cut else A * (1 - .30 * st(y, 900, 1340)), C(255, 200, 140) + (C(255, 236, 206) - C(255, 200, 140)) * ins * np.clip((yu + r0 - Yb) / 150, 0, 1)[..., None])
        else: b = bars(b, [700 + 66 * i for i in range(8)], [306 + 89 * i for i in range(9)], lambda x, y: 0 if hid(x, y) or (x <= 766 and y > 430) else .88 * (1 - .68 * st(y, 560, 1060)), np.where(ins, C(255, 232, 196), C(255, 184, 104)))
        m = curtain(-150, 980, 1500, 1610, 34, 10, 52, 4.4, .10, .62); u = np.hypot(X - x0, Yb - yd) < r1
        b = over(b, m * .72 * (1 - .45 * st(X, 950, 1450)), np.where(u[..., None], C(206, 190, 248) if k[:3] in ("남보라", "막대그") or k in ("확정", "두호") else C(240, 186, 222), C(178, 146, 226)))
        b = circ(b, x0, yu, r0 + 66, 1.8, .97, 147, 214)
        gx, gy = (304.4, 675.5) if k == "두호" else (288, 682)      # 왼쪽 작은 고리: 호에서 84px(오른쪽 고리는 90px)
        if k == "두호": b = circ(b, x0, yd, r1 + 66, 1.8, .97, -40, 11); b = over(b, shape(lambda d, p: d.ellipse([p(1296 - 13.6, 1155 - 13.6), p(1296 + 13.6, 1155 + 13.6)], outline=255, width=round(2.3 * Q))) * .95, (222, 232, 255))      # 아래 큰 원 오른쪽의 흰 호와 작은 고리(위 원의 것과 점대칭인 짝, 물결과 안 겹침)
        return grain(over(b, shape(lambda d, p: d.ellipse([p(gx - 13.6, gy - 13.6), p(gx + 13.6, gy + 13.6)], outline=255, width=round(2.3 * Q))) * .95, (222, 232, 255)), .5)
    WV = os.environ.get("WV", "1")
    if k in ("막대주황", "막대연두"):              # 2027-01-01 막대1에서: 막대 색 주황빛/연두빛, 왼쪽으로 옮겨 위 원과 겹침, 아래 원 색 되돌림, 흰 호는 큰 원 왼쪽으로
        b = grad([(0, C(124, 152, 248)), (.42, C(96, 112, 230)), (1, C(64, 50, 162))], (Yb - BY0) / h) + rng.uniform(-.5, .5, (h, W, 1)); x0, yu, yd, r0, r1 = 737, 505, 1375, 315, 445
        g2 = lambda y, q, c0, c1: grad([(0, c0), (1, c1)], np.clip((Yb - y) / q / 2 + .5, 0, 1))
        b = orb(b, x0, yu, r0 + 140, C(186, 139, 207), .15); b = orb(b, x0, yu, r0, g2(yu, r0, C(232, 186, 226), C(168, 146, 230)), .94)
        b = bars(b, [964 + 66 * i for i in range(6)], [306 + 89 * i for i in range(9)], lambda x, y: 0 if (x < 1000 and y > 600) or (x < 1060 and y > 1000) else .85 * (1 - .70 * st(y, 560, 1060)), (255, 184, 104) if k == "막대주황" else (200, 242, 128))
        b = orb(b, x0, yd, r1, g2(yd, r1, C(212, 154, 210), C(150, 118, 212)), .94)                                          # 위아래5의 아래 원 색
        m = curtain(*{"0": (-150, 470, 1500, 1690, 92, 11.5, 66, 4.6), "1": (-150, 830, 1500, 1690, 44, 10, 58, 4.4), "2": (-150, 980, 1500, 1610, 34, 10, 52, 4.4)}[WV], .10, .62); u = (np.hypot(X - x0, Yb - yu) < r0) | (np.hypot(X - x0, Yb - yd) < r1)
        b = over(b, m * .72 * (1 - .45 * st(X, 950, 1450)), np.where(u[..., None], C(236, 176, 218), C(178, 146, 226)))
        b = circ(b, x0, yu, r0 + 66, 1.8, .97, 147, 214)      # 흰 호: 위 원 왼쪽(가운데 같음)
        return grain(over(b, shape(lambda d, p: d.ellipse([p(288 - 13.6, 682 - 13.6), p(288 + 13.6, 682 + 13.6)], outline=255, width=round(2.3 * Q))) * .95, (222, 232, 255)), .5)
    if k in ("막대1", "막대2"):                    # 2027-01-01 위 원 흰 선 없애기, 아래 원 호는 원을 따라, 아래 원 둘레 연보라 없애기, 두 원 음영 차, 대수의 막대 무늬 응용
        b = grad([(0, C(124, 152, 248)), (.42, C(96, 112, 230)), (1, C(64, 50, 162))], (Yb - BY0) / h) + rng.uniform(-.5, .5, (h, W, 1)); x0, yu, yd, r0, r1 = 737, 505, 1375, 315, 445
        if k == "막대1": b = bars(b, [1096 + 66 * i for i in range(6)], [306 + 89 * i for i in range(9)], lambda x, y: .62 * (1 - .75 * st(y, 560, 1060)) * (.55 + .45 * st(x, 1090, 1300)))
        else: b = bars(b, [44 + 66 * i for i in range(22)], [290 + 89 * i for i in range(16)], lambda x, y: 0 if abs(x - 1241) < 40 and abs(y + 30 - 1094) < 60 else (.44 - .18 * st(y, 300, 1500)) * (1 - .72 * st(y - .62 * x, 420, 640)))      # 물결 자리는 옅게, 작은 고리 자리는 비움
        b = orb(b, x0, yu, r0 + 140, C(186, 139, 207), .15)
        g2 = lambda y, q, c0, c1: grad([(0, c0), (1, c1)], np.clip((Yb - y) / q / 2 + .5, 0, 1))
        b = orb(b, x0, yu, r0, g2(yu, r0, C(232, 186, 226), C(168, 146, 230)), .94); b = orb(b, x0, yd, r1, g2(yd, r1, C(192, 110, 194), C(112, 66, 182)), .96)      # 위는 밝게, 아래는 짙게
        m = curtain(-150, 470, 1500, 1690, 92, 11.5, 66, 4.6, .10, .62); u = (np.hypot(X - x0, Yb - yu) < r0) | (np.hypot(X - x0, Yb - yd) < r1)
        b = over(b, m * .72 * (1 - .45 * st(X, 950, 1450)), np.where(u[..., None], C(232, 164, 216), C(178, 146, 226)))
        b = circ(b, x0, yd, r1 + 66, 1.7, .95, -56, 24)                                                                    # 아래 원과 가운데가 같은 호
        return grain(over(b, shape(lambda d, p: d.ellipse([p(1241 - 17, 1094 - 17), p(1241 + 17, 1094 + 17)], outline=255, width=round(2.3 * Q))) * .95, (214, 226, 255)), .5)
    if k in ("위아래1", "위아래2", "위아래3", "위아래4", "위아래5", "위아래6", "위아래5선1", "위아래5선2", "위아래5선3", "위아래5선4", "위아래5선5", "위아래5선6", "위아래5선7"):                # 2027-01-01 '원 위아래로' (제목 줄 y 1441 에 안 걸리게)
        b = grad([(0, C(124, 152, 248)), (.42, C(96, 112, 230)), (1, C(64, 50, 162))], (Yb - BY0) / h) + rng.uniform(-.5, .5, (h, W, 1)); x0 = 737
        yu, yd, r0, r1 = {"1": (648, 1046, 356, 356), "2": (565, 1135, 283, 283), "3": (530, 1290, 335, 335), "4": (440, 1440, 356, 356), "5": (505, 1375, 315, 445), "6": (490, 1555, 315, 565)}[k[3]]      # 위·아래 원 높이, 반지름(3·4 간격 넓게, 5·6 아래 원 더 크게)
        for y, q in ((yu, r0), (yd, r1)): b = orb(b, x0, y, q + 140, C(186, 139, 207), .15)
        col = lambda y, q: grad([(0, C(212, 154, 210)), (1, C(150, 118, 212))], np.clip((Yb - y) / q / 2 + .5, 0, 1))
        b = orb(b, x0, yd, r1, col(yd, r1), .94); b = orb(b, x0, yu, r0, col(yu, r0), .80 if k == "위아래1" else .94)
        m = curtain(-150, 470, 1500, 1690, 92, 11.5, 66, 4.6, .10, .62); u = (np.hypot(X - x0, Yb - yu) < r0) | (np.hypot(X - x0, Yb - yd) < r1)
        b = over(b, m * .72 * (1 - .45 * st(X, 950, 1450)), np.where(u[..., None], C(236, 176, 218), C(178, 146, 226)))
        if k[-1] in "67" and "선" in k:           # 2027-01-01 '미적분1에있는 흰선도 참고': 열린 가는 호 둘 + 작은 고리 둘
            AR, RG = {"6": (((455, 480, 222, 48, 232), (1012, 1262, 292, -72, 74)), ((385, 425), (1235, 1215))), "7": (((960, 440, 290, -62, 128), (759, 517, 392, 92, 222)), ((1118, 372), (430, 396)))}[k[-1]]
            for cx, cy, q, a0, a1 in AR: b = circ(b, cx, cy, q, 1.6, .92, a0, a1)
            for cx, cy in RG: b = over(b, shape(lambda d, p: d.ellipse([p(cx - 17, cy - 17), p(cx + 17, cy + 17)], outline=255, width=round(2.3 * Q))) * .95, (214, 226, 255))
            return grain(b, .5)
        if "선" in k:                              # 2027-01-01 '흰 원 선 다시 그리기'
            for cx, cy, q, w, a in {"1": ((x0, yu, 385, 1.6, .85), (x0, yd, 515, 1.6, .85)), "2": ((1035, 640, 318, 1.6, .85), (385, 1110, 262, 1.5, .75)), "3": ((x0, 846, 556, 1.6, .85),),
                                       "4": ((x0 - 205, 395, 300, 1.8, .95), (x0 - 22, yu + 12, 384, 1.5, .70)), "5": ((x0 + 205, 395, 300, 1.8, .95), (x0 + 22, yu + 12, 384, 1.5, .70))}[k[-1]]: b = circ(b, cx, cy, q, w, a)
            return grain(b, .5)
        b = circ(b, x0 + 105, yu + 40, r0 + 25, 1.6, .85); b = circ(b, x0 + 150, yu + 110, r0 + 85, 1.3, .55); return grain(b, .5)
    if k in ("나란히1", "나란히2"):                # 2027-01-01 '두 원을 가로로 정렬하고 배경은 아래쪽이 진하게 그라데이션'
        b = grad([(0, C(124, 152, 248)), (.42, C(96, 112, 230)), (1, C(64, 50, 162))], (Yb - BY0) / h) + rng.uniform(-.5, .5, (h, W, 1)); y0 = 880
        xl, xr, r0 = (262, 1212, 318) if k == "나란히1" else (470, 1004, 372)                                     # 가운데(737)에서 같은 거리
        b = orb(b, xr, y0, r0 + 150, C(186, 139, 207), .15); b = orb(b, xl, y0, r0 + 150, C(186, 139, 207), .15)
        col = lambda x: grad([(0, C(206, 150, 210)), (1, C(150, 118, 210))], np.clip((Yb - y0) / r0 / 2 + .5, 0, 1))
        b = orb(b, xl, y0, r0, col(xl), .94); b = orb(b, xr, y0, r0, col(xr), .94 if k == "나란히1" else .72)
        m = curtain(-150, 470, 1500, 1690, 92, 11.5, 66, 4.6, .10, .62); u = np.minimum(np.hypot(X - xl, Yb - y0), np.hypot(X - xr, Yb - y0)) < r0
        b = over(b, m * .72 * (1 - .45 * st(X, 950, 1450)), np.where(u[..., None], C(236, 176, 218), C(178, 146, 226)))
        b = circ(b, xr - (20 if k == "나란히1" else 70), y0 - 95, r0 + 20, 1.6, .85); b = circ(b, xr + (20 if k == "나란히1" else -40), y0 + 10, r0 + (88 if k == "나란히1" else 70), 1.3, .55); return grain(b, .5)
    if k in ("발표회1", "발표회2", "발표회1그라1", "발표회1그라2", "발표회1그라3"):                # 2027-01-01 '졸업작품발표회 느낌 살리기 가위 실 그림 빼고 원 색감 곡선 물결등 활용'
        F = k == "발표회2"; fx = lambda x: W - x if F else x; b = np.ones((h, W, 3)) * (95, 112, 228)
        if "그라" in k:                            # 2027-01-01 '오른쪽 위 원 있는 시안에서 바탕 그라데이션'
            cs, ang = {"1": ([(104, 136, 244), (95, 112, 228), (104, 84, 200)], 55), "2": ([(92, 160, 246), (95, 114, 230), (150, 104, 214)], 50), "3": ([(74, 76, 190), (95, 112, 228), (130, 152, 246)], 62)}[k[-1]]
            z = X * np.cos(np.radians(ang)) + Yb * np.sin(np.radians(ang)); z = (z - z.min()) / (z.max() - z.min()); b = grad([(0, cs[0]), (.48, cs[1]), (1, cs[2])], z) + rng.uniform(-.5, .5, (h, W, 1))
        b = orb(b, fx(1105), 560, 520, C(186, 139, 207), .15); b = orb(b, fx(1190), 500, 335, C(188, 140, 207), 1.0)
        lo = grad([(0, C(168, 132, 212)), (1, C(150, 133, 211))], np.clip(along(90, 0, 1500, 420), 0, 1)); b = orb(b, fx(270), 1500, 425, lo, .97)
        m = curtain(-150, 470, 1500, 1690, 92, 11.5, 66, 4.6, .10, .62, F); u = np.hypot(X - fx(270), Yb - 1500) < 425; fade = (1 - .45 * st(np.abs(X - fx(0)), 950, 1450))
        b = over(b, m * .80 * fade, np.where(u[..., None], C(232, 158, 208), C(190, 152, 226)))
        b = circ(b, fx(1010), 395, 322, 1.6, .85); b = circ(b, fx(1160), 560, 415, 1.3, .6); return grain(b, .5)
    if k == "물결":
        b = grad([(0, C(104, 126, 240)), (.55, C(92, 106, 226)), (1, C(104, 92, 208))], along(62)); pk = C(226, 148, 206)
        b = orb(b, 250, 470, 455, C(150, 128, 226), .42); b = orb(b, 205, 520, 318, grad([(0, C(238, 160, 206)), (1, C(176, 132, 220))], along(70, 205, 520, 318)), .88)       # 왼쪽 위 원과 옅은 겹원
        b = orb(b, 1235, 1385, 372, grad([(0, C(232, 146, 200)), (1, C(150, 122, 222))], along(70, 1235, 1385, 372)), .80)                                                 # 오른쪽 아래 원
        b = circ(b, 420, 330, 330, 1.5, .75); b = circ(b, 330, 560, 405, 1.3, .55)
        u = np.linspace(-.03, 1.03, 320); N = 54; L1 = []
        for i in range(N):
            t = i / (N - 1); y = 640 + 560 * np.maximum(u, 0) ** 1.15 + 120 * np.sin(2 * np.pi * (u * 1.5 + .62 + .10 * t)) * (.5 + .5 * u) + (t - .25) * (250 + 260 * np.sin(np.pi * (u * .95 + .05)) ** 2) + 26 * np.sin(2 * np.pi * (u * 3.1 + t * .8)) * u
            L1.append(list(zip(u * W, y)))
        m = many(L1, .95); b = over(b, m * .62 * (.55 + .45 * st(X, 0, 700)), (250, 190, 224))
        return grain(b, .8)
    if k == "노을":
        t = (Yb - BY0) / h; b = grad([(0, C(36, 66, 158)), (.52, C(40, 72, 164)), (.78, C(98, 96, 154)), (1, C(206, 142, 104))], np.clip(t + .05 * np.sin(X / W * 2.4 + .4) - .02, 0, 1))
        b = orb(b, 1210, 455, 330, C(150, 172, 232), .55 * (1 - st(Yb, 230, 700)))                                                                                        # 위쪽 옅은 원
        g = st(Yb, 760, 1420); b = orb(b, 255, 1085, 372, grad([(0, C(246, 168, 92)), (.45, C(206, 138, 118)), (1, C(92, 92, 156))], np.clip((Yb - 713) / 744, 0, 1)), .97 - .75 * st(Yb, 960, 1440))                 # 왼쪽 큰 노을 원
        b = orb(b, 1130, 1560, 330, C(206, 212, 232), .62 * (1 - st(Yb, 1250, 1640)))                                                                                     # 오른쪽 아래 옅은 원
        U, V = np.meshgrid(np.linspace(0, 1, 118), np.linspace(0, 1, 40)); tw = 2 * np.pi
        px = 1500 - 1560 * U + 150 * np.sin(tw * (V * .55 + U * .5)) * V; py = 470 + 560 * U + 200 * np.sin(tw * (U * 1.05 + .08)) + (V - .5) * (430 * np.cos(tw * (U * .62 + .05)) + 60) + 40 * np.sin(tw * (U * 1.7 + V * .7))
        dep = .5 + .5 * np.sin(tw * (U * 1.05 + V * .5 + .2)); rd_ = .9 + 2.9 * dep; al = (.18 + .62 * dep) * np.sin(np.pi * np.clip(V, .02, .98)) ** .6 * np.clip(np.sin(np.pi * np.clip(U * .96 + .02, 0, 1)) * 2.2, 0, 1)
        b = dots(b, np.stack([px.ravel(), py.ravel()], 1), rd_.ravel(), al.ravel(), (226, 232, 250)); return grain(b, 4.2)
    p = np.clip(along(118, 740, 900, 820), 0, 1); b = grad([(0, C(98, 84, 214)), (.30, C(150, 92, 206)), (.62, C(196, 130, 190)), (1, C(160, 196, 200))], p)
    def moon(x, y, r, ang, al=1., soft=0, sa=180): return lambda im: orb(im, x, y, r, grad([(0, C(132, 210, 204)), (.26, C(168, 196, 200)), (.44, C(242, 166, 176)), (.58, C(232, 150, 180)), (.72, C(200, 130, 192)), (1, C(150, 114, 206))], np.clip(along(ang, x, y, r), 0, 1)), al, soft, sa)
    b = moon(770, 850, 500, 128, .96, 150, 155)(b); b = moon(130, 1400, 215, 150, .94, 46, 200)(b); b = moon(1385, 1330, 190, 118, .94, 46, 160)(b); b = moon(1330, 420, 84, 120, .9, 40, 200)(b)
    b = circ(b, 770, 850, 556, 1.3, .55, -200, 95); b = circ(b, 748, 872, 612, 1.2, .38, 20, 250)
    for x, y0, l, c in ((210, 380, 120, (255, 244, 236)), (300, 980, 130, (196, 246, 236)), (255, 560, 76, (255, 226, 214)), (1180, 300, 130, (255, 236, 222)), (1262, 590, 110, (206, 250, 242)), (1236, 1130, 84, (255, 240, 232)), (420, 1320, 74, (255, 236, 236))):        # 내려오는 빛줄기
        f = np.exp(-((X - x) / 1.9) ** 2) * st(Yb, y0, y0 + l * .7) * (1 - st(Yb, y0 + l * .92, y0 + l)); b = over(b, f * .8, c)
    return grain(b, 2.6)
def title_lines(im):
    for cy in (1441.65, 1577.65):
        for t, c, rr in ((1.45, (45, 38, 45), 2.4), (0, (255, 255, 255), .95)):
            X0, Y0, w0, h0 = 445, int(cy) - 10, 590, 20; m = Image.new("L", (w0 * 8, h0 * 8), 0)
            ImageDraw.Draw(m).rounded_rectangle(((455.3 - t - X0) * 8, (cy - 2.1 - t - Y0) * 8, (1020.3 + t - X0) * 8 - 1, (cy + 2.1 + t - Y0) * 8 - 1), radius=rr * 8, fill=255)
            a = np.asarray(m.resize((w0, h0), Image.LANCZOS)).astype(float) / 255; im[Y0:Y0 + h0, X0:X0 + w0] = over(im[Y0:Y0 + h0, X0:X0 + w0], a, c)
if __name__ == "__main__":
    im = np.ones((H, W, 3)) * 254.0; im[:250] = cur[:250]; im[1680:] = cur[1680:]; im[BY0:BY1] = np.clip(art(K), 0, 255)
    im = over(im, LO, (255, 255, 255)); im = over(im, L, (4, 5, 6)); im = over(im, mm, WHITE); im = over(im, WO, BLACK); im = over(im, word_a, WHITE); title_lines(im); sv(im, f"시안/CLIMATH_m_미적분2_앞표지_시안{K}{os.environ.get('TAG', '')}.png")
