# -*- coding: utf-8 -*-
"""쪽 번호를 마스터 페이지로 (2026-12-06).
python master_pagenum.py <입력.idml> <출력.idml>
- 사용자: '공통수학2(C) 인디자인 파일을 다시 만들거야. 워크북 쪽번호 위치와 크기를 기억해. 마스터 페이지 적용하기.'
- 쪽마다 놓았던 쪽 번호 글상자(자동 쪽 번호만 든 글상자)를 모두 지우고, 마스터 'A-마스터'의 왼쪽·오른쪽 쪽에
  자동 쪽 번호 글상자 하나씩을 둔다. 단원 PDF·빈 쪽은 A-마스터(쪽 번호 보임), 1쪽 차례·단원 표지·빠른 정답 표지는 [없음] 마스터.
- 모양은 CLIMATH(c) 공통수학2 워크북(한글 바탕쪽)의 쪽 번호와 같게: HY울릉도B, 검정, 가운데 정렬.
  크기: 한글 글자 모양은 12pt지만 워크북 PDF에 실제로 찍힌 글자 크기는 9.78pt(숫자 너비 0.662em = 6.47pt, 두 자리 간격도 6.48pt로
  자간 없음) → 인디자인에서 같은 크기로 보이게 9.78pt, 자간 0.
  자리(워크북 PDF에서 잼, A4 PDF를 쪽 위에 맞춰 놓으므로 PDF 좌표 = 쪽 좌표):
    짝수(왼쪽) 쪽 글자 가운데 = 쪽 왼쪽에서 287.34pt(쪽 가운데 −10.30), 기준선 = 쪽 위에서 788.04pt(재단선 아래에서 19.83pt 위)
    홀수(오른쪽) 쪽 글자 가운데 = 쪽 왼쪽에서 306.54pt(쪽 가운데 +8.90), 기준선 = 쪽 위에서 788.76pt
  글상자는 첫 기준선 '고정 높이' 9pt로 기준선 자리를 정확히 맞춤.
- 마스터 항목은 쪽 항목 뒤에 그려지므로 맨 위에 레이어 '쪽 번호'를 새로 만들어 단원 PDF에 가려지지 않게 함.
"""
import sys, re, zipfile

src, out = sys.argv[1:3]
z = zipfile.ZipFile(src)
order = z.namelist()
files = {n: z.read(n) for n in order}
T = lambda n: files[n].decode("utf-8")
dm = T("designmap.xml")
used = set(re.findall(r'Self="([^"]+)"', "".join(v.decode("utf-8", "ignore") for k, v in files.items() if k.endswith(".xml"))))
cnt = [0x7c000]


def nid():
    while True:
        cnt[0] += 1
        s = "u%x" % cnt[0]
        if s not in used:
            used.add(s)
            return s


story = lambda sid: T("Stories/Story_%s.xml" % sid)
txt = lambda sid: "".join(re.findall(r"<Content>([^<]*)</Content>", story(sid)))


def is_pn(sid):
    st = story(sid)
    return "<?ACE 18?>" in st and not re.sub(r"\s", "", txt(sid).replace("<?ACE 18?>", ""))


PW = 595.2755905509999
PT = 807.8740157480315
POS = {"L": (287.335, 788.04), "R": (306.535, 788.76)}   # (글자 가운데 x, 기준선 y) — 쪽 왼쪽·위에서
SIZE, TRACK, FONT, BASE = 9.78, 0, "HY울릉도B", 9.0
FW, FH = 60.0, 14.0

# ---- 1) 쪽마다 있던 쪽 번호 글상자 지우기, 표지·차례 쪽은 [없음] 마스터
gone = []
master = re.search(r'<idPkg:MasterSpread src="([^"]+)"', dm).group(1)
ms = T(master)
MID = re.search(r'<MasterSpread Self="([^"]+)"', ms).group(1)
n_none = n_master = 0
for f in re.findall(r'<idPkg:Spread src="([^"]+)"', dm):
    s = T(f)

    def drop(m):
        if is_pn(m.group(1)):
            gone.append(m.group(1))
            return ""
        return m.group(0)
    s = re.sub(r'\s*<TextFrame Self="[^"]+" ParentStory="([^"]+)".*?</TextFrame>', drop, s, flags=re.S)
    pages = list(re.finditer(r"<Page .*?</Page>", s, re.S))
    body = re.sub(r"<Page .*?</Page>", "", s, flags=re.S)
    # 쪽마다 내용: PDF 틀(x 가운데로 왼쪽/오른쪽), 채운 글상자(표지), 차례
    kinds = {}
    for r in re.finditer(r"<Rectangle Self=.*?</Rectangle>", body, re.S):
        if "<PDF " in r.group(0):
            tx = float(re.search(r'ItemTransform="1 0 0 1 (\S+)', r.group(0)).group(1))
            kinds["L" if tx < 0 else "R"] = "pdf"
    for m in re.finditer(r'<TextFrame Self="[^"]+" ParentStory="([^"]+)"[^>]*ItemTransform="([^"]+)"', body):
        tx = float(m.group(2).split()[4])
        side = "L" if tx < 0 else "R"
        if side not in kinds:
            kinds[side] = "frame"                     # 표지·차례 글상자
    out_s = s
    for k, pm in enumerate(pages):
        p = pm.group(0)
        tx = float(re.search(r'ItemTransform="1 0 0 1 (\S+)', p).group(1))
        side = "L" if tx < 0 else "R"
        want = "n" if kinds.get(side) == "frame" else MID
        p2 = re.sub(r'AppliedMaster="[^"]*"', 'AppliedMaster="%s"' % want, p, count=1)
        if want == "n":
            n_none += 1
        else:
            n_master += 1
        out_s = out_s.replace(p, p2, 1)
    files[f] = out_s.encode("utf-8")
for sid in gone:
    files.pop("Stories/Story_%s.xml" % sid, None)
dm = re.sub(r'\s*<idPkg:Story src="Stories/Story_(%s)\.xml" />' % "|".join(map(re.escape, gone)), "", dm) if gone else dm
sl = [x for x in re.search(r'StoryList="([^"]*)"', dm).group(1).split() if x not in set(gone)]

# ---- 2) 마스터 왼쪽·오른쪽 쪽에 자동 쪽 번호 글상자
# 마스터 항목은 쪽 항목(단원 PDF) 뒤에 그려지므로, 맨 위 레이어 '쪽 번호'를 새로 만들어 거기에 둠(PDF에 가려지지 않게).
# designmap의 Layer는 위에서 아래 순서 → 기존 레이어 앞에 넣음.
layer = nid()
lm = re.search(r'\n?\t?<Layer Self=', dm)
dm = (dm[:lm.start()] + '\n\t<Layer Self="%s" Name="쪽 번호" Visible="true" Locked="false" IgnoreWrap="false" ShowGuides="true" '
      'LockGuides="false" UI="true" Expendable="true" Printable="true">\n\t\t<Properties>\n\t\t\t<LayerColor type="enumeration">Red</LayerColor>'
      '\n\t\t</Properties>\n\t</Layer>' % layer + dm[lm.start():])
mpages = re.findall(r"<Page .*?</Page>", ms, re.S)
items = ""
new_st = []
for mp in mpages:
    tr = list(map(float, re.search(r'ItemTransform="([^"]+)"', mp).group(1).split()))
    gb = list(map(float, re.search(r'GeometricBounds="([^"]+)"', mp).group(1).split()))
    px, py = tr[4] + gb[1], tr[5] + gb[0]                  # 쪽 왼쪽 위(펼침면 좌표)
    side = "L" if px < -1 else "R"
    cx, by = POS[side]
    x, top = px + cx, py + by - BASE
    sid, fid = nid(), nid()
    new_st.append(sid)
    files["Stories/Story_%s.xml" % sid] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<idPkg:Story xmlns:idPkg="http://ns.adobe.com/AdobeInDesign/idml/1.0/packaging" DOMVersion="21.5">\n'
        '\t<Story Self="%s" AppliedTOCStyle="n" UserText="true" IsEndnoteStory="false" TrackChanges="false" StoryTitle="$ID/" AppliedNamedGrid="n">\n'
        '\t\t<StoryPreference OpticalMarginAlignment="false" OpticalMarginSize="12" FrameType="TextFrameType" StoryOrientation="Horizontal" StoryDirection="LeftToRightDirection" />\n'
        '\t\t<InCopyExportOption IncludeGraphicProxies="true" IncludeAllResources="false" />\n'
        '\t\t<ParagraphStyleRange AppliedParagraphStyle="ParagraphStyle/$ID/NormalParagraphStyle" Justification="CenterAlign">\n'
        '\t\t\t<CharacterStyleRange AppliedCharacterStyle="CharacterStyle/$ID/[No character style]" FontStyle="Regular" PointSize="%g" Tracking="%d" FillColor="Color/Black">\n'
        '\t\t\t\t<Properties>\n\t\t\t\t\t<AppliedFont type="string">%s</AppliedFont>\n\t\t\t\t</Properties>\n'
        '\t\t\t\t<Content><?ACE 18?></Content>\n'
        '\t\t\t</CharacterStyleRange>\n\t\t</ParagraphStyleRange>\n\t</Story>\n</idPkg:Story>\n' % (sid, SIZE, TRACK, FONT)).encode("utf-8")
    hw, hh = FW / 2, FH / 2
    pts = "".join('<PathPointType Anchor="%r %r" LeftDirection="%r %r" RightDirection="%r %r" />' % (a, b, a, b, a, b)
                  for a, b in ((-hw, -hh), (-hw, hh), (hw, hh), (hw, -hh)))
    items += ('\n\t\t<TextFrame Self="%s" ParentStory="%s" PreviousTextFrame="n" NextTextFrame="n" ContentType="TextType" ItemLayer="%s" Locked="false" '
              'AppliedObjectStyle="ObjectStyle/$ID/[Normal Text Frame]" Visible="true" Name="쪽 번호" ItemTransform="1 0 0 1 %r %r">'
              '<Properties><PathGeometry><GeometryPathType PathOpen="false"><PathPointArray>%s</PathPointArray></GeometryPathType></PathGeometry></Properties>'
              '<TextFramePreference TextColumnCount="1" TextColumnFixedWidth="%g" FirstBaselineOffset="FixedHeight" MinimumFirstBaselineOffset="%g" '
              'VerticalJustification="TopAlign"><Properties><InsetSpacing type="list">'
              '<ListItem type="unit">0</ListItem><ListItem type="unit">0</ListItem><ListItem type="unit">0</ListItem><ListItem type="unit">0</ListItem>'
              '</InsetSpacing></Properties></TextFramePreference></TextFrame>' % (fid, sid, layer, x, top + hh, pts, FW, BASE))
ms = ms.replace("</MasterSpread>", items + "\n\t</MasterSpread>", 1)
files[master] = ms.encode("utf-8")
sl += new_st
dm = re.sub(r'StoryList="[^"]*"', 'StoryList="%s"' % " ".join(sl), dm, count=1)
b = dm.index('<idPkg:BackingStory src="XML/BackingStory.xml" />') + len('<idPkg:BackingStory src="XML/BackingStory.xml" />')
dm = dm[:b] + "".join('\n\t<idPkg:Story src="Stories/Story_%s.xml" />' % x for x in new_st) + dm[b:]
files["designmap.xml"] = dm.encode("utf-8")

# ---- 3) 글꼴 목록에 HY울릉도B
fx = T("Resources/Fonts.xml")
if 'Name="%s"' % FONT not in fx:
    did = "di" + nid()
    fam = ('<FontFamily Self="%s" Name="%s">\n\t\t<Font Self="%sFontn%s Regular" FontFamily="%s" Name="%s Regular" PostScriptName="HYwulB" '
           'Status="Installed" FontStyleName="Regular" FontType="OpenTypeTT" WritingScript="3" FullName="HYwulB" FullNameNative="%s" '
           'FontStyleNameNative="Regular" PlatformName="$ID/" Version="Version 3.50" TypekitID="$ID/" />\n\t</FontFamily>') % (
        did, FONT, did, FONT, FONT, FONT, FONT)
    i = fx.rindex("</FontFamily>") + len("</FontFamily>")
    fx = fx[:i] + "\n\t" + fam + fx[i:]
    files["Resources/Fonts.xml"] = fx.encode("utf-8")

names = [n for n in order if n in files] + [n for n in files if n not in order]
with zipfile.ZipFile(out, "w") as w:
    for n in names:
        info = zipfile.ZipInfo(n, date_time=(2026, 12, 6, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(info, files[n])
print("쪽 번호 글상자 지움", len(gone), "/ A-마스터 쪽", n_master, "/ [없음] 쪽", n_none, "->", out)
