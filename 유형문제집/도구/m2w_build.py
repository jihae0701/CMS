# -*- coding: utf-8 -*-
"""CLIMATH(m) 공통수학2 워크북(한글 HWPX) 만들기 (2026-12-21).
python m2w_build.py <출력.hwpx> [단원 번호 …]   (단원 번호를 빼면 문항 파일이 있는 단원 모두)
- 사용자: 'climath m 공통수학2 워크북 만들기' + 'm 공통수학1 워크북과 같은 조건'.
  → 수업필수문항(도구/guide/guide2.json 'must')의 숫자 변형 단계별 서술형, 단원당 16문항까지, 문항마다 단 나누기,
    정답 줄 '󰂼 (1) 답  (2) 답 …', 등호 뒤 음수 '= it-2', 보이는 괄호 묶음은 문항 파일에서 LEFT { … RIGHT }로 직접 씀
    (m1w_fix의 자동 바꾸기는 overline{…}·{…}^{2}까지 바꿔서 쓰지 않고, 의심 묶음만 알림 — suspect()).
- 틀: 최종 CLIMATH(m) 공통수학1 워크북(사용자 수정본 꼴 그대로: 문제 문단 35·글자 25(미주 번호 run 26), 단계 줄 34·25,
  단계 사이 빈 줄 34(첫 단계 앞에는 빈 줄 없음), 미주 정답 문단 5·글자 41 ' 󰂼 ', 풀이 5·42, '$='로 시작하는 줄 47·42).
  바탕쪽은 구역마다 있는 것을 그대로 쓰고 단원 이름·'공통수학 1'→'공통수학 2'만 바꿈.
- 문항: CLIMATH_m/공통수학2_워크북/문항/uNN.py (UNIT, PROBS: src 본책 번호, q 문제 글('\\n'은 줄 바꿈), steps, ans(단계별 답), sol 풀이 줄, fig).
"""
import sys, os, re, zipfile, html, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "guide"))
from extract import top_paras

TPL = os.path.join(ROOT, "CLIMATH_m", "공통수학1_워크북", "CLIMATH(m)_공통수학1_워크북.hwpx")
QDIR = os.path.join(ROOT, "CLIMATH_m", "공통수학2_워크북", "문항")
UNITS = ["평면좌표", "직선의 방정식", "원의 방정식", "도형의 이동", "집합의 뜻과 표현", "집합의 연산",
         "명제", "절대부등식", "함수", "합성함수와 역함수", "유리식과 유리함수", "무리식과 무리함수"]
OLD_UNITS = ["다항식의 연산과 항등식", "나머지정리", "인수분해", "복소수와 이차방정식", "이차함수와 이차방정식의 관계", "이차함수의 최대, 최소",
             "여러 가지 방정식", "이차부등식", "연립부등식", "경우의 수와 순열", "조합", "행렬"]
OUT = sys.argv[1]
SEL = [int(a) for a in sys.argv[2:]] or [u for u in range(1, 13) if os.path.exists(os.path.join(QDIR, "u%02d.py" % u))]

# 수식 크기 어림·그림 틀(m1w_build)을 그대로 가져옴
_src = open(os.path.join(HERE, "m1w_build.py"), encoding="utf-8").read()
g = {"re": re, "html": html, "os": os, "zipfile": zipfile}
exec(_src[_src.index("EQ_TPL = ("):_src.index("def runs_of(text):")], g)
exec(_src[_src.index("PIC_TPL = ("):_src.index("def fig_para(fig):")], g)
g["EQID"][0] = 1860000000
eq_raw, PIC_TPL = g["eq"], g["PIC_TPL"]


def load(u):
    spec = importlib.util.spec_from_file_location("u%02d" % u, os.path.join(QDIR, "u%02d.py" % u))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.PROBS


KEEP = r"(\^|_|sqrt|over|overline|underline|angle|LEFT|RIGHT|left|right|rm|it|bold|bar|hat|vec|dot|pmatrix|bmatrix|matrix|cases|eqalign)$"


def suspect(sc):
    """'{…}'가 묶음 표시(^·_·over 앞, 함수 인자, 짧은 이름)가 아니라 보이는 괄호처럼 쓰였는지"""
    for i, c in enumerate(sc):
        if c != "{" or re.search(KEEP, sc[:i].rstrip()) or sc[:i].rstrip().endswith(("^", "_")):
            continue
        d, j = 0, i
        while j < len(sc):
            d += {"{": 1, "}": -1}.get(sc[j], 0)
            if d == 0:
                break
            j += 1
        inner, post = sc[i + 1:j], sc[j + 1:].lstrip()
        if post.startswith(("^", "_", "over")) or re.fullmatch(r"\s*(rm\s*)?\w{0,3}\s*", inner):
            continue
        return True
    return False


def runs_of(text):
    """'글 $수식$ 글' ('\\n' → 줄 바꿈)"""
    out = []
    for k, part in enumerate(re.split(r"\$", text)):
        if k % 2:
            if part.strip():
                if suspect(part):                              # 보이는 괄호로 읽힐 묶음은 문항 파일에서 LEFT { … RIGHT }로 직접 씀 — 알림만
                    WARN.append(part)
                out.append(eq_raw(part))
        elif part:
            out.append("<hp:t>%s</hp:t>" % "<hp:lineBreak/>".join(html.escape(x, quote=False) for x in part.split("\n")))
    return "".join(out)


WARN = []
NID = [3600000000]


def nid():
    NID[0] += 1
    return str(NID[0])


FIGN, NEWBIN = [0], []


def fig_para(fig):
    """("file", 워크북 폴더 기준 경로, 너비 HWPUNIT) — 새로 그린 그림"""
    from PIL import Image
    path = os.path.join(os.path.dirname(QDIR), fig[1])
    pw, ph = Image.open(path).size
    Wd = fig[2]
    Hd = int(Wd * ph / pw)
    FIGN[0] += 1
    nidx = "m2wfig%d" % FIGN[0]
    NEWBIN.append(("BinData/%s.png" % nidx, open(path, "rb").read(), nidx, "image/png"))
    pic = PIC_TPL % (3700000000 + FIGN[0], 3710000000 + FIGN[0], Wd, Hd, Wd, Hd, Wd // 2, Hd // 2, nidx, Wd, Wd, Hd, Hd,
                     pw * 75, ph * 75, pw * 75, ph * 75, Wd, Hd)
    return '<hp:p id="%s" paraPrIDRef="34" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="25">%s<hp:t/></hp:run></hp:p>' % (nid(), pic)


# ---------------------------------------------------------------- 틀
z = zipfile.ZipFile(TPL)
files = {n: z.read(n) for n in z.namelist()}
NAMES = list(z.namelist())
NU = len(SEL)
sec0 = files["Contents/section0.xml"].decode("utf-8")
P0 = top_paras(sec0)
head_xml = sec0[:sec0.index("<hp:p ")]
first_open = P0[0][:P0[0].index("</hp:run>") + len("</hp:run>")]          # 문단 시작 + 구역·단 정의 run
first_open = re.sub(r'<hp:p id="\d+"', '<hp:p id="0"', first_open, count=1)
en_open = re.search(r"<hp:endNote [^>]*><hp:subList [^>]*>", sec0).group(0)
autonum = re.search(r'<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>', sec0, re.S).group(0)

# 바탕쪽: 구역 j(=단원 SEL[j])에 틀의 바탕쪽 2u-2, 2u-1을 masterpage 2j, 2j+1로
newmp = {}
for j, u in enumerate(SEL):
    for k in (0, 1):
        m = files["Contents/masterpage%d.xml" % (2 * (u - 1) + k)].decode("utf-8")
        m = m.replace("<hp:t>%d. %s</hp:t>" % (u, OLD_UNITS[u - 1]), "<hp:t>%d. %s</hp:t>" % (u, html.escape(UNITS[u - 1])))
        assert UNITS[u - 1] in m
        m = m.replace("<hp:t>공통수학1</hp:t>", "<hp:t>공통수학2</hp:t>")
        m = re.sub(r"(<hp:t>공통수학</hp:t>(?:(?!<hp:t>).)*?<hp:t> </hp:t>(?:(?!<hp:t>).)*?<hp:t>)1(</hp:t>)", r"\g<1>2\2", m, count=1, flags=re.S)
        assert "공통수학1" not in m and ("<hp:t>공통수학2</hp:t>" in m) != bool(re.search(r"<hp:t>공통수학</hp:t>(?:(?!<hp:t>).)*?<hp:t> </hp:t>(?:(?!<hp:t>).)*?<hp:t>2</hp:t>", m, re.S))
        m = re.sub(r'(<masterPage [^>]*\bid=")masterpage\d+"', r'\g<1>masterpage%d"' % (2 * j + k), m, count=1)
        newmp["Contents/masterpage%d.xml" % (2 * j + k)] = m.encode("utf-8")
drop = [n for n in NAMES if re.match(r"Contents/(section|masterpage)\d+\.xml$", n)]
for n in drop:
    del files[n]
files.update(newmp)
NAMES = [n for n in NAMES if n not in drop or n in newmp or (n.startswith("Contents/section") and int(re.search(r"\d+", n).group(0)) < NU)]

ENO = [0]


def ans_line(ans):
    return runs_of(ans[0]) if len(ans) == 1 else runs_of("  ".join("(%d) %s" % (k, a) for k, a in enumerate(ans, 1)))


def endnote(ans, sol):
    ENO[0] += 1
    ps = ['<hp:p id="2147483648" paraPrIDRef="5" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="41">%s<hp:t> 󰂼 </hp:t>%s</hp:run></hp:p>'
          % (re.sub(r'num="\d+"', 'num="%d"' % ENO[0], autonum, count=1), ans_line(ans))]
    for line in sol:
        pp = "47" if line.lstrip().startswith(("$=", "$+", "$geq", "$leq")) else "5"       # 이어 쓰는 줄
        ps.append('<hp:p id="2147483648" paraPrIDRef="%s" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="42">%s</hp:run></hp:p>' % (pp, runs_of(line)))
    o = re.sub(r'number="\d+"', 'number="%d"' % ENO[0], en_open, count=1)
    o = re.sub(r'instId="\d+"', 'instId="%d"' % (1960000000 + ENO[0]), o, count=1)
    return o + "".join(ps) + "</hp:subList></hp:endNote>"


total, MAP = 0, []
for j, u in enumerate(SEL):
    probs = load(u)[:16]                                      # 단원당 16문항까지
    MAP.extend((u, ENO[0] + i + 1, pr["src"]) for i, pr in enumerate(probs))
    f = re.sub(r'<hp:masterPage idRef="masterpage\d+"/>\s*<hp:masterPage idRef="masterpage\d+"/>',
               '<hp:masterPage idRef="masterpage%d"/><hp:masterPage idRef="masterpage%d"/>' % (2 * j, 2 * j + 1), first_open, count=1)
    body = [head_xml]
    for i, pr in enumerate(probs):
        assert all(a.strip() and "참조" not in a for a in pr["ans"]), (u, pr["src"])      # 정답 줄에 '풀이 참조' 금지
        assert len(pr["ans"]) == max(1, len(pr.get("steps") or [])), (u, pr["src"])
        run = '<hp:run charPrIDRef="26"><hp:ctrl>%s</hp:ctrl></hp:run><hp:run charPrIDRef="25">%s</hp:run></hp:p>' % (endnote(pr["ans"], pr["sol"]), runs_of(pr["q"].rstrip()))
        if i == 0:
            body.append(f + run)
        else:
            body.append('<hp:p id="%s" paraPrIDRef="35" styleIDRef="0" pageBreak="0" columnBreak="1" merged="0">' % nid() + run)
        if pr.get("fig"):
            body.append(fig_para(pr["fig"]))
        for k, st in enumerate(pr.get("steps") or [], 1):
            if k > 1:
                body.append('<hp:p id="%s" paraPrIDRef="34" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="25"/></hp:p>' % nid())
            body.append('<hp:p id="%s" paraPrIDRef="34" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="25">%s</hp:run></hp:p>'
                        % (nid(), runs_of("(%d) %s" % (k, st))))
        total += 1
    files["Contents/section%d.xml" % j] = ("".join(body) + "</hs:sec>").encode("utf-8")

# content.hpf: 구역·바탕쪽 목록 다시, 안 쓰는 그림 빼고, 새 그림 넣기
hpf = files["Contents/content.hpf"].decode("utf-8")
hpf = re.sub(r'<opf:item id="(?:section|masterpage)\d+" [^>]*/>', "", hpf)
hpf = re.sub(r'<opf:itemref idref="section\d+" [^>]*/>', "", hpf)
items = "".join('<opf:item id="masterpage%d" href="Contents/masterpage%d.xml" media-type="application/xml"/>' % (2 * j + k, 2 * j + k) for j in range(NU) for k in (0, 1))
items += "".join('<opf:item id="section%d" href="Contents/section%d.xml" media-type="application/xml"/>' % (j, j) for j in range(NU))
used = "".join(files[n].decode("utf-8") for n in files if re.match(r"Contents/(section|masterpage)\d+\.xml$|Contents/header\.xml$", n))
for iid, href in re.findall(r'<opf:item id="([^"]+)" href="(BinData/[^"]+)"[^>]*/>', hpf):
    if 'binaryItemIDRef="%s"' % iid not in used:
        hpf = re.sub(r'<opf:item id="%s" [^>]*/>' % re.escape(iid), "", hpf)
        files.pop(href, None)
        NAMES = [n for n in NAMES if n != href]
items += "".join('<opf:item id="%s" href="%s" media-type="%s" isEmbeded="1"/>' % (iid, path, mt) for path, data, iid, mt in NEWBIN)
hpf = hpf.replace("</opf:manifest>", items + "</opf:manifest>", 1)
hpf = hpf.replace("</opf:spine>", "".join('<opf:itemref idref="section%d" linear="yes"/>' % j for j in range(NU)) + "</opf:spine>", 1)
files["Contents/content.hpf"] = hpf.encode("utf-8")
for path, data, iid, mt in NEWBIN:
    files[path] = data
    NAMES.append(path)
for n in newmp:
    if n not in NAMES:
        NAMES.append(n)
head = files["Contents/header.xml"].decode("utf-8")
files["Contents/header.xml"] = re.sub(r'secCnt="\d+"', 'secCnt="%d"' % NU, head, count=1).encode("utf-8")
files["Preview/PrvText.txt"] = "CLIMATH(m) 공통수학2 워크북".encode("utf-8")
NAMES = [n for n in NAMES if n in files]

with zipfile.ZipFile(OUT, "w") as w:
    for n in NAMES:
        info = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(info, files[n])
print("단원", SEL, "문항", total, "->", OUT)
for w_ in WARN:
    print("  [괄호 확인]", w_)
for n in files:                                               # 단 너비(약 30700)를 넘는 수식 알림
    if n.startswith("Contents/section"):
        for w_, sc in re.findall(r'<hp:equation [^>]*><hp:sz width="(\d+)".*?<hp:script>(.*?)</hp:script>', files[n].decode("utf-8"), re.S):
            if int(w_) > 29500:
                print("  [너비 %s]" % w_, html.unescape(sc)[:90])
with open(os.path.splitext(OUT)[0] + "_대응표.tsv", "w", encoding="utf-8") as f:
    f.write("단원\t워크북 번호\t본책 번호\n" + "".join("%d\t%d\t%d\n" % m for m in MAP))
