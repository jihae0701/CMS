#!/usr/bin/env python3
"""고1 모의고사 대비 본문 PDF: 머리띠의 'CMS' 칸을 넓혀 CLIMATH 로고로, 바닥글을 우리 책 바탕쪽(대수 실전·CLIMATH)과 똑같이.
python3 -I mock_master.py <in.pdf> <out.pdf> <우리 책 PDF(쪽 번호 글꼴·'CMS 고등부' 글자 모양을 가져올 것)>
홀수 쪽: 바닥 선 + 오른쪽 'CMS 고등부 CLIMATH'  짝수 쪽: 바닥 선 + 왼쪽 책 이름  가운데: 쪽 번호. 단위는 원고 B4(728.5×1031.8pt, 아래가 0)."""
import html, os, re, sys
import pymupdf, pypdf
from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject)
HERE = os.path.dirname(os.path.abspath(sys.argv[0] if "__file__" not in globals() else __file__))
SRC, OUT, REF = sys.argv[1:4]
K = 728.504 / 595.22                       # 우리 책 A4 인쇄본 → B4 원고
L, R, MID, Y0 = 51.02362, 677.48037, 364.252, 1031.811 - 946.77      # 본문 좌우 끝·가운데 선·바닥 선(대수 실전 바탕쪽 세로 위치 94677)
BOX = (168, 66); LOGO = 130                # 진회색 칸(폭·높이), 그 안 로고 폭
TB = 932.611                               # 문제 쪽 제목의 글자 밑줄 높이(틀 2번)
DARK, LINE, EVEN = ".184 .184 .192", ".153 .153 .165", ".376 .392 .376"


def f(v): return ("%.4f" % v).rstrip("0").rstrip(".")


def svgpath(d, T):
    """SVG 경로(절대 좌표) → PDF 경로. T: 점 변환"""
    o = []; c = (0, 0); s = (0, 0)
    for k, a in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        n = [float(x) for x in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", a)]
        if k == "Z" or k == "z": o.append("h"); c = s; continue
        if k == "H": P = [(x, c[1]) for x in n]; k = "L"
        elif k == "V": P = [(c[0], y) for y in n]; k = "L"
        else: P = list(zip(n[::2], n[1::2]))
        assert k in "MLCQ", k
        if k in "ML":
            for i, p in enumerate(P):
                if k == "M" and i == 0: s = p
                o.append("%s %s %s" % (f(T(p)[0]), f(T(p)[1]), "m" if k == "M" and i == 0 else "l")); c = p
        elif k == "C":
            for i in range(0, len(P), 3): o.append(" ".join(f(v) for p in P[i:i + 3] for v in T(p)) + " c"); c = P[i + 2]
        else:
            for i in range(0, len(P), 2):
                q, e = P[i], P[i + 1]; a1 = tuple(c[j] + 2 / 3 * (q[j] - c[j]) for j in (0, 1)); a2 = tuple(e[j] + 2 / 3 * (q[j] - e[j]) for j in (0, 1))
                o.append(" ".join(f(v) for p in (a1, a2, e) for v in T(p)) + " c"); c = e
    return "\n".join(o)


def glyphs():
    """우리 책 PDF의 바닥글: 숫자 글자 모양 {숫자: (경로, 폭)}, 'CMS 고등부' [(경로, 행렬)]"""
    D, cms = {}, []
    for pg in pymupdf.open(REF):
        s = pg.get_svg_image(text_as_path=True)
        sym = dict(re.findall(r'<symbol id="([^"]+)"[^>]*>\s*<path d="([^"]*)"', s)) or dict(re.findall(r'<path id="([^"]+)" d="([^"]*)"', s))
        U = [(html.unescape(t), h, [float(v) for v in m.split(",")]) for t, h, m in re.findall(r'<use data-text="([^"]*)" xlink:href="#([^"]+)" transform="matrix\(([^)]*)\)"', s)]
        chars = [(c["c"], c["origin"], c["bbox"], sp["font"], sp["size"]) for b in pg.get_text("rawdict")["blocks"] for l in b.get("lines", []) for sp in l["spans"] for c in sp["chars"]]
        for t, h, m in U:
            for c, o, b, fn, sz in chars:
                if c == t and abs(o[0] - m[4]) < .05 and abs(o[1] - m[5]) < .05:
                    if fn == "HYwulB" and o[1] > 780 and t.isdigit(): D[t] = (sym[h], (b[2] - b[0]) / sz)
                    if 766 < o[1] < 775 and abs(sz - 4.08) < .01 and not cms_done(cms, m): cms.append((sym[h], m, t))
                    break
        if len(cms) and pg.number == 0: first = list(cms)
        cms = first
    return D, first


def cms_done(cms, m): return any(abs(a[1][4] - m[4]) < .01 for a in cms)


def bi():
    """BI 원본(.ai) CLIMATH 로고 → 폭 1, 왼쪽 위 (0,0)의 조각들"""
    pg = pymupdf.open(os.path.join(HERE, "../../표지/원본/클라이매쓰_BI.ai"), filetype="pdf")[0]; o = []
    for d in pg.get_drawings():
        if d.get("type") != "f" or d["rect"].x1 > pg.rect.width / 2 or d["rect"].width > pg.rect.width / 3: continue
        last = None
        for it in d["items"]:
            if it[0] == "re": q = it[1]; o += [("m", q.tl), ("l", q.tr), ("l", q.br), ("l", q.bl)]; last = None; continue
            if last is None or abs(it[1] - last) > 1e-3: o.append(("m", it[1]))
            o.append(("l", it[2]) if it[0] == "l" else ("c",) + tuple(it[2:5])); last = it[-1]
    P = [q for c in o for q in c[1:]]; x0, x1 = min(q.x for q in P), max(q.x for q in P); y0, y1 = min(q.y for q in P), max(q.y for q in P); w = x1 - x0
    return [(c[0],) + tuple(((q.x - x0) / w, (q.y - y0) / w) for q in c[1:]) for c in o], (y1 - y0) / w


def climath(x, top, w, col):
    o = []
    for i, c in enumerate(BI):
        if c[0] == "m" and i: o.append("h")
        o.append(" ".join(f(v) for p in c[1:] for v in (x + p[0] * w, top - p[1] * w)) + " " + c[0])
    return "q %s rg\n%s\nh f* Q\n" % (col, "\n".join(o))


def number(n):
    s = 9.78 * K; w = sum(DG[c][1] for c in str(n)) * s; x = MID - w / 2; y = Y0 - (788.82 - 771.96) * K; o = "q 0 0 0 rg\n"
    for c in str(n): o += svgpath(DG[c][0], lambda p: (x + p[0] * s, y + p[1] * s)) + "\n"; x += DG[c][1] * s
    return o + "f Q\n"


def foot(n, name):
    if n % 2 == 0:
        return "q 2.28 w %s RG %s %s m %s %s l S Q\n" % (EVEN, f(L), f(Y0), f(R), f(Y0)) + name(L + 1.56 * K, Y0 - (784.14 - 772.44) * K, 11) + number(n)
    X = lambda a: R - (557.3 - a) * K; Y = lambda b: Y0 - (b - 771.96) * K; T = lambda p: (X(p[0]), Y(p[1])); q = .5523
    o = "q 2.28 w %s RG %s %s m %s %s l S\n" % (LINE, f(L), f(Y0), f(X(491.76)), f(Y0))
    a, b, c, d = 491.22, 497.34, 767.22, 772.8                                  # 왼쪽 위 둥근 모서리
    o += "1.98 w %s RG %s %s m %s c S\n" % (DARK, f(X(a)), f(Y(d)), " ".join(f(v) for p in ((a, d - (d - c) * q), (b - (b - a) * q, c), (b, c)) for v in T(p)))
    o += "%s %s m %s %s l %s %s l S Q\n" % tuple(f(v) for p in ((496.56, 767.22), (521.64, 767.34), (519.44, 772.62)) for v in T(p))
    o += climath(X(491), Y0 + 1.3, 66.3 * K, DARK) + "q %s rg\n" % DARK
    for d, m, t in CMS: o += svgpath(d, lambda p: T((m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]))) + "\n"
    return o + "f Q\n" + number(n)


BI, _ = bi(); DG, CMS = glyphs(); H = _
assert sorted(DG) == list("0123456789") and "".join(t for _, _, t in CMS).replace(" ", "") == "CMS고등부", (sorted(DG), CMS)
w = pypdf.PdfWriter(clone_from=SRC); N = len(w.pages)
box = "%s 896.111 66 49.7 re" % "51.02362"; nbox = "51.02362 896.111 %s %s re" % BOX
head = climath(L + (BOX[0] - LOGO) / 2, 896.111 + BOX[1] / 2 + LOGO * H / 2, LOGO, "1 1 1")
num = lambda c, a, b: (c.count(a) == 1 or sys.exit("없음: " + a)) and c.replace(a, b)
for i, pg in enumerate(w.pages):
    n = i + 1; X = pg["/Resources"]["/XObject"]; fr = X[list(X)[0]].get_object(); XO = fr["/Resources"]["/XObject"]; ref = XO.raw_get("/fullpage"); o = ref.get_object()
    c = o.get_data().decode("latin1"); c = num(c, box, nbox)
    line = "q\n51.02362 48 m\n677.48037 48 l\n1.35 w\n.18 .18 .18 RG S\nQ\n"
    if n < N:
        for k in (0, 9, 10): c = num(c, "q /fzFrm%d Do Q" % k, "")           # CMS 글씨·쪽 번호·오른쪽 책 이름
        c = num(num(c, line, ""), "364.25199 62 l", "364.25199 %s l" % f(Y0))
        def name(x, y, s):                                                     # 제목(28pt, 틀 안 가운데 맞춤) 서식을 줄여 씀
            k = s / 28; return "q %s 0 0 %s %s %s cm /fzFrm2 Do Q\n" % (f(k), f(k), f(x - 259.476 * k), f(y - TB * k))
    else:
        c, m = re.subn(r"q\nBT\n1 0 0 1 64\.82662 916\.81106 Tm\n[^\n]*\nET\nQ\n", "", c); assert m == 1
        a, tail = c.split(line); assert re.fullmatch(r"\s*q\nBT\n1 0 0 1 356\.75199 28 Tm\n[^\n]*\nET\nQ\s*", tail)
        k = a.index("q\n51.02362 789.81106 150.61418 21 re"); s = (810.81 - 94) / (810.81 - 78.81)
        c = a[:k] + "q 1 0 0 %s 0 %s cm\n" % (f(s), f(810.81 * (1 - s))) + a[k:] + "\nQ\n"
        name = lambda x, y, s: "q BT 1 0 0 1 %s %s Tm /KeyBold %g Tf .08 g [<001d000700010029003a001d002f00010025002d>]TJ ET Q\n" % (f(x), f(y), s)
    st = DecodedStreamObject(); st.set_data((c + "\n" + head + foot(n, name)).encode("latin1"))
    for k in o:
        if k not in ("/Length", "/Filter", "/DecodeParms"): st[NameObject(k)] = o.raw_get(k)
    XO[NameObject("/fullpage")] = w._add_object(st.flate_encode())
w.compress_identical_objects(remove_identicals=True, remove_orphans=True) if hasattr(w, "compress_identical_objects") else None
w.write(OUT); print("저장", OUT, N, "쪽", os.path.getsize(OUT))
