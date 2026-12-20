# -*- coding: utf-8 -*-
"""공통수학2 기본서 10단원 369번(미주 15) 해설 끝에 y=(g∘f)(x) 그래프를 예전 등록본에서 다시 넣기
(2026-12-20 사용자 '그래프는 예전 등록본에서 다시 넣기').

python c2b_369_graph.py <고친 10단원.hwpx> <예전 등록본 10단원.hwpx> <출력.hwpx>
- 예전 등록본 미주 15의 마지막 두 문단('y=(g∘f)(x)의 그래프는 다음과 같다.' + 그림)을 가져와
  지금 파일의 같은 미주 끝에 붙임. 문단·글자 모양은 지금 파일 미주 15의 'y=f(x), y=g(x)의 그래프는 각각 …' 문단과 그 그림 문단 것을 씀
  (두 파일의 글자 모양 번호가 달라서). 그림 파일(BinData)과 content.hpf 항목을 더함.
"""
import sys, re, zipfile

src, old, out = sys.argv[1:4]
N = 15
PARA = re.compile(r"<hp:p\b(?:(?!<hp:p\b).)*?</hp:p>", re.S)
zs, zo = zipfile.ZipFile(src), zipfile.ZipFile(old)
x = zs.read("Contents/section0.xml").decode()
xo = zo.read("Contents/section0.xml").decode()
EN = re.compile(r"<hp:endNote\b.*?</hp:endNote>", re.S)
en = EN.findall(x)[N - 1]
eno = EN.findall(xo)[N - 1]
po = re.findall(r"<hp:p\b.*?</hp:p>", eno, re.S)
ptxt, ppic = po[-2], po[-1]
assert "그래프는 다음과 같다" in ptxt and "<hp:pic" in ppic
ps = re.findall(r"<hp:p\b.*?</hp:p>", en, re.S)
ltxt = next(p for p in ps if "그래프는 각각 다음과 같다" in p)
lpic = ps[ps.index(ltxt) + 1]
assert "<hp:pic" in lpic

ids = [int(v) for v in re.findall(r'\bid="(\d+)"', x)]
nid = [max(i for i in ids if i < 2000000000) + 1]


def newid(s, tag):
    def f(m):
        nid[0] += 1
        return m.group(1) + str(nid[0]) + '"'
    return re.sub(r'(<hp:%s id=")\d+"' % tag, f, s)


eq = newid(re.search(r"<hp:equation\b.*?</hp:equation>", ptxt, re.S).group(0), "equation")
tag = re.match(r"<hp:p [^>]*>", ltxt).group(0)
cpr = re.search(r'<hp:run charPrIDRef="(\d+)"', ltxt).group(1)
new_txt = '%s<hp:run charPrIDRef="%s">%s<hp:t>의 그래프는 다음과 같다.</hp:t></hp:run></hp:p>' % (tag, cpr, eq)

bin_old = re.search(r'binaryItemIDRef="([^"]+)"', ppic).group(1)
names = zs.namelist()
k = 1
while any(n.startswith("BinData/image%d." % k) for n in names):
    k += 1
bin_new = "image%d" % k
oldfile = next(n for n in zo.namelist() if n.startswith("BinData/%s." % bin_old))
ext = oldfile.rsplit(".", 1)[1]
pic = re.search(r"<hp:pic\b.*?</hp:pic>", ppic, re.S).group(0).replace('binaryItemIDRef="%s"' % bin_old, 'binaryItemIDRef="%s"' % bin_new)
pic = newid(pic, "pic")
lp = re.search(r"<hp:pic\b.*?</hp:pic>", lpic, re.S).group(0)
new_pic = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", lpic.replace(lp, pic), flags=re.S)
new_txt = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", new_txt, flags=re.S)
kk = en.rindex("</hp:subList>")
en2 = en[:kk] + new_txt + new_pic + en[kk:]
x2 = x.replace(en, en2, 1)

hpf = zs.read("Contents/content.hpf").decode()
item = re.search(r'<opf:item id="%s"[^>]*/>' % bin_old, zo.read("Contents/content.hpf").decode()).group(0)
item = item.replace('id="%s"' % bin_old, 'id="%s"' % bin_new).replace("BinData/%s." % bin_old, "BinData/%s." % bin_new)
hpf = hpf.replace("</opf:manifest>", item + "</opf:manifest>", 1)

with zipfile.ZipFile(out, "w") as zw:
    for it in zs.infolist():
        data = zs.read(it.filename)
        if it.filename == "Contents/section0.xml":
            data = x2.encode()
        elif it.filename == "Contents/content.hpf":
            data = hpf.encode()
        zw.writestr(it, data, compress_type=zipfile.ZIP_STORED if it.filename == "mimetype" else zipfile.ZIP_DEFLATED)
    zw.writestr("BinData/%s.%s" % (bin_new, ext), zo.read(oldfile), compress_type=zipfile.ZIP_DEFLATED)
print("369번 그래프:", bin_old, "->", bin_new, ext)
