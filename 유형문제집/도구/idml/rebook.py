# -*- coding: utf-8 -*-
"""완성된 책 IDML(차례·보라 단원 표지·마스터 쪽 번호·도련 3mm)을 틀로 다른 책 IDML 만들기 (2026-12-13).

python rebook.py <틀.idml> <PDF 폴더> <출력.idml> <링크 폴더(file:… 끝 /)> <단원명1> <단원명2> … --quick=<빠른정답 링크 이름>

- 틀: CLIMATH(c) 공통수학2 완성본 `인디자인/CLIMATH(c)_공통수학2_차례_쪽번호_빠른정답.idml`
  (climath2_build c2c → append_quickans → master_pagenum → set_bleed 3mm). 1쪽 펼침면(차례)·마스터·스타일·환경설정(도련)은 그대로,
  나머지 펼침면은 틀의 쪽·PDF 틀·표지 글상자를 복사해 새로 짬.
- <PDF 폴더>: 'N. 단원명.pdf'(링크 이름과 같음) + 빠른 정답 PDF(--quick 이름).
- 쪽 배치(climath2_build·append_quickans와 같음): 1쪽 차례, 단원마다 짝수 쪽 보라 표지('N 단원명') + 홀수 쪽부터 단원 PDF(짝수 쪽수면 뒤 빈 쪽),
  짝수 쪽 '빠른 정답' 표지 + 홀수 쪽부터 빠른 정답 PDF, 총 쪽수가 짝수면 끝에 빈 쪽.
  단원 PDF·빈 쪽은 A-마스터(쪽 번호), 차례·표지는 [없음].
- 차례: 'N. 단원명<탭>표지 쪽' + '빠른 정답<탭>표지 쪽'.
- --body=<워크북 PDF 이름>(2026-12-13 대수(m) 워크북, 사용자 '대수(m) 워크북 인디자인은 만들어'): 단원 PDF 대신 워크북 한 권 PDF를 2쪽부터(단원 표지 없음),
  차례 쪽 = 쪽 머리 'N. 단원명'이 바뀌는 쪽. 워크북 PDF에 쪽 번호가 인쇄돼 있지 않아 본책처럼 A-마스터 쪽 번호.
  --bodystart=3: 워크북 PDF 1쪽이 홀수(오른쪽) 쪽 모양일 때 2쪽을 빈 쪽으로 두고 3쪽부터(기본 2).
- (2026-12-13 수능특작 대수, 사용자 '수능특작 대수도 만들기', 'PDF에 인쇄된 번호를 그대로')
  --prefix=<앞말>: 단원 링크 이름 '<앞말>N. 단원명.pdf'.
  --nopn: 모든 쪽 [없음] 마스터(PDF에 쪽 번호가 인쇄돼 있음 → 마스터 쪽 번호를 넣지 않음).
  --cover-rgb=R,G,B: 단원·빠른 정답·풀이 표지 색(틀의 보라 대신).
  --sol=<파일1>|<파일2>|…, --sollabel=<표지 글>: 빠른 정답 뒤 짝수 쪽에 표지(빠른 정답 표지와 같은 꼴, 글만 바꿈) + 다음 홀수 쪽부터 풀이 PDF들을 빈 쪽 없이 이어서. 차례 끝에 '<표지 글><탭>표지 쪽'.
"""
import sys, os, re, zipfile, subprocess
from urllib.parse import quote

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
tpl, pdfdir, out, link_dir = args[:4]
UNITS = args[4:]
QUICK = opts["quick"]
BODY = opts.get("body")
BSTART = int(opts.get("bodystart", "2"))                     # --bodystart=3: 워크북 PDF를 3쪽(홀수)부터(2026-12-13 대수(m) 223문항 PDF는 1쪽이 홀수 쪽 모양)
PREFIX = opts.get("prefix", "")
NOPN = "nopn" in [a[2:] for a in sys.argv[1:] if a.startswith("--")]
SOL = [x for x in opts.get("sol", "").split("|") if x]
SOLLABEL = opts.get("sollabel", "정답과 풀이")
FILES = ([BODY] if BODY else ["%s%d. %s.pdf" % (PREFIX, i + 1, u) for i, u in enumerate(UNITS)]) + [QUICK] + SOL
NQ = len(FILES) - 1 - len(SOL)                                # 빠른 정답 PDF 번호

z = zipfile.ZipFile(tpl)
files = {n: z.read(n) for n in z.namelist()}
order = z.namelist()
T = lambda n: files[n].decode("utf-8")
dm = T("designmap.xml")
spreads = re.findall(r'<idPkg:Spread src="([^"]+)"', dm)
used = set(re.findall(r'Self="([^"]+)"', "".join(v.decode("utf-8", "ignore") for k, v in files.items() if k.endswith(".xml"))))
cnt = [0x9a000]


def nid():
    while True:
        cnt[0] += 1
        s = "u%x" % cnt[0]
        if s not in used:
            used.add(s)
            return s


def npages(p):
    return int(re.search(r"Pages:\s+(\d+)", subprocess.check_output(["pdfinfo", p]).decode()).group(1))


SRC = [os.path.join(pdfdir, f) for f in FILES]
counts = [npages(p) for p in SRC]
sizes = [os.path.getsize(p) for p in SRC]
for p in SRC:
    w, h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", subprocess.check_output(["pdfinfo", p]).decode()).groups())
    assert abs(w - 595.2) < 0.6 and abs(h - 842) < 0.6, (p, w, h)          # A4만(틀의 PDF 틀 크기)

# ---- 틀 조각
s1, s2 = T(spreads[1]), T(spreads[2])                     # 2쪽 표지 + 3쪽 PDF / 4·5쪽 PDF
pages1 = re.findall(r"<Page .*?</Page>", s1, re.S)
pages2 = re.findall(r"<Page .*?</Page>", s2, re.S)
PAGE = {("L", "n"): pages1[0], ("L", "A"): pages2[0], ("R", "A"): pages2[1]}
PAGE[("R", "n")] = re.sub(r'AppliedMaster="[^"]+"', 'AppliedMaster="n"', pages2[1], count=1)
assert 'AppliedMaster="n"' in PAGE[("L", "n")] and all('AppliedMaster="n"' not in PAGE[k] for k in (("L", "A"), ("R", "A")))
rects2 = re.findall(r"<Rectangle .*?</Rectangle>", s2, re.S)
RECT = {"L": rects2[0], "R": rects2[1]}
head = s2[:s2.index("<Page ")]
cover_frames = re.findall(r"<TextFrame .*?</TextFrame>", s1, re.S)               # 보라 글상자 + 단원명 글상자
qsp = [s for s in spreads if re.search(r"ParentStory=", T(s)) and any(
    "<Content>빠른 정답</Content>" in T("Stories/Story_%s.xml" % st) for st in re.findall(r'ParentStory="([^"]+)"', T(s)))]
assert len(qsp) == 1, qsp
qcover_frames = re.findall(r"<TextFrame .*?</TextFrame>", T(qsp[0]), re.S)
assert len(cover_frames) == 2 and len(qcover_frames) == 2
if "cover-rgb" in opts:                                    # 표지 채움 색(단원·빠른 정답·풀이 표지 글상자가 쓰는 색 견본)을 바꿈
    rgb = " ".join(opts["cover-rgb"].split(","))
    g = T("Resources/Graphic.xml")
    for cid in set(re.findall(r'FillColor="Color/([^"]+)"', cover_frames[0] + qcover_frames[0])):
        g, k = re.subn(r'(<Color Self="Color/%s" [^>]*?ColorValue=")[^"]*"' % re.escape(cid), lambda m: m.group(1) + rgb + '"', g)
        assert k == 1 and 'Space="RGB"' in re.search(r'<Color Self="Color/%s" [^>]*>' % re.escape(cid), g).group(0), cid
        print("표지 색", cid, "->", rgb)
    files["Resources/Graphic.xml"] = g.encode("utf-8")

# 1쪽(차례)·마스터 글상자 말고는 지움
keep_stories = set(re.findall(r'ParentStory="([^"]+)"', T(spreads[0])))
for n in files:
    if n.startswith("MasterSpreads/"):
        keep_stories |= set(re.findall(r'ParentStory="([^"]+)"', T(n)))
old_stories = re.findall(r'<idPkg:Story src="Stories/Story_([^"]+)\.xml" />', dm)
story_xml = {s: T("Stories/Story_%s.xml" % s) for s in old_stories}
for s in old_stories:
    if s not in keep_stories:
        del files["Stories/Story_%s.xml" % s]
for s in spreads[1:]:
    del files[s]
toc_story = [s for s in keep_stories if s in story_xml and "\t" in "".join(re.findall(r"<Content>(.*?)</Content>", story_xml[s], re.S))]
assert len(toc_story) == 1, toc_story

new_stories = []


def frame_clone(fr, text):
    st_old = re.search(r'ParentStory="([^"]+)"', fr).group(1)
    sid, fid = nid(), nid()
    x = re.sub(r'^<TextFrame Self="[^"]+" ParentStory="[^"]+"', '<TextFrame Self="%s" ParentStory="%s"' % (fid, sid), fr)
    assert len(re.findall(r'Self="', x)) == 1, "글상자 안에 다른 Self가 있음"
    sx = story_xml[st_old].replace('<Story Self="%s"' % st_old, '<Story Self="%s"' % sid, 1)
    if text is not None:
        assert sx.count("<Content>") == 1
        sx = re.sub(r"<Content>.*?</Content>", "<Content>%s</Content>" % text, sx, count=1, flags=re.S)
    files["Stories/Story_%s.xml" % sid] = sx.encode("utf-8")
    new_stories.append(sid)
    return x


def page_xml(side, master, num):
    x = PAGE[(side, master)]
    x = re.sub(r'<Page Self="[^"]+"', '<Page Self="%s"' % nid(), x, count=1)
    x = re.sub(r' Name="\d+"', ' Name="%d"' % num, x, count=1)
    return re.sub(r'(<ListItem type="long">)\d+(</ListItem>)', lambda m: m.group(1) + str(num) + m.group(2), x)


def rect_xml(side, f, k):
    x = RECT[side]
    for tag in ("Rectangle", "PDF", "Link"):
        x = re.sub(r'<%s Self="[^"]+"' % tag, '<%s Self="%s"' % (tag, nid()), x, count=1)
    assert len(re.findall(r'Self="', x)) == 3
    x = re.sub(r'PageNumber="\d+"', 'PageNumber="%d"' % k, x, count=1)
    x = re.sub(r'LinkResourceURI="[^"]+"', 'LinkResourceURI="%s"' % (link_dir + quote(FILES[f])), x, count=1)
    return re.sub(r'LinkResourceSize="[^"]+"', 'LinkResourceSize="0~%x"' % sizes[f], x, count=1)


# ---- 쪽 배치
plan, starts, p = {1: ("toc",)}, [], 2
if BODY:                                                   # 워크북: 2쪽부터 한 권 PDF, 단원 시작 = 쪽 머리 단원 번호가 바뀌는 쪽
    import pymupdf
    hd = []
    for pg in pymupdf.open(SRC[0]):
        hd.append(int(next(re.match(r"\s*(\d+)\.\s*\S", x).group(1) for x in pg.get_text().split("\n")[:8] if re.match(r"\s*(\d+)\.\s*\S", x))))
    if BSTART == 3:                                        # 워크북 PDF 1쪽이 홀수 쪽 모양 → 2쪽 빈 쪽, 3쪽부터
        plan[2] = ("blank",); p = 3
    starts = [i + p for i, h in enumerate(hd) if i == 0 or h != hd[i - 1]]
    assert len(starts) == len(UNITS) and sorted(set(hd)) == list(range(1, len(UNITS) + 1)), (starts, hd)
    for k in range(counts[0]):
        plan[p] = ("pdf", 0, k + 1); p += 1
for u, n in enumerate([] if BODY else counts[:NQ]):
    if p % 2 == 1:
        plan[p] = ("blank",); p += 1
    starts.append(p)
    plan[p] = ("cover", u); p += 1
    for k in range(n):
        plan[p] = ("pdf", u, k + 1); p += 1
if p % 2 == 1:
    plan[p] = ("blank",); p += 1
QCOVER = p
plan[p] = ("qcover",); p += 1
for k in range(counts[NQ]):
    plan[p] = ("pdf", NQ, k + 1); p += 1
SCOVER = None
if SOL:
    if p % 2 == 1:
        plan[p] = ("blank",); p += 1
    SCOVER = p
    plan[p] = ("scover",); p += 1
    for f in range(NQ + 1, len(FILES)):
        for k in range(counts[f]):
            plan[p] = ("pdf", f, k + 1); p += 1
TOTAL = p - 1
if TOTAL % 2 == 0:
    TOTAL += 1
    plan[TOTAL] = ("blank",)

new_spreads = []
SPREAD_DY = float(re.search(r'<Spread [^>]*ItemTransform="1 0 0 1 0 ([\d.]+)"', s1).group(1))
for i, left in enumerate(range(2, TOTAL + 1, 2)):
    sid = nid()
    pg, items = [], []
    for side, num in (("L", left), ("R", left + 1)):
        kind = plan[num]
        pg.append(page_xml(side, "n" if kind[0] in ("cover", "qcover", "scover") or NOPN else "A", num))
        if kind[0] == "cover":
            assert side == "L"
            items += [frame_clone(cover_frames[0], None), frame_clone(cover_frames[1], "%d %s" % (kind[1] + 1, UNITS[kind[1]]))]
        elif kind[0] == "qcover":
            assert side == "L"
            items += [frame_clone(qcover_frames[0], None), frame_clone(qcover_frames[1], None)]
        elif kind[0] == "scover":
            assert side == "L"
            items += [frame_clone(qcover_frames[0], None), frame_clone(qcover_frames[1], SOLLABEL)]
        elif kind[0] == "pdf":
            items.append(rect_xml(side, kind[1], kind[2]))
    h = re.sub(r'<Spread Self="[^"]+"', '<Spread Self="%s"' % sid, head, count=1)
    h = re.sub(r'(<Spread [^>]*ItemTransform="1 0 0 1 0 )[\d.]+"', lambda m: m.group(1) + repr(SPREAD_DY * (i + 1)) + '"', h, count=1)
    files["Spreads/Spread_%s.xml" % sid] = (h + "".join(pg) + "".join(items) + "</Spread>\n</idPkg:Spread>\n").encode("utf-8")
    new_spreads.append("Spreads/Spread_%s.xml" % sid)

# ---- 차례
ts = toc_story[0]
lines = "<Br />".join("<Content>%d. %s\t%d</Content>" % (i + 1, u, starts[i]) for i, u in enumerate(UNITS))
lines += "<Br /><Content>빠른 정답\t%d</Content>" % QCOVER
if SOL:
    lines += "<Br /><Content>%s\t%d</Content>" % (SOLLABEL, SCOVER)
tx = story_xml[ts]
a, b = tx.index("<Content>"), tx.rindex("</Content>") + len("</Content>")
tx = tx[:a] + lines + tx[b:]
assert all(x in lines for x in ("\t",)) and tx.count("<CharacterStyleRange") == story_xml[ts].count("<CharacterStyleRange")
files["Stories/Story_%s.xml" % ts] = tx.encode("utf-8")

# ---- designmap
dm = re.sub(r'(<idPkg:Spread src="[^"]+" />\s*)+',
            lambda m: "".join('<idPkg:Spread src="%s" />\n\t' % x for x in [spreads[0]] + new_spreads), dm, count=1)
dm = re.sub(r'(<Document [^>]*?) Name="[^"]*"', lambda m: m.group(1) + ' Name="%s"' % (os.path.splitext(os.path.basename(out))[0] + ".indd"), dm, count=1)
dm = re.sub(r'(<Section Self="[^"]+" )Length="\d+" AlternateLayoutLength="\d+"', r'\1Length="%d" AlternateLayoutLength="%d"' % (TOTAL, TOTAL), dm, count=1)
kept = [s for s in old_stories if s in keep_stories]
sl = [s for s in re.search(r'StoryList="([^"]*)"', dm).group(1).split() if s not in old_stories or s in keep_stories] + new_stories
dm = re.sub(r'StoryList="[^"]*"', 'StoryList="%s"' % " ".join(sl), dm, count=1)
dm = re.sub(r'\s*<idPkg:Story src="Stories/Story_[^"]+\.xml" />', "", dm)
b = dm.index('<idPkg:BackingStory src="XML/BackingStory.xml" />') + len('<idPkg:BackingStory src="XML/BackingStory.xml" />')
dm = dm[:b] + "".join('\n\t<idPkg:Story src="Stories/Story_%s.xml" />' % x for x in kept + new_stories) + dm[b:]
files["designmap.xml"] = dm.encode("utf-8")

names = [n for n in order if n in files and not n.startswith("Spreads/")]
i = max(k for k, n in enumerate(names) if n.startswith("MasterSpreads/")) + 1
names = names[:i] + [spreads[0]] + new_spreads + names[i:]
names += [n for n in files if n not in names]
with zipfile.ZipFile(out, "w") as w:
    for n in names:
        info = zipfile.ZipInfo(n, date_time=(2026, 12, 13, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(info, files[n])
print("총 쪽수", TOTAL, "펼침면", 1 + len(new_spreads), "단원 쪽수", counts[:NQ], "빠른 정답", counts[NQ], "풀이", counts[NQ + 1:])
print("차례:", [("%d. %s" % (i + 1, u), starts[i]) for i, u in enumerate(UNITS)] + [("빠른 정답", QCOVER)] + ([(SOLLABEL, SCOVER)] if SOL else []))
print("빈 쪽", [k for k, v in plan.items() if v[0] == "blank"], "->", out)
