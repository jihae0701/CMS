# -*- coding: utf-8 -*-
"""(m) 공통수학2 앞표지: 띠 대신 둥근 유리칩 시안 (2027-01-01)
python climath_cover_gong2_chip.py <표지 폴더> <칩1|칩2> [배율 1] [표본 수 256]  → 시안/CLIMATH_공통수학2_앞표지_시안칩N.png
mitsuba(빛의 굴절·흡수를 계산하는 입체 그림 도구)로 유리 원판을 그림. 바탕·글자·제목은 climath_cover_gong2_ribbon.py 것을 그대로 씀.
"""
import os, sys
import mitsuba as mi
HERE = os.path.dirname(os.path.abspath(__file__)); MODE = sys.argv[2]; SC = float(sys.argv[3]) if len(sys.argv) > 3 else 1; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 256
_s = open(os.path.join(HERE, "climath_cover_gong2_ribbon.py"), encoding="utf-8").read().replace("; K = 3", "; K = 1"); exec(_s.split("ys = np.arange(Y0 + 2")[0].split("TONE = ")[0], globals())
mi.set_variant("llvm_ad_rgb"); T = mi.ScalarTransform4f
Y0 = 260; Y1 = 1666; BH = Y1 - Y0; PAD = 1300; U = 100.
Yk, Xk = np.mgrid[-PAD:BH + PAD, -PAD:W + PAD].astype(float); Yk += Y0; yc = Yk.clip(Y0 + 4, Y1 - 4); xc = Xk.clip(0, W - 1)
ys = np.arange(Y0 + 6, Y1 - 2); pf = np.stack([np.polyval(np.polyfit((ys - 965) / 700, row[ys, c], 7), (yc - 965) / 700) for c in range(3)], -1)
BG = pf + st(xc, 0, 900)[..., None] * np.array((9., 7., 1.)) - st(xc, 900, 1473)[..., None] * np.array((4., 6., 3.))
VIO, MINT, WHITE = ((150, 118, 255), (196, 170, 255)), ((40, 196, 222), (138, 236, 232)), ((255, 255, 255), (255, 255, 255))
def dot(cx, cy, r, tone, ang=60, al=1.):                                  # 뒤에 놓이는 불투명 원(은은한 그러데이션)
    global BG
    m = np.clip(r - np.hypot(Xk - cx, Yk - cy) + .5, 0, 1) * al; v = ((Xk - cx) * np.cos(np.radians(ang)) + (Yk - cy) * np.sin(np.radians(ang))) / r * .5 + .5
    BG = BG * (1 - m[..., None]) + (np.array(tone[0], float) * (1 - v[..., None]) + np.array(tone[1], float) * v[..., None]) * m[..., None]
SH = []; VEIL = []; TMP = os.environ.get("CHIP_TMP", "/tmp")
def disc(cx, cy, r, th, n, z, absorb, rough=0., ior=1.45, solid=None):                # 유리 원판: 가운데 (cx,cy), 반지름, 두께, 바라보는 방향 n, 앞뒤 위치 z, 빛을 먹는 양(rgb), 뿌연 정도
    if rough and n[2] > .98: VEIL.append((cx, cy, r))
    rb = th * .32; k = np.linspace(0, np.pi / 2, 9); pr = [(r * f, th / 2) for f in (0, .5, .9)] + [(r - rb + rb * np.sin(t), th / 2 - rb + rb * np.cos(t)) for t in k]; pr += [(x, -y) for x, y in pr[::-1]]; pr = np.array(pr); N = 360; a = np.arange(N) * 2 * np.pi / N
    V = np.stack([np.outer(pr[:, 0], np.cos(a)), np.outer(pr[:, 0], np.sin(a)), np.outer(pr[:, 1], np.ones(N))], -1); g = np.array([[0, 1]] * 3 + [(np.sin(t), np.cos(t)) for t in k]); g = np.r_[g, g[::-1] * (1, -1)]; Nn = np.stack([np.outer(g[:, 0], np.cos(a)), np.outer(g[:, 0], np.sin(a)), np.outer(g[:, 1], np.ones(N))], -1)
    n = np.array(n, float); n /= np.linalg.norm(n); up = np.array((0, 1., 0)) if abs(n[1]) < .95 else np.array((1., 0, 0)); e1 = np.cross(up, n); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); R = np.stack([e1, e2, n])
    V = V.reshape(-1, 3) @ R / U + np.array(((cx - W / 2) / U, -(cy - Y0 - BH / 2) / U, z)); Nn = Nn.reshape(-1, 3) @ R; i, j = np.mgrid[0:len(pr) - 1, 0:N]; A = i * N + j; Bq = i * N + (j + 1) % N; F = np.concatenate([np.stack([A, A + N, Bq], -1).reshape(-1, 3), np.stack([Bq, A + N, Bq + N], -1).reshape(-1, 3)])
    bs = {"type": "roughdielectric", "distribution": "ggx", "alpha": rough, "int_ior": ior} if rough else {"type": "dielectric", "int_ior": ior}
    fn = os.path.join(TMP, "%s_d%d.obj" % (MODE, len(SH))); F1 = F + 1
    with open(fn, "w") as w: w.write("".join("v %.6f %.6f %.6f\n" % tuple(v) for v in V) + "".join("vn %.6f %.6f %.6f\n" % tuple(v) for v in Nn) + "".join("f %d//%d %d//%d %d//%d\n" % (x, x, y, y, z_, z_) for x, y, z_ in F1))
    if solid is not None: SH.append({"type": "obj", "filename": fn, "bsdf": {"type": "diffuse", "reflectance": {"type": "rgb", "value": [float(v) for v in solid]}}}); return
    SH.append({"type": "obj", "filename": fn, "bsdf": bs, "interior": {"type": "homogeneous", "albedo": 0., "sigma_t": {"type": "rgb", "value": [float(v / max(absorb)) for v in absorb]}, "scale": float(max(absorb))}})
cv, cm, cw = np.array((.37, 1.15, .05)), np.array((1.6, .10, .10)), np.array((.10, .06, .04))      # 보라 유리, 푸른 민트 유리, 맑은 유리
co = np.array((.02, .50, 2.6))
def orange(cx, cy, r, th, n, z):                                       # 작은 주황 칩: 주황 유리 + 뒷면에 얇은 밝은 판(푸른 바탕에서도 색이 탁해지지 않게)
    u = np.array(n, float); u /= np.linalg.norm(u); k = th * .36; disc(cx, cy, r, th, n, z, co); disc(cx - u[0] * k, cy + u[1] * k, r * .80, th * .08, n, z - u[2] * k / U, co, solid=(1., .74, .24))
exec(open(os.path.join(HERE, "climath_cover_gong2_chip_layout.py"), encoding="utf-8").read().split("#== %s ---" % MODE)[1].split("#==")[0])
eh, ew = 128, 256; ty, tx = np.mgrid[0:eh, 0:ew] / np.array((eh, ew)).reshape(2, 1, 1); env = .80 + .55 * np.cos(ty * np.pi)[..., None] * np.ones(3) * .5 + np.array((.02, .0, .10)); 
for c0, c1, w0, w1, p in ((.10, .30, .25, .15, 1.3), (.62, .30, .12, .20, .6), (.38, .55, .06, .25, .5)): env += p * (np.exp(-((tx - c0) / w0) ** 6 - ((ty - c1) / w1) ** 6))[..., None]
env *= (1 - .45 * np.exp(-((ty - .80) / .10) ** 4))[..., None]
bgimg = mi.Bitmap(np.ascontiguousarray(BG.clip(0, 255).round().astype(np.uint8)[::-1])); w_, h_ = int(W * SC), int(BH * SC)
sc = {"type": "scene", "integrator": {"type": "aov", "aovs": "nn:sh_normal", "i": {"type": "volpath", "max_depth": 24, "rr_depth": 30}},
      "sensor": {"type": "orthographic", "near_clip": .1, "far_clip": 100., "to_world": T().look_at(origin=[0, 0, 30], target=[0, 0, 0], up=[0, 1, 0]) @ T().scale([W / 2 / U, W / 2 / U, 1]), "film": {"type": "hdrfilm", "width": w_, "height": h_, "rfilter": {"type": "box"}, "pixel_format": "rgb"}, "sampler": {"type": "independent", "sample_count": SPP}},
      "env": {"type": "envmap", "bitmap": mi.Bitmap(env.astype(np.float32)), "scale": 1., "to_world": T().rotate([0, 1, 0], 0)},
      "bg": {"type": "rectangle", "to_world": T().translate([0, 0, -6]) @ T().scale([(W / 2 + PAD) / U, (BH / 2 + PAD) / U, 1]), "bsdf": {"type": "diffuse", "reflectance": 0.}, "emitter": {"type": "area", "radiance": {"type": "bitmap", "bitmap": bgimg, "filter_type": "bilinear", "wrap_mode": "clamp"}}}}
for i, m in enumerate(SH): sc["d%d" % i] = m
S_ = mi.load_dict(sc); acc = 0; PASS = max(1, round(SPP / 64))
for k in range(PASS): acc = acc + np.array(mi.render(S_, spp=min(SPP, 64), seed=k))
acc = acc / PASS; np.save(TMP + "/chip_%s.npy" % MODE, acc.astype(np.float32)); rgb = acc[..., :3].astype(np.float32)
try:
    import oidn
    dv = oidn.NewDevice(); oidn.CommitDevice(dv); ft = oidn.NewFilter(dv, "RT"); out = np.zeros_like(rgb); rgb = np.ascontiguousarray(rgb); nn_ = np.ascontiguousarray(acc[..., 3:6].astype(np.float32)); alb = np.ones_like(rgb)
    oidn.SetSharedFilterImage(ft, "color", rgb, oidn.FORMAT_FLOAT3, w_, h_); oidn.SetSharedFilterImage(ft, "output", out, oidn.FORMAT_FLOAT3, w_, h_); oidn.SetFilter1b(ft, "hdr", True) if hasattr(oidn, "SetFilter1b") else None; oidn.CommitFilter(ft); oidn.ExecuteFilter(ft); print("oidn", oidn.GetDeviceError(dv)); rgb = out.copy() if out.max() > 0 else rgb
except Exception as ex: print("잡음 지우개 없음:", repr(ex)[:200])
x = rgb.clip(0, 1); srgb = np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055) * 255
if SC != 1: srgb = cv2.resize(srgb.astype(np.float32), (W, BH), interpolation=cv2.INTER_AREA if SC > 1 else cv2.INTER_CUBIC)
for vx, vy, vr in VEIL:                                                    # 뿌연 원: 왼쪽 위가 살짝 밝은 흰 막
    gx, gy = np.meshgrid(np.arange(W), np.arange(Y0, Y1)); v = np.clip(vr - 5 - np.hypot(gx - vx, gy - vy) + .5, 0, 1) * (.20 - .10 * (((gx - vx) + (gy - vy)) / vr * .5 + .5).clip(0, 1)); srgb = srgb * (1 - v[..., None]) + 255 * v[..., None]
tail = _s[_s.index("def over(o, a, c)"):].replace("시안새띠{KIND}", "시안{MODE}"); o = cur.copy(); o[Y0:Y1] = srgb + np.random.default_rng(1).uniform(-.5, .5, (BH, W, 1)); exec(tail, globals())
