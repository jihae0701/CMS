# -*- coding: utf-8 -*-
"""우리가 만든 인디자인(IDML) 책을 PDF로 (인디자인 없이) (2026-11-19).
python idml2pdf.py <책.idml> <출력.pdf> <Pretendard 폴더> [--marks] <링크파일이름=PDF경로> ...
- --marks(2026-12-06 사용자 'PDF 내보내기 파일 만들기(도련표기)'): IDML 문서 도련(위·아래·안쪽·바깥쪽)만큼 쪽 밖까지 그리고
  (도련 밖은 흰색으로 가림), 그 둘레에 자르기 표시(재단선)·도련 표시를 그림 — 인디자인 PDF 내보내기 '표시 및 도련'에서
  자르기 표시·도련 표시 + 문서 도련 설정 사용과 같은 꼴. 선 0.25pt 맞춰찍기(CMYK 100%)색, 자르기 표시는 재단선에서 오프셋 6pt(도련보다 작으면 도련 밖)부터 길이 18pt.
  PDF의 TrimBox·BleedBox도 정함(MediaBox = 표시까지).
- 사용자: '위에 만든 인디자인 파일들 PDF로 만들어 줄 수 있어?'(링크가 끊겨 있어서).
- IDML에서 쪽마다 읽어 그대로 그림: 놓인 PDF 쪽(링크 이름 → 받은 단원 PDF, 쪽 번호·크기·자리 그대로), 단원 표지(채운 글상자 색 + 'N 단원명'),
  1쪽 '이 책의 차례'와 차례 글상자(탭 오른쪽 맞춤 + 가운뎃점 채움), 쪽 번호 글상자(자동 쪽 번호 → 그 쪽 번호).
- 글꼴: 인디자인 글꼴(a파도소리·아는체·HY울릉도M)이 여기 없어 Pretendard로 바꿔 씀 — 제목 ExtraBold(흰 글자 + 검은 테두리), 차례 Bold, 쪽 번호 SemiBold.
  크기·자리는 IDML 값 그대로.
- 마스터 페이지(2026-12-06 사용자 '마스터 페이지 적용하기'): 쪽마다 적용된 마스터(AppliedMaster)의 왼쪽/오른쪽 마스터 쪽에 있는
  쪽 번호 글상자를 그 쪽 위에 그림([없음] 마스터 쪽은 안 그림). 첫 기준선 '고정 높이'면 글상자 위 + 그 값이 기준선, 가운데 정렬, 자간 반영.
  --pnfont=<글꼴 파일>: 쪽 번호 글꼴(예: 워크북 PDF에서 뽑은 HY울릉도B 숫자 글꼴). 없으면 Pretendard SemiBold.
"""
import sys, os, re, zipfile
from urllib.parse import unquote
import pymupdf

idml, out, pdir = sys.argv[1:4]
ARGS = sys.argv[4:]
MARKS = "--marks" in ARGS
PNFONT = next((a.split("=", 1)[1] for a in ARGS if a.startswith("--pnfont=")), None)
LINK = dict(a.split("=", 1) for a in ARGS if not a.startswith("--"))
F_TITLE = os.path.join(pdir, "Pretendard-ExtraBold.otf")
F_TOC = os.path.join(pdir, "Pretendard-Bold.otf")
F_PN = os.path.join(pdir, "Pretendard-SemiBold.otf")
F_MPN = PNFONT or F_PN

z = zipfile.ZipFile(idml)
T = lambda n: z.read(n).decode("utf-8")
dm = T("designmap.xml")
gr = T("Resources/Graphic.xml")
PREF = T("Resources/Preferences.xml")
BLEED = {k: float(re.search(r'DocumentBleed%sOffset="([^"]+)"' % k, PREF).group(1)) for k in ("Top", "Bottom", "InsideOrLeft", "OutsideOrRight")} if MARKS else {}
MOFF, MLEN, MW = 6.0, 18.0, 0.25                     # 자르기 표시: 재단선에서 떨어진 거리·길이·굵기(pt)
MG = (max(MOFF, max(BLEED.values())) + MLEN + 6.0) if MARKS else 0.0    # 쪽 둘레 여백(표시까지)
COLORS = {m.group(1): m for m in re.finditer(r'<Color Self="(Color/[^"]+)"[^>]*>', gr)}


def rgb(name):
    if name == "Color/Paper": return (1, 1, 1)
    if name == "Color/Black": return (0, 0, 0)
    m = COLORS.get(name)
    if not m: return (0, 0, 0)
    tag = m.group(0)
    v = list(map(float, re.search(r'ColorValue="([^"]+)"', tag).group(1).split()))
    if 'Space="RGB"' in tag:
        return tuple(x / 255 for x in v)
    c, mm, y, k = [x / 100 for x in v]
    return ((1 - c) * (1 - k), (1 - mm) * (1 - k), (1 - y) * (1 - k))


def story(sid):
    return T("Stories/Story_%s.xml" % sid)


def box(el):
    """요소의 펼침면 좌표 상자 (ItemTransform이 이동만 있다고 봄)"""
    tr = list(map(float, re.search(r'ItemTransform="([^"]+)"', el.split(">", 1)[0]).group(1).split()))
    pts = [tuple(map(float, a.split())) for a in re.findall(r'PathPointType Anchor="([^"]+)"', el)]
    xs = [tr[0] * x + tr[2] * y + tr[4] for x, y in pts]
    ys = [tr[1] * x + tr[3] * y + tr[5] for x, y in pts]
    return min(xs), min(ys), max(xs), max(ys)


def text_white_stroke(page, rect, text, size, fill, stroke, sw, font, fontname, align_center=True):
    tw = font.text_length(text, size)
    x = (rect.x0 + rect.x1) / 2 - tw / 2 if align_center else rect.x0
    y = rect.y0 + size * 0.9 + 4
    page.insert_text((x, y), text, fontsize=size, fontname=fontname, fontfile=None, color=stroke, fill=fill,
                     render_mode=2, border_width=sw / size)


def page_box(p):
    gb = list(map(float, re.search(r'GeometricBounds="([^"]+)"', p).group(1).split()))
    tr = list(map(float, re.search(r'ItemTransform="([^"]+)"', p).group(1).split()))
    return tr[4] + gb[1], tr[5] + gb[0], tr[4] + gb[3], tr[5] + gb[2], ("L" if tr[4] < -1 else "R")


# 마스터: {마스터 id: {"L"/"R": [(쪽 왼쪽 위 기준 상자, 스토리, 고정 첫 기준선 또는 None), ...]}}
MASTERS = {}
for f in re.findall(r'<idPkg:MasterSpread src="([^"]+)"', dm):
    s = T(f)
    mid = re.search(r'<MasterSpread Self="([^"]+)"', s).group(1)
    mps = [page_box(p) for p in re.findall(r"<Page .*?</Page>", s, re.S)]
    body = re.sub(r"<Page .*?</Page>", "", s, flags=re.S)
    items = {}
    for m in re.finditer(r'<TextFrame Self="[^"]+" ParentStory="([^"]+)"[^>]*>.*?</TextFrame>', body, re.S):
        el, st = m.group(0), story(m.group(1))
        if "<?ACE 18?>" not in st: continue
        bx = box(el)
        cx = (bx[0] + bx[2]) / 2
        mp = next((q for q in mps if q[0] - 1 <= cx <= q[2] + 1), mps[0])
        fb = re.search(r'FirstBaselineOffset="FixedHeight"[^>]*MinimumFirstBaselineOffset="([\d.]+)"', el)
        items.setdefault(mp[4], []).append(((bx[0] - mp[0], bx[1] - mp[1], bx[2] - mp[0], bx[3] - mp[1]), st, float(fb.group(1)) if fb else None))
    MASTERS[mid] = items


doc = pymupdf.open()
src = {}
fonts = {}
for key, path in (("T", F_TITLE), ("C", F_TOC), ("P", F_PN), ("M", F_MPN)):
    fonts[key] = pymupdf.Font(fontfile=path)
PH = None
for f in re.findall(r'<idPkg:Spread src="([^"]+)"', dm):
    s = T(f)
    pages = re.findall(r"<Page .*?</Page>", s, re.S)
    plist = []
    for p in pages:
        gb = list(map(float, re.search(r'GeometricBounds="([^"]+)"', p).group(1).split()))
        tr = list(map(float, re.search(r'ItemTransform="([^"]+)"', p).group(1).split()))
        name = re.search(r' Name="([^"]+)"', p).group(1)
        am = re.search(r' AppliedMaster="([^"]*)"', p)
        x0, y0 = tr[4] + gb[1], tr[5] + gb[0]
        plist.append(dict(name=name, x0=x0, y0=y0, x1=tr[4] + gb[3], y1=tr[5] + gb[2], items=[],
                          master=am.group(1) if am else "n", side=page_box(p)[4]))
    body = re.sub(r"<Page .*?</Page>", "", s, flags=re.S)

    def page_of(bx):
        cx = (bx[0] + bx[2]) / 2
        for pg in plist:
            if pg["x0"] - 1 <= cx <= pg["x1"] + 1:
                return pg
        return plist[0]
    for m in re.finditer(r"<Rectangle Self=.*?</Rectangle>", body, re.S):
        r = m.group(0)
        if "<PDF " not in r: continue
        lk = unquote(re.search(r'LinkResourceURI="([^"]+)"', r).group(1)).rsplit("/", 1)[1]
        pn = int(re.search(r'PageNumber="(\d+)"', r).group(1))
        bx = box(r)
        page_of(bx)["items"].append(("pdf", bx, lk, pn))
    for m in re.finditer(r'<TextFrame Self="[^"]+" ParentStory="([^"]+)"[^>]*>.*?</TextFrame>', body, re.S):
        el, sid = m.group(0), m.group(1)
        st = story(sid)
        bx = box(el)
        fill = re.search(r'FillColor="([^"]+)"', el.split(">", 1)[0])
        page_of(bx)["items"].append(("text", bx, st, fill.group(1) if fill else None))
    for pg in plist:
        W, H = pg["x1"] - pg["x0"], pg["y1"] - pg["y0"]
        page = doc.new_page(width=W + 2 * MG, height=H + 2 * MG)
        for key, path in (("T", F_TITLE), ("C", F_TOC), ("P", F_PN), ("M", F_MPN)):
            page.insert_font(fontname="f" + key, fontfile=path)
        loc = lambda bx: pymupdf.Rect(bx[0] - pg["x0"] + MG, bx[1] - pg["y0"] + MG, bx[2] - pg["x0"] + MG, bx[3] - pg["y0"] + MG)
        # 그리는 차례: PDF → 채운 글상자 → 글
        for it in pg["items"]:
            if it[0] == "pdf":
                _, bx, lk, pn = it
                if lk not in LINK:
                    raise SystemExit("PDF 없음: %s" % lk)
                if lk not in src: src[lk] = pymupdf.open(LINK[lk])
                page.show_pdf_page(loc(bx), src[lk], pn - 1, keep_proportion=True)
        for it in pg["items"]:
            if it[0] == "text" and it[3] and it[3] not in ("Swatch/None",):
                page.draw_rect(loc(it[1]), color=None, fill=rgb(it[3]), overlay=True)
        for it in pg["items"]:
            if it[0] != "text": continue
            _, bx, st, _f = it
            R = loc(bx)
            cs = re.findall(r"<Content>([^<]*)</Content>", st)
            if "<?ACE 18?>" in st and not "".join(cs).replace("<?ACE 18?>", "").strip():
                size = float(re.search(r'PointSize="([\d.]+)"', st).group(1)) if 'PointSize="' in st else 11
                t = pg["name"]
                tw = fonts["P"].text_length(t, size)
                page.insert_text(((R.x0 + R.x1) / 2 - tw / 2, (R.y0 + R.y1) / 2 + size * 0.36), t, fontsize=size, fontname="fP", color=(0, 0, 0))
                continue
            if not cs: continue
            size = float(re.search(r'PointSize="([\d.]+)"', st).group(1)) if 'PointSize="' in st else 12
            fillc = re.search(r'<CharacterStyleRange [^>]*FillColor="([^"]+)"', st)
            strk = re.search(r'<CharacterStyleRange [^>]*StrokeColor="([^"]+)"', st)
            swm = re.search(r'<CharacterStyleRange [^>]*StrokeWeight="([\d.]+)"', st)
            if "\t" in "".join(cs):                                    # 차례: 왼쪽 글 + 오른쪽 맞춤 탭(가운뎃점 채움)
                tab = float(re.search(r"<Position type=\"unit\">([\d.]+)</Position>", st).group(1)) if "<Position" in st else R.width
                after = float(re.search(r'SpaceAfter="([\d.]+)"', st).group(1)) if "SpaceAfter" in st else 0
                lead = size * 1.2 + after
                y = R.y0 + size
                for line in cs:
                    left, right = line.split("\t", 1)
                    page.insert_text((R.x0, y), left, fontsize=size, fontname="fC", color=(0, 0, 0))
                    rw = fonts["C"].text_length(right, size)
                    xr = R.x0 + tab
                    page.insert_text((xr - rw, y), right, fontsize=size, fontname="fC", color=(0, 0, 0))
                    lw = fonts["C"].text_length(left, size)
                    dot = fonts["C"].text_length("·", size)
                    xd = R.x0 + lw + 4
                    while xd + dot < xr - rw - 4:
                        page.insert_text((xd, y), "·", fontsize=size, fontname="fC", color=(0.25, 0.25, 0.25))
                        xd += dot * 1.6
                    y += lead
                continue
            t = "".join(cs)
            fill = rgb(fillc.group(1)) if fillc else (0, 0, 0)
            if strk:
                sw = float(swm.group(1)) if swm else 1
                tw = fonts["T"].text_length(t, size)
                x = (R.x0 + R.x1) / 2 - tw / 2
                yb = R.y0 + size * 0.95
                page.insert_text((x, yb), t, fontsize=size, fontname="fT", color=rgb(strk.group(1)), fill=fill,
                                 render_mode=2, border_width=sw / size * 0.7)   # 테두리 굵기는 글자 크기에 대한 비율(InDesign 2pt 테두리 ≈ 바깥 1pt)
            else:
                tw = fonts["T"].text_length(t, size)
                page.insert_text(((R.x0 + R.x1) / 2 - tw / 2, R.y0 + size), t, fontsize=size, fontname="fT", color=fill)
        # 마스터 쪽 번호(맨 위 레이어라 쪽 내용 위에)
        for rb, st, fb in MASTERS.get(pg["master"], {}).get(pg["side"], []):
            R = pymupdf.Rect(rb[0] + MG, rb[1] + MG, rb[2] + MG, rb[3] + MG)
            size = float(re.search(r'PointSize="([\d.]+)"', st).group(1)) if 'PointSize="' in st else 12
            trk = float(re.search(r'Tracking="(-?[\d.]+)"', st).group(1)) / 1000 * size if 'Tracking="' in st else 0
            t = pg["name"]
            adv = [fonts["M"].text_length(c, size) for c in t]
            tw = sum(adv) + trk * len(t)
            x = (R.x0 + R.x1) / 2 - tw / 2
            y = R.y0 + fb if fb is not None else (R.y0 + R.y1) / 2 + size * 0.36
            for c, a in zip(t, adv):
                page.insert_text((x, y), c, fontsize=size, fontname="fM", color=(0, 0, 0))
                x += a + trk
if MARKS:
    REG = (0, 0, 0)
    for i, page in enumerate(doc):
        W, H = page.rect.width - 2 * MG, page.rect.height - 2 * MG
        left = (i + 1) % 2 == 0                         # 짝수 쪽 = 왼쪽 쪽(1쪽은 오른쪽)
        bt, bb = BLEED["Top"], BLEED["Bottom"]
        bi, bo = BLEED["InsideOrLeft"], BLEED["OutsideOrRight"]
        bl, br = (bo, bi) if left else (bi, bo)         # 왼쪽 쪽은 바깥이 왼쪽
        trim = pymupdf.Rect(MG, MG, MG + W, MG + H)
        bleed = pymupdf.Rect(trim.x0 - bl, trim.y0 - bt, trim.x1 + br, trim.y1 + bb)
        full = page.rect
        for r in (pymupdf.Rect(0, 0, full.x1, bleed.y0), pymupdf.Rect(0, bleed.y1, full.x1, full.y1),
                  pymupdf.Rect(0, bleed.y0, bleed.x0, bleed.y1), pymupdf.Rect(bleed.x1, bleed.y0, full.x1, bleed.y1)):
            page.draw_rect(r, color=None, fill=(1, 1, 1), overlay=True)     # 도련 밖(표시 자리)은 흰색
        sh = page.new_shape()
        for (x, sx), (y, sy) in ((p, q) for p in ((trim.x0, -1), (trim.x1, 1)) for q in ((trim.y0, -1), (trim.y1, 1))):
            dx = max(MOFF, bl if sx < 0 else br)
            dy = max(MOFF, bt if sy < 0 else bb)
            sh.draw_line((x + sx * dx, y), (x + sx * (dx + MLEN), y))       # 자르기 표시(가로)
            sh.draw_line((x, y + sy * dy), (x, y + sy * (dy + MLEN)))       # 자르기 표시(세로)
        for (x, sx), (y, sy) in ((p, q) for p in ((bleed.x0, -1), (bleed.x1, 1)) for q in ((bleed.y0, -1), (bleed.y1, 1))):
            # 도련 표시: 도련선을 따라 자르기 표시 바깥으로 짧은 선
            sh.draw_line((x + sx * (max(MOFF, bl if sx < 0 else br) + 2), y), (x + sx * (max(MOFF, bl if sx < 0 else br) + 2 + MLEN * 0.5), y))
            sh.draw_line((x, y + sy * (max(MOFF, bt if sy < 0 else bb) + 2)), (x, y + sy * (max(MOFF, bt if sy < 0 else bb) + 2 + MLEN * 0.5)))
        sh.finish(color=REG, width=MW)
        sh.commit(overlay=True)
        page.set_bleedbox(bleed)
        page.set_trimbox(trim)
doc.save(out, garbage=3, deflate=True)
print("쪽", doc.page_count, "->", out)
