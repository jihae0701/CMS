"""우리 책 바탕쪽 바닥글(대수 실전·CLIMATH와 같은 모양)을 PDF 명령으로 그리는 공통 도구.
쓰는 쪽에서 setup(우리 책 PDF) → foot(n, 자리, name). 자리 G = (왼쪽 끝, 오른쪽 끝, 가운데, 바닥 선 높이, 배율 K). 배율 1 = 우리 책 A4 인쇄본.
방학특강 네 권은 place(n, 왼쪽 끝, 오른쪽 끝, 가운데, 재단 아래 끝, 이름)으로 CLIMATH(m)과 똑같이 그린다(2026-12-28 '기준 climath m'):
바닥 선은 재단 끝에서 짝수 쪽 35.49pt·홀수 쪽 35.91pt(12.5mm), 이름은 배달의민족 주아 9pt, 쪽 번호는 검정."""
import html, os, re
import pymupdf
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
HERE = os.path.dirname(os.path.abspath(__file__))
DARK, LINE, EVEN = ".184 .184 .192", ".153 .153 .165", ".376 .392 .376"
LW, CW = 2.28, 1.98                  # 바닥 선·로고 위 모서리 선 굵기(place 는 CLIMATH(m) 실측값을 씀)
NUM = "0 0 0"                       # 쪽 번호 색(쓰는 쪽에서 바꿀 수 있음)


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


def glyphs(REF):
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


def number(n, G):
    L, R, MID, Y0, K = G; s = 9.78 * K; w = sum(DG[c][1] for c in str(n)) * s; x = MID - w / 2; y = Y0 - (16.8 if n % 2 else 15.66) * K; o = "q %s rg\n" % NUM
    for c in str(n): o += svgpath(DG[c][0], lambda p: (x + p[0] * s, y + p[1] * s)) + "\n"; x += DG[c][1] * s
    return o + "f Q\n"


def foot(n, G, name):
    L, R, MID, Y0, K = G
    if n % 2 == 0:
        return "q %s w %s RG %s %s m %s %s l S Q\n" % (f(LW), EVEN, f(L), f(Y0), f(R), f(Y0)) + name(L + 1.56 * K, Y0 - (784.14 - 772.44) * K, 11) + number(n, G)
    X = lambda a: R - (557.3 - a) * K; Y = lambda b: Y0 - (b - 771.96) * K; T = lambda p: (X(p[0]), Y(p[1])); q = .5523
    o = "q %s w %s RG %s %s m %s %s l S\n" % (f(LW), LINE, f(L), f(Y0), f(X(491.76)), f(Y0))
    a, b, c, d = 491.22, 497.34, 767.22, 772.8                                  # 왼쪽 위 둥근 모서리
    o += "%s w %s RG %s %s m %s c S\n" % (f(CW), DARK, f(X(a)), f(Y(d)), " ".join(f(v) for p in ((a, d - (d - c) * q), (b - (b - a) * q, c), (b, c)) for v in T(p)))
    o += "%s %s m %s %s l %s %s l S Q\n" % tuple(f(v) for p in ((496.56, 767.22), (521.64, 767.34), (519.44, 772.62)) for v in T(p))
    o += climath(X(491), Y0 + 1.3, 66.3 * K, DARK) + "q %s rg\n" % DARK
    for d, m, t in CMS: o += svgpath(d, lambda p: T((m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]))) + "\n"
    return o + "f Q\n" + number(n, G)


def jua(x, y, s, size=9.0, ls=.12):
    """이름: CLIMATH(m) 바탕쪽과 같은 배달의민족 주아 9pt(한글 11pt), 짙은 회색, 윤곽선"""
    t = TTFont(os.path.join(HERE, "fonts/BMJUA.ttf")); g, c = t.getGlyphSet(), t.getBestCmap(); k = size / t["head"].unitsPerEm; o = "q %s rg\n" % DARK
    for ch in s:
        p = DecomposingRecordingPen(g); g[c[ord(ch)]].draw(p); P = lambda q: "%s %s" % (f(x + q[0] * k), f(y + q[1] * k))
        for op, a in p.value:
            if op == "closePath": o += "h\n"
            elif op in ("moveTo", "lineTo"): o += P(a[0]) + (" m\n" if op == "moveTo" else " l\n"); cur = a[0]
            elif op == "curveTo": o += " ".join(map(P, a)) + " c\n"; cur = a[-1]
            else:
                assert op == "qCurveTo" and a[-1] is not None, op
                Q = list(a)
                for i in range(len(Q) - 1):
                    e = Q[-1] if i == len(Q) - 2 else tuple((Q[i][j] + Q[i + 1][j]) / 2 for j in (0, 1)); q = Q[i]
                    o += " ".join(map(P, (tuple(cur[j] + 2 / 3 * (q[j] - cur[j]) for j in (0, 1)), tuple(e[j] + 2 / 3 * (q[j] - e[j]) for j in (0, 1)), e))) + " c\n"; cur = e
        x += g[c[ord(ch)]].width * k + ls
    return o + "f Q\n"


def place(n, L, R, MID, B, name):
    """CLIMATH(m)과 똑같은 바닥글. 좌표는 나올 PDF 그대로(pt, 아래가 0), B = 재단 아래 끝"""
    global LW, CW
    old = LW, CW; LW, CW = 1.86, 1.62
    o = foot(n, (L, R, MID, B + (35.91 if n % 2 else 35.49), 1), lambda x, y, s: jua(L + 1.56, B + 23.79, name)); LW, CW = old
    return o


def setup(ref):
    global BI, H, DG, CMS
    BI, H = bi(); DG, CMS = glyphs(ref)
    assert sorted(DG) == list("0123456789") and "".join(t for _, _, t in CMS).replace(" ", "") == "CMS고등부", (sorted(DG), CMS)
    return H
