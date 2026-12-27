# -*- coding: utf-8 -*-
"""방학특강 '대수 실전' 앞표지 시안 (2026-12-24).
python 도구/cover/special_front.py <글꼴 폴더(Pretendard-Black.otf·anton woff2)> <출력 폴더> [A B C]
판형 210x285mm(+도련 3mm). 단위는 mm, 재단선 왼쪽 위가 (0,0). 모양은 모두 대수 내용에서 계산해 그림:
 A 사인 물결(y = sin x), B 지수·로그 잎(y = 1.2^x 과 y = log_1.2 x 로 둘러싸인 부분), C 등차수열 막대.
"""
import base64, io, math, os, re, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); fdir, out = sys.argv[1:3]; which = sys.argv[3:] or ["A", "B", "C"]
W, H, B = 210, 285, 3; SP = float(os.environ.get("SPINE", 10))
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()


def logo(main, sub, x, y, w, only=False, rot=False):
    """cms 고등부 로고(only = 'cms'만): 짙은 곳 → main, 흰 곳 → sub 색으로 바꿔 넣음"""
    a = np.asarray(Image.open(os.path.join(HERE, "../../표지/cms_고등부_로고.png")).convert("RGBA")).astype(float)
    if only: a = a[:, :780]
    k = np.clip((a[..., :3].mean(axis=2) - 66) / (250 - 66), 0, 1)[..., None]; h = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
    o = np.dstack([h(main) * (1 - k) + h(sub) * k, a[..., 3]]).round().astype("uint8"); im = Image.fromarray(o); im = im.crop(im.getchannel("A").getbbox()); im = im.transpose(Image.ROTATE_270) if rot else im
    f = io.BytesIO(); im.save(f, "PNG"); return '<image href="data:image/png;base64,%s" x="%g" y="%g" width="%g" height="%g"/>' % (base64.b64encode(f.getvalue()).decode(), x, y, w, w * im.height / im.width)


def climath(x, yc, w, col, rot=False):
    """CLIMATH 로고: BI 원본(.ai) 1쪽 왼쪽 로고의 벡터 그대로. x 왼쪽 끝, yc 세로 가운데, w 폭. rot: 시계 방향으로 세움(x = 가로 가운데, yc = 위 끝)"""
    import pymupdf
    pg = pymupdf.open(os.path.join(HERE, "../../표지/원본/클라이매쓰_BI.ai"), filetype="pdf")[0]; o = []; last = None
    for d in pg.get_drawings():
        if d.get("type") != "f" or d["rect"].x1 > pg.rect.width / 2 or d["rect"].width > pg.rect.width / 3: continue
        last = None
        for it in d["items"]:
            if it[0] == "re": q = it[1]; o += [("M", q.tl), ("L", q.tr), ("L", q.br), ("L", q.bl)]; last = None; continue
            if last is None or abs(it[1] - last) > 1e-3: o.append(("M", it[1]))
            o.append(("L", it[2]) if it[0] == "l" else ("C",) + tuple(it[2:5])); last = it[-1]
    P = [q for c in o for q in c[1:]]; x0, x1 = min(q.x for q in P), max(q.x for q in P); y0, y1 = min(q.y for q in P), max(q.y for q in P); k = w / (x1 - x0)
    return '<path class="cl" fill="%s" fill-rule="evenodd" d="%sZ"/>' % (col, "".join(("Z" if c[0] == "M" and i else "") + c[0] + " ".join("%.4f %.4f" % ((x - (q.y - (y0 + y1) / 2) * k, yc + (q.x - x0) * k) if rot else (x + (q.x - x0) * k, yc + (q.y - (y0 + y1) / 2) * k)) for q in c[1:]) for i, c in enumerate(o)))


def path(P, close=True): return "M" + "L".join("%.3f %.3f" % p for p in P) + ("Z" if close else "")


def grad(i, p, q, stops):
    return '<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%g" y1="%g" x2="%g" y2="%g">%s</linearGradient>' % ((i,) + p + q + ("".join('<stop offset="%g" stop-color="%s"/>' % s for s in stops),))


def ko(x, y, s, t, fill, anchor="start", ls=-.04): return '<text x="%g" y="%g" font-family="Pre" font-size="%g" fill="%s" text-anchor="%s" letter-spacing="%gem">%s</text>' % (x, y, s, fill, anchor, ls, t)
def vert(x, y, s, t, fill, ls=.02): return '<text transform="translate(%g %g) rotate(90)" font-family="Anton" font-size="%g" fill="%s" letter-spacing="%gem">%s</text>' % (x, y, s, fill, ls, t)
def pill(x, y, w, h, t, bg, fg): return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (x, y, w, h, h / 2, bg) + ko(x + w / 2, y + h * .71, h * .6, t, fg, "middle", -.01)


def A():
    bg = "#141C5E"; f = lambda x: 158 - 52 * math.sin((x - 18) / 188 * 2 * math.pi)
    X = [-4 + i * .5 for i in range(437)]; top = [(x, f(x)) for x in X]
    g = grad("g", (60, 80), (150, 285), [(0, "#19B5F1"), (.28, "#7ADCF7"), (.47, "#F7FEFF"), (.55, "#FFF6FB"), (.75, "#9D8BF0"), (1, "#3B2FA8")])
    s = '<path d="%s" fill="url(#g)"/>' % path(top + [(220, 295), (-6, 295)])
    s += ko(17, 72, 41, "대수 실전", "#FFFFFF") + pill(18, 20, 33, 10.4, "방학특강", "#19B5F1", bg)
    return bg, g, s + vert(181, 19.5, 17, "ALGEBRA", "#7ADCF7") + logo("#FFFFFF", "#3B2FA8", 18, 260, 40)


def B_():
    bg = "#07433D"; a = 1.2; e = lambda x: a ** x; g_ = lambda x: math.log(x) / math.log(a)
    def root(lo, hi):
        for _ in range(80):
            m = (lo + hi) / 2
            if (e(lo) - lo) * (e(m) - m) <= 0: hi = m
            else: lo = m
        return lo
    p, q = root(1.0, 2.5), root(10, 20); K = 12.1; M = lambda x, y: (6 + K * x, 200 - K * y)
    T = [p + (q - p) * i / 300 for i in range(301)]; leaf = [M(t, e(t)) for t in T] + [M(e(t), t) for t in reversed(T)]
    U = [i * .05 for i in range(-20, 420)]; c1, c2 = [M(t, e(t)) for t in U if t < 24], [M(e(t), t) for t in U if .2 < t < 24]
    P1, P2 = M(8 - 4.3, 8 + 4.3), M(8 + 4.3, 8 - 4.3)
    g = grad("g", P1, P2, [(0, "#B9F227"), (.30, "#DDFB8E"), (.47, "#FBFFF2"), (.54, "#F1FFFB"), (.74, "#38D6B4"), (1, "#0A8F86")])
    s = '<path d="%s" fill="url(#g)"/>' % path(leaf) + "".join('<path d="%s" fill="none" stroke="#B9F227" stroke-width=".55"/>' % path(c, False) for c in (c1, c2))
    s += ko(17, 243, 41, "대수 실전", "#FFFFFF") + pill(18, 20, 33, 10.4, "방학특강", "#B9F227", bg) + vert(179.5, 188, 17, "ALGEBRA", "#38D6B4") + logo("#FFFFFF", bg, 18, 260, 40)
    return bg, g, s


def C():
    bg = "#F2412B"; n = 7; w = 20; gap = 34 / 6; x0 = 18; s = ""
    g = grad("g", (30, 120), (190, 262), [(0, "#FFC21A"), (.30, "#FFE27A"), (.48, "#FFFDF4"), (.55, "#FFF5F8"), (.76, "#FF8FC0"), (1, "#C2186B")])
    for k in range(n):
        h = 22 + 24.5 * k; s += '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="url(#g)"/>' % (x0 + k * (w + gap), 245 - h, w, h, w / 2)
    s += ko(17, 72, 41, "대수 실전", "#FFFFFF") + pill(18, 20, 33, 10.4, "방학특강", "#FFFFFF", bg) + vert(18.5, 93, 17, "ALGEBRA", "#FFC21A") + logo("#FFFFFF", bg, 18, 260, 40)
    return bg, g, s


def ring(cx, cy, r, t, col, fs=5, start=168, span=214, lw=.75, gap=9):
    """고리: 글씨가 start도(왼쪽=180, 위=270)부터 시계 방향으로 span도만큼 돌고, 나머지는 선"""
    P = lambda R, d: (cx + R * math.cos(math.radians(d)), cy + R * math.sin(math.radians(d))); a, b = P(r, start), P(r, start + span); R = r + fs * .36
    c, d = P(R, start + span + gap), P(R, start + 360 - gap)
    return ('<path id="rg" d="M%.3f %.3fA%g %g 0 %d 1 %.3f %.3f" fill="none"/><text font-family="PreM" font-size="%g" fill="%s"><textPath href="#rg" textLength="%.3f" lengthAdjust="spacing">%s</textPath></text>' % (a + (r, r, span > 180) + b + (fs, col, math.radians(span) * r, t))
            + '<path d="M%.3f %.3fA%g %g 0 %d 1 %.3f %.3f" fill="none" stroke="%s" stroke-width="%g"/>' % (c + (R, R, 360 - span - 2 * gap > 180) + d + (col, lw)))


def brand():
    """왼쪽 위 CLIMATH 로고. 환경 변수 CLIMATH: 검정(기본, BI 본래 색) | 흰판(흰 알약 위에 본래 색) | 흰색"""
    k = os.environ.get("CLIMATH", "검정")
    if k == "흰판": return '<rect x="18" y="10.7" width="44.6" height="15" rx="7.5" fill="#FFFFFF"/>' + climath(23.3, 18.2, 34.3, "#231F20")
    return climath(18, 18.2, 34.3, "#FFFFFF" if k == "흰색" else "#231F20")


def D(two=False, back=0, side="front"):
    """확정 표지(고리 흰검 = two). side="back": 앞표지 타원이 책등(back mm)을 넘어 뒤표지로 이어짐"""
    bg = "#29326E"; cx, cy, a, b, t = 88.3, 202.5, 200, 93.5, -52; dx = W + back if side == "back" else 0
    g = grad("g", (206 + dx, 80), (14 + dx, 282), [(0, "#10A2DD"), (.18, "#28AFE3"), (.34, "#73CBEC"), (.47, "#C6E8F5"), (.545, "#F6FBFD"), (.575, "#FFFFFF"), (.61, "#FAF6FC"), (.69, "#DCCFEC"), (.82, "#9684CC"), (.93, "#5B52AC"), (1, "#3A3796")])
    e = '<clipPath id="k"><ellipse cx="0" cy="0" rx="%g" ry="%g" transform="translate(%g %g) rotate(%g)"/></clipPath><rect x="-5" y="-5" width="220" height="300" fill="url(#g)" clip-path="url(#k)"/>' % (a, b, cx + dx, cy, t)
    if side == "back": return bg, g, e + climath((W - 34.3) / 2, H / 2 - 5, 34.3, "#FFFFFF")
    R = lambda c: ring(36, 120, 13.6, "CMS 고등부 CLIMATH", c, lw=.5)
    s = (R("#FFFFFF") + e + '<g clip-path="url(#k)">' + R("#0B0B12") + '</g>') if two else e + R("#0B0B12")      # two: 남색 위에 놓인 부분만 흰색
    s += "".join(ko(175.5, 63.8 + 24 * i, 22, c, "#0B1036", "middle", 0) for i, c in enumerate("대수실전"))      # 세로쓰기(글자는 바로 섬)
    return bg, g, s + pill(159, 13, 33, 10.4, "방학특강", "#FFFFFF", bg) + logo("#FFFFFF", "#FFFFFF", 18, 264.59, 19, True) + brand()      # cms는 m 첫 획까지 꽉 채움


OFF = (0, .18, .34, .47, .545, .575, .61, .69, .82, .93, 1)
BOOKS = {      # 이름: (제목 줄, 바탕, 제목 글씨, 그러데이션 11색, 나안 도형)
 "대수실전": (("대수실전",), "#29326E", "#0B1036", "#10A2DD #28AFE3 #73CBEC #C6E8F5 #F6FBFD #FFFFFF #FAF6FC #DCCFEC #9684CC #5B52AC #3A3796", "타원"),
 "고1모의고사": (("고1", "모의고사"), "#23594F", "#062A22", "#2DBE8D #4CCB9C #8EDFBE #D2F3E3 #F8FDFB #FFFFFF #FBFCEF #E6EDB4 #A9C76A #4E9560 #1F6F5E", "원"),
 "대수모의고사": (("대수", "모의고사"), "#74304B", "#3A0A20", "#FF6E7F #FF8390 #FFABB2 #FFDDE0 #FFF9F9 #FFFFFF #FFF8F1 #FFDDBE #F2A184 #BE5A6C #8C2F58", "물결"),
 "기하": (("기하",), "#A8572B", "#43190A", "#FFB21F #FFBE3F #FFD37D #FFECC8 #FFFCF5 #FFFFFF #FFF7F3 #FFD9CB #F79E83 #DB6644 #B8452A", "쌍곡선"),
}


def shape(k):
    """도형의 경계 점(mm)과, 왼쪽 경계에서 x = 36mm 일 때 높이"""
    if k == "타원":
        c, d = math.cos(math.radians(-52)), math.sin(math.radians(-52)); P = [(88.3 + 200 * math.cos(u) * c - 93.5 * math.sin(u) * d, 202.5 + 200 * math.cos(u) * d + 93.5 * math.sin(u) * c) for u in (i * math.pi / 360 for i in range(720))]
    elif k == "원": P = [(131 + 136 * math.cos(u), 165 + 136 * math.sin(u)) for u in (i * math.pi / 360 for i in range(720))]
    elif k == "물결": P = [(x, 93 - 61 * math.cos((x - 176) * math.pi / 112)) for x in (i * .5 - 5 for i in range(441))] + [(216, 292), (-6, 292)]
    else: P = [(-24 + 40 * math.cosh(u), 176 + 29 * math.sinh(u)) for u in (i * .02 - 3.2 for i in range(321))]      # 쌍곡선 (x+24)²/40² - (y-176)²/29² = 1 의 오른쪽 가지
    ys = [a[1] + (36 - a[0]) / (b[0] - a[0]) * (b[1] - a[1]) for a, b in zip(P, P[1:] + P[:1]) if (a[0] - 36) * (b[0] - 36) <= 0 and a[0] != b[0]]
    return P, min([y for y in ys if y > 40] or [150])


def series(name, own):
    """시리즈 표지. own = 책마다 다른 도형(나안), 아니면 모두 타원(가안)"""
    lines, bg, ink, cs, sh = BOOKS[name]; P, ry = shape(sh if own else "타원")
    g = grad("g", (206, 80), (14, 282), list(zip(OFF, cs.split()))) + '<clipPath id="k"><path d="%s"/></clipPath>' % path(P)
    R = lambda c: ring(36, round(ry), 13.6, "CMS 고등부 CLIMATH", c, lw=.5)
    s = R("#FFFFFF") + '<rect x="-5" y="-5" width="220" height="300" fill="url(#g)" clip-path="url(#k)"/><g clip-path="url(#k)">' + R("#0B0B12") + '</g>'
    y = 63.8
    for l in lines:
        for ch in l: s += ko(175.5, y, 22, ch, ink, "middle", 0); y += 24
        y += 5
    return bg, g, s + pill(159, 13, 33, 10.4, "방학특강", "#FFFFFF", bg) + logo("#FFFFFF", "#FFFFFF", 18, 264.59, 19, True) + brand()


def back(name):
    """뒤표지: 대수실전 뒤표지(D side=back)와 같은 모양에 책마다의 바탕·타원 색"""
    _, g, s = D(back=SP, side="back"); c = iter(BOOKS[name][3].split())
    return BOOKS[name][1], re.sub(r'stop-color="#\w+"', lambda m: 'stop-color="%s"' % next(c), g), s


def spine(name):
    """책등(폭 SP mm): 앞표지 타원이 왼쪽으로 이어짐. 위에서부터 CLIMATH(흰색), '특강' 알약, 책 이름 세로쓰기, cms"""
    lines, bg, ink, cs, sh = BOOKS[name]; P = [(x + SP, y) for x, y in shape("타원")[0]]; m = SP / 2; k = min(SP, 14) / 10
    g = grad("g", (206 + SP, 80), (14 + SP, 282), list(zip(OFF, cs.split()))) + '<clipPath id="k"><path d="%s"/></clipPath>' % path(P)
    s = '<rect x="-5" y="-5" width="220" height="300" fill="url(#g)" clip-path="url(#k)"/>' + climath(m, 13, 22 * k, "#FFFFFF", True)
    y = 13 + 22 * k + 7; w = 5 * k; h = 9.2 * k      # 로고 아래 7mm: '특강' 알약, 그 아래 5mm: 책 이름
    s += '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="#FFFFFF"/>' % (m - w / 2, y, w, h, w / 2)
    for i, ch in enumerate("특강"): s += ko(m, y + (1.55 + 3.3 * .81 + 3.45 * i) * k, 3.3 * k, ch, bg, "middle", 0)
    y += h + 5 + 6 * k * .81
    for l in lines:
        for ch in l: s += ko(m, y, 6 * k, ch, "#FFFFFF", "middle", 0); y += 6.9 * k
        y += 1.6 * k
    c = 19 * 22 / 34.3 * k; return bg, g, s + logo("#FFFFFF", "#FFFFFF", m - c * 171 / 632 / 2, 269.7 - c, c * 171 / 632, True, True)


def divider(name, logos=False):
    """간지·차례 바탕: 앞표지에서 책 이름과 고리를 뺌. 간지는 로고도 뺌(2026-12-27 "중간 간지에는 로고들은 빼자"), 차례만 로고 있음. 알약에는 책 이름. 번호·단원 이름은 tf_book.py 가 얹음"""
    bg = BOOKS[name][1]; _, g, s = series(name, False); i, j = s.index('<text x="175.5"'), s.index('<rect x="159"')
    s = (s[:i] + s[j:]).replace(">방학특강</text>", ">%s</text>" % name)
    s = re.sub(r'<path id="rg".*?stroke-width="[\d.]+"/>', "", s)                     # 고리
    return bg, g, s if logos else re.sub(r'<image [^>]*/>|<path class="cl"[^>]*/>', "", s)   # cms·CLIMATH 로고


CSS = "@font-face{font-family:PreM;src:url(data:font/otf;base64,%s)}@font-face{font-family:Pre;src:url(data:font/otf;base64,%s)}@font-face{font-family:Anton;src:url(data:font/woff2;base64,%s)}*{margin:0}svg{display:block}" % (b64(os.path.join(fdir, "Pretendard-Medium.otf")), b64(os.path.join(fdir, "Pretendard-Black.otf")), b64(os.path.join(fdir, "anton-latin-400-normal.woff2")))
os.makedirs(out, exist_ok=True)
for k in which:
    bg, g, s = {"A": A, "B": B_, "C": C, "D": D, "D2": lambda: D(True), "BACK": lambda: D(back=SP, side="back"), **{n + v: (lambda n=n, v=v: series(n, v == "_나안")) for n in BOOKS for v in ("_가안", "_나안")}, **{n + "_책등": (lambda n=n: spine(n)) for n in BOOKS}, **{n + "_뒤표지": (lambda n=n: back(n)) for n in BOOKS}, **{n + "_간지": (lambda n=n: divider(n)) for n in BOOKS}, **{n + "_차례": (lambda n=n: divider(n, True)) for n in BOOKS}}[k]()
    PW = SP if k.endswith("_책등") else W; PX = round(PW * 5); SC = 4 if PW < W else 2
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="1425" viewBox="0 0 %g %d"><defs>%s</defs><rect x="-5" y="-5" width="230" height="300" fill="%s"/>%s</svg>' % (PX, PW, H, g, bg, s)
    h = os.path.join(out, "시안%s.html" % k); open(h, "w", encoding="utf-8").write("<meta charset=utf-8><style>%s</style>%s" % (CSS, svg))
    js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:1425},deviceScaleFactor:%d});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2]});await b.close()})()" % (PX, SC)
    subprocess.run(["node", "-e", js, os.path.abspath(h), os.path.abspath(os.path.join(out, "방학특강_%s.png" % k if "_" in k else "방학특강_대수실전_앞표지_시안%s.png" % k))], check=True)
    if k in ("D2", "BACK") or k.endswith(("_가안", "_책등", "_뒤표지", "_간지", "_차례")):      # 인쇄용: 판형 + 사방 도련 3mm
        pg = svg.replace('width="%d" height="1425" viewBox="0 0 %g %d"' % (PX, PW, H), 'width="%gmm" height="%dmm" viewBox="-3 -3 %g %d"' % (PW + 6, H + 6, PW + 6, H + 6))
        hp = os.path.join(out, "인쇄%s.html" % k); open(hp, "w", encoding="utf-8").write("<meta charset=utf-8><style>@page{size:%gmm %dmm;margin:0}%s</style>%s" % (PW + 6, H + 6, CSS, pg))
        jp = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true,pageRanges:'1'});await b.close()})()"
        subprocess.run(["node", "-e", jp, os.path.abspath(hp), os.path.abspath(os.path.join(out, "인쇄_rgb_%s.pdf" % k))], check=True)
