# -*- coding: utf-8 -*-
"""수능특작 앞표지 — 인쇄소에 넘길 벡터 PDF(인쇄 판 + 홀로그램 박 판)와 같은 벡터에서 그린 PNG.

python3 suneung_print.py <시안> <Pretendard 폴더(Pretendard-*.otf)> <출력 폴더> <책 이름 꼬리, 예: 확률과통계>

만드는 것(<출력 폴더>):
- 수능특작_<꼬리>_앞표지_인쇄.pdf : 인쇄 판. 210×285mm + 사방 도련 3mm(216×291mm), TrimBox·BleedBox 지정, CMYK(FOGRA39 기준 값).
    박이 들어갈 것(CLIMATH 로고·과목명·두 번째 원)은 빼 둠 — 그 자리는 바탕 보라 그대로(박이 덮음).
- 수능특작_<꼬리>_앞표지_박.pdf  : 홀로그램 박 판. 같은 판 크기·자리, 박 부분만 K100(먹 100%), 나머지 흰색.
- 수능특작_<꼬리>_앞표지.png      : 같은 벡터를 화면 색으로 그린 앞표지(1474×2000, 박 부분은 시안 색).
- 수능특작_<꼬리>_앞표지_박위치.png : 인쇄 판 위에 박 부분을 은색으로 칠해 본 확인용.

자리·크기는 suneung_cover.py와 같은 식(시안 좌표 × 1.3, 테두리 선 세로 12.5mm·가로 14mm, 원 1.14배 …).
벡터로 바꾼 방법:
- 바탕·테두리 선·원·상자 테두리: 도형 그대로.
- 과목명 '확률과 통계': Pretendard SemiBold 글자 윤곽을 글자마다 시안 글자 자리(잉크 상자)에 맞춰 놓음(가로·세로 배율 따로).
  시안 글자는 Pretendard와 거의 같은 꼴이지만 조금 넓어(어떤 글꼴과도 딱 맞지 않음) 글자마다 맞춤.
- 평촌·고등부: G마켓 산스 Medium 윤곽(suneung_cover.py와 같은 자리).
- cms 로고: `표지/원본/cms_master_charcoal.png`(잉크 폭 792px)를 반지름 6px 원판으로 깎은 뒤 윤곽을 땀(potrace).
- CLIMATH 로고·'수능특작'·'2027'·세로 C L I M A T H: 시안 그림을 8배로 키워 윤곽을 땀(potrace; 세로 글자는 4배에서 2px 불린 것).
색(FOGRA39 Coated, 상대 색역): 보라 #544288 → C80 M84 Y0 K15, 연분홍 #FBCECD → C2 M26 Y15 K0, 흰 글자 = 종이색(빼냄).
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageFilter
import potrace
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from reportlab.pdfgen import canvas
from reportlab.lib.colors import CMYKColor, Color

SRC, PDIR, OUTD, TAIL = sys.argv[1:5]
SUBJECT = {"확률과통계": "확률과 통계"}.get(TAIL, TAIL)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_BOX = os.path.join(HERE, "fonts", "gmarketsansmedium-normal.woff")
LOGO = os.path.join(HERE, "..", "..", "표지", "원본", "cms_master_charcoal.png")
BLUR = float(os.environ.get('SN_BLUR', '0.7'))
OPT = float(os.environ.get('SN_OPT', '0.2'))
PF = lambda w: os.path.join(PDIR, "Pretendard-%s.otf" % w)

# ---------------- 자리(suneung_cover.py와 같음) ----------------
W = 1474
MM = W / 210.0
H = 285 * MM                 # 2000.5px — PDF 판을 정확히 210×285mm로(PNG는 1474×2000으로 자름)
M, MT = 12.5 * MM, 14 * MM
k, kc = 1.3, 1.14
LINE_W, BOX_W = 3.4, 2.8
BLEED = 3 * MM
sLX, sRX, sTY, sBY = 405.5, 1430, 88, 1598
LX, RX, TY, BY = M, W - M, MT, H - MT
COL = {  # 화면 색, CMYK(0~1)
    "purple": ((84, 66, 136), (0.80, 0.84, 0.0, 0.15)),
    "peach": ((251, 206, 205), (0.02, 0.26, 0.15, 0.0)),
    "white": ((255, 255, 255), (0, 0, 0, 0)),
}
src = Image.open(SRC).convert("RGB")
assert src.size == (2000, 1680), src.size
srcf = np.asarray(src).astype(float)
BGV = np.array(COL["purple"][0], float)

def alpha(box, fg, pad=4):
    x0, y0, x1, y1 = box
    c = srcf[y0 - pad:y1 + pad, x0 - pad:x1 + pad]
    f = np.array(COL[fg][0], float)
    return np.clip(((c - BGV) @ (f - BGV)) / ((f - BGV) @ (f - BGV)), 0, 1)

# 모양 하나 = dict(paths=[[op…]…], color, fill/stroke, width, foil)
ITEMS = []
def add(paths, color, foil=False, stroke=None):
    ITEMS.append(dict(paths=paths, color=color, foil=foil, stroke=stroke))

def rect(x0, y0, x1, y1):
    return [[("M", x0, y0), ("L", x1, y0), ("L", x1, y1), ("L", x0, y1), ("Z",)]]

def circle(cx, cy, r):
    q = 0.5522847498 * r
    return [[("M", cx + r, cy), ("C", cx + r, cy + q, cx + q, cy + r, cx, cy + r), ("C", cx - q, cy + r, cx - r, cy + q, cx - r, cy),
             ("C", cx - r, cy - q, cx - q, cy - r, cx, cy - r), ("C", cx + q, cy - r, cx + r, cy - q, cx + r, cy), ("Z",)]]

def trace(mask, tf, turd=4):
    """bool 그림(True = 칠함)의 윤곽을 따서 page 좌표 경로로. tf(x, y) = 그림 좌표 → page 좌표."""
    pl = potrace.Bitmap(~mask).trace(turdsize=turd, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                                      alphamax=1.0, opticurve=True, opttolerance=OPT)
    out = []
    for cv in pl:
        sp = [("M",) + tf(cv.start_point.x, cv.start_point.y)]
        for s in cv.segments:
            if s.is_corner:
                sp += [("L",) + tf(s.c.x, s.c.y), ("L",) + tf(s.end_point.x, s.end_point.y)]
            else:
                sp.append(("C",) + tf(s.c1.x, s.c1.y) + tf(s.c2.x, s.c2.y) + tf(s.end_point.x, s.end_point.y))
        sp.append(("Z",))
        out.append(sp)
    return out

def trace_src(box, fg, X0, Y0, up=8, grow=0):
    """시안 box의 글자 몫을 up배로 키워(grow px 불림) 윤곽을 땀. 시안 box 왼쪽 위 → page (X0, Y0), 배율 k."""
    pad = 4
    a = Image.fromarray((alpha(box, fg, pad) * 255).astype("uint8"))
    a = a.resize((a.width * up, a.height * up), Image.BICUBIC)
    if grow:
        a = a.filter(ImageFilter.MaxFilter(2 * grow + 1))
    a = a.filter(ImageFilter.GaussianBlur(BLUR * up))      # 키운 계단 무늬를 고르게(시안 1px의 BLUR배)
    m = np.asarray(a) > 127
    s = k / up
    return trace(m, lambda x, y: (X0 + (x / up - pad) * k, Y0 + (y / up - pad) * k))

class PathPen(BasePen):
    def __init__(self, gs, tf):
        super().__init__(gs); self.tf = tf; self.paths = []; self.cur = None
    def _moveTo(self, p): self.cur = [("M",) + self.tf(*p)]
    def _lineTo(self, p): self.cur.append(("L",) + self.tf(*p))
    def _curveToOne(self, p1, p2, p3): self.cur.append(("C",) + self.tf(*p1) + self.tf(*p2) + self.tf(*p3))
    def _closePath(self): self.cur.append(("Z",)); self.paths.append(self.cur); self.cur = None
    _endPath = _closePath

_fonts = {}
def font(fp):
    if fp not in _fonts:
        f = TTFont(fp); _fonts[fp] = (f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
    return _fonts[fp]

def glyph(fp, ch, tf):
    gs, cmap, hm, upm = font(fp)
    pen = PathPen(gs, tf); gs[cmap[ord(ch)]].draw(pen)
    return pen.paths

def gbounds(fp, ch):
    gs, cmap, hm, upm = font(fp)
    bp = BoundsPen(gs); gs[cmap[ord(ch)]].draw(bp); return bp.bounds

def fit_glyphs(text, fp, box, fg, X0, Y0):
    """시안 box 글자들을 글자마다 잉크 상자에 맞춰 fp 글꼴 윤곽으로. 글자 나눔은 글자 수에 맞게 세로 빈 줄로(가까운 것끼리 합침)."""
    pad = 4
    a = alpha(box, fg, pad) > 0.5
    chars = [c for c in text if c != " "]
    col = a.any(0)
    runs, st = [], None
    for i, b in enumerate(col):
        if b and st is None: st = i
        if not b and st is not None: runs.append([st, i - 1]); st = None
    if st is not None: runs.append([st, len(col) - 1])
    # 글꼴의 글자 폭 비율로 기대 자리를 잡고, 각 조각을 가장 가까운 글자에 붙임
    gs, cmap, hm, upm = font(fp)
    adv = [hm[cmap[ord(c)]][0] for c in text]
    tot = sum(adv); x = 0; centers = []
    ink0, ink1 = runs[0][0], runs[-1][1]
    for c, w_ in zip(text, adv):
        if c != " ": centers.append(ink0 + (x + w_ / 2) / tot * (ink1 - ink0))
        x += w_
    groups = [[] for _ in chars]
    for r in runs:
        mid = (r[0] + r[1]) / 2
        groups[int(np.argmin([abs(mid - c) for c in centers]))].append(r)
    paths = []
    for ch, g in zip(chars, groups):
        c0, c1 = min(r[0] for r in g), max(r[1] for r in g)
        sub = a[:, c0:c1 + 1]; ys = np.where(sub.any(1))[0]
        gx0, gx1, gy0, gy1 = c0, c1 + 1, ys[0], ys[-1] + 1
        b = gbounds(fp, ch)
        sx, sy = (gx1 - gx0) / (b[2] - b[0]), (gy1 - gy0) / (b[3] - b[1])
        tf = lambda x, y, gx0=gx0, gy1=gy1, b=b, sx=sx, sy=sy: (X0 + (gx0 + (x - b[0]) * sx - pad) * k, Y0 + (gy1 - (y - b[1]) * sy - pad) * k)
        paths += glyph(fp, ch, tf)
    return paths

# ---------------- 모양들 ----------------
add(rect(-BLEED, -BLEED, W + BLEED, H + BLEED), "purple")

P0 = lambda b: (LX + (b[0] - sLX) * k, TY + (b[1] - sTY) * k)     # 위 무리 자리
# CLIMATH 로고(박)
b = (486, 167, 673, 218); add(trace_src(b, "white", *P0(b)), "white", foil=True)
# 수능특작
b = (486, 288, 863, 376); add(trace_src(b, "peach", *P0(b)), "peach")
# 과목명(박)
b = (486, 449, 766, 500); X0, Y0 = P0(b)
add(fit_glyphs(SUBJECT, PF("SemiBold"), b, "white", X0, Y0), "white", foil=True)
sub_bot = Y0 + (b[3] - b[1]) * k
# 2027
b = (1214, 1496, 1383, 1550); X0, Y0 = RX + (b[0] - sRX) * k, BY + (b[1] - sBY) * k
add(trace_src(b, "peach", X0, Y0), "peach"); n27_top = Y0
# 세로 C L I M A T H (4배에서 2px 불림 = 8배에서 4px)
b = (399, 1291, 418, 1570); X0, Y0 = LX + (b[0] - sLX) * k, BY + (b[1] - sBY) * k
add(trace_src(b, "peach", X0, Y0, up=8, grow=4), "peach"); vt_top = Y0

# 상자: 테두리 + 평촌·고등부 + cms 로고
bx = (1292, 96, 1418, 241)
BX0, BY0 = RX + 1 - (bx[2] - bx[0]) * k, TY + 4
bw, bh = (bx[2] - bx[0]) * k, (bx[3] - bx[1]) * k
add([[("M", BX0 + BOX_W / 2, BY0 + BOX_W / 2), ("L", BX0 + bw - BOX_W / 2, BY0 + BOX_W / 2),
      ("L", BX0 + bw - BOX_W / 2, BY0 + bh - BOX_W / 2), ("L", BX0 + BOX_W / 2, BY0 + bh - BOX_W / 2), ("Z",)]], "peach", stroke=BOX_W)
TB = lambda sx, sy: (BX0 + (sx - bx[0]) * k, BY0 + (sy - bx[1]) * k)
def word(chars, sy0, sy1, sx0=1315, sx1=1393):
    gs, cmap, hm, upm = font(FONT_BOX)
    hb = gbounds(FONT_BOX, "평"); sc = (sy1 - sy0) * k / (hb[3] - hb[1])     # px / 글꼴 단위
    bs = [gbounds(FONT_BOX, c) for c in chars]
    L, R_ = TB(sx0, 0)[0], TB(sx1, 0)[0]
    ws = [(bb[2] - bb[0]) * sc for bb in bs]
    free = (R_ - L - sum(ws)) / (len(chars) - 1)
    top = max(bb[3] for bb in bs)
    ytop = TB(0, sy0)[1]; cx = L; out = []
    for c, bb, w_ in zip(chars, bs, ws):
        out += glyph(FONT_BOX, c, lambda x, y, cx=cx, bb=bb: (cx + (x - bb[0]) * sc, ytop + (top - y) * sc))
        cx += w_ + free
    return out
add(word("평촌", 124, 145) + word("고등부", 195, 215), "peach")
lg = Image.open(LOGO).convert("RGBA").split()[3]
lg = lg.crop(lg.getbbox())
la = np.asarray(lg).astype(np.int16); r6 = 6; pad = np.pad(la, r6); er = la.copy()
for dy in range(-r6, r6 + 1):
    for dx in range(-r6, r6 + 1):
        if dx * dx + dy * dy <= r6 * r6 + r6 * 0.5:
            er = np.minimum(er, pad[r6 + dy:r6 + dy + la.shape[0], r6 + dx:r6 + dx + la.shape[1]])
lx0, lx1 = TB(1315, 0)[0], TB(1393, 0)[0]
ls = (lx1 - lx0) / la.shape[1]
lcy = TB(0, (160 + 179) / 2)[1]
ly0 = lcy - la.shape[0] * ls / 2
add(trace(er > 127, lambda x, y: (lx0 + x * ls, ly0 + y * ls), turd=20), "peach")

# 원
c_top0, c_bot0 = 688, 1351
gap = (n27_top - sub_bot) - (c_bot0 - c_top0) * kc
c_top = sub_bot + gap * 188 / (188 + 145)
cx_mid0 = (586 + 1251) / 2
XC = lambda x: (LX + RX) / 2 + (x - cx_mid0) * kc
YC = lambda y: c_top + (y - c_top0) * kc
r, step, cw = 195.3, 68.6, 4.0 * kc
for i in range(5):
    add(circle(XC(586 + r + i * step), YC(688 + r + i * step), r * kc), "peach", foil=(i == 1), stroke=cw)

# 테두리 선(판 끝까지 가는 것은 도련 끝까지)
add(rect(-BLEED, TY - LINE_W / 2, LX + (882 - sLX) * k, TY + LINE_W / 2), "peach")            # 윗선
add(rect(LX - LINE_W / 2, -BLEED, LX + LINE_W / 2, vt_top - 48 * k), "peach")                  # 왼쪽 세로선
add(rect(RX - LINE_W / 2, YC(749), RX + LINE_W / 2, H + BLEED), "peach")                       # 오른쪽 세로선
add(rect(RX - (sRX - 969) * k, BY - LINE_W / 2, W + BLEED, BY + LINE_W / 2), "peach")          # 아랫선

# ---------------- PDF ----------------
PT = 72 / 25.4 / MM          # pt / px
def write(path, mode):
    """mode: 'print'(CMYK, 박 빼고) / 'foil'(K100 박만) / 'look'(화면 색, 다) / 'check'(화면 색, 박은 은색)."""
    pw, ph = (W + 2 * BLEED) * PT, (H + 2 * BLEED) * PT
    c = canvas.Canvas(path, pagesize=(pw, ph))
    c.setTitle("수능특작 %s 앞표지 (%s)" % (SUBJECT, {"print": "인쇄 판", "foil": "홀로그램 박 판", "look": "화면", "check": "박 위치"}[mode]))
    c.setTrimBox((BLEED * PT, BLEED * PT, (W + BLEED) * PT, (H + BLEED) * PT))
    c.setBleedBox((0, 0, pw, ph))
    c.translate(BLEED * PT, (H + BLEED) * PT); c.scale(PT, -PT)
    for it in ITEMS:
        if mode == "print" and it["foil"]: continue
        if mode == "foil" and not it["foil"]: continue
        if mode == "foil":
            col = CMYKColor(0, 0, 0, 1)
        elif mode == "print":
            col = CMYKColor(*COL[it["color"]][1])
        elif mode == "check" and it["foil"]:
            col = Color(0.78, 0.80, 0.86)
        else:
            col = Color(*[v / 255 for v in COL[it["color"]][0]])
        if mode == "print" and it["color"] == "white":
            continue                                        # 흰 글자 = 종이(여기선 박이라 이미 빠짐)
        p = c.beginPath()
        for sp in it["paths"]:
            for op in sp:
                if op[0] == "M": p.moveTo(op[1], op[2])
                elif op[0] == "L": p.lineTo(op[1], op[2])
                elif op[0] == "C": p.curveTo(*op[1:])
                elif op[0] == "Z": p.close()
        if it["stroke"]:
            c.setStrokeColor(col); c.setLineWidth(it["stroke"]); c.drawPath(p, stroke=1, fill=0)
        else:
            c.setFillColor(col); c.drawPath(p, stroke=0, fill=1, fillMode=1)    # 1 = even-odd(글자 속 구멍)
    c.showPage(); c.save()
    import pymupdf                                      # reportlab이 넣는 빈 글자 묶음·안 쓰는 Helvetica를 지움(인쇄소 검사에서 '글꼴 안 넣음' 경고 방지)
    d = pymupdf.open(path); d[0].clean_contents(); d.save(path + '.tmp', garbage=4, deflate=True); d.close(); os.replace(path + '.tmp', path)

os.makedirs(OUTD, exist_ok=True)
base = os.path.join(OUTD, "수능특작_%s_앞표지" % TAIL)
write(base + "_인쇄.pdf", "print")
write(base + "_박.pdf", "foil")
import tempfile, pymupdf
for mode, out in [("look", base + ".png"), ("check", base + "_박위치.png")]:
    tmp = tempfile.mktemp(suffix=".pdf"); write(tmp, mode)
    doc = pymupdf.open(tmp); pg = doc[0]
    zoom = 1 / PT                       # 1px = 1 판 px
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=pymupdf.Rect(BLEED * PT, BLEED * PT, (W + BLEED) * PT, (H + BLEED) * PT), alpha=False)
    pix.save(out); doc.close(); os.remove(tmp)
    im = Image.open(out).convert("RGB").crop((0, 0, W, 2000)); im.save(out, dpi=(178.3, 178.3)); print(out, im.size)
print(base + "_인쇄.pdf / _박.pdf — 판 %.0f×%.0fmm + 도련 3mm" % (W / MM, H / MM))
