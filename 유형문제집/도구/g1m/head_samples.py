# -*- coding: utf-8 -*-
"""방학특강 '고1 모의고사' 본문 머리띠 시안 4가지 (2026-12-28). 형태는 지금 머리띠 그대로, 색만 표지(진초록·초록·연두)에 맞춤.
python3 도구/g1m/head_samples.py <Pretendard otf 폴더> <출력.png> [번호 …]      단위 pt, 지금 PDF 자리와 같음(본문 폭 490.5)"""
import base64, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FD, OUT = sys.argv[1:3]; WHICH = sys.argv[3:] or list("1234")
CP = os.path.join(HERE, "../cover/special_front.py"); G = {"__file__": CP}; sys.argv = ["x", FD, "."]
exec(open(CP, encoding="utf-8").read().split("\nCSS = ")[0], G)      # 표지 도구에서 로고·글자·그러데이션 함수만 가져옴(표지는 만들지 않음)
climath, grad, ko = G["climath"], G["grad"], G["ko"]
from playwright.sync_api import sync_playwright                   # noqa: E402
W, HH, LW, LH = 490.5, 77.4, 131.5, 51.7                          # 띠 폭·높이, 로고 칸 폭·높이
DEEP, INK, MAIN, MINT, LIME = "#23594F", "#062A22", "#2DBE8D", "#DDF1E8", "#A9C76A"
COVER = [(0, "#2DBE8D"), (.18, "#4CCB9C"), (.36, "#8EDFBE"), (.52, "#D2F3E3"), (.66, "#F8FDFB"), (.8, "#FBFCEF"), (.92, "#E6EDB4"), (1, "#C9DC95")]


def band(bg, box, logo, top, title, sub, line, extra="", defs=""):
    s = '<defs>%s<clipPath id="c"><rect width="%g" height="%g"/></clipPath></defs><g clip-path="url(#c)"><rect width="%g" height="%g" fill="%s"/>%s</g>' % (defs, W, HH, W, HH, bg, extra)
    if box: s += '<rect y="%g" width="%g" height="%g" fill="%s"/>' % (HH - LH, LW, LH, box)
    s += climath((LW - 101.8) / 2, HH - LH / 2 if box else 40.3 if bg != DEEP else HH - LH / 2, 101.8, logo) + '<rect y="%g" width="%g" height="1.6" fill="%s"/>' % (HH - .8, W, line)
    return s + ko(W / 2, 13.5, 9.4, "2027년 겨울 특강", top, "middle", 0) + ko(W / 2, 48, 22, "고1 모의고사 대비", title, "middle", -.01) + ko(W - 9, 60.5, 7, "원문과 숫자 변형 · 학생용", sub, "end", 0)


def unit(fill, stroke, col): return '<rect x="6.3" y="88.6" width="477.9" height="25.8" fill="%s" stroke="%s" stroke-width="1.2"/>' % (fill, stroke) + ko(W / 2, 105.7, 11.7, "1. 다항식", col, "middle", 0)


ELL = '<ellipse cx="%g" cy="%g" rx="230" ry="74" transform="rotate(-24 %g %g)" fill="url(#g)"/>' % ((508, 72) * 2)
V = [("1", "연한 민트 띠 + 진초록 로고 칸", band(MINT, DEEP, "#FFFFFF", DEEP, INK, DEEP, DEEP), unit("#FFFFFF", MAIN, INK)),
     ("2", "진초록 띠 + 초록 로고 칸", band(DEEP, MAIN, "#FFFFFF", "#D2F3E3", "#FFFFFF", "#D2F3E3", INK), unit("#EEF8F3", DEEP, INK)),
     ("3", "표지 그러데이션 띠 + 진초록 로고 칸", band("url(#g)", DEEP, "#FFFFFF", INK, INK, INK, DEEP, "", grad("g", (0, 0), (W, 30), COVER)), unit("#FFFFFF", DEEP, INK)),
     ("4", "표지 타원을 넣은 진초록 띠", band(DEEP, None, "#FFFFFF", "#D2F3E3", "#FFFFFF", INK, INK, ELL, grad("g", (385, 0), (480, 105), [(0, "#4CCB9C"), (.35, "#A6E5CB"), (.6, "#FFFFFF"), (.8, "#F3F6D6"), (1, "#C9DC95")])), unit("#FFFFFF", MAIN, INK))]
V += [(n, t, band("url(#g)", None, c, INK, INK, INK, DEEP, "", grad("g", (0, 0), (W, 30), COVER)), unit("#FFFFFF", DEEP, INK)) for n, t, c in (("3-1", "그러데이션 띠, 로고 칸 없음 · 진초록 로고", INK), ("3-2", "그러데이션 띠, 로고 칸 없음 · 흰색 로고", "#FFFFFF"))]      # 로고 칸을 빼고 로고를 제목 높이에
V = [v for v in V if v[0] in WHICH]
T = lambda s: "".join('<i class="m">%s</i>' % a if i % 2 else a for i, a in enumerate(s.split("$")))


def col(no, src, r, ch, c):
    return ('<div class="col"><div class="lb" style="color:%s">%s</div><div class="src">%s</div><p><b style="color:%s">%s.</b> %s</p><div class="bx">%s<br>%s</div><p>%s</p><div class="ch">%s</div></div>') % (
        DEEP, "변형 문제" if "-" in no else "원래 문제", src, c, no, T("다항식 $f(x)$가 다음 조건을 만족시킨다."), T("(가) $f(x)$를 $x^3-1$로 나눈 몫과 나머지는 서로 같다."), T("(나) $f(x)-x$는 $x^2+x+1$로 나누어떨어진다."),
        T("$f(x)$를 $x-2$로 나눈 나머지가 $%s$일 때, $f(1)$의 값은?" % r), "".join("<span>%s %s</span>" % ("①②③④⑤"[i], T("$%s$" % v)) for i, v in enumerate(ch)))


pages = "".join('<div class="t"><em>%s</em> %s</div><div class="pg"><svg width="%g" height="116" viewBox="0 0 %g 116">%s%s</svg><div class="cols">%s%s</div></div>' % (
    n, name, W, W, s.replace("#g)", "#g%s)" % n).replace('id="g"', 'id="g%s"' % n).replace("#c)", "#c%s)" % n).replace('id="c"', 'id="c%s"' % n), u,
    col("4", "2024년 9월 인천교육청 [4점]", 72, (4, 7, 10, 13, 16), DEEP), col("4-1", "2024년 9월 인천교육청 [4점] 변형", 128, (7, 10, 13, 16, 19), DEEP)) for n, name, s, u in V)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
K = os.path.join(HERE, "../npmk/node_modules/katex/dist")
face = "".join('@font-face{font-family:Pre;font-weight:%d;src:url(data:font/otf;base64,%s)}' % (w, b64(os.path.join(FD, "Pretendard-%s.otf" % n))) for w, n in ((400, "Regular"), (700, "Bold")))
HTML = '''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="file://%s/katex.min.css"><script src="file://%s/katex.min.js"></script><style>%s
body{margin:0;background:#E9ECEB;width:560px;font-family:Pre;color:#111}svg text{font-weight:700}.t{font-size:13px;font-weight:700;margin:16px 20px 7px}em{font-style:normal;display:inline-block;min-width:20px;box-sizing:border-box;padding:0 6px;height:20px;line-height:20px;border-radius:10px;background:#111;color:#fff;text-align:center;margin-right:4px}
.pg{background:#fff;padding:18px 14.7px 10px;margin:0 20px}.cols{display:flex;margin-top:5px;position:relative}.cols:before{content:"";position:absolute;left:50%%;top:0;bottom:0;border-left:.7px solid #444}.col{width:50%%;box-sizing:border-box;padding:2px 9px 0 7px;font-size:9.4px;line-height:1.65}.col+.col{padding:2px 7px 0 10px}
.lb{font-weight:700;font-size:8.6px}.src{text-align:right;font-size:6.8px;color:#444}p{margin:2px 0}p b{font-size:11px}.bx{border:.8px solid #333;padding:4px 7px;margin:4px 0}.ch{display:grid;grid-template-columns:repeat(3,1fr);margin-top:5px;row-gap:3px}i{font-style:normal}.katex{font-size:1.06em!important}</style>%s<div style="height:18px"></div>
<script>document.querySelectorAll(".m").forEach(e=>katex.render(e.textContent,e))</script>''' % (K, K, face, pages)
tmp = OUT + ".html"; open(tmp, "w", encoding="utf-8").write(HTML)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/opt/pw-browsers/chromium")); g = b.new_page(viewport={"width": 560, "height": 300}, device_scale_factor=2.6); g.goto("file://" + os.path.abspath(tmp)); g.wait_for_timeout(500); g.screenshot(path=OUT, full_page=True); b.close()
os.remove(tmp)
