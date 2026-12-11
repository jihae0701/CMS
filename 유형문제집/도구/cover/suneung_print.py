# -*- coding: utf-8 -*-
"""수능특작 표지(확률과 통계·대수·미적분Ⅰ) — 인쇄소에 넘길 벡터 PDF(인쇄 판 + 홀로그램 박 판), 같은 벡터에서 그린 앞표지·책등 PNG.

python3 suneung_print.py <확통 시안(2000×1680)> <대수 실전 시안(4배, 7998×6720)> <Pretendard 폴더> <출력 폴더> <책: 확률과통계|대수|미적분1>

만드는 것(<출력 폴더>, 꼬리 = 책):
- 수능특작_<꼬리>_앞표지_인쇄.pdf : 인쇄 판 210×285mm + 사방 도련 3mm(216×291mm), TrimBox·BleedBox, CMYK만(글꼴·그림 없음, 글자는 윤곽선).
    박 자리(CLIMATH 로고·과목명·두 번째 도형)는 빼 둠 — 그 자리는 바탕색 그대로(박이 덮음).
- 수능특작_<꼬리>_앞표지_박.pdf  : 홀로그램 박 판. 같은 판·자리, 박 부분만 K100.
- 수능특작_<꼬리>_앞표지.png      : 같은 벡터를 화면 색으로(1474×2000, 박 부분은 시안 색).
- 수능특작_<꼬리>_앞표지_박위치.png : 박 부분을 은색으로 칠해 본 확인용.
- 수능특작_<꼬리>_책등.png        : 책등 14mm(98×2000), CLIMATH(m) 책등과 같은 자리(suneung_spine.py에서 옮김). CLIMATH 로고·과목명·cms 로고 흰색, 제목 주색.
- 수능특작_<꼬리>_책등_인쇄.pdf   : 책등 따로 인쇄 판 14×285mm + 사방 도련 3mm(20×291mm), CMYK, 흰 글자는 잉크 없음(바탕을 뺌).
- 수능특작_<꼬리>_뒤표지_인쇄.pdf / _뒤표지.png : 바탕색에 CLIMATH 로고만 흰색(앞표지 로고와 같은 크기, 판 가운데보다 5mm 위), 인쇄 판은 앞표지와 같은 판·도련.

틀(세 권 같음; 2026-12-10 사용자와 정한 것):
- 테두리 선: 세로선 판 끝에서 12.5mm, 윗선·아랫선 14mm, 윗선은 왼쪽 판 끝까지·아랫선은 오른쪽 판 끝까지(도련까지), 굵기 3.4px.
- 글자·로고: 시안 좌표 × 1.3을 세로선·가로선 기준으로(위 무리는 왼쪽 세로선·윗선, 2027은 오른쪽 세로선·아랫선, 세로 글자는 왼쪽 세로선·아랫선).
- 상자: 오른쪽 끝 = 오른쪽 세로선, 위 = 윗선 + 4px, 테두리 2.8px, 평촌·고등부 G마켓 산스 Medium, 가운데 cms 로고(원판 6px 깎음).
- 도형 5개: 시안 자리 × 1.14, 가로는 두 세로선 가운데 기준(시안의 세로선 가운데 917.75 기준 자리 그대로), 세로는 과목 아래 ~ 2027 위 사이
  (확통 원 무리 위·아래 688·1351을 틈 비율 188:145로 놓는 식을 세 권 모두에 씀 → 시안끼리의 자리 차이는 그대로). 선 굵기 4 × 1.14px.
책마다(시안에서 잼):
- 확률과 통계: 바탕 #544288, 주색 #FBCECD(제목·2027·선·상자·세로 글자·원), 원 5개(반지름 195.3, 간격 68.6).
- 대수: 바탕 #B83252, 주색 #FAD3C4, 삼각형 5개(시안 '대수 실전': 노랑 #FBF8CC·주색 번갈아; 꼭짓점은 4배 시안에서 잰 바깥 끝을 선 굵기 반만큼 안으로).
- 미적분Ⅰ: 바탕 #2E6061, 주색 #FBF8CC, 정사각형 5개(시안 '대수 모의고사': 주색·민트 #D1F9D4 번갈아).
글자 벡터:
- '수능특작'·'2027': 확통 시안(1배)을 8배로 키워 흐림(0.7px) 후 윤곽 땀(potrace).
- CLIMATH 로고: 사용자가 보낸 BI 원본(표지/원본/클라이매쓰_BI.ai)의 벡터 그대로, 시안 로고 자리에 맞춤(2026-12-11).
- 세로 C L I M A T H: '대수 실전' 4배 시안에서(2배 더 키워) 윤곽 땀 — 세 권 같은 모양.
- 과목명: Pretendard SemiBold. 확통은 글자마다 시안 글자 잉크 상자에 맞춤, 대수·미적분Ⅰ은 확통 맞춤에서 얻은 크기·가로 배율·글자 사이를 그대로 씀
  (같은 기준선, 왼쪽 끝 = 시안 과목명 왼쪽 끝).
색(FOGRA39 Coated, 상대 색역; colord-data FOGRA39L_coated.icc로 계산):
- 보라 C80 M84 Y0 K15, 연분홍 C2 M26 Y15 K0 / 빨강 C4 M93 Y43 K25, 대수 주색 C4 M22 Y22 K0, 노랑 C4 M2 Y25 K0 /
  초록 C84 M39 Y51 K38, 크림 C4 M2 Y25 K0, 민트 C18 M0 Y20 K0 / 흰 글자 = 종이(박이라 인쇄 판에서 빠짐). (실행할 때 계산해 찍어 줌)
- 과목명 '미적분 Ⅰ'은 CLIMATH(m)·CMStory 표지처럼 Ⅰ 앞을 띄움.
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
import pymupdf

Image.MAX_IMAGE_PIXELS = None
SRC1, SRC4, PDIR, OUTD, BOOK = sys.argv[1:6]
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_BOX = os.path.join(HERE, "fonts", "gmarketsansmedium-normal.woff")
LOGO = os.path.join(HERE, "..", "..", "표지", "원본", "cms_master_charcoal.png")
LOGO_CL_AI = os.path.join(HERE, "..", "..", "표지", "원본", "클라이매쓰_BI.ai")   # 사용자가 보낸 CLIMATH BI 원본(일러스트레이터, PDF 호환)
PF = lambda w: os.path.join(PDIR, "Pretendard-%s.otf" % w)
BLUR = 0.7

BOOKS = {
    "확률과통계": dict(subject="확률과 통계", bg=(84, 66, 136), main=(251, 206, 205), motif="circle", alt=None),
    "대수": dict(subject="대수", bg=(184, 50, 82), main=(250, 211, 196), motif="tri", alt=(251, 248, 204)),
    "미적분1": dict(subject="미적분 Ⅰ", bg=(46, 96, 97), main=(251, 248, 204), motif="square", alt=(209, 249, 212)),
}
B = BOOKS[BOOK]
COLS = {"bg": B["bg"], "main": B["main"], "alt": B["alt"] or B["main"], "white": (255, 255, 255)}

# 화면 색 → CMYK (FOGRA39)
from PIL import ImageCms
ICC = os.environ.get("SN_ICC", "/tmp/claude-0/s/143653487657/scratchpad/icc/x/usr/share/color/icc/colord/FOGRA39L_coated.icc")
_tr = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), ImageCms.getOpenProfile(ICC), "RGB", "CMYK",
                              renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
def cmyk(rgb):
    if rgb == (255, 255, 255): return (0, 0, 0, 0)
    v = ImageCms.applyTransform(Image.new("RGB", (1, 1), rgb), _tr).getpixel((0, 0))
    return tuple(round(c / 2.55) / 100 for c in v)
CMYK = {k_: cmyk(v) for k_, v in COLS.items()}

# ---------------- 자리 ----------------
W = 1474
MM = W / 210.0
H = 285 * MM
M, MT = 17.2 * MM, 16.6 * MM                   # 세로선 17.2mm·가로선 16.6mm (2026-12-10 다시 지정; 전 12.5·14 → 18·20 → 16·20 → 18·16 → 17·16 → 17.2·16.6)
k, kc = 1.3, 1.14
LINE_W, BOX_W = 3.4, 2.8
BLEED = 3 * MM
sLX, sRX, sTY, sBY = 405.5, 1430, 88, 1598
LX, RX, TY, BY = M, W - M, MT, H - MT

src1 = np.asarray(Image.open(SRC1).convert("RGB")).astype(float)
assert src1.shape[:2] == (1680, 2000)
src4 = np.asarray(Image.open(SRC4).convert("RGB")).astype(float)
S4 = src4.shape[1] / 2000.0

def alpha(src, sc, box, bg, fg, pad=4):
    x0, y0, x1, y1 = [round(v * sc) for v in (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)]
    c = src[y0:y1, x0:x1]
    b, f = np.array(bg, float), np.array(fg, float)
    return np.clip(((c - b) @ (f - b)) / ((f - b) @ (f - b)), 0, 1), (x0 / sc, y0 / sc)

ITEMS = []
def add(paths, color, foil=False, stroke=None, tag=None, grow=None):
    ITEMS.append(dict(paths=paths, color=color, foil=foil, stroke=stroke, tag=tag, grow=grow))

def rect(x0, y0, x1, y1):
    return [[("M", x0, y0), ("L", x1, y0), ("L", x1, y1), ("L", x0, y1), ("Z",)]]

def poly(pts):
    return [[("M",) + tuple(pts[0])] + [("L",) + tuple(p) for p in pts[1:]] + [("Z",)]]

def circle(cx, cy, r):
    q = 0.5522847498 * r
    return [[("M", cx + r, cy), ("C", cx + r, cy + q, cx + q, cy + r, cx, cy + r), ("C", cx - q, cy + r, cx - r, cy + q, cx - r, cy),
             ("C", cx - r, cy - q, cx - q, cy - r, cx, cy - r), ("C", cx + q, cy - r, cx + r, cy - q, cx + r, cy), ("Z",)]]

def trace(mask, tf, turd=4):
    pl = potrace.Bitmap(~mask).trace(turdsize=turd, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                                      alphamax=1.0, opticurve=True, opttolerance=0.2)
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

def trace_src(src, sc, box, bg, fg, X0, Y0, up, grow=0):
    """시안 box(시안 좌표)의 글자 몫을 up배로 키워 윤곽을 땀. 시안 box 왼쪽 위 → page (X0, Y0), 배율 k."""
    a, (ox, oy) = alpha(src, sc, box, bg, fg)
    im = Image.fromarray((a * 255).astype("uint8"))
    im = im.resize((im.width * up, im.height * up), Image.BICUBIC)
    if grow:
        im = im.filter(ImageFilter.MaxFilter(2 * grow + 1))
    im = im.filter(ImageFilter.GaussianBlur(BLUR * up))
    m = np.asarray(im) > 127
    f = 1.0 / (up * sc)                       # 키운 그림 1px = 시안 f px
    return trace(m, lambda x, y: (X0 + (ox + x * f - box[0]) * k, Y0 + (oy + y * f - box[1]) * k))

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
    pen = PathPen(gs, tf); gs[cmap[ord(ch)]].draw(pen); return pen.paths
def gbounds(fp, ch):
    gs, cmap, hm, upm = font(fp)
    bp = BoundsPen(gs); gs[cmap[ord(ch)]].draw(bp); return bp.bounds

def fit_glyphs(text, fp, box, bg, fg, X0, Y0):
    """확통 시안 과목명을 글자마다 잉크 상자에 맞춤. 돌려줌: 경로, 맞춤 값(세로 배율·가로 배율·기준선·글자 사이)."""
    pad = 4
    a = alpha(src1, 1, box, bg, fg, pad)[0] > 0.5
    chars = [c for c in text if c != " "]
    col = a.any(0); runs, st = [], None
    for i, b in enumerate(col):
        if b and st is None: st = i
        if not b and st is not None: runs.append([st, i - 1]); st = None
    if st is not None: runs.append([st, len(col) - 1])
    gs, cmap, hm, upm = font(fp)
    adv = [hm[cmap[ord(c)]][0] for c in text]
    tot = sum(adv); x = 0; centers = []
    ink0, ink1 = runs[0][0], runs[-1][1]
    for c, w_ in zip(text, adv):
        if c != " ": centers.append(ink0 + (x + w_ / 2) / tot * (ink1 - ink0))
        x += w_
    groups = [[] for _ in chars]
    for r in runs:
        groups[int(np.argmin([abs((r[0] + r[1]) / 2 - c) for c in centers]))].append(r)
    paths, fits = [], []
    for ch, g in zip(chars, groups):
        c0, c1 = min(r[0] for r in g), max(r[1] for r in g)
        ys = np.where(a[:, c0:c1 + 1].any(1))[0]
        gx0, gx1, gy0, gy1 = c0, c1 + 1, ys[0], ys[-1] + 1
        b = gbounds(fp, ch)
        sx, sy = (gx1 - gx0) / (b[2] - b[0]), (gy1 - gy0) / (b[3] - b[1])
        tf = lambda x, y, gx0=gx0, gy1=gy1, b=b, sx=sx, sy=sy: (X0 + (gx0 + (x - b[0]) * sx - pad) * k, Y0 + (gy1 - (y - b[1]) * sy - pad) * k)
        paths += glyph(fp, ch, tf)
        fits.append(dict(ch=ch, sx=sx, sy=sy, base=gy1 + b[1] * sy - pad, left=gx0 - pad, right=gx1 - pad, b=b))
    sy = np.mean([f["sy"] for f in fits]); st_ = np.mean([f["sx"] / f["sy"] for f in fits])
    base = np.median([f["base"] for f in fits])
    # 글자 사이: 다음 글자 잉크 왼쪽 − (이 글자 펜 + 전진폭) 을 평균(공백 쪽은 빼고)
    gaps = []
    pen = fits[0]["left"] - fits[0]["b"][0] * sy * st_
    for i in range(len(fits) - 1):
        f0, f1 = fits[i], fits[i + 1]
        pen0 = f0["left"] - f0["b"][0] * sy * st_
        pred = pen0 + hm[cmap[ord(f0["ch"])]][0] * sy * st_ + f1["b"][0] * sy * st_
        if text.find(f0["ch"] + f1["ch"]) >= 0:
            gaps.append(f1["left"] - pred)
    return paths, dict(sy=sy, stretch=st_, base=base, gap=float(np.mean(gaps)), left=fits[0]["left"])

def set_text(text, fp, P, X0, Y0):
    """확통 맞춤 값 P로 text를 놓음(P.left·P.base는 과목명 box 왼쪽 위 기준 시안 px) → page((X0, Y0) = box 왼쪽 위)."""
    gs, cmap, hm, upm = font(fp)
    sy, sx = P["sy"], P["sy"] * P["stretch"]
    out = []; pen = None
    for ch in text:
        if ch == " ":
            pen += hm[cmap[32]][0] * sx + P["gap"]; continue
        b = gbounds(fp, ch)
        if pen is None: pen = P["left"] - b[0] * sx
        out += glyph(fp, ch, lambda x, y, pen=pen: (X0 + (pen + x * sx) * k, Y0 + (P["base"] - y * sy) * k))
        pen += hm[cmap[ord(ch)]][0] * sx + P["gap"]
    return out

# ---------------- 앞표지 ----------------
add(rect(-BLEED, -BLEED, W + BLEED, H + BLEED), "bg", tag="bg")
P0 = lambda b: (LX + (b[0] - sLX) * k, TY + (b[1] - sTY) * k)
PURPLE, PEACH = (84, 66, 136), (251, 206, 205)
RED, RPEACH = (184, 50, 82), (250, 211, 196)
# CLIMATH 로고(박) — 4배 시안
b = (486, 167, 673, 218); _old = trace_src(src4, S4, b, RED, (255, 255, 255), *P0(b), up=2)
# 2026-12-11: 사용자가 보낸 CLIMATH BI 원본(.ai)의 벡터를 그대로 씀 — 1쪽 왼쪽(흰 바탕) 로고의 채움 9개(위·아래 막대, C L I M A T H).
# 자리는 시안에서 땄던 로고의 잉크 상자에 맞춤(왼쪽 끝·폭 같게, 세로 가운데 같게).
def _bb(ps):
    xs = [v for sp in ps for op in sp for v in op[1::2] if op[0] != "Z"]; ys = [v for sp in ps for op in sp for v in op[2::2] if op[0] != "Z"]
    return min(xs), min(ys), max(xs), max(ys)
def ai_logo(path):
    pg = pymupdf.open(path)[0]; out = []
    for dr in pg.get_drawings():
        if dr.get("type") != "f" or dr["rect"].x1 > pg.rect.width / 2 or dr["rect"].width > pg.rect.width / 3: continue   # 왼쪽(흰 바탕) 로고만
        sp, last = None, None
        for it in dr["items"]:
            p0 = it[1]
            if last is None or abs(p0.x - last.x) > 1e-3 or abs(p0.y - last.y) > 1e-3:   # 끊기면 새 윤곽(A 속 구멍 등)
                if sp: out.append(sp + [("Z",)])
                sp = [("M", p0.x, p0.y)]
            if it[0] == "l": sp.append(("L", it[2].x, it[2].y)); last = it[2]
            elif it[0] == "c": sp.append(("C", it[2].x, it[2].y, it[3].x, it[3].y, it[4].x, it[4].y)); last = it[4]
            elif it[0] == "re":
                r = it[1]; sp = [("M", r.x0, r.y0), ("L", r.x1, r.y0), ("L", r.x1, r.y1), ("L", r.x0, r.y1)]; last = None
        if sp: out.append(sp + [("Z",)])
    return out
_new = ai_logo(LOGO_CL_AI)
ox0, oy0, ox1, oy1 = _bb(_old); nx0, ny0, nx1, ny1 = _bb(_new); _s = (ox1 - ox0) / (nx1 - nx0)
_tf = lambda x, y: (ox0 + (x - nx0) * _s, (oy0 + oy1) / 2 + (y - (ny0 + ny1) / 2) * _s)
logo_paths = [[op if op[0] == "Z" else (op[0],) + tuple(v for i in range(1, len(op), 2) for v in _tf(op[i], op[i + 1])) for op in sp] for sp in _new]
add(logo_paths, "white", foil=True, tag="logo")
# 수능특작
b = (486, 288, 863, 376); add(trace_src(src1, 1, b, PURPLE, PEACH, *P0(b), up=8), "main", tag="title")
# 과목명(박)
b = (486, 449, 766, 500); X0, Y0 = P0(b)
sub_paths, FIT = fit_glyphs("확률과 통계", PF("SemiBold"), b, PURPLE, (255, 255, 255), X0, Y0)
if BOOK != "확률과통계":
    sub_paths = set_text(B["subject"], PF("SemiBold"), FIT, X0, Y0)
SUB_DX = 2.0 * MM                              # 과목명만 오른쪽으로 2mm (2026-12-10 사용자)
sub_paths = [[op if op[0] == "Z" else (op[0],) + tuple(v + (SUB_DX if j % 2 == 0 else 0) for j, v in enumerate(op[1:])) for op in sp] for sp in sub_paths]
add(sub_paths, "white", foil=True, tag="sub")
sub_bot = Y0 + (b[3] - b[1]) * k
# 2027
b = (1214, 1496, 1383, 1550); X0, Y0 = RX + (b[0] - sRX) * k, BY + (b[1] - sBY) * k
add(trace_src(src1, 1, b, PURPLE, PEACH, X0, Y0, up=8), "main", tag="2027"); n27_top = Y0
# 세로 C L I M A T H — 4배 시안, 4배에서 2px 불림(= 8배에서 4px)
b = (399, 1291, 418, 1570); X0, Y0 = LX + (b[0] - sLX) * k, BY + (b[1] - sBY) * k
add(trace_src(src4, S4, b, RED, RPEACH, X0, Y0, up=2, grow=4), "main", tag="vt"); vt_top = Y0

# 상자
bx = (1292, 96, 1418, 241)
BX0, BY0 = RX + 1 - (bx[2] - bx[0]) * k, TY + 4
bw, bh = (bx[2] - bx[0]) * k, (bx[3] - bx[1]) * k
add([[("M", BX0 + BOX_W / 2, BY0 + BOX_W / 2), ("L", BX0 + bw - BOX_W / 2, BY0 + BOX_W / 2),
      ("L", BX0 + bw - BOX_W / 2, BY0 + bh - BOX_W / 2), ("L", BX0 + BOX_W / 2, BY0 + bh - BOX_W / 2), ("Z",)]], "main", stroke=BOX_W, tag="box")
TB = lambda sx, sy: (BX0 + (sx - bx[0]) * k, BY0 + (sy - bx[1]) * k)
def word(chars, sy0, sy1, sx0=1315, sx1=1393):
    hb = gbounds(FONT_BOX, "평"); sc = (sy1 - sy0) * k / (hb[3] - hb[1])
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
# 평촌·고등부: Gmarket Medium 획(≈0.37mm)이 cms 로고 획(≈0.67mm)보다 가늘어, 같은 색 윤곽선(둥근 이음)으로 획을 양쪽 1px씩 키움
# (2026-12-10 사용자 '로고랑 굵기 비슷해지게 좀더 굵게') — 1474px 판에서 획 +2.0px ≈ +0.28mm
BOXTEXT_GROW = 0.1 * MM                         # 획 0.37mm + 0.10mm = 0.47mm (사용자 지정; 전 2.0px≈0.66mm·1.0px≈0.51mm)
add(word("평촌", 124, 145) + word("고등부", 195, 215), "main", tag="boxtext", grow=BOXTEXT_GROW)
lg = Image.open(LOGO).convert("RGBA").split()[3]
lg = lg.crop(lg.getbbox())
LOGO_FULL = np.asarray(lg) > 127
la = np.asarray(lg).astype(np.int16); r6 = 6; padl = np.pad(la, r6); er = la.copy()
for dy in range(-r6, r6 + 1):
    for dx in range(-r6, r6 + 1):
        if dx * dx + dy * dy <= r6 * r6 + r6 * 0.5:
            er = np.minimum(er, padl[r6 + dy:r6 + dy + la.shape[0], r6 + dx:r6 + dx + la.shape[1]])
lx0, lx1 = TB(1315, 0)[0], TB(1393, 0)[0]
ls = (lx1 - lx0) / la.shape[1]
ly0 = TB(0, (160 + 179) / 2)[1] - la.shape[0] * ls / 2
add(trace(er > 127, lambda x, y: (lx0 + x * ls, ly0 + y * ls), turd=20), "main", tag="cms")

# 도형 5개
c_top0, c_bot0 = 688, 1351
gap = (n27_top - sub_bot) - (c_bot0 - c_top0) * kc
c_top = sub_bot + gap * 188 / (188 + 145)
XC = lambda x: (LX + RX) / 2 + (x - (sLX + sRX) / 2) * kc
YC = lambda y: c_top + (y - c_top0) * kc
MOTIF_UP = {"tri": 3.0, "square": 2.0}.get(B["motif"], 3.0) * MM   # 사용자 요청(2026-12-10): 가운데 도형만 위로 — 세모 3mm·네모 2mm·원 3mm (오른쪽 세로선 시작점은 그대로)
YM = lambda y: YC(y) - MOTIF_UP
cw = 4.0 * kc
# 박으로 찍는 도형(0부터 셈; 2026-12-11 사용자 '박 원은 2번째꺼, 세모는 첫번째꺼, 네모는 2번째 4번째') — 박 도형은 선 굵기 × FOIL_W
FOIL_IDX = {"circle": (1,), "tri": (0,), "square": (1, 3)}[B["motif"]]
FOIL_W = float(os.environ.get("SN_FOIL_W", "1.4"))          # 1.3배 시안 → 사용자 '1.4배로 변경'
fw = lambda i: cw * (FOIL_W if i in FOIL_IDX else 1.0)

def inset(pts, d):
    """바깥 끝 꼭짓점(뾰족 이음) → 선 가운데 꼭짓점: 각 변을 안쪽으로 d만큼 평행 이동해 만나는 점."""
    n = len(pts); P_ = np.array(pts, float)
    area = sum(P_[i][0] * P_[(i + 1) % n][1] - P_[(i + 1) % n][0] * P_[i][1] for i in range(n))
    sgn = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        a_, b_ = P_[i], P_[(i + 1) % n]
        t = (b_ - a_) / np.linalg.norm(b_ - a_); nrm = np.array([-t[1], t[0]]) * sgn
        lines.append((a_ + nrm * d, t))
    out = []
    for i in range(n):
        (p1, t1), (p2, t2) = lines[i - 1], lines[i]
        A = np.array([t1, -t2]).T; s = np.linalg.solve(A, p2 - p1)
        out.append(tuple(p1 + t1 * s[0]))
    return out

if B["motif"] == "circle":
    r, step = 195.3, 68.6
    for i in range(5):
        add(circle(XC(586 + r + i * step), YM(688 + r + i * step), r * kc), "main", foil=(i in FOIL_IDX), stroke=fw(i), tag="motif%d" % i)
elif B["motif"] == "tri":
    # 4배 '대수 실전' 시안에서 잰 바깥 끝(위 꼭짓점·왼쪽 꼭짓점·오른쪽 아래 꼭짓점), 2번 삼각형 모양을 기준으로 옮김
    ap = [(856.12, 696.88), (911.38, 761.38), (966.62, 828.62), (1019.62, 891.12), (1075.88, 957.12)]
    shape = [(911.38, 761.38), (627.62, 1016.12), (995.62, 1133.12)]
    cen = inset(shape, 2.0)
    for i, a_ in enumerate(ap):
        dx, dy = a_[0] - shape[0][0], a_[1] - shape[0][1]
        pts = [(XC(x + dx), YM(y + dy)) for x, y in cen]
        add(poly(pts), "alt" if i % 2 == 0 else "main", foil=(i in FOIL_IDX), stroke=fw(i), tag="motif%d" % i)
elif B["motif"] == "square":
    tl = [(631.38, 750.12), (701.38, 813.88), (762.62, 880.62), (831.88, 945.38), (898.62, 1013.38)]
    side = 306.0 - 4.0                         # 바깥 306 − 선 굵기
    for i, (x, y) in enumerate(tl):
        x0, y0 = x + 2, y + 2
        pts = [(XC(x0), YM(y0)), (XC(x0 + side), YM(y0)), (XC(x0 + side), YM(y0 + side)), (XC(x0), YM(y0 + side))]
        add(poly(pts), "main" if i % 2 == 0 else "alt", foil=(i in FOIL_IDX), stroke=fw(i), tag="motif%d" % i)

# 테두리 선
add(rect(-BLEED, TY - LINE_W / 2, LX + (882 - sLX) * k, TY + LINE_W / 2), "main", tag="line")
add(rect(LX - LINE_W / 2, -BLEED, LX + LINE_W / 2, vt_top - 48 * k), "main", tag="line")
add(rect(RX - LINE_W / 2, YC(749), RX + LINE_W / 2, H + BLEED), "main", tag="line")
add(rect(RX - (sRX - 969) * k, BY - LINE_W / 2, W + BLEED, BY + LINE_W / 2), "main", tag="line")

# ---------------- PDF ----------------
PT = 72 / 25.4 / MM
def draw_items(c, items, mode):
    for it in items:
        if mode == "print" and it["foil"]: continue
        if mode == "foil" and not it["foil"]: continue
        if mode == "foil": col = CMYKColor(0, 0, 0, 1)
        elif mode == "print": col = CMYKColor(*CMYK[it["color"]])
        elif mode == "check" and it["foil"]: col = Color(0.78, 0.80, 0.86)
        else: col = Color(*[v / 255 for v in COLS[it["color"]]])
        if mode == "print" and it["color"] == "white": col = CMYKColor(0, 0, 0, 0)   # 흰색 = 잉크 없음(바탕을 빼냄; 박 아닌 흰 글자는 책등에만 있음)
        p = c.beginPath()
        for sp in it["paths"]:
            for op in sp:
                if op[0] == "M": p.moveTo(op[1], op[2])
                elif op[0] == "L": p.lineTo(op[1], op[2])
                elif op[0] == "C": p.curveTo(*op[1:])
                elif op[0] == "Z": p.close()
        if it["stroke"]:
            c.setStrokeColor(col); c.setLineWidth(it["stroke"]); c.setLineJoin(0); c.setMiterLimit(10)
            c.drawPath(p, stroke=1, fill=0)
        elif it.get("grow"):
            c.setFillColor(col); c.setStrokeColor(col); c.setLineWidth(it["grow"]); c.setLineJoin(1); c.setLineCap(1)
            c.drawPath(p, stroke=1, fill=1, fillMode=1)
        else:
            c.setFillColor(col); c.drawPath(p, stroke=0, fill=1, fillMode=1)

def write(path, mode, items, w, h, bleed=BLEED, title=""):
    pw, ph = (w + 2 * bleed) * PT, (h + 2 * bleed) * PT
    c = canvas.Canvas(path, pagesize=(pw, ph))
    c.setTitle(title)
    c.setTrimBox((bleed * PT, bleed * PT, (w + bleed) * PT, (h + bleed) * PT)); c.setBleedBox((0, 0, pw, ph))
    c.translate(bleed * PT, (h + bleed) * PT); c.scale(PT, -PT)
    draw_items(c, items, mode)
    c.showPage(); c.save()
    d = pymupdf.open(path); d[0].clean_contents(); d.save(path + ".tmp", garbage=4, deflate=True); d.close(); os.replace(path + ".tmp", path)

def to_png(items, w, h, out, mode, size):
    import tempfile
    tmp = tempfile.mktemp(suffix=".pdf"); write(tmp, mode, items, w, h, bleed=0)
    doc = pymupdf.open(tmp); pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(1 / PT, 1 / PT), alpha=False)
    pix.save(out); doc.close(); os.remove(tmp)
    Image.open(out).convert("RGB").crop((0, 0) + size).save(out, dpi=(178.3, 178.3))

os.makedirs(OUTD, exist_ok=True)
base = os.path.join(OUTD, "수능특작_%s_앞표지" % BOOK)
ttl = "수능특작 %s 앞표지" % B["subject"]
write(base + "_인쇄.pdf", "print", ITEMS, W, H, title=ttl + " (인쇄 판)")
write(base + "_박.pdf", "foil", ITEMS, W, H, title=ttl + " (홀로그램 박 판)")
to_png(ITEMS, W, H, base + ".png", "look", (W, 2000))
to_png(ITEMS, W, H, base + "_박위치.png", "check", (W, 2000))

# ---------------- 책등(14mm, CLIMATH(m) 책등과 같은 자리) ----------------
SW = 14 * MM                                   # 책등 14mm(PNG는 98px로 자름)
def bbox_of(paths):
    xs = [v for sp in paths for op in sp for v in op[1::2] if op[0] != "Z"]
    ys = [v for sp in paths for op in sp for v in op[2::2] if op[0] != "Z"]
    return min(xs), min(ys), max(xs), max(ys)
def rot_place(paths, y0, length=None, thick=None, scale=None):
    """시계 방향 90°((x, y) → (−y, x)) 돌려 책등 가운데, 위 끝 y0에. 길이(세로)·폭(가로)·배율 중 하나로 크기."""
    x0, y0_, x1, y1 = bbox_of(paths)
    s = scale if scale else (length / (x1 - x0) if length else thick / (y1 - y0_))
    cx = SW / 2
    def tf(x, y):  # 돌린 뒤: 가로 = −y, 세로 = x
        return (cx + (-(y - (y0_ + y1) / 2)) * s, y0 + (x - x0) * s)
    out = []
    for sp in paths:
        q = []
        for op in sp:
            if op[0] == "Z": q.append(op); continue
            v = []
            for i in range(1, len(op), 2): v += list(tf(op[i], op[i + 1]))
            q.append((op[0],) + tuple(v))
        out.append(q)
    return out, y0 + (x1 - x0) * s
SP = [dict(paths=rect(-BLEED, -BLEED, SW + BLEED, H + BLEED), color="bg", foil=False, stroke=None)]
get = lambda tag: next(it["paths"] for it in ITEMS if it["tag"] == tag)
pp, _ = rot_place(get("logo"), 90, length=126); SP.append(dict(paths=pp, color="white", foil=False, stroke=None))
# '수능특작': 폭(잉크 높이) 30px였던 것을 글자 크기 1pt 키움(2026-12-11 사용자). 잉크 높이 ≈ 글자 크기 × 0.9로 보고
# 30px ≈ 4.27mm ≈ 13.5pt → 14.5pt, 곧 잉크 높이 × (pt + 1) / pt.
PT_MM = 25.4 / 72
_t_pt = 30 / MM / 0.9 / PT_MM
T_THICK = 30 * (_t_pt + 1) / _t_pt
tp = get("title"); tx0, ty0, tx1, ty1 = bbox_of(tp); s_t = T_THICK / (ty1 - ty0)
pp, ye = rot_place(tp, 530, scale=s_t); SP.append(dict(paths=pp, color="main", foil=False, stroke=None))
# 과목명: 확통 '확률과 통계' 잉크 높이를 24px로 하는 배율을 세 권 모두에(글자 크기 같게)
_hx = bbox_of(fit_glyphs("확률과 통계", PF("SemiBold"), (486, 449, 766, 500), PURPLE, (255, 255, 255), 0, 0)[0]); s_sub = 24 / (_hx[3] - _hx[1])
# 제목과 과목명 사이: 전엔 24px(과목명 한 글자 칸 ≈ 한 칸) → 두 칸 = 과목명 한글 한 글자 너비(advance) × 2 (2026-12-11 사용자 '두칸 띄우기')
_gs, _cm, _hm, _upm = font(PF("SemiBold"))
SUB_CELL = _hm[_cm[ord("가")]][0] * FIT["sy"] * FIT["stretch"] * k * s_sub
T_SUB_GAP = 2 * SUB_CELL
print("책등: 제목 폭 %.1fpx(%.2fmm, ≈%.1fpt→%.1fpt), 과목명 한 칸 %.1fpx, 사이 %.1fpx(%.2fmm)" % (T_THICK, T_THICK / MM, _t_pt, _t_pt + 1, SUB_CELL, T_SUB_GAP, T_SUB_GAP / MM))
pp, _ = rot_place(get("sub"), ye + T_SUB_GAP, scale=s_sub); SP.append(dict(paths=pp, color="white", foil=False, stroke=None))
cms = trace(LOGO_FULL, lambda x, y: (x, y), turd=20)
pp, _ = rot_place(cms, 1782, length=70); SP.append(dict(paths=pp, color="white", foil=False, stroke=None))   # 책등 cms 로고는 흰색(2026-12-10 사용자)
to_png(SP, SW, H, os.path.join(OUTD, "수능특작_%s_책등.png" % BOOK), "look", (round(SW), 2000))
write(os.path.join(OUTD, "수능특작_%s_책등_인쇄.pdf" % BOOK), "print", SP, SW, H, title="수능특작 %s 책등 (인쇄 판)" % B["subject"])
# ---------------- 뒤표지(2026-12-11 사용자 '뒷페이지는 가운데 climath 로고만 흰색으로, 크기는 앞표지의 2배') ----------------
# 바탕색 위에 CLIMATH 로고(앞표지와 같은 BI 벡터)만 흰색으로, 폭 = 앞표지 로고 폭 × BACK_SCALE, 로고 잉크 상자 가운데 = 판(210×285mm) 가운데에서 BACK_UP 위.
# 흰색은 인쇄 판에서 잉크 없음(바탕을 빼냄, 박 아님).
BACK_SCALE = 1.0                               # 처음 2배 → 사용자 '너무 크다 반으로'(같은 날) → 앞표지와 같은 크기
BACK_UP = 5 * MM                               # 가운데보다 5mm 위(같은 날 사용자)
lp = get("logo"); bx0, by0, bx1, by1 = bbox_of(lp); bcx, bcy = (bx0 + bx1) / 2, (by0 + by1) / 2
_btf = lambda x, y: (W / 2 + (x - bcx) * BACK_SCALE, H / 2 - BACK_UP + (y - bcy) * BACK_SCALE)
back_logo = [[op if op[0] == "Z" else (op[0],) + tuple(v for i in range(1, len(op), 2) for v in _btf(op[i], op[i + 1])) for op in sp] for sp in lp]
BK = [dict(paths=rect(-BLEED, -BLEED, W + BLEED, H + BLEED), color="bg", foil=False, stroke=None),
      dict(paths=back_logo, color="white", foil=False, stroke=None)]
bb = bbox_of(back_logo)
print("뒤표지: 로고 %.1f×%.1fmm (앞표지 %.1f×%.1fmm), 가운데 (%.1f, %.1f)mm" % ((bb[2] - bb[0]) / MM, (bb[3] - bb[1]) / MM, (bx1 - bx0) / MM, (by1 - by0) / MM,
      (bb[0] + bb[2]) / 2 / MM, (bb[1] + bb[3]) / 2 / MM))
to_png(BK, W, H, os.path.join(OUTD, "수능특작_%s_뒤표지.png" % BOOK), "look", (W, 2000))
write(os.path.join(OUTD, "수능특작_%s_뒤표지_인쇄.pdf" % BOOK), "print", BK, W, H, title="수능특작 %s 뒤표지 (인쇄 판)" % B["subject"])
print(BOOK, "→", base + "_인쇄.pdf / _박.pdf / .png / _박위치.png, 책등.png / 책등_인쇄.pdf", "CMYK", {k_: tuple(round(v * 100) for v in c) for k_, c in CMYK.items()})
