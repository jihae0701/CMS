# -*- coding: utf-8 -*-
"""방학특강 '고1 모의고사' 본문 PDF (2026-12-28): 글 파일(uNN.txt) → 재단 210×285 + 도련 3mm, 재단선 표시.
python3 도구/g1m/build_pdf.py <Pretendard ttf 폴더(otf는 인쇄용 PDF에 Type 3으로 들어가 쓰지 않음)> <우리 책 PDF(바닥글 글자 모양)> <출력.pdf> <첫 쪽 번호> <전체 쪽수> uNN.txt …
글 표시: '!' 단원 이름, '#번호 출처', '=' 가운데 식, '[[ … ]]' 조건 상자, '{fig 이름 [폭pt]}'(폭이 없으면 그림 글씨가 7.5pt가 되는 크기), '@' 선지 5개(|), '▶' 정답(인쇄 안 함). 수식은 $LaTeX$.
'[[보기' 는 [보기] 상자(ㄱ. ㄴ. ㄷ.). '##번호 출처' 묶음은 <<원래||변형>> 자리만 바꿔 두 문항으로 펼침(출처 끝에 ' 변형', 출처를 모르면 '##번호 '로 두어 빈칸). \s{AB}=선분, \p{A}=점. 글 파일 이름 자리에 '빠른정답'을 쓰면 정답 쪽을 붙임.
한 쪽 = 왼쪽 원래 문제 N, 오른쪽 변형 문제 N-1. 머리띠: 표지 그러데이션 + 흰 로고(칸 없음), 제목 위 글 없음."""
import base64, html, os, re, sys, tempfile
import pypdf
from pypdf.generic import DecodedStreamObject, NameObject, RectangleObject
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); FD, REF, OUT, P1, TOT = sys.argv[1:6]; P1 = int(P1); SRC = sys.argv[6:]
sys.path.insert(0, os.path.join(HERE, "../cover")); import foot_common as FC          # noqa: E402
CP = os.path.join(HERE, "../cover/special_front.py"); G = {"__file__": CP}; _a, sys.argv = sys.argv, ["x", FD, "."]
exec(open(CP, encoding="utf-8").read().split("\nCSS = ")[0], G); sys.argv = _a          # 로고·글자·그러데이션 함수만
climath, grad, ko = G["climath"], G["grad"], G["ko"]
PW, PH, T0 = 680.315, 892.913, 42.52                       # 종이(pt), 재단선 자리
X0, W, YH, HH, YF = 94.9, 490.5, 71.4, 43.94, 806.2        # 본문 왼쪽·폭, 머리띠 위·높이(15.5mm), 바닥 선(재단 끝에서 15.5mm, 대수 모의고사와 같은 높이)
UP = 77.4 - HH                                             # 머리띠가 처음(77.4pt)보다 줄어든 만큼 아래 것을 올림
DEEP, INK = "#23594F", "#062A22"
COVER = [(0, "#2DBE8D"), (.18, "#4CCB9C"), (.36, "#8EDFBE"), (.52, "#D2F3E3"), (.66, "#F8FDFB"), (.8, "#FBFCEF"), (.92, "#E6EDB4"), (1, "#C9DC95")]


def head(unit):
    return ('<svg class="hd" width="%gpt" height="%gpt" viewBox="0 0 %g %g"><defs>%s</defs><rect width="%g" height="%g" fill="url(#g)"/>' % (W, 116 - UP, W, 116 - UP, grad("g", (0, 0), (W, 30), COVER), W, HH)
            + climath(14.85, HH / 2 - .2, 101.8, "#FFFFFF") + '<rect y="%g" width="%g" height="1.6" fill="%s"/>' % (HH - .8, W, DEEP)
            + ko(W / 2, HH / 2 + 7.5, 22, "고1 모의고사 대비", INK, "middle", -.01) + ko(W - 9, HH / 2 + 7.5, 7, "원문과 숫자 변형 · 학생용", INK, "end", 0)
            + '<rect x="6.3" y="%g" width="477.9" height="25.8" fill="#FFFFFF" stroke="%s" stroke-width="1.2"/>' % (88.6 - UP, DEEP) + ko(W / 2, 105.7 - UP, 11.7, unit, INK, "middle", 0) + "</svg>")


def rich(s):
    """글+수식: 빈칸 없이 이어진 덩어리(수식+조사)는 줄이 나뉘지 않게 묶음"""
    keep = []
    s = re.sub(r"\$(.+?)\$", lambda m: keep.append(m.group(1)) or ("\3" if m.group(1).startswith("\\}") else "") + "\0%d\0" % (len(keep) - 1), s); assert "$" not in s, s
    # 앞 괄호·따옴표 + 수식 + 바로 뒤 한 글자(조사 첫 글자·문장 부호)는 붙여 둠. 나머지 한글은 우리 책처럼 글자 단위로 줄이 나뉨
    s = re.sub("((?:[가-힣]\3)?[(]?(?:\0\\d+\0)+[,.)?]*[가-힣]?[,.)?]*)", "\1\\1\2", html.escape(s, False))
    s = re.sub("\0(\\d+)\0", lambda m: '<i class="m">%s</i>' % html.escape(keep[int(m.group(1))]), s)
    return s.replace("\3", "").replace("\1", '<span class="nb">').replace("\2", "</span>").replace("⏎", "<br>")


def problem(no, src, ls, k):
    o = ['<div class="ls"><span class="lb">%s</span><span class="src">%s</span></div>' % (("원래 문제", "변형 문제")[k], html.escape(src))]; first = True; i = 0
    while i < len(ls):
        l = ls[i]
        if l in ("[[", "[[보기"):
            j = ls.index("]]", i); o.append('<div class="bx%s">%s%s</div>' % (" bg" if l != "[[" else "", '<div class="bt">[보기]</div>' if l != "[[" else "", "".join('<p%s>%s</p>' % (' class="c"' if re.match(r"\([가-힣]\) ", x) else ' class="k"' if re.match("[ㄱㄴㄷ]\\. ", x) else "", rich(x)) for x in ls[i + 1:j]))); i = j
        elif l.startswith("{fig "):
            n, *w = l.strip("{}").split()[1:]; w = w[0] if w else "%.1f" % (int.from_bytes(open(os.path.join(HERE, "../그림", n + ".png"), "rb").read(20)[16:], "big") / 3 * .3033)
            o.append('<div class="fig"><img style="width:%spt" src="data:image/png;base64,%s"></div>' % (w, b64(os.path.join(HERE, "../그림", n + ".png"))))
        elif l.startswith("= "): o.append('<div class="eq"><i class="m">%s</i></div>' % html.escape(l[2:]))
        elif l.startswith("@ "):
            c = [x.strip() for x in l[2:].split("|")]; assert len(c) == 5, l
            o.append('<div class="ch">%s</div>' % "".join('<span><u>%s</u><i%s>%s</i></span>' % ("①②③④⑤"[a], "" if re.search("[ㄱ-ㄷ]", x) else ' class="m"', html.escape(x)) for a, x in enumerate(c)))
        elif l.startswith("▶"): pass
        else: o.append("<p%s>%s%s</p>" % (' class="f"' if first else "", "<b>%s.</b>" % no if first else "", rich(l))); first = False
        i += 1
    return '<div class="col">%s</div>' % "".join(o)


b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
pages, ANS = [], []


def expand(t):
    def two(m):
        no, src, b = m.groups(); src = src.strip(); pick = lambda k: re.sub(r"<<(.*?)\|\|(.*?)>>", lambda x: x.group(k), b, flags=re.S)
        return "#%s %s\n%s#%s-1 %s\n%s" % (no, src, pick(1), no, src and src + " 변형", pick(2))
    return re.sub(r"^##(\S+) ([^\n]*)\n(.*?)(?=^##|\Z)", two, t if t.endswith("\n") else t + "\n", flags=re.S | re.M)


def answers():
    """빠른 정답: 30문항씩 네 묶음(번호 | 원래 | 변형)"""
    n = -(-len(ANS) // 4); cell = lambda v: v if v in "①②③④⑤" else '<i class="m">%s</i>' % html.escape(v.replace("\\dfrac", "\\tfrac"))
    return '<div class="an">%s</div>' % "".join("<table><tr><th>번호</th><th>원래</th><th>변형</th></tr>%s</table>" % "".join(
        "<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (a, cell(x), cell(y)) for a, x, y in ANS[k:k + n]) for k in range(0, len(ANS), n))


for f in SRC:
    if f == "빠른정답": pages.append(("빠른 정답", None, None)); continue
    t = open(f if os.path.exists(f) else os.path.join(HERE, f), encoding="utf-8").read(); t = expand(t); unit = re.match(r"!(.*)\n", t).group(1)
    q = [(m.group(1), m.group(2), m.group(3).strip("\n").split("\n")) for m in re.finditer(r"^#(\S+) ([^\n]*)\n(.*?)(?=^#\S+ |\Z)", t, re.S | re.M)]
    for a, b in zip(q[::2], q[1::2]):
        assert b[0] == a[0] + "-1" and all(any(l.startswith("▶ ") for l in x[2]) for x in (a, b)), a[0]
        pages.append((unit, a, b)); ANS.append((a[0], *(next(l[2:].strip() for l in x[2] if l.startswith("▶ ")) for x in (a, b))))
mark = lambda: "".join('<div style="position:absolute;background:#000;left:%gpt;top:%gpt;width:%gpt;height:%gpt"></div>' % r for x in (T0, PW - T0) for r in ((x - .13, 11.3, .25, 22.7), (x - .13, PH - 34, .25, 22.7))) + "".join(
    '<div style="position:absolute;background:#000;left:%gpt;top:%gpt;width:%gpt;height:%gpt"></div>' % r for y in (T0, PH - T0) for r in ((11.3, y - .13, 22.7, .25), (PW - 34, y - .13, 22.7, .25)))
body = "".join('<section>%s%s%s%s<div class="slug">고1 모의고사 방학특강 &nbsp;|&nbsp; %d/%s &nbsp;|&nbsp; 재단 210x285mm, 도련 3mm</div></section>' % (
    mark(), head(u), '<div class="cols">%s%s</div>' % (problem(*a, 0), problem(*b, 1)) if a else answers(), '<div class="fn">고1 모의고사 대비</div>' if (P1 + i) % 2 == 0 else "", P1 + i, TOT) for i, (u, a, b) in enumerate(pages))
K = os.path.join(HERE, "../npmk/node_modules/katex/dist")
CSS = "".join("@font-face{font-family:Pre;font-weight:%d;src:url(data:font/ttf;base64,%s)}" % (w, b64(os.path.join(FD, "Pretendard-%s.ttf" % n))) for w, n in ((400, "Regular"), (700, "Bold"))) + """
@page{size:%gpt %gpt;margin:0}*{margin:0;padding:0;box-sizing:border-box}body{font-family:Pre;color:#000}svg text{font-weight:700}
section{position:relative;width:%gpt;height:%gpt;overflow:hidden;break-after:page}section:last-of-type{break-after:auto}.hd{position:absolute;left:%gpt;top:%gpt}
.cols{position:absolute;left:%gpt;top:%gpt;width:%gpt;height:%gpt}.cols:before{content:"";position:absolute;left:245.25pt;top:0;bottom:0;border-left:.7pt solid #2b2b2b;transform:translateX(-.35pt)}
.col{position:absolute;top:0;width:245.25pt;height:100%%;padding:1.5pt 11pt 0 7pt;font-size:9.4pt;line-height:16pt;text-align:justify}.col:nth-child(2){left:245.25pt;padding:1.5pt 7pt 0 11pt}
.lb{font-weight:700;font-size:8.6pt;line-height:12pt;color:%s}.src{font-size:6.9pt;line-height:12pt;color:#333}.ls{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:8pt}
p b{font-size:11.4pt;color:%s;margin-right:4pt}.nb{white-space:nowrap}i{font-style:normal}u{text-decoration:none;font-size:10.4pt;margin-right:3.5pt}
.bx{border:.8pt solid #333;padding:5pt 8pt 5pt 7pt;margin:5pt 0 6pt}.bx p.c{padding-left:15.4pt;text-indent:-15.4pt}.bx p.k{padding-left:14pt;text-indent:-14pt}.bt{font-weight:700;font-size:8.8pt;line-height:13pt;text-align:center;color:%s;margin-bottom:2pt}
.an{position:absolute;left:%gpt;top:%gpt;width:%gpt;display:flex;gap:10pt}.an table{flex:1;border-collapse:collapse;align-self:flex-start;font-size:9.4pt;text-align:center;table-layout:fixed}.an th{background:%s;color:#fff;font-size:8.6pt;height:18pt}.an td{border-bottom:.4pt solid #b9cfc6;height:20pt;line-height:12pt}.an .m{display:inline-block;height:12pt;vertical-align:middle}.an td b{color:%s}.an tr:last-child td{border-bottom:.9pt solid %s}
.eq{padding-left:18pt;margin:2pt 0;text-align:left}.fig{text-align:center;margin:9pt 0 5pt}.fig img{display:inline-block}
.ch{display:grid;grid-template-columns:repeat(3,1fr);margin-top:8pt;row-gap:5pt;text-align:left}.slug{position:absolute;left:76.5pt;top:872pt;font-size:6pt;line-height:8pt}.fn{position:absolute;left:96.4pt;top:808.4pt;font-weight:700;font-size:8.6pt;line-height:12pt}
.katex{font-size:1.09em!important;line-height:1!important}.katex .mspace[style*="0.2222em"]{margin-right:.13em!important}.katex .mspace[style*="0.2778em"]{margin-right:.2em!important}""" % (PW, PH, PW, PH, X0, YH, X0, 193.6 - UP, W, YF - 193.6 + UP, DEEP, DEEP, DEEP, X0, 200 - UP, W, DEEP, DEEP, DEEP)
HTML = '<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="file://%s/katex.min.css"><script src="file://%s/katex.min.js"></script><style>%s</style>%s<script>document.querySelectorAll(".m").forEach(e=>katex.render(e.textContent,e,{throwOnError:true,macros:{"\\\\s":"\\\\overline{\\\\mathrm{#1}}","\\\\p":"\\\\mathrm{#1}"}}))</script>' % (K, K, CSS, body)
with tempfile.TemporaryDirectory() as td, sync_playwright() as p:
    h = os.path.join(td, "b.html"); open(h, "w", encoding="utf-8").write(HTML)
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/opt/pw-browsers/chromium")); g = b.new_page(); err = []; g.on("pageerror", lambda e: err.append(str(e)))
    g.goto("file://" + h); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
    # 양끝 맞춤: 긴 식이 다음 줄로 밀려 낱말 사이가 3pt 넘게 벌어질 줄은 줄바꿈을 넣어 왼쪽 맞춤으로 둠
    loose = g.evaluate("""()=>{let n=0;document.querySelectorAll('.col p').forEach(p=>{p.style.textAlign='left';const R=p.getBoundingClientRect().right;
      const A=[];p.childNodes.forEach(c=>{if(c.nodeType===3){for(let i=0;i<c.length;i++){const r=document.createRange();r.setStart(c,i);r.setEnd(c,i+1);const q=r.getBoundingClientRect();if(q.width)A.push([q.left,q.right,c.data[i]===' ',c,i])}}
        else if(c.tagName==='BR')A.push(null);else{const q=c.getBoundingClientRect();A.push([q.left,q.right,false,c,-1])}});
      const cut=[];let sp=0,right=0,prev=null;A.forEach(a=>{if(!a){sp=0;prev=null;return}if(prev!==null&&a[0]<prev-5){if(sp&&(R-right)/sp>4)cut.push(a);sp=0}if(a[2])sp++;else right=a[1];prev=a[0]});
      cut.reverse().forEach(a=>{const b=document.createElement('br');if(a[4]<0)p.insertBefore(b,a[3]);else p.insertBefore(b,a[3].splitText(a[4]));n++});p.style.textAlign=''});return n}""")
    print("왼쪽 맞춤으로 둔 줄", loose)
    # 넘침 검사: 단 폭·바닥 선을 넘는 글, 선지 칸 간격
    bad = g.evaluate("""()=>{const o=[];document.querySelectorAll('.col').forEach((c,i)=>{const r=c.getBoundingClientRect(),s=getComputedStyle(c),R=r.right-parseFloat(s.paddingRight)+1.5;
      c.querySelectorAll('p,.nb,.ch>span,.bx,img,.eq .katex').forEach(e=>{const q=e.getBoundingClientRect();if(q.right>R||q.bottom>r.bottom-4)o.push([i,e.textContent.slice(0,30),Math.round(q.right-R)])});
      const x=[...c.querySelectorAll('.ch>span')].map(e=>e.getBoundingClientRect().left);if(x.length&&Math.abs((x[1]-x[0])-(x[2]-x[1]))+Math.abs(x[3]-x[0])+Math.abs(x[4]-x[1])>.1)o.push([i,'선지 간격'])});return o}""")
    assert not err and not bad, (err, bad)
    g.pdf(path=os.path.join(td, "b.pdf"), prefer_css_page_size=True, print_background=True); b.close()
    w = pypdf.PdfWriter(clone_from=os.path.join(td, "b.pdf"))
assert len(w.pages) == len(pages), (len(w.pages), len(pages))
FC.setup(REF); s = W / (677.48037 - 51.02362); L, R, MID, Y0, KK = 51.02362, 677.48037, 364.252, 1031.811 - 946.77, 728.504 / 595.22
for i, pg in enumerate(w.pages):
    c = "q %.6f 0 0 %.6f %.4f %.4f cm\n%s\nQ\n" % (s, s, X0 - L * s, (PH - YF) - Y0 * s, FC.foot(P1 + i, (L, R, MID, Y0, KK), lambda *a: ""))
    pg.merge_page(pypdf.PageObject.create_blank_page(None, PW, PH)); st = DecodedStreamObject(); st.set_data(b"q\n" + pg.get_contents().get_data() + b"\nQ\n" + c.encode("latin1"))
    pg[NameObject("/Contents")] = w._add_object(st.flate_encode())
    pg.mediabox = pg.cropbox = RectangleObject((0, 0, PW, PH)); pg.trimbox = RectangleObject((T0, T0, PW - T0, PH - T0)); pg.bleedbox = RectangleObject((T0 - 8.504, T0 - 8.504, PW - T0 + 8.504, PH - T0 + 8.504))
w.add_metadata({"/Title": "고1 모의고사 방학특강"}); w.write(OUT); print("저장", OUT, len(w.pages), "쪽", os.path.getsize(OUT))
