# -*- coding: utf-8 -*-
"""책 IDML에 놓인 PDF들의 인쇄 쪽 번호를 지우고 책 쪽 번호로 다시 쓰기 + 빨간 'NNNN 대비' 글 지우기 (2026-12-13).
python renumber_pdf.py <책.idml> <PDF 폴더> <출력 폴더> <쪽 번호 글꼴 파일> [--drop-red]
- 사용자(수능특작 대수): '네가 쪽번호 지우고 다시 써줄수있어? 같은크기같은폰트로', '문서에 빨간글씨로 2027년대비 2026년대비...같이 써있는거 지워줄수있어?'.
- IDML 쪽마다 놓인 PDF(링크 이름·PDF 쪽)를 읽어 'PDF 쪽 → 책 쪽'을 얻음.
- 쪽 번호: 쪽 아래(위에서 760pt 밑)에 있는 숫자만 글(span) 중 쪽 번호 글꼴(HY울릉도B = TT720548A4tCID)인 것 하나를 찾아
  그 글만 지우고(redaction — 글만, 선·그림은 그대로, 흰 상자 없음) 같은 기준선·같은 크기(9.78pt)·같은 글꼴로 책 쪽 번호를 씀.
  자리: 원래 번호 글의 가운데 x에 가운데 맞춤(한글 꼬리말 가운데 정렬과 같게).
- --drop-red: 빨간 글(RGB 빨강 ≥150, 초록·파랑 <100) 중 'NNNN 대비'(한 줄)만 지움(같은 방식, 그 줄 글만).
  수능특작 확통(2026-12-13): 빨간 줄이 'NNNN 대비-NNNN년 수능특강' 꼴 → 이것도 지움. 쪽 번호 글꼴 이름 HYwulB 도 받음.
- 쪽 번호 글꼴 파일: HY울릉도B 숫자 글꼴(전에 공통수학2 도련표기 PDF에서 뽑은 부분 글꼴; 저장소에 넣지 않음).
"""
import sys, os, re, zipfile
from urllib.parse import unquote
import pymupdf

idml, pdir, odir, fontfile = sys.argv[1:5]
DROP_RED = "--drop-red" in sys.argv
PN_FONT = ("TT720548A4tCID", "HYwulB")                    # 수능특작 확통 PDF는 글꼴 이름이 HYwulB

z = zipfile.ZipFile(idml)
dm = z.read("designmap.xml").decode("utf-8")
book = {}                                                  # (링크 이름, PDF 쪽) → 책 쪽
for sp in re.findall(r'<idPkg:Spread src="([^"]+)"', dm):
    x = z.read(sp).decode("utf-8")
    pages = [(int(m.group(1)), m.start()) for m in re.finditer(r'<Page [^>]*Name="(\d+)"', x)]
    for r in re.finditer(r"<Rectangle .*?</Rectangle>", x, re.S):
        link = re.search(r'LinkResourceURI="([^"]+)"', r.group(0))
        if not link:
            continue
        name = unquote(link.group(1)).rsplit("/", 1)[-1]
        k = int(re.search(r'PageNumber="(\d+)"', r.group(0)).group(1))
        left = float(re.search(r'ItemTransform="1 0 0 1 (-?[\d.]+)', r.group(0)).group(1)) < 0
        num = pages[0][0] if left else pages[-1][0]
        book[(name, k)] = num

os.makedirs(odir, exist_ok=True)
font = pymupdf.Font(fontfile=fontfile)
assert all(font.has_glyph(ord(c)) for c in "0123456789")
tot_pn, tot_red = 0, 0
for name in sorted({n for n, _ in book}):
    d = pymupdf.open(os.path.join(pdir, name))
    for i, pg in enumerate(d):
        bnum = book[(name, i + 1)]
        spans = [s for b in pg.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"]]
        pn = [s for s in spans if s["font"].endswith(PN_FONT) and re.fullmatch(r"\d{1,3}", s["text"].strip()) and s["bbox"][1] > 760]
        assert len(pn) == 1, (name, i + 1, [s["text"] for s in pn])
        s = pn[0]
        size, base = s["size"], s["origin"][1]
        cx = (s["bbox"][0] + s["bbox"][2]) / 2
        pg.add_redact_annot(pymupdf.Rect(s["bbox"]), fill=False)
        red = []
        if DROP_RED:
            for b in pg.get_text("dict")["blocks"]:
                for l in b.get("lines", []):
                    t = "".join(x["text"] for x in l["spans"]).strip()
                    rs = [x for x in l["spans"] if x["text"].strip() and (x["color"] >> 16) >= 150 and ((x["color"] >> 8) & 255) < 100 and (x["color"] & 255) < 100]
                    if rs and re.fullmatch(r"\d{4}\s*대비(\s*-\s*\d{4}\s*년\s*수능특강)?", t):
                        assert len(rs) == len([x for x in l["spans"] if x["text"].strip()]), (name, i + 1, t)   # 줄 전체가 빨강
                        bb = pymupdf.Rect(l["bbox"])
                        pg.add_redact_annot(pymupdf.Rect(bb.x0, bb.y0 + 1, bb.x1, bb.y1 - 1), fill=False)
                        red.append(t)
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                            text=pymupdf.PDF_REDACT_TEXT_REMOVE)
        txt = str(bnum)
        w = font.text_length(txt, fontsize=size)
        pg.insert_text((cx - w / 2, base), txt, fontsize=size, fontname="hyulb", fontfile=fontfile, color=(0, 0, 0))
        tot_pn += 1
        tot_red += len(red)
        if red or int(s["text"]) != bnum:
            print(name, "PDF %d쪽" % (i + 1), "번호 %s → %d" % (s["text"].strip(), bnum), ("빨간 글 지움 %s" % red) if red else "")
    d.save(os.path.join(odir, name), garbage=3, deflate=True)
print("쪽 번호 다시 씀", tot_pn, "빨간 'NNNN 대비' 지움", tot_red, "->", odir)
