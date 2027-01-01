# -*- coding: utf-8 -*-
"""CLIMATH(m) 확률과 통계 앞표지 시안 (2027-01-01): python climath_cover_m_prob.py <표지 폴더> <물결|노을|달|도넛1|도넛2|도넛눕1|도넛눕2|도넛결1|도넛결2|도넛결3|원본1|원본2|유리모음1|유리모음2|유리자리1|유리자리2|유리흰|유리한방울|유리두방울|유리세움|유리옮김1|유리옮김2|유리확정|유리더1|유리더2|유리돌림1|유리돌림2|유리올림1|유리올림2|유리정면1|유리정면2|유리노랑1|유리노랑2|유리노랑3|업1|업2|업3|합1|합2|부숨1|부숨2|부숨3|부숨4|부숨5|부숨6|부숨7|부숨8|부숨9|부숨10|부숨11|부숨12|직사각1|직사각2|직사각3|직사각4|직사각5|직사각6|직사각7|직사각8|직사각9|직사각10|직사각11|직사각12|도넛뺌|펼침|확정>
보관해 둔 시안 셋(climath_cover_m_mi2_b.py)의 그림은 그대로, 제목만 '확률과 통계'로. 제목 글자는 C 확률과 통계 앞표지의 흰 글자를 떼어 씀 → 시안/CLIMATH_m_확률과통계_앞표지_시안<종류>.png"""
import os, sys
HERE1 = os.path.dirname(os.path.abspath(__file__)); K1 = sys.argv[2]
SRC1 = open(os.path.join(HERE1, "climath_cover_m_mi2_b.py"), encoding="utf-8").read().split('if __name__ == "__main__"')[0]
if K1.startswith(("도넛", "유리")):                                  # 2027-01-01 '왼쪽 주황 원을 도넛모양으로 변형': 노을 그림에서 왼쪽 원만 바꿔 그림(나머지·입자 그대로)
    i = SRC1.index("g = st(Yb, 760, 1420); b = orb(b, 255, 1085, 372"); j = SRC1.index("\n", i); SRC1 = SRC1[:i] + ("b = donut(b, K1)" if not K1.startswith("유리") and K1 != "도넛뺌" else "pass") + SRC1[j:]
    if K1.startswith("유리") and K1 != "유리노랑1": m0 = SRC1.index("b = orb(b, 1130, 1560, 330"); SRC1 = SRC1[:m0] + "pass" + SRC1[SRC1.index("\n", m0):]      # 오른쪽 아래 흰 원 뺌
    if K1.startswith(("유리올림", "유리정면")) or K1 in ("유리노랑2", "유리노랑3"): m0 = SRC1.index("b = orb(b, 1210, 455, 330"); SRC1 = SRC1[:m0] + "pass" + SRC1[SRC1.index("\n", m0):]      # 오른쪽 위 반원 뺌
    if K1.startswith("도넛눕"):                            # 바탕 아래쪽 주황빛 약하게
        o = "(.78, C(98, 96, 154)), (1, C(206, 142, 104))"; assert o in SRC1; SRC1 = SRC1.replace(o, "(.78, C(90, 92, 158)), (1, C(166, 126, 136))")
    if K1.startswith(("도넛결", "유리")) or K1 == "도넛뺌":                            # 참고 화면의 색감: 차분한 파랑 → 옅은 갈색빛, 입자 조금 더
        o = "[(0, C(36, 66, 158)), (.52, C(40, 72, 164)), (.78, C(98, 96, 154)), (1, C(206, 142, 104))]"; assert o in SRC1; SRC1 = SRC1.replace(o, "BG1").replace("return grain(b, 4.2)", "return grain(b, 5.6)")
        if K1 in ("도넛결3", "도넛뺌") or K1.startswith("유리"):                                # '저 배경을 그대로 쓰되 … 원본과 거의 같게 보이게': 색·입자·사라지는 결만 더 가깝게(배치는 우리 것)
            SRC1 = SRC1.replace("grad(BG1", "grad(BG4" if K1 in ("유리흰", "유리한방울", "유리두방울", "유리세움", "유리옮김1", "유리옮김2", "유리확정", "유리더1", "유리더2", "유리돌림1", "유리돌림2", "유리올림1", "유리올림2", "유리정면1", "유리정면2", "유리노랑2") else "grad(BG3").replace("grain(b, 5.6)", "grain(b, 7.0)").replace("C(150, 172, 232), .55", "C(132, 152, 204), .55").replace("C(206, 212, 232), .62", "C(160, 166, 192), .66").replace("return grain(b, 7.0)", "return grain(glasses(grain(sun(b, K1), 6.4), K1), 2.0) if K1.startswith('유리') else grain(b, 7.0)")
exec(SRC1.replace("__file__", repr(os.path.join(HERE1, "x"))))
BG1 = [(0, C(42, 73, 156)), (.50, C(44, 75, 154)), (.74, C(72, 86, 140)), (1, C(156, 122, 108))]
BG4 = [(0, C(42, 73, 151)), (.46, C(44, 75, 149)), (.63, C(66, 83, 141)), (.80, C(108, 107, 129)), (1, C(154, 130, 121))]      # 유리흰 바탕: 주황 부분을 위로 조금 넓히고 주황빛은 조금 뺌
BG3 = [(0, C(42, 73, 151)), (.60, C(44, 75, 149)), (.74, C(64, 82, 139)), (.88, C(104, 102, 122)), (1, C(150, 119, 103))]
PALS = {4: (((178, 108, 70), (140, 96, 96), (92, 80, 122), (60, 74, 138), (50, 76, 144)), ((218, 152, 92), (188, 136, 108), (132, 112, 126), (86, 92, 140), (64, 82, 142)), ((230, 170, 112), (204, 156, 126), (148, 132, 144), (104, 112, 156), (82, 98, 152))),
        5: (((182, 102, 68), (150, 86, 88), (104, 74, 112), (72, 70, 132), (56, 72, 142)), ((226, 154, 90), (210, 142, 102), (172, 124, 122), (122, 106, 142), (88, 92, 146)), ((240, 180, 116), (226, 166, 126), (190, 150, 146), (142, 130, 162), (110, 114, 160))),
        3: (((176, 120, 88), (132, 100, 104), (88, 84, 124), (60, 76, 138), (50, 76, 144)), ((206, 152, 106), (172, 134, 116), (124, 112, 128), (84, 92, 140), (64, 82, 142)), ((224, 174, 126), (194, 156, 134), (146, 134, 146), (104, 112, 156), (82, 98, 152))),
        0: (((190, 98, 76), (142, 78, 100), (84, 68, 134)), ((246, 168, 92), (226, 146, 108), (166, 116, 142)), ((255, 214, 150), (252, 194, 146), (214, 166, 164))),
        1: (((158, 92, 84), (92, 78, 120), (52, 70, 138)), ((226, 158, 102), (142, 116, 128), (78, 92, 146)), ((248, 200, 146), (184, 150, 148), (118, 128, 172))),
        2: (((168, 92, 80), (124, 78, 102), (74, 70, 130)), ((232, 160, 98), (200, 138, 112), (128, 106, 140)), ((250, 204, 146), (232, 180, 146), (178, 150, 164)))}
def torus(im, x, y, r, tilt, lean, pal=0, fade1=.22, fy=(1150, 1480), hole=.40, Z=2):
    """입체 고리를 3차원으로 셈: 화면 안의 기울기 lean 도 축을 잡고 tilt 도만큼 눕힘(아래쪽이 앞으로). 왼쪽 위 빛 + 구멍 안 그늘 + 옅은 윤기"""
    R1, r1 = r * (1 + hole) / 2, r * (1 - hole) / 2; n = int(2 * r + 24) * Z; u = (np.arange(n) + .5) / Z - n / Z / 2; px, py = [q.ravel() for q in np.meshgrid(u, u)]; a, l = np.radians(tilt), np.radians(lean)
    ax = np.array((np.cos(l), np.sin(l), 0)); nn = np.array((np.sin(l) * np.sin(a) * -1, np.cos(l) * np.sin(a), np.cos(a))) * (1, -1, 1)   # 고리 면의 법선(z가 보는 쪽)
    def sdf(P): h_ = P @ nn; q = P - h_[:, None] * nn; e = np.linalg.norm(q, axis=1); return np.hypot(e - R1, h_) - r1, q / np.maximum(e, 1e-6)[:, None]
    P = np.stack([px, py, np.full(px.size, r + 20.)], 1); act = np.hypot(px, py) < r + 4; hit = np.zeros(px.size, bool)
    for _ in range(90):
        i = np.nonzero(act)[0]
        if not len(i): break
        d, _q = sdf(P[i]); hit[i[d < .15]] = True; act[i[d < .15]] = False; g = i[d >= .15]; P[g, 2] -= d[d >= .15]; act[g[P[g, 2] < -r - 20]] = False
    i = np.nonzero(hit)[0]; d, q = sdf(P[i]); N = P[i] - q * R1; N /= np.linalg.norm(N, axis=1)[:, None]; L_ = np.array((-.45, -.62, .64)); L_ /= np.linalg.norm(L_)
    f = np.clip(N @ L_, -1, 1) * .5 + .5; inner = np.clip(-(N * q).sum(1), 0, 1); f = f * (1 - .30 * inner); Hh = L_ + (0, 0, 1); Hh /= np.linalg.norm(Hh); sp = np.clip(N @ Hh, 0, 1) ** 26
    v = np.clip((P[i, 1] + r) / (2 * r), 0, 1); dark, mid, lite = (grad([(z, C(*c)) for z, c in zip(np.linspace(0, 1, len(q_)), q_)], v) for q_ in PALS[pal])
    t = st(f, .12, 1.0)[:, None]; col = np.where(t < .55, dark + (mid - dark) * t / .55, mid + (lite - mid) * (t - .55) / .45); col = col + (C(255, 240, 220) - col) * (sp * .28)[:, None]
    buf = np.zeros((n * n, 4)); buf[i, :3] = col; buf[i, 3] = 1; buf = buf.reshape(n, n, 4).reshape(n // Z, Z, n // Z, Z, 4).mean((1, 3)); m = n // Z; x0, y0 = round(x - m / 2), round(y - m / 2) - BY0
    xa, xb = max(0, x0), min(W, x0 + m); ya, yb_ = max(0, y0), min(h, y0 + m); c = buf[ya - y0:yb_ - y0, xa - x0:xb - x0]; A_ = c[..., 3:] ; fade = (.98 - fade1 * st(Yb[ya:yb_, xa:xb], *fy))[..., None]; o = im.copy()
    b0 = o[ya:yb_, xa:xb]; o[ya:yb_, xa:xb] = b0 * (1 - A_ * fade) + c[..., :3] * fade; return o
def donut(im, k, x=255, y=1085, r=372):
    """도넛1 = 평평한 고리(구멍 반지름 0.5배) / 도넛2 = 통통한 입체 고리(왼쪽 위에서 빛)"""
    if k.startswith("도넛결"): return torus(im, x, y, r, 36, -24, **{"도넛결1": dict(pal=1, fade1=.60, fy=(960, 1400)), "도넛결2": dict(pal=2, fade1=.34, fy=(1080, 1440)), "도넛결3": dict(pal=3, fade1=.80, fy=(1060, 1400))}[k])
    if k.startswith("도넛눕"): return torus(im, x, y, r, *{"도넛눕1": (36, -24), "도넛눕2": (50, -24)}[k])
    d = np.hypot(X - x, Yb - y); q = {"도넛1": .50, "도넛2": .40}[k] * r; m = (1 - st(d, r - 1, r + .8)) * st(d, q - .8, q + 1); v = np.clip((Yb - y + r) / (2 * r), 0, 1)
    col = grad([(0, C(248, 172, 94)), (.5, C(222, 144, 108)), (1, C(150, 112, 142))], v); al = .97 - .45 * st(Yb, 1060, 1450)
    if k == "도넛2":
        u = np.clip((d - (r + q) / 2) / ((r - q) / 2), -1, 1); nz = np.sqrt(1 - u * u * .96); nx, ny = u * (X - x) / np.maximum(d, 1), u * (Yb - y) / np.maximum(d, 1); L_ = np.array((-.42, -.62, .66))
        f = np.clip(nx * L_[0] + ny * L_[1] + nz * L_[2], 0, 1); dark = grad([(0, C(206, 112, 74)), (.5, C(160, 88, 98)), (1, C(92, 74, 132))], v); lite = grad([(0, C(255, 212, 146)), (.5, C(248, 186, 140)), (1, C(196, 150, 160))], v)
        t = f[..., None]; col = np.where(t < .62, dark + (col - dark) * np.clip(t / .62, 0, 1), col + (lite - col) * np.clip((t - .62) / .38, 0, 1)); al = .98 - .30 * st(Yb, 1100, 1450)
    a = (m * al)[..., None]; return im * (1 - a) + col * a
def disc3(im, x, y, r, tilt, lean, th, tint, deep, a0=.50, a1=.14, Z=3, refr=.25, edge=.80, dens=.008, frost=0):
    """유리 원판(모서리 둥근 얇은 원기둥)을 3차원으로 셈. 넓은 면은 맑게(왼쪽 위 a0 → 오른쪽 아래 a1 만큼만 색이 낌), 테두리는 진한 색 + 밝은 줄, 뒤 그림은 살짝 밀려 비치고 뒤쪽 모서리 줄도 비침"""
    from scipy.ndimage import map_coordinates
    bs = im if not frost else np.stack([cv2.GaussianBlur(im[..., c].astype(np.float32), (0, 0), frost) for c in range(3)], -1)                       # 젖빛 유리: 뒤 그림이 뿌옇게 비침
    rr = th * .46; n = int(2 * (r + th) + 16) * Z; u = (np.arange(n) + .5) / Z - n / Z / 2; px, py = [q.ravel() for q in np.meshgrid(u, u)]; a, l = np.radians(tilt), np.radians(lean); nn = np.array((np.sin(l) * np.sin(a), -np.cos(l) * np.sin(a), np.cos(a)))
    def sd(P): h_ = P @ nn; e = np.sqrt(np.maximum((P * P).sum(1) - h_ * h_, 0)); dx, dy = e - (r - rr), np.abs(h_) - (th / 2 - rr); return np.minimum(np.maximum(dx, dy), 0) + np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) - rr
    ea = np.hypot(px * np.cos(l) + py * np.sin(l), (-px * np.sin(l) + py * np.cos(l)) / max(np.cos(a), .15)); inside = (np.hypot(px, py) < r + th) & (np.abs(-px * np.sin(l) + py * np.cos(l)) < r * np.cos(a) + th)
    def march(sg):
        P = np.stack([px, py, np.full(px.size, sg * (r + th + 10.))], 1); act = inside.copy(); hit = np.zeros(px.size, bool)
        for _ in range(160):
            k_ = np.nonzero(act)[0]
            if not len(k_): break
            d = sd(P[k_]); ok = d < .06; hit[k_[ok]] = True; act[k_[ok]] = False; g = k_[~ok]; P[g, 2] -= sg * d[~ok]; act[g[sg * P[g, 2] < -r - th - 10]] = False
        return P, hit
    F, hf = march(1); B, hb = march(-1); k_ = np.nonzero(hf & hb)[0]; F, B = F[k_], B[k_]
    def nor(P): e = .25; g = np.stack([sd(P + e * np.eye(3)[c]) - sd(P - e * np.eye(3)[c]) for c in range(3)], 1); return g / np.maximum(np.linalg.norm(g, axis=1), 1e-6)[:, None]
    N, M_ = nor(F), nor(B); ln = np.clip(F[:, 2] - B[:, 2], 0, None); c1, c2 = N @ nn, M_ @ -nn; face = st(c1, .90, .995); rim = 1 - face
    of = (N[:, :2] * rim[:, None] * .9 + nn[:2] * .35) * (ln * refr)[:, None]; sx, sy = np.clip(F[:, 0] + x - of[:, 0], 0, W - 1), np.clip(F[:, 1] + y - BY0 - of[:, 1], 0, h - 1); bgc = np.stack([map_coordinates(bs[..., c], [sy, sx], order=1) for c in range(3)], 1)
    g = lambda v, m, s_: np.exp(-((v - m) / s_) ** 2); ang = np.arctan2(F[:, 1], F[:, 0]); lit = .5 + .5 * np.cos(ang - np.radians(-125))                       # 왼쪽 위에서 밝음
    v = np.clip((F[:, 0] * .55 + F[:, 1] * .85 / max(np.cos(a), .3) + r) / (2 * r), 0, 1); al = a0 + (a1 - a0) * v ** .8; col = bgc * (1 - al)[:, None] + C(*tint) * al[:, None]                       # 넓은 면
    er = edge * (1 - np.exp(-dens * ln * 2.2)) + .12; rc = bgc * (1 - er)[:, None] + (C(*deep) * (.72 + .5 * lit)[:, None]).clip(0, 255) * er[:, None]; col = col * face[:, None] + rc * rim[:, None]                           # 테두리 색
    W_ = C(255, 250, 246); add = lambda w_, c=W_: col + (c - col) * np.clip(w_, 0, 1)[:, None]
    col = add(g(c1, .80, .10) * rim * (.35 + .55 * lit)); col = add(g(c1, .18, .07) * (.10 + .30 * (1 - lit))); col = add(g(c1, .45, .10) * .22 * g(ang, -2.2, .7))             # 테두리를 따라 흐르는 밝은 줄
    bk = (1 - st(c2, .55, .99)) * face; col = col + (C(*deep) * .55 + C(*tint) * .45 - col) * (bk * .55)[:, None]; col = add(g(c2, .70, .14) * face * .42)                                                     # 비쳐 보이는 뒤쪽 모서리
    d_ = (F[:, 0] * np.cos(l) + F[:, 1] * np.sin(l)) / r + .35 * (-F[:, 0] * np.sin(l) + F[:, 1] * np.cos(l)) / r / max(np.cos(a), .3); col = add((g(d_, -.42, .16) * .16 + g(d_, -.12, .05) * .09) * face)                          # 넓은 면의 윤기 띠
    buf = np.zeros((n * n, 4)); buf[k_, :3] = col; buf[k_, 3] = 1; m = n // Z; buf = buf.reshape(m, Z, m, Z, 4).mean((1, 3)); x0, y0 = round(x - m / 2), round(y - m / 2) - BY0; xa, xb, ya, yb_ = max(0, x0), min(W, x0 + m), max(0, y0), min(h, y0 + m)
    o = im.copy(); c = buf[ya - y0:yb_ - y0, xa - x0:xb - x0]; o[ya:yb_, xa:xb] = o[ya:yb_, xa:xb] * (1 - c[..., 3:]) + c[..., :3]; return o
mix = lambda a, b, t: tuple(tuple(round(u + (v - u) * t) for u, v in zip(p_, q_)) for p_, q_ in zip(a, b)); WH, OR = ((238, 242, 255), (176, 190, 232)), ((255, 170, 110), (238, 120, 66))
GL = {"맑은노랑": ((306, 250, 92), (238, 160, 44)), "흰한방울": mix(WH, OR, .24), "흰두방울": mix(WH, OR, .46), "노랑": ((255, 208, 96), (238, 160, 44)), "복숭아": ((255, 206, 176), (226, 112, 88)), "흰": ((238, 242, 255), (176, 190, 232)), "분홍": ((244, 200, 214), (196, 120, 150)), "주황": ((255, 132, 78), (222, 58, 36))}
SPOT = [(307, 1289, 112, 46, 10, 18), (310, 1136, 185, 72, 55, 20), (1048, 1234, 269, 62, -41, 26), (1087, 864, 50, 38, 24, 22)]      # 사용자가 빨간 선으로 표시한 네 자리(왼쪽 아래·왼쪽 위·ⓜ 뒤 큰 것·작은 것)
spot = lambda *c: [q + w for q, w in zip(SPOT, c)]
SETS = {"유리자리1": spot(("흰", .46, .18), ("분홍", .60, .24), ("복숭아", .66, .28), ("주황", .92, .80)), "유리세움": [(*SPOT[0], "흰", .48, .18), (*SPOT[1], "분홍", .60, .24), (1048, 1204, 269, 62, -41, 26, "흰한방울", .50, .19), (1087, 864, 50, 57, 66, 22, "노랑", .92, .80)], "유리흰": spot(("흰", .48, .18), ("분홍", .60, .24), ("흰", .50, .17), ("노랑", .92, .80)), "유리한방울": spot(("흰", .48, .18), ("분홍", .60, .24), ("흰한방울", .50, .19), ("노랑", .92, .80)), "유리두방울": spot(("흰", .48, .18), ("분홍", .60, .24), ("흰두방울", .50, .19), ("노랑", .92, .80)), "유리자리2": spot(("복숭아", .66, .30), ("분홍", .60, .24), ("흰", .48, .16), ("주황", .92, .80)),  # (x, y, 반지름, 눕힘, 기울기, 두께, 색, 왼쪽 위 진하기, 오른쪽 아래 진하기) 뒤 → 앞
    "유리모음1": [(1232, 1352, 262, 30, -24, 16, "흰", .40, .12), (1385, 800, 150, 70, 64, 18, "복숭아", .62, .26), (1112, 1205, 232, 69, -30, 26, "분홍", .58, .20), (1222, 1020, 244, 66, 9, 22, "복숭아", .66, .28), (1262, 850, 88, 56, 24, 34, "주황", .92, .80), (1436, 905, 46, 74, 84, 26, "주황", .92, .80)],
    "유리모음2": [(262, 1330, 236, 28, 22, 16, "흰", .40, .12), (110, 905, 138, 70, -62, 18, "복숭아", .62, .26), (330, 1235, 236, 69, 28, 26, "분홍", .58, .20), (262, 1055, 240, 66, -8, 22, "복숭아", .66, .28), (236, 880, 84, 56, -24, 34, "주황", .92, .80), (1300, 1290, 190, 34, -20, 15, "흰", .36, .10), (1362, 1130, 66, 58, 28, 28, "주황", .92, .80)]}
for n_, d_ in (("유리옮김1", 42), ("유리옮김2", 92)): SETS[n_] = [(SPOT[0][0] + d_, *SETS["유리세움"][0][1:]), *SETS["유리세움"][1:]]      # 왼쪽 아래 흰 원판만 오른쪽으로
SETS["유리확정"] = [*SETS["유리옮김2"][:3], (*SETS["유리옮김2"][3][:6], "맑은노랑", .78, .62)]      # 노란 원판을 조금 더 비치게
SETS["유리더1"] = [*SETS["유리확정"], (462, 1018, 84, 58, -68, 24, "복숭아", .74, .40)]; SETS["유리더2"] = [*SETS["유리확정"], (838, 1284, 88, 68, 14, 24, "복숭아", .74, .40)]      # 작은 원판 하나 더: 1 = MATH 의 M 뒤(거의 세움), 2 = ⓜ 뒤(거의 눕힘)
for n_, l_ in (("유리돌림1", 102), ("유리돌림2", 80)): SETS[n_] = [*SETS["유리확정"], (452, 1018, 84, 68, l_, 24, "복숭아", .74, .40)]      # M 뒤 작은 원판이 오른쪽을 보게 + 더 세움(1 = 위가 오른쪽으로, 2 = 위가 왼쪽으로 조금 기움)
for n_, big, yel in (("유리올림1", (1146, 985, 256, 46, -38), (1142, 1290)), ("유리올림2", (1172, 775, 256, 46, -38), (1120, 1165))):      # 큰 원판을 위로 + 조금 더 정면, 노란 원판은 아래로(돌림2 바탕)
    q_ = SETS["유리돌림2"]; SETS[n_] = [q_[0], q_[1], (*big, 26, "흰한방울", .50, .19), (*yel, *q_[3][2:]), q_[4]]
for n_, al in (("유리정면1", (.44, .22)), ("유리정면2", (.56, .34, 9))):      # 큰 원판을 더 위로·글자 뒤로 더 겹치게·거의 정면(1 = 맑은 반투명, 2 = 뿌연 젖빛)
    q_ = SETS["유리올림2"]; SETS[n_] = [q_[0], q_[1], (1062, 612, 262, 30, -38, 24, "흰한방울", *al), q_[3], q_[4]]
SETS["유리노랑1"] = SETS["유리노랑3"] = []; SETS["유리노랑2"] = [q_ for n_, q_ in enumerate(SETS["유리정면2"]) if n_ in (0, 1, 4)]      # 1 = 표시해 주신 그림(도넛뺌) 그대로 + 노란 원, 2 = 지금 시안의 왼쪽 원판 셋 + 노란 원
def sun(b, k, x=938, y=882, r=319):
    """노란 원(글자 뒤): 왼쪽 위 노랑 → 30도 방향 오른쪽 아래로 가며 바탕에 스며듦"""
    if not k.startswith("유리노랑"): return b
    a = np.radians(30); t = np.clip((((X - x) * np.cos(a) + (Yb - y) * np.sin(a)) / r + 1) / 2, 0, 1); al = np.clip(r - np.hypot(X - x, Yb - y) + .5, 0, 1) * (1 - st(t, .22, 1.0)) * .98
    c = grad([(0, C(255, 202, 52)), (.35, C(255, 186, 52)), (.70, C(250, 164, 92)), (1, C(226, 150, 140))], t); return b * (1 - al[..., None]) + c * al[..., None]
def glasses(im, k):
    for x, y, r, t_, l_, th, c, a0, a1, *f_ in SETS[k]: im = disc3(im, x, y, r, t_, l_, th, *GL[c], a0, a1, frost=f_[0] if f_ else 0)
    return im
def sheet(im, ctr, wid, n, rows, lo, hi, ph, al0=.62, f0=.12, f1=.2):
    """천처럼 휘는 점무늬: 가운데 길 ctr, 너비 wid. 점은 길을 따라 조금 길쭉하고, 크기·진하기가 완만하게 바뀌며 양 끝·가장자리에서 사라짐"""
    from scipy.interpolate import PchipInterpolator as PC
    c = np.array(ctr, float); q = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; q /= q[-1]; t = np.linspace(0, 1, n); f = CS1(q, c); P = f(t); D = f(t, 1); D /= np.hypot(*D.T)[:, None]; N = np.stack([-D[:, 1], D[:, 0]], 1); w = PC(q, wid)(t)
    v = np.linspace(-.5, .5, rows); T, V_ = np.meshgrid(t, v); u = V_ + .10 * np.sin(2 * np.pi * (V_ * .8 + T * .5 + ph)); slant = 46 * np.sin(2 * np.pi * (V_ * .55 + ph))
    Q = P[None] + N[None] * (u * w)[..., None] + D[None] * slant[..., None]; dep = .5 + .5 * np.sin(2 * np.pi * (T * .55 + V_ * .5 + ph)); e = np.clip(T / f0, 0, 1) * np.clip((1 - T) / f1, 0, 1) * np.cos(np.pi * V_ * .94) ** .6
    R = (lo + (hi - lo) * dep) * np.clip(w / rows / 11.5, .3, 1)[None]; A = al0 * (.45 + .55 * dep) * e; DD = np.broadcast_to(D[None], Q.shape); Q = np.concatenate([(Q + DD * (R * z)[..., None]).reshape(-1, 2) for z in (-.55, 0, .55)])
    return dots(im, Q, np.tile(R.ravel(), 3), np.tile(A.ravel(), 3), (186, 200, 234))
def like_ref(k):
    """원본1·2: 사용자가 미리캔버스 유료 사용자로 허가받은 디자인(2027-01-01) → 배치까지 원본에 맞춤. 원본 아래 2/3(세로 389~1008)를 띠 폭에 맞춘 자리. 그림 파일은 쓰지 않고 새로 그림"""
    b = grad(BG3, np.clip((Yb - BY0) / h + .05 * (X / W - .5), 0, 1)); g_ = st(np.hypot((X - W) / 1.3, Yb - BY1) * -1, -620, 0)[..., None] * .30; b = b * (1 - g_) + C(196, 134, 84) * g_        # 오른쪽 아래 모서리 주황빛 조금
    b = orb(b, 1215, 300, 290, C(132, 152, 204), .50 * (1 - st(Yb, 250, 540)))
    b = torus(b, 1262, 890, 500, 36, 24, **{"원본1": dict(pal=4, fade1=.74, fy=(980, 1360)), "원본2": dict(pal=5, fade1=.34, fy=(1080, 1400))}[k])
    b = orb(b, 949, 1610, 462, C(160, 166, 192), .62 * (1 - st(Yb, 1210, 1640)))
    b = sheet(b, [(1330, 130), (1385, 300), (1440, 460), (1530, 640)], [360, 360, 330, 260], 32, 24, 1.2, 4.7, .10, .55, .05, .5)
    b = sheet(b, [(700, 740), (900, 800), (1050, 905), (1165, 1060), (1250, 1230), (1330, 1420)], [230, 220, 150, 190, 280, 320], 60, 22, 1.1, 4.3, .42, .60, .15, .35)
    b = sheet(b, [(-60, 300), (10, 460), (80, 640), (190, 860)], [250, 240, 200, 130], 36, 18, 1.1, 3.8, .30, .5, .1, .4)
    return grain(b, 7.0)
from scipy.interpolate import CubicSpline as CS1
def prob_word():
    c = rd("시안/이전_CLIMATH_c_확률과통계_앞표지_흰글씨.png"); y0, y1, x0, x1 = 1470, 1550, 550, 925; p = c[y0:y1, x0:x1]; Z = 6
    g = cv2.resize(p.min(2).astype(np.float32), None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); n, lab = cv2.connectedComponents((g > 150).astype(np.uint8), connectivity=4); keep = np.zeros(g.shape, np.uint8)
    for i in range(1, n):
        q = lab == i
        if q.sum() > 60 and np.median(g[q]) > 247: keep[q] = 1                       # 흰 글자 조각만(바탕·글자 속 구멍은 색이 있음)
    near = cv2.resize(cv2.dilate(keep, np.ones((9, 9), np.uint8)).astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) > .3
    a = np.clip((p.min(2) - 20) / 228, 0, 1) * near; xs = np.nonzero((a > .5).any(0))[0]; w = np.zeros((H, W)); s = round((455.3 + 1020.3) / 2 - (x0 + (xs[0] + xs[-1] + 1) / 2)); w[y0:y1, x0 + s:x1 + s] = a; return w
word_a = prob_word(); WO = grow(word_a, 2)
def cover(band):
    im = np.ones((H, W, 3)) * 254.0; im[:250] = cur[:250]; im[1680:] = cur[1680:]; im[BY0:BY1] = np.clip(band, 0, 255)
    im = over(im, LO, (255, 255, 255)); im = over(im, L, (4, 5, 6)); im = over(im, mm, WHITE); im = over(im, WO, BLACK); im = over(im, word_a, WHITE); title_lines(im); return im
BG5 = [(0, C(30, 56, 132)), (.30, C(40, 72, 152)), (.60, C(50, 80, 156)), (.78, C(84, 94, 146)), (.90, C(134, 112, 132)), (1, C(180, 136, 118))]      # 업그레이드 바탕: 위는 더 깊은 파랑, 아래는 맑은 살구빛 갈색
BG6 = [(0, C(30, 56, 132)), (.28, C(40, 72, 152)), (.47, C(50, 80, 156)), (.64, C(84, 94, 146)), (.78, C(134, 112, 132)), (.91, C(178, 135, 118)), (1, C(192, 143, 114))]      # BG5에서 아래 주황 영역을 위로 넓힘
SX, SY, SR, SA = (872, 882, 350, 70) if K1 in ("부숨7", "부숨9", "부숨11") else (836, 882, 319, 70) if K1 in ("부숨8", "부숨10", "부숨12") or K1.startswith("직사각") else (872, 882, 319, 70) if K1.startswith(("합", "부숨")) else (938, 882, 319, 30)      # 노란 원 자리·반지름·스며드는 방향
def warm(): return np.exp(-(np.maximum(np.hypot(X - SX, Yb - SY) - SR * .55, 0) / 190) ** 2)                     # 노란 원에 가까울수록 1
def cdots(im, P, rad, al, Z=3, hot=C(255, 226, 150), cold=C(226, 232, 250)):
    """점무늬: 노란 원 가까이의 점은 노란빛을 받음"""
    m = np.zeros((h * Z, W * Z), np.float32); o = np.argsort(rad)
    for (x_, y_), r_, a_ in zip(P[o], rad[o], al[o]):
        if r_ > .25 and a_ > .02 and -8 < x_ < W + 8 and BY0 - 8 < y_ < BY1 + 8: cv2.circle(m, (round(x_ * Z * 8), round((y_ - BY0) * Z * 8)), round(r_ * Z * 8), float(a_), -1, cv2.LINE_8, 3)
    a = cv2.resize(m, (W, h), interpolation=cv2.INTER_AREA)[..., None]; w_ = warm()[..., None]; return im * (1 - a) + (cold * (1 - w_) + hot * w_) * a
def wave(fr=1.0):                                                        # 지금 점무늬와 같은 물결
    U, V = np.meshgrid(np.linspace(0, 1, 118), np.linspace(0, 1, 40)); tw = 2 * np.pi
    px = 1500 - 1560 * U + 150 * np.sin(tw * (V * .55 + U * .5)) * V; py = 470 + 560 * U + 200 * np.sin(tw * (U * 1.05 + .08)) + (V - .5) * (430 * np.cos(tw * (U * .62 + .05)) + 60) + 40 * np.sin(tw * (U * 1.7 + V * .7))
    dep = .5 + .5 * np.sin(tw * (U * 1.05 + V * .5 + .2)); al = (.18 + .62 * dep) * np.sin(np.pi * np.clip(V, .02, .98)) ** .6 * np.clip(np.sin(np.pi * np.clip(U * .96 + .02, 0, 1)) * 2.2, 0, 1)
    return np.stack([px.ravel(), py.ravel()], 1), (.9 + 2.9 * dep).ravel(), (al * fr).ravel()
SUNC = [(0, C(255, 214, 84)), (.25, C(255, 196, 56)), (.55, C(253, 170, 74)), (.80, C(240, 142, 110)), (1, C(206, 128, 150))]
def crumble(b, far, n, seed=5, Z=3):
    """노란 원의 아래쪽 면이 그 자리의 그라데이션 색을 지닌 점으로 쪼개져 SA 방향으로 흘러내림: 처음엔 촘촘하고 큰 점(원 모양이 남음) → 멀수록 작고 옅고 성기게"""
    g2 = np.random.default_rng(seed); a = np.radians(SA); L = []
    for q in range(n):
        g_ = np.arange(-SR, SR, 9.5); u, v = [e.ravel() + g2.uniform(-4.2, 4.2, g_.size ** 2) for e in np.meshgrid(g_, g_)]; ok = np.hypot(u, v) < SR - 2; u, v = u[ok], v[ok]; t = (u / SR + 1) / 2
        go = np.clip((t - .40) / .60, 0, 1); k = g2.random(u.size) ** (2.6 if q == 0 else 1.25); d = far * go ** 1.25 * k; u2 = u + d; v2 = v * (1 + .22 * d / far) + g2.normal(0, 1, u.size) * d * .10
        rd_ = (1.5 + 3.0 * st(t, .36, .62)) * (1 - .62 * (d / far) ** .55) * g2.uniform(.55, 1.1, u.size); al = st(t, .36, .58) * (1 - .80 * (d / far) ** .8) * g2.uniform(.55, 1, u.size); L.append(np.stack([SX + u2 * np.cos(a) - v2 * np.sin(a), SY + u2 * np.sin(a) + v2 * np.cos(a), rd_, al, np.clip(.25 + .62 * go - .22 * d / far, 0, 1)], 1))
    L = np.concatenate(L); tt = ((L[:, 0] > 425) & (L[:, 0] < 1050) & (L[:, 1] > 1405) & (L[:, 1] < 1610)); L[tt, 3] *= .35                          # 과목 이름 둘레는 옅게
    for lo in np.arange(0, 1, .125):
        q = L[(L[:, 4] >= lo) & (L[:, 4] < lo + .125 + (lo > .85))]; m = np.zeros((h * Z, W * Z), np.float32)
        for x_, y_, r_, a_, _ in q:
            if -8 < x_ < W + 8 and BY0 - 8 < y_ < BY1 + 8: cv2.circle(m, (round(x_ * Z * 8), round((y_ - BY0) * Z * 8)), round(r_ * Z * 8), float(a_), -1, cv2.LINE_8, 3)
        c = grad(SUNC, np.array([lo + .0625]))[0]; c = c + (C(255, 236, 190) - c) * .22; am = cv2.resize(m, (W, h), interpolation=cv2.INTER_AREA)[..., None]; b = b * (1 - am) + c * am
    return b
def sun2(b, fade=(.30, 1.0), halo=.55):
    d = np.hypot(X - SX, Yb - SY); a = np.radians(SA); t = np.clip((((X - SX) * np.cos(a) + (Yb - SY) * np.sin(a)) / SR + 1) / 2, 0, 1)
    g_ = np.exp(-(np.maximum(d - SR * .8, 0) / 135) ** 1.5) * halo * (1 - .75 * st(t, .25, .95)); b = b + (C(150, 128, 176) - b) * (g_ * .62)[..., None]                      # 둘레로 번지는 은은한 빛
    al = np.clip(SR - d + .5, 0, 1) * (1 - st(t, *fade)); c = grad(SUNC, t)
    c = c + (rim - c) * (.55 * np.exp(-((SR - d) / 26) ** 2) * (1 - st(t, .0, .55)))[..., None]; return b * (1 - al[..., None]) + c * al[..., None]                         # 왼쪽 위 테두리의 밝은 빛
def broken(b, far=400, cut=.40, sp=6.4, big=4.7, seed=5, Z=3, cols=None, rim=C(255, 246, 206), bow=0):
    """투명하게 옅어지는 것 없이 부서짐만으로 그라데이션: 단단한 노란 원(t < cut) + 그 아래는 같은 색의 불투명한 점. 경계에선 점이 서로 붙어 면이 되고, 아래로 갈수록 작아지고 성기며 SA 방향으로 흘러내림"""
    a = np.radians(SA); d = np.hypot(X - SX, Yb - SY); t = (((X - SX) * np.cos(a) + (Yb - SY) * np.sin(a)) / SR + 1) / 2; te = t + bow * ((-(X - SX) * np.sin(a) + (Yb - SY) * np.cos(a)) / SR) ** 2; col = lambda q: grad(cols or [(0, C(255, 212, 80)), (.40, C(255, 192, 58)), (1, C(253, 172, 66))], np.clip(q, 0, 1))
    b = b + (C(150, 128, 176) - b) * (.34 * np.exp(-(np.maximum(d - SR * .8, 0) / 135) ** 1.5) * (1 - st(t, .15, .62)))[..., None]; c = col(t); c = c + (C(255, 246, 206) - c) * (.55 * np.exp(-((SR - d) / 26) ** 2) * (1 - st(t, 0, .40)))[..., None]
    g2 = np.random.default_rng(seed); g_ = np.arange(-SR, SR, sp); u, v = [e.ravel() for e in np.meshgrid(g_, g_)]; v = v + np.tile(np.arange(g_.size) % 2 * sp / 2, g_.size)
    tq = (u / SR + 1) / 2 + bow * (v / SR) ** 2; go = np.clip((tq - cut) / (1 - cut), 0, 1); jt = sp * (.10 + .62 * st(go, .0, .55)); u, v = u + g2.uniform(-1, 1, u.size) * jt, v + g2.uniform(-1, 1, u.size) * jt; tq = (u / SR + 1) / 2 + bow * (v / SR) ** 2; ok = (np.hypot(u, v) < SR - 3) & (tq > cut - .03) & (g2.random(u.size) > .30 * st(go, .05, 1)); u, v, go = u[ok], v[ok], go[ok]
    D = far * go ** 1.25 * g2.random(u.size) ** 2.4; u2 = u + D; v2 = v * (1 + .22 * D / far) + g2.normal(0, 1, u.size) * D * .10; rd_ = (big * (.27 + .73 * (1 - go) ** 1.35)) * (1 - (.45 * st(go, .02, .5)) * g2.random(u.size)) * (1 - .42 * (D / far) ** .6)
    px, py = SX + u2 * np.cos(a) - v2 * np.sin(a), SY + u2 * np.sin(a) + v2 * np.cos(a); al = np.where((px > 425) & (px < 1050) & (py > 1405), .35, 1) * (1 - .30 * D / far); m = np.zeros((h * Z, W * Z), np.float32); o = np.argsort(al)
    for q in o:
        if -8 < px[q] < W + 8 and BY0 - 8 < py[q] < BY1 + 8: cv2.circle(m, (round(px[q] * Z * 8), round((py[q] - BY0) * Z * 8)), round(rd_[q] * Z * 8), float(al[q]), -1, cv2.LINE_8, 3)
    A = np.maximum(cv2.resize(m, (W, h), interpolation=cv2.INTER_AREA), np.clip(SR - d + .5, 0, 1) * (te < cut))[..., None]; print("꽉 찬 넓이", round(float(((d < SR) & (te < cut)).sum() / (d < SR).sum()), 2)); return b * (1 - A) + c * A
def clear(b0):
    """맑은 반투명: 그냥 90%로 겹치면 파랑이 섞여 겨자색이 되므로 색은 맑게 두고(조금 밝게) 뒤의 점무늬가 원 속에서 흰빛으로 은은히 비침"""
    OR2 = [(0, C(255, 150, 62)), (.22, C(255, 172, 68)), (.50, C(255, 200, 78)), (.78, C(255, 214, 98)), (1, C(255, 212, 102))]; b = paper(b0, OR2, 10.5); b = b0 + (b - b0) * .97
    a = np.radians(SA); U = ((X - SX) * np.cos(a) + (Yb - SY) * np.sin(a)) / SR; V = (-(X - SX) * np.sin(a) + (Yb - SY) * np.cos(a)) / SR; D = (np.clip(SR - np.hypot(X - SX, Yb - SY) + .5, 0, 1) * ((U + 1) / 2 + .15 * V ** 2 < .74))[..., None]
    P, rd_, al = wave(1.0); z = np.zeros_like(b); m = np.clip(cdots(z, P, rd_, al).max(-1, keepdims=True) / C(255, 255, 255).max(), 0, 1); return b + (C(255, 250, 232) - b) * m * D * .85
def paper(b, cols, sp=11.0, far=300, cut=.74, bow=.15, seed=5, Z=3):
    """broken과 같은 꽉 찬 원인데 네모난 종이 조각으로 부서짐: 경계에선 조각이 모눈처럼 맞붙고, 멀어질수록 돌고 기울고 작아지며 성기게. 조각마다 밝기가 조금씩 다름. 원 테두리 빛은 없음"""
    a = np.radians(SA); ca, sa = np.cos(a), np.sin(a); d = np.hypot(X - SX, Yb - SY); U = ((X - SX) * ca + (Yb - SY) * sa) / SR; V = (-(X - SX) * sa + (Yb - SY) * ca) / SR; t = (U + 1) / 2; col = lambda q: grad(cols, np.clip(q, 0, 1))
    b = b + (C(150, 128, 176) - b) * (.34 * np.exp(-(np.maximum(d - SR * .8, 0) / 135) ** 1.5) * (1 - st(t, .15, .62)))[..., None]
    A = (np.clip(SR - d + .5, 0, 1) * (t + bow * V ** 2 < cut))[..., None]; b = b * (1 - A) + col(t) * A
    g2 = np.random.default_rng(seed); g_ = np.arange(-SR, SR, sp); u, v = [e.ravel() for e in np.meshgrid(g_, g_)]; tq = (u / SR + 1) / 2 + bow * (v / SR) ** 2; go = np.clip((tq - cut) / (1 - cut), 0, 1)
    ok = (np.hypot(u, v) < SR - sp * .4) & (tq > cut - .03) & (g2.random(u.size) > .34 * st(go, .05, 1)); u, v, go = u[ok], v[ok], go[ok]; n = u.size; go = np.clip(go - .10 * g2.random(n) ** .7 * (go < .22), 0, 1); R = lambda lo, hi: g2.uniform(lo, hi, n)
    D = far * go ** 1.25 * g2.random(n) ** 2.4; jt = sp * .62 * st(go, .0, .42); u2 = u + D + R(-1, 1) * jt; v2 = v * (1 + .22 * D / far) + g2.normal(0, 1, n) * D * .10 + R(-1, 1) * jt
    f = st(go, .02, .40); side = sp * (1.12 - .58 * go ** .8) * (1 - .30 * f * g2.random(n)) * (1 - .35 * (D / far) ** .6); w_, h_ = side, side * (1 - f * R(0, .55)); ro = a + f * R(-1, 1) * 1.3; sk = f * R(-.35, .35)
    cx, cy = SX + u2 * ca - v2 * sa, SY + u2 * sa + v2 * ca; cc = col((u / SR + 1) / 2); li = f * R(-1, 1); cc = np.where(li[:, None] > 0, cc + (C(255, 236, 170) - cc) * (li * .50)[:, None], cc + (C(246, 150, 44) - cc) * (-li * .62)[:, None])
    al = np.where((cx > 425) & (cx < 1050) & (cy > 1405), .35, 1.0); m = np.zeros((h * Z, W * Z, 4), np.float32)
    for q in range(n):
        if not (-20 < cx[q] < W + 20 and BY0 - 20 < cy[q] < BY1 + 20): continue
        x_ = np.array([-1, 1, 1, -1]) * w_[q] / 2; y_ = np.array([-1, -1, 1, 1]) * h_[q] / 2; x_ = x_ + sk[q] * y_; co, si = np.cos(ro[q]), np.sin(ro[q])
        cv2.fillPoly(m, [np.round(np.stack([cx[q] + x_ * co - y_ * si, cy[q] - BY0 + x_ * si + y_ * co], 1) * Z * 8).astype(np.int32)], [float(e * al[q]) for e in cc[q]] + [float(al[q])], cv2.LINE_8, 3)
    m = cv2.resize(m, (W, h), interpolation=cv2.INTER_AREA); return b * (1 - m[..., 3:]) + m[..., :3]
def ball(b, x, y, r, c0, c1):                                             # 작은 공(왼쪽 위에서 빛)
    d = np.hypot(X - x, Yb - y); t = np.clip(np.hypot(X - x + r * .4, Yb - y + r * .45) / (1.6 * r), 0, 1)[..., None]; a = np.clip(r - d + .5, 0, 1)[..., None]; return b * (1 - a) + (c0 * (1 - t) + c1 * t) * a
def up(k):
    t = (Yb - BY0) / h; b = grad(BG6 if K1 in ("부숨7", "부숨8", "부숨9", "부숨10", "부숨11", "부숨12") or K1.startswith("직사각") else BG5, np.clip(t + .03 * np.sin(X / W * 2.4 + .4) * st(X, 0, 500), 0, 1)); g2 = np.random.default_rng(11)
    if k == "업1":                                                       # 빛과 궤도
        b = sun2(b); P, rd_, al = wave(); b = cdots(b, P, rd_, al * 1.05)
        for r_, a0, a1, a_ in ((392, 196, 372, .62), (470, 150, 330, .34), (470, 20, 74, .30)): b = circ(b, SX, SY, r_, 1.5, a_, a0, a1)
        q = lambda r_, an: (SX + r_ * np.cos(np.radians(an)), SY + r_ * np.sin(np.radians(an)))
        b = ball(b, *q(392, 318), 17, C(255, 255, 255), C(196, 208, 244)); b = ball(b, *q(470, 46), 26, C(255, 226, 130), C(240, 146, 70)); b = ball(b, *q(470, 205), 9, C(255, 255, 255), C(206, 216, 246))
    if k == "업2":                                                       # 30도 방향으로 점이 되어 흩어지는 원(확률)
        b = sun2(b, (.34, .80)); P, rd_, al = wave(.9); b = cdots(b, P, rd_, al); a = np.radians(30); N = 4200; u = g2.beta(1.6, 2.5, N) * 860 - 130; sp = np.sqrt(np.clip(1 - (u / SR) ** 2, 0, 1)) * SR; v = np.where(u < 210, g2.uniform(-1, 1, N) * sp, g2.normal(0, 1, N) * (158 + .04 * u))
        px, py = SX + u * np.cos(a) - v * np.sin(a), SY + u * np.sin(a) + v * np.cos(a); f = np.clip((u + 130) / 900, 0, 1); rd2 = (1.1 + 3.1 * g2.random(N) ** 2.6) * (1 - .40 * f); al2 = np.clip((u + 130) / 170, 0, 1) * (1 - f) ** .9 * (.45 + .55 * g2.random(N))
        b = cdots(b, np.stack([px, py], 1), rd2, al2, hot=C(255, 214, 104), cold=C(255, 226, 186))
    if k in ("합1", "합2"):                                              # 업1(궤도) + 업2(흩어지는 점), 70도
        b = sun2(b, (.36, .84)); P, rd_, al = wave(.95); b = cdots(b, P, rd_, al); b = crumble(b, 430 if k == "합1" else 620, 1 if k == "합1" else 2)
        for r_, a0, a1, a_ in ((392, 196, 372, .62), (470, 150, 330, .34), (470, 350, 412, .30)): b = circ(b, SX, SY, r_, 1.5, a_, a0, a1)
        q = lambda r_, an: (SX + r_ * np.cos(np.radians(an)), SY + r_ * np.sin(np.radians(an)))
        b = ball(b, *q(392, 318), 17, C(255, 255, 255), C(196, 208, 244)); b = ball(b, *q(470, 22), 25, C(255, 226, 130), C(240, 146, 70)); b = ball(b, *q(470, 187), 10, C(255, 255, 255), C(206, 216, 246))
    if k.startswith("직사각"):                                          # '노란원 통째로 빼고 대수에 있는 직사각형 패턴': 대수와 같은 막대(9칸×10줄, 66×89 간격). 글자에 거의 가려 조각만 보일 자리는 뺌
        P, rd_, al = wave(.95); b = cdots(b, P, rd_, al); q = lambda r_, an: (SX + r_ * np.cos(np.radians(an)), SY + r_ * np.sin(np.radians(an))); ink = np.maximum(np.maximum(LO, L), mm)
        def vis(x, y): xa, ya = round(x), round(y); return 1 - float((ink[ya - 2:ya + 46, xa - 9:xa + 10] > .3).mean())
        inm = lambda x, y: np.hypot(x - 917, y + 24 - 1191) < 84; A0 = .80 if k == "직사각1" else .88
        if k in ("직사각3", "직사각4", "직사각5", "직사각6", "직사각7", "직사각8", "직사각9", "직사각10", "직사각11", "직사각12"):                                  # '맨 밑줄은 지우고 … 그라데이션 … 오른쪽아래 연두빛으로 … 패턴 넣은 뒤 그 위에 글자올리기': 9칸×9줄을 빠짐없이 깔고 글자를 위에
            dx_ = int(os.environ.get("DX", 20)) if k in ("직사각5", "직사각6", "직사각7", "직사각8", "직사각9", "직사각10", "직사각11", "직사각12") else 0      # 직사각5: 무늬만 왼쪽으로 조금
            d_ = np.clip((X + dx_ - 562) / 544 * .5 + (Yb - 537) / 767 * .5, 0, 1); b = bars(b, [570 - dx_ + 66 * i for i in range(9)], [537 + 89 * i for i in range(9)], lambda x, y: .92, (lambda c: c + (255 - c) * (float(os.environ.get("WH", .22)) if k in ("직사각10", "직사각11", "직사각12") else 0))(grad({"직사각6": [(0, C(255, 128, 40)), (.50, C(255, 156, 56)), (.70, C(255, 200, 84)), (.84, C(212, 230, 98)), (1, C(156, 232, 110))], "직사각7": [(0, C(255, 122, 34)), (.62, C(255, 144, 48)), (.80, C(255, 192, 78)), (.91, C(216, 228, 96)), (1, C(160, 232, 108))]}.get("직사각6" if k in ("직사각8", "직사각9", "직사각10", "직사각11", "직사각12") else k, [(0, C(255, 150, 62)), (.42, C(255, 206, 88)), (.70, C(206, 232, 100)), (1, C(150, 232, 112))]), d_)))      # 직사각10: 막대 색에 흰색 한 방울
        else:
            b = bars(b, [570 + 66 * i for i in range(9)], [537 + 89 * i for i in range(10)], lambda x, y: 0 if inm(x, y) or vis(x, y) < .55 else A0 * (1 - .30 * st(y, 900, 1340)), grad([(0, C(255, 166, 70)), (.45, C(255, 206, 92)), (1, C(255, 226, 170))], np.clip((Yb - 537) / 800, 0, 1)))
        if k in ("직사각1", "직사각3", "직사각5", "직사각6", "직사각7", "직사각8", "직사각9", "직사각10", "직사각11", "직사각12"):
            ox = int(os.environ.get("OX", 70)) if k in ("직사각8", "직사각9", "직사각10", "직사각11", "직사각12") else 0; cx_ = SX - ox; q = lambda r_, an: (cx_ + r_ * np.cos(np.radians(an)), SY + r_ * np.sin(np.radians(an)))      # 직사각8: 흰 선·공만 왼쪽으로
            for r_, a0, a1, a_ in ((392, 206, 372, .62), (470, 150, 330, .34), (470, 350, 403 if ox else 412, .30)): b = circ(b, cx_, SY, r_, 1.5, a_, a0, a1)
            b = ball(b, *q(392, float(os.environ.get("BA", 350)) if k in ("직사각9", "직사각10", "직사각11", "직사각12") else 337 if ox else 329), float(os.environ.get("BR", 11.5)) if k in ("직사각9", "직사각10", "직사각11", "직사각12") else 17, C(255, 255, 255), C(196, 208, 244)); b = ball(b, *q(470, 22), 13, *((C(186, 213, 136), C(120, 184, 97)) if k == "직사각12" else (C(214, 244, 132), C(132, 208, 84)) if k == "직사각11" else (C(255, 255, 255), C(200, 211, 245)))); b = ball(b, *q(470, 166), 18 if k in ("직사각11", "직사각12") else 22, C(255, 206, 92), C(243, 136, 36))      # 직사각12: 80% 비침으로 보이던 색을 그대로 불투명하게(흰 선 위에 얹음)
    if k.startswith("부숨"):                                            # 합1에서: 투명 그라데이션 없이 부서짐만, 오른쪽 공은 작게·흰색, 왼쪽 작은 공은 노랑·조금 크게·M 옆
        P, rd_, al = wave(.95); b = cdots(b, P, rd_, al); new = k not in ("부숨1", "부숨2"); OR = [(0, C(250, 140, 48)), (.22, C(253, 162, 52)), (.50, C(255, 192, 60)), (.78, C(255, 206, 78)), (1, C(255, 204, 84))]      # 부숨3·4: 3분의 2 넘게 꽉 찬 원, 위쪽 주황빛
        b0 = b; b = {"부숨11": lambda: clear(b0), "부숨12": lambda: clear(b0), "부숨9": lambda: b0 + (paper(b0, OR, 10.5) - b0) * .90, "부숨10": lambda: b0 + (paper(b0, OR, 10.5) - b0) * .90, "부숨1": lambda: broken(b), "부숨2": lambda: broken(b, 440, .40, 8.4, 6.1), "부숨5": lambda: paper(b, OR, 10.5), "부숨7": lambda: paper(b, OR, 10.5), "부숨8": lambda: paper(b, OR, 10.5), "부숨6": lambda: paper(b, OR, 15.0, 340), "부숨3": lambda: broken(b, 300, .74, 6.0, 4.5, cols=OR, rim=C(255, 214, 150), bow=.15), "부숨4": lambda: broken(b, 260, .84, 6.0, 4.5, cols=OR, rim=C(255, 214, 150), bow=.15)}[k]()
        r1 = 410 if k in ("부숨7", "부숨9", "부숨11") else 392
        for r_, a0, a1, a_ in ((r1, 206 if k in ("부숨8", "부숨10", "부숨12") else 196, 372, .62), (470, 150, 330, .34), (470, 350, 412, .30)): b = circ(b, SX, SY, r_, 1.5, a_, a0, a1)
        q = lambda r_, an: (SX + r_ * np.cos(np.radians(an)), SY + r_ * np.sin(np.radians(an)))
        b = ball(b, *q(r1, 318), 17, C(255, 255, 255), C(196, 208, 244)); b = ball(b, *q(470, 22), 13, C(255, 255, 255), C(200, 211, 245)); b = ball(b, *q(470, 166), 22, C(255, 206, 92), C(243, 136, 36)) if new else ball(b, *q(470, 166), 16, C(255, 228, 130), C(246, 164, 58))
    if k == "업3":                                                       # 점으로 그린 정규분포 산 + 뒤에 뜬 노란 원
        b = sun2(b, (.42, 1.06)); R_ = 46; u = np.linspace(-3.5, 3.5, 190)
        for j in range(R_):
            z = j / (R_ - 1); sc = .74 + .50 * z; base = 1010 + 420 * z ** 1.25; am = 640 * np.exp(-((z - .30) / .30) ** 2); px = 700 + u * 232 * sc; py = base - am * np.exp(-u * u / 2) + 10 * np.sin(u * 1.7 + z * 6)
            sl = np.abs(u) * np.exp(-u * u / 2); al = (.22 + .50 * (1 - z) + .22 * sl) * (.30 + .70 * st(z, 0, .12)) * (1 - st(z, .62, 1.0)) * np.clip((3.5 - np.abs(u)) * .9 + .25, 0, 1); b = cdots(b, np.stack([px, py], 1), np.full(190, 1.15 + 1.25 * z) + .5 * sl, al, Z=2)
    return grain(b, 5.0)
def fix(k="직사각12", final=False):
    """앞표지 시안 k 에 맞춘 책등(x 1178~1413)·뒤표지(x 1178~1473): 띠 = 그 바탕의 왼쪽 끝 세로 색 + 같은 고운 입자(원·도넛·점무늬는 접힘선에서 끝남). final 이면 정식 파일로.
    책등 글자 = C 확률과 통계 책등의 제목을 흰색으로, ⓒ 자리에 (m) 공통수학1 책등의 ⓜ(가운데 같은 자리)."""
    bg, gr = {"노을": ([(0, C(36, 66, 158)), (.52, C(40, 72, 164)), (.78, C(98, 96, 154)), (1, C(206, 142, 104))], 4.2), "도넛결3": (BG3, 7.0), "도넛뺌": (BG3, 7.0), "유리흰": (BG4, 6.7), "유리한방울": (BG4, 6.7), "유리두방울": (BG4, 6.7), "유리세움": (BG4, 6.7), "유리옮김1": (BG4, 6.7), "유리옮김2": (BG4, 6.7), "유리확정": (BG4, 6.7), "유리더1": (BG4, 6.7), "유리더2": (BG4, 6.7), "유리돌림1": (BG4, 6.7), "유리돌림2": (BG4, 6.7), "유리올림1": (BG4, 6.7), "유리올림2": (BG4, 6.7), "유리정면1": (BG4, 6.7), "유리정면2": (BG4, 6.7), "유리노랑1": (BG3, 6.7), "유리노랑3": (BG3, 6.7), "유리노랑2": (BG4, 6.7), "합1": (BG5, 5.0), "부숨5": (BG5, 5.0), "부숨11": (BG6, 5.0), "부숨12": (BG6, 5.0), "직사각6": (BG6, 5.0), "직사각8": (BG6, 5.0), "직사각9": (BG6, 5.0), "직사각10": (BG6, 5.0), "직사각11": (BG6, 5.0), "직사각12": (BG6, 5.0)}[k]
    out = (lambda n: "CLIMATH_m_확률과통계_" + n) if final else (lambda n: "시안/CLIMATH_m_확률과통계_%s_시안%s" % (n, k))
    fr = rd("시안/CLIMATH_m_확률과통계_앞표지_시안%s.png" % k); t = (Yb[:, 0] - BY0) / h
    if final: sv(fr, out("앞표지") + ".png")
    g = grad(bg, np.clip(t + .05 * np.sin(.4) - .02, 0, 1))[:, None]
    def ink(n):                                                                       # 검은 글자 진하기(바탕은 가로로 한 색)
        s = rd(n + ".png"); r = s[480:900, 1300:1414]; bg = np.median(r[:, -14:], 1)[:, None]; a = np.clip(((bg - r) / (bg - 6)).mean(2), 0, 1); a[a < .06] = 0; return a
    a, m = ink("CLIMATH_c_확률과통계_책등"), ink("시안/이전_CLIMATH_공통수학1_책등_글자높이전"); cut = np.nonzero((a > .3).any(1))[0]; g0 = np.split(cut, np.nonzero(np.diff(cut) > 1)[0] + 1)[-1][0] - 4
    a[g0:] = m[g0:]; A = np.zeros((H, 1414)); A[480:900, 1300:1414] = a; print("ⓜ 자리 y", g0 + 484, "글자 끝", np.nonzero((a > .3).any(1))[0][-1] + 480)
    for base, x1, n in (("책등", 1414, "책등"), ("뒤표지", W, "뒤표지")):
        o = rd("CLIMATH_m_미적분2_%s.png" % base); o[250:1680, 1170:] = 255.0; nz = grain(np.zeros((h, W, 3)), gr)[:, :x1 - 1178]; o[BY0:BY1, 1178:x1] = g + nz
        if n == "책등": o = o * (1 - A[..., None]) + WHITE * A[..., None]
        sv(o, out(n) + ".png")
if __name__ == "__main__":
    if K1 == "확정": fix(final=True)
    elif K1 == "펼침": fix()
    else: sv(cover(like_ref(K1) if K1.startswith("원본") else up(K1) if K1.startswith(("업", "합", "부숨", "직사각")) else art("노을" if K1.startswith(("도넛", "유리")) else K1)), f"시안/CLIMATH_m_확률과통계_앞표지_시안{K1}.png")
