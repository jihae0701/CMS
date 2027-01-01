# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 워크북(HWPX) 만들기.  python3 도구/mi2w/wb_build.py <출력.hwpx> [단원 …] [--c]
--c 를 붙이면 CLIMATH(C) 미적분Ⅱ 워크북(문항 CLIMATH_c/미적분2/워크북/문항, 머리글 ⓒ, 그림 mi2cw_*)
틀 = 사용자가 확정한 CLIMATH(m) 대수 워크북(쪽·2단·바탕쪽·글자/문단 모양·조건 상자·보기 상자). 구역 = 단원, 번호는 단원을 넘어 이어짐, 풀이는 미주.
문항 = CLIMATH_m/미적분2/워크북/문항/wNN.py 의 PROBS: dict(src, q=[줄…], box=[조건 줄…], bogi=[보기 줄…], q2=[상자 뒤 줄…], pic=PNG 이름, ans, sol=[줄…], chk=검산식)
한 단에 두 문항씩(길면 한 문항), 사이에 풀이 자리 빈 줄.
"""
import sys, os, re, zipfile, html, importlib.util, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(ROOT, "도구", "guide"), os.path.join(ROOT, "도구", "alg")]
from extract import top_paras
from mac import tx
TPL = os.path.join(ROOT, "CLIMATH_m", "대수", "워크북", "CLIMATH(m)_대수_워크북.hwpx")
C = "--c" in sys.argv; BR, PX = ("c", "mi2cw") if C else ("m", "mi2w"); sys.argv = [a for a in sys.argv if a != "--c"]
import mac; mac.GREEK = C
QDIR = os.path.join(ROOT, "CLIMATH_" + BR, "미적분2", "워크북", "문항")
PICDIR = os.path.join(ROOT, "도구", "그림")
UNITS = ["수열의 극한", "급수", "지수함수와 로그함수의 미분", "삼각함수의 미분", "여러 가지 미분법", "도함수의 활용 (1)", "도함수의 활용 (2)", "부정적분", "정적분", "정적분의 활용"]
OUT = sys.argv[1]
SEL = [int(a) for a in sys.argv[2:]] or [u for u in range(1, 11) if os.path.exists(os.path.join(QDIR, "w%02d.py" % u))]
src = open(os.path.join(ROOT, "도구", "m1w_build.py"), encoding="utf-8").read()
G = {"re": re, "html": html}
exec(src[src.index("EQ_TPL = ("):src.index("# ---------------------------------------------------------------- 틀")], G)
G["EQID"][0] = 2710000000
BGR = [None]                                                               # 문장 속 '보 기' 도형(확정본의 것)


def runs_of(s):
    return bg().join(G["runs_of"](tx(q)) for q in s.split("[보기]")) if "[보기]" in s else G["runs_of"](tx(s))


def bg():
    r = re.sub(r'(<hp:rect id=")\d+', lambda q: q[1] + nid(), BGR[0], count=1); r = re.sub(r'instid="\d+"', lambda q: 'instid="%s"' % nid(), r)
    return re.sub(r'zOrder="\d+"', lambda q: 'zOrder="%d"' % (Z.__setitem__(0, Z[0] + 1) or Z[0]), r)


NID = [3820000000]; NEWBIN = []; ENO = [0]; Z = [10000]


def nid():
    NID[0] += 1
    return str(NID[0])


def load(u):
    sp = importlib.util.spec_from_file_location("w%02d" % u, os.path.join(QDIR, "w%02d.py" % u)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m.PROBS


z = zipfile.ZipFile(TPL); files = {n: z.read(n) for n in z.namelist()}; NAMES = z.namelist()
NU = len(SEL)
drop = [n for n in NAMES if (re.match(r"Contents/section(\d+)\.xml$", n) and int(re.search(r"\d+", n)[0]) >= NU) or (re.match(r"Contents/masterpage(\d+)\.xml$", n) and int(re.search(r"\d+", n)[0]) >= 2 * NU)
        or (n.startswith("BinData/") and n != "BinData/image2.jpg")]        # image2 = 보기 상자의 제목 그림
hpf = files["Contents/content.hpf"].decode()
for n in drop:
    del files[n]
    iid = os.path.basename(n).rsplit(".", 1)[0]
    hpf = re.sub(r'<opf:item id="%s"[^>]*/>' % re.escape(iid), "", hpf); hpf = re.sub(r'<opf:itemref idref="%s"[^>]*/>' % re.escape(iid), "", hpf)
NAMES = [n for n in NAMES if n not in drop]
hpf = re.sub(r"<opf:title>.*?</opf:title>", "<opf:title>CLIMATH(%s) 미적분Ⅱ 워크북</opf:title>" % BR, hpf, count=1, flags=re.S)
head = files["Contents/header.xml"].decode()
head = re.sub(r'secCnt="\d+"', 'secCnt="%d"' % NU, head, count=1)
# 바탕쪽 'Ⅱ' 글자: 37·63 글자 모양을 본떠 글꼴만 굴림(11번 글자 모양의 글꼴)으로
cnt = int(re.search(r'<hh:charProperties itemCnt="(\d+)"', head)[1]); f11 = re.search(r'<hh:charPr id="11".*?(<hh:fontRef [^>]*/>)', head, re.S)[1]; add = ""; ROM = {}
for c in ("37", "63"):
    x = re.search(r'<hh:charPr id="%s".*?</hh:charPr>' % c, head, re.S)[0]
    ROM[c] = str(cnt); add += re.sub(r"<hh:fontRef [^>]*/>", f11, x.replace('id="%s"' % c, 'id="%d"' % cnt, 1), count=1); cnt += 1
head = head.replace("</hh:charProperties>", add + "</hh:charProperties>", 1); head = re.sub(r'(<hh:charProperties itemCnt=")\d+', r"\g<1>%d" % cnt, head, count=1)
files["Contents/header.xml"] = head.encode()
files["Preview/PrvText.txt"] = ("CLIMATH(%s) 미적분Ⅱ 워크북" % BR).encode()
strip = lambda s: re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", s, flags=re.S)
mps = [files["Contents/masterpage0.xml"].decode(), files["Contents/masterpage1.xml"].decode()]
for j, u in enumerate(SEL):
    title = "%d. %s" % (u, UNITS[u - 1])
    for k in (0, 1):
        m = strip(mps[k]); a = m
        m = m.replace("<hp:t>1. 지수</hp:t>", "<hp:t>%s</hp:t>" % html.escape(title)); assert m != a; a = m
        m = re.sub(r'<hp:run charPrIDRef="(\d+)"><hp:t>대수</hp:t></hp:run>', lambda q: '<hp:run charPrIDRef="%s"><hp:t>미적분</hp:t></hp:run><hp:run charPrIDRef="%s"><hp:t>Ⅱ</hp:t></hp:run>' % (q[1], ROM[q[1]]), m); assert m != a and "대수" not in m
        if C and k == 0: assert m.count("ⓜ") == 1; m = m.replace("ⓜ", "ⓒ")
        m = re.sub(r'(<masterPage [^>]*\bid=")masterpage\d+"', r'\g<1>masterpage%d"' % (2 * j + k), m, count=1)
        if j:
            m = re.sub(r'(\s(?:id|instid)=")(\d{6,})"', lambda q: '%s%d"' % (q[1], (int(q[2]) + 7919 * j) if q[2] != "2147483648" else 2147483648), m)
        files["Contents/masterpage%d.xml" % (2 * j + k)] = m.encode()
sec0 = files["Contents/section0.xml"].decode(); s6 = z.read("Contents/section6.xml").decode()
head_xml = sec0[:sec0.index("<hp:p ")]
first = strip(top_paras(sec0)[0])
first = re.match(r'<hp:p [^>]*><hp:run charPrIDRef="\d+"><hp:secPr .*?</hp:secPr><hp:ctrl><hp:colPr [^>]*/></hp:ctrl></hp:run>', first, re.S)[0]       # 구역·단 정의만
en_open = re.search(r"<hp:endNote [^>]*><hp:subList [^>]*>", sec0)[0]
autonum = re.search(r'<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>', sec0, re.S)[0]
noen = lambda s: re.sub(r"<hp:endNote .*?</hp:endNote>", "", s, flags=re.S)
BOX = strip(re.search(r"<hp:tbl .*?</hp:tbl>", noen(s6), re.S)[0])
BOGI = strip(re.search(r"<hp:tbl .*?</hp:tbl>", noen(sec0), re.S)[0]); assert 'colCnt="5"' in BOGI
BGR[0] = strip(re.search(r"<hp:rect .*?</hp:rect>", noen(sec0), re.S)[0]); assert re.sub(r"<[^>]+>", "", BGR[0]).startswith("보 기")


def para(pp, inner, cp="24", extra=""):
    return '<hp:p id="%s" paraPrIDRef="%s" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="%s">%s</hp:run></hp:p>' % (nid(), pp, cp, inner or "<hp:t/>")


def box(tpl, lines):
    """틀 상자의 글 문단들을 lines로 바꿈. 높이는 줄 수·분수로 어림(한글이 열 때 다시 잼)"""
    t = tpl
    m = max(re.finditer(r"(<hp:subList [^>]*>)((?:(?!<hp:subList ).)*?)(</hp:subList>)", t, re.S), key=lambda q: len(q[2]))
    p0 = re.search(r'<hp:p [^>]*paraPrIDRef="(\d+)"[^>]*><hp:run charPrIDRef="(\d+)"', m[2])
    body = "".join(para(p0[1], runs_of(l), p0[2]) for l in lines)
    t = t[:m.start(2)] + body + t[m.end(2):]
    t = re.sub(r'(\s(?:id|instid)=")(\d{6,})"', lambda q: q[0] if q[2] == "2147483648" or q[2].startswith(("27100", "38200")) else '%s%s"' % (q[1], nid()), t)
    t = re.sub(r'zOrder="\d+"', lambda q: 'zOrder="%d"' % (Z.__setitem__(0, Z[0] + 1) or Z[0]), t)
    return para("34", t + "<hp:t/>")


pt = open(os.path.join(ROOT, "도구", "alg", "alg_wb_build.py"), encoding="utf-8").read()
exec(pt[pt.index("PIC_TPL = ("):pt.index("def pic_para")])
WIDTHS = json.load(open(os.path.join(PICDIR, PX + "_widths.json"))) if os.path.exists(os.path.join(PICDIR, PX + "_widths.json")) else {}


def pic_xml(name):
    from PIL import Image
    path = os.path.join(PICDIR, "%s_%s.png" % (PX, name)); W = WIDTHS[name]; pw, ph = Image.open(path).size; H = int(W * ph / pw); k = len(NEWBIN) + 1; iid = "mi2w%d" % k
    NEWBIN.append(("BinData/%s.png" % iid, open(path, "rb").read(), iid))
    return PIC_TPL % (3930000000 + k, 3940000000 + k, W, H, W, H, W // 2, H // 2, iid, W, W, H, H, pw * 75, ph * 75, pw * 75, ph * 75, W, H), H


CENTER = None
for i, x in re.findall(r'(?=<hh:paraPr id="(\d+)"(.*?)</hh:paraPr>)', head, re.S):
    if 'horizontal="CENTER"' in x and 'type="NONE"' in x and 'type="PERCENT" value="160"' in x and 'intent value="0"' in x and CENTER is None: CENTER = i


def endnote(pr):
    ENO[0] += 1; mk = lambda c, x: '<hp:p id="2147483648" paraPrIDRef="5" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="%s">%s</hp:run></hp:p>' % (c, x)
    ps = [mk("11", re.sub(r'num="\d+"', 'num="%d"' % ENO[0], autonum, count=1) + "<hp:t> 정답 </hp:t>" + runs_of(pr["ans"]))] + [mk("40", runs_of(l)) for l in pr["sol"]]
    o = re.sub(r'number="\d+"', 'number="%d"' % ENO[0], en_open, count=1); o = re.sub(r'instId="\d+"', 'instId="%d"' % (1960000000 + ENO[0]), o, count=1)
    return o + "".join(ps) + "</hp:subList></hp:endNote>"


def est(l):
    """줄 수 어림(한 줄 글자 약 30칸, 분수 1.6줄)"""
    t = tx(l); w = sum((G["_w"](x)[0] * 1.02 if i % 2 else len(x) * .9) for i, x in enumerate(t.split("$"))); n = max(1, -(-w // 28.5)); return n * (1.55 if " over " in t or "sum " in t else 1)


def problem(pr, brk, blank):
    o = ['<hp:p id="%s" paraPrIDRef="35" styleIDRef="0" pageBreak="0" columnBreak="%d" merged="0"><hp:run charPrIDRef="66"><hp:ctrl>%s</hp:ctrl></hp:run><hp:run charPrIDRef="24">%s</hp:run></hp:p>' % (nid(), brk, endnote(pr), runs_of(pr["q"][0]))]
    o += [para("34", runs_of(l)) for l in pr["q"][1:]]
    if pr.get("box"): o.append(box(BOX, pr["box"]))
    if pr.get("bogi"): o.append(box(BOGI, pr["bogi"]))
    o += [para("34", runs_of(l)) for l in pr.get("q2", [])]
    if pr.get("pic"): o.append(para(CENTER, pic_xml(pr["pic"])[0] + "<hp:t/>"))
    return o + [para("34", "") for _ in range(blank)]


def height(pr):
    h = sum(est(l) for l in pr["q"] + pr.get("q2", [])) + sum(est(l) for l in pr.get("box", []) + pr.get("bogi", [])) + (2 if pr.get("box") else 0) + (4 if pr.get("bogi") else 0)
    if pr.get("pic"):
        from PIL import Image
        a, b = Image.open(os.path.join(PICDIR, "%s_%s.png" % (PX, pr["pic"]))).size; h += WIDTHS[pr["pic"]] * b / a / 1600
    return h


MAP = []; first0 = first
for j, u in enumerate(SEL):
    f = re.sub(r'<hp:masterPage idRef="masterpage\d+"/>\s*<hp:masterPage idRef="masterpage\d+"/>', '<hp:masterPage idRef="masterpage%d"/><hp:masterPage idRef="masterpage%d"/>' % (2 * j, 2 * j + 1), first0, count=1)
    PR = load(u)
    if C: assert [q["con"] for q in PR] == sorted(q["con"] for q in PR), "개념 차례가 어긋남"       # C 워크북은 본책 개념 순서대로
    body = []; i = 0; col = 0
    while i < len(PR):
        a = height(PR[i]); b = height(PR[i + 1]) if i + 1 < len(PR) else 99
        two = a + b <= 34
        grp = PR[i:i + 2] if two else PR[i:i + 1]
        for k, pr in enumerate(grp):
            body += problem(pr, 1 if (k == 0 and col) else 0, int(max(9, 26 - a)) if (k == 0 and two) else 0); MAP.append((u, ENO[0], pr["src"], re.sub(r"\$", "", pr["ans"])))
        i += len(grp); col += 1
    # 구역 정의는 첫 문항 문단 앞에 붙임(확정본과 같은 꼴)
    p0 = body[0]; sec_run = re.search(r"<hp:run .*", f, re.S)[0]; body[0] = re.sub(r"^(<hp:p [^>]*>)", lambda q: q[1] + sec_run, p0, count=1)
    files["Contents/section%d.xml" % j] = (head_xml + "".join(body) + "</hs:sec>").encode()
if not any(pr.get("bogi") for u in SEL for pr in load(u)):
    del files["BinData/image2.jpg"]; NAMES.remove("BinData/image2.jpg"); hpf = re.sub(r'<opf:item id="image2"[^>]*/>', "", hpf)
if NEWBIN:
    hpf = hpf.replace("</opf:manifest>", "".join('<opf:item id="%s" href="%s" media-type="image/png" isEmbeded="1"/>' % (iid, p) for p, d, iid in NEWBIN) + "</opf:manifest>", 1)
    for p, d, iid in NEWBIN: files[p] = d; NAMES.append(p)
files["Contents/content.hpf"] = hpf.encode()
with zipfile.ZipFile(OUT, "w") as w:
    for n in NAMES:
        info = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0)); info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED; w.writestr(info, files[n])
open(os.path.splitext(OUT)[0] + "_출처.tsv", "w", encoding="utf-8").write("단원\t워크북 번호\t출처\t정답\n" + "".join("%d\t%d\t%s\t%s\n" % m for m in MAP))
from collections import Counter
print("문항", len(MAP), dict(Counter(m[0] for m in MAP)), "->", OUT)
