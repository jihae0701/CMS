# -*- coding: utf-8 -*-
"""방학특강 '대수 실전' 표지 → 인쇄소용 PDF(210x285mm + 사방 도련 3mm, CMYK 벡터, 글자는 윤곽선). special_front.py 가 만든 HTML·PDF에서 모양·글자 자리를 읽음.
python special_print.py <special_front 출력 폴더> <글꼴 폴더> <FOGRA39L_coated.icc> <D2|BACK|고1모의고사_가안|대수모의고사_가안|기하_가안|<책>_책등|<책>_뒤표지> <나올 PDF>"""
import base64, io, math, os, re, sys
import numpy as np, pymupdf, potrace
from PIL import Image, ImageCms
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
src, fdir, icc, key, out = sys.argv[1:6]
svg = open(os.path.join(src, "인쇄%s.html" % key), encoding="utf-8").read(); svg = svg[svg.index("<svg"):]
W, H, B, MM = float(re.search(r'viewBox="-3 -3 ([\d.]+) ', svg)[1]) - 6, 285, 3, 72 / 25.4
T = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), ImageCms.getOpenProfile(icc), "RGB", "CMYK", 1, flags=0x2000)
def cmyk(h):
    h = h.lower()
    if h == "#ffffff": return (0, 0, 0, 0)          # 흰 글자 = 잉크 없음
    if h == "#0b0b12": return (0, 0, 0, 1)          # 가는 검은 고리 = 먹 한 색(판 어긋남 막기)
    im = Image.new("RGB", (1, 1), tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))); return tuple(round(v / 255, 3) for v in ImageCms.applyTransform(im, T).getpixel((0, 0)))
col = lambda h, op="k": "%g %g %g %g %s\n" % (cmyk(h) + (op,)); used = {}
class Pen(BasePen):
    def __init__(s, gs, f): super().__init__(gs); s.f = f; s.o = []
    def _moveTo(s, p): s.o.append("%.4f %.4f m" % s.f(p))
    def _lineTo(s, p): s.o.append("%.4f %.4f l" % s.f(p))
    def _curveToOne(s, a, b, c): s.o.append("%.4f %.4f %.4f %.4f %.4f %.4f c" % (s.f(a) + s.f(b) + s.f(c)))
    def _closePath(s): s.o.append("h")
F = {n: TTFont(os.path.join(fdir, n + ".otf")) for n in ("Pretendard-Black", "Pretendard-Medium")}
def glyph(font, ch, x, y, d, size):
    f = F[font]; gs = f.getGlyphSet(); k = size / f["head"].unitsPerEm; c, s = d
    p = Pen(gs, lambda q: (x + k * (q[0] * c + q[1] * s), y + k * (q[0] * s - q[1] * c))); gs[f.getBestCmap()[ord(ch)]].draw(p); return "\n".join(p.o) + "\n"
# 글자: 크롬 PDF에서 글자마다 자리·방향(mm, 재단선 기준)
tr = {}
for sp in pymupdf.open(os.path.join(src, "인쇄_rgb_%s.pdf" % key))[0].get_texttrace():
    fn = "Pretendard-Medium" if sp["size"] / MM < 5.5 and W > 100 else "Pretendard-Black"; h = "#%02x%02x%02x" % tuple(round(v * 255) for v in sp["color"])
    for u, g, o, bb in sp["chars"]:
        if u > 32: tr.setdefault((fn, h), []).append(glyph(fn, chr(u), o[0] / MM - B, o[1] / MM - B, sp["dir"], sp["size"] / MM))
text = lambda k: col(k[1]) + "".join(tr[k]) + "f\n"
def ellipse(cx, cy, a, b, t):
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); K = 4 / 3 * (math.sqrt(2) - 1); f = lambda u, v: "%.4f %.4f " % (cx + a * u * c - b * v * s, cy + a * u * s + b * v * c)
    o = f(1, 0) + "m\n"
    for i in range(4):
        p, q = (math.cos(i * math.pi / 2), math.sin(i * math.pi / 2)), (math.cos((i + 1) * math.pi / 2), math.sin((i + 1) * math.pi / 2)); o += f(p[0] + K * q[0], p[1] + K * q[1]) + f(q[0] + K * p[0], q[1] + K * p[1]) + f(*q) + "c\n"
    return o + "h\n"
def arc(x0, y0, r, big, x1, y1):       # 시계 방향(화면) 원호
    dx, dy = x1 - x0, y1 - y0; d = math.hypot(dx, dy); h = math.sqrt(max(r * r - d * d / 4, 0)) * (1 if not big else -1); cx, cy = (x0 + x1) / 2 - dy / d * h, (y0 + y1) / 2 + dx / d * h
    a0 = math.atan2(y0 - cy, x0 - cx); sp = (math.atan2(y1 - cy, x1 - cx) - a0) % (2 * math.pi); n = 8; k = 4 / 3 * math.tan(sp / n / 4); o = "%.4f %.4f m\n" % (x0, y0)
    for i in range(n):
        p, q = a0 + sp * i / n, a0 + sp * (i + 1) / n; o += "%.4f %.4f %.4f %.4f %.4f %.4f c\n" % (cx + r * (math.cos(p) - k * math.sin(p)), cy + r * (math.sin(p) + k * math.cos(p)), cx + r * (math.cos(q) + k * math.sin(q)), cy + r * (math.sin(q) - k * math.cos(q)), cx + r * math.cos(q), cy + r * math.sin(q))
    return o
def trace(mask, x, y, w):
    n = 4; im = Image.fromarray((mask * 255).astype("uint8")).resize((mask.shape[1] * n, mask.shape[0] * n), Image.LANCZOS); m = np.asarray(im) > 127; k = w / m.shape[1]; o = ""
    f = lambda p: "%.4f %.4f " % (x + p[0] * k, y + p[1] * k); P = lambda p: (p.x, p.y) if hasattr(p, "x") else p
    for c in potrace.Bitmap(~m).trace(turdsize=20):
        o += f(P(c.start_point)) + "m\n"
        for s in c.segments: o += (f(P(s.c)) + "l\n" + f(P(s.end_point)) + "l\n") if s.is_corner else f(P(s.c1)) + f(P(s.c2)) + f(P(s.end_point)) + "c\n"
        o += "h\n"
    return o
bg = re.search(r'<rect x="-5" y="-5" width="230"[^>]*fill="(#\w+)"', svg)[1]
s = col(bg) + "-4 -4 218 293 re f\n"
cp = re.search(r'<clipPath id="k"><path d="M([^"]+)Z"', svg)
if cp: el = "".join("%s %s\n" % (q, "l" if n else "m") for n, q in enumerate(cp[1].split("L"))) + "h\n"
else: el = ellipse(*(lambda m: (float(m[3]), float(m[4]), float(m[1]), float(m[2]), float(m[5])))(re.search(r'rx="([\d.-]+)" ry="([\d.-]+)" transform="translate\(([\d.-]+) ([\d.-]+)\) rotate\(([\d.-]+)\)"', svg)))
arcs = re.findall(r'd="M([\d.-]+) ([\d.-]+)A([\d.-]+) [\d.-]+ 0 (\d) 1 ([\d.-]+) ([\d.-]+)" fill="none" stroke="(#\w+)" stroke-width="([\d.]+)"', svg)
def ring(h):
    k = ("Pretendard-Medium", h.lower()); o = text(k) if k in tr else ""
    for a in arcs:
        if a[6].lower() == h.lower(): o += col(h, "K") + "%s w\n" % a[7] + arc(float(a[0]), float(a[1]), float(a[2]), int(a[3]), float(a[4]), float(a[5])) + "S\n"
    return o
s += ring("#FFFFFF") + "q\n" + el + "W n\n/Sh0 sh\n" + ring("#0B0B12") + "Q\n"
for x, y, w, h, r, c in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" rx="([\d.]+)" fill="(#\w+)"', svg):
    x, y, w, h, r = map(float, (x, y, w, h, r))
    if h > w: s += col(c) + arc(x, y + r, r, 0, x + w, y + r) + "%g %g l\n" % (x + w, y + h - r) + arc(x + w, y + h - r, r, 0, x, y + h - r).split("\n", 1)[1] + "h f\n"; continue      # 세로 알약(책등)
    s += col(c) + arc(x + w - r, y, r, 0, x + w - r, y + h).replace(" m\n", " m\n", 1) + "%g %g l\n" % (x + r, y + h) + arc(x + r, y + h, r, 0, x + r, y).split("\n", 1)[1] + "h f\n"
for k in tr:
    if k[0] == "Pretendard-Black": s += text(k)
m = re.search(r'<image href="data:image/png;base64,([^"]+)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"', svg)
if m:
    a = np.asarray(Image.open(io.BytesIO(base64.b64decode(m[1]))).convert("RGBA")).astype(float); x, y, w = map(float, m.groups()[1:])
    s += col("#FFFFFF") + trace(a[..., 3] / 255, x, y, w) + "f*\n"      # cms 로고: 한 색으로 꽉 채움
m = re.search(r'<path class="cl" fill="(#\w+)"[^>]* d="([^"]+)"', svg)
if m: s += col(m[1]) + "".join("h\n" if c == "Z" else v + " " + c.lower() + "\n" for c, v in re.findall(r"([MLCZ])([^MLCZ]*)", m[2])) + "f*\n"
# 그러데이션: 자동 변환하면 연한 하늘색에 노랑이 섞여 잿빛이 나므로, 색마다 잉크 값을 직접 정함(노랑·먹 거의 없음)
gx = [float(i) for i in re.search(r'id="g"[^>]*x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"', svg).groups()]
INK = {"고1모의고사_가안": [(0, 74, 0, 61, 0), (.18, 70, 0, 57, 0), (.26, 61, 0, 49, 0), (.34, 50, 0, 40, 0), (.405, 38, 0, 28, 0), (.47, 21, 0, 16, 0), (.545, 4, 0, 3, 0), (.575, 0, 0, 0, 0), (.61, 1, 0, 6, 0), (.69, 12, 0, 36, 0), (.82, 38, 5, 70, 0), (.93, 72, 20, 74, 2), (1, 86, 32, 66, 17)],
 "대수모의고사_가안": [(0, 0, 70, 35, 0), (.18, 0, 61, 29, 0), (.34, 0, 42, 19, 0), (.47, 0, 16, 7, 0), (.545, 0, 2, 1, 0), (.575, 0, 0, 0, 0), (.61, 0, 2, 5, 0), (.69, 0, 15, 27, 0), (.82, 2, 44, 45, 0), (.93, 18, 74, 38, 6), (1, 36, 92, 35, 18)],
 "기하_가안": [(0, 0, 34, 92, 0), (.18, 0, 28, 82, 0), (.34, 0, 18, 60, 0), (.47, 0, 7, 25, 0), (.545, 0, 1, 3, 0), (.575, 0, 0, 0, 0), (.61, 0, 3, 4, 0), (.69, 0, 17, 18, 0), (.82, 0, 47, 45, 0), (.93, 8, 71, 77, 0), (1, 18, 82, 92, 7)]}.get(key.replace("_책등", "_가안").replace("_뒤표지", "_가안")) or [(0, 78, 18, 0, 0), (.18, 70, 8, 0, 0), (.34, 52, 2, 2, 0), (.47, 21, 0, 1, 0), (.545, 3, 0, 0, 0), (.575, 0, 0, 0, 0), (.61, 1, 3, 0, 0), (.69, 14, 17, 0, 0), (.82, 50, 46, 0, 0), (.93, 80, 69, 0, 0), (1, 94, 83, 0, 3)]
N = 257; t = np.linspace(0, 1, N); q = np.stack([np.interp(t, [r[0] for r in INK], [r[i] * 2.55 for r in INK]) for i in range(1, 5)], 1)
tab = (q / 255 * 65535).round().astype(">u2").tobytes()
doc = pymupdf.open(); page = doc.new_page(width=(W + 2 * B) * MM, height=(H + 2 * B) * MM)
fx, cx = doc.get_new_xref(), None; doc.update_object(fx, "<</FunctionType 0/Domain[0 1]/Range[0 1 0 1 0 1 0 1]/Size[%d]/BitsPerSample 16>>" % N); doc.update_stream(fx, tab)
cx = doc.get_new_xref(); doc.update_object(cx, "<<>>"); doc.update_stream(cx, ("q\n%.6f 0 0 %.6f %.6f %.6f cm\n" % (MM, -MM, B * MM, (H + B) * MM) + s + "Q\n").encode())
doc.xref_set_key(page.xref, "Contents", "%d 0 R" % cx); doc.xref_set_key(page.xref, "Resources", "<</Shading<</Sh0<</ShadingType 2/ColorSpace/DeviceCMYK/Coords[%g %g %g %g]/Function %d 0 R/Extend[true true]>>>>>>" % (*gx, fx))
doc.xref_set_key(page.xref, "BleedBox", "[0 0 %.3f %.3f]" % ((W + 2 * B) * MM, (H + 2 * B) * MM)); doc.xref_set_key(page.xref, "TrimBox", "[%.3f %.3f %.3f %.3f]" % (B * MM, B * MM, (W + B) * MM, (H + B) * MM))
doc.save(out, garbage=3, deflate=True)
print(key, "바탕", [round(100 * v) for v in cmyk(bg)], "그러데이션 최대 잉크 %d%%" % (q.sum(1).max() / 2.55), "글자", {k: len(v) for k, v in tr.items()})
