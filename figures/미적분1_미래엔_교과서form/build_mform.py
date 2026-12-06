"""교과서 편집 form(미래엔 기하 form)에 새 문제를 옮기고 정답·풀이를 미주로 넣는다. 단원 제목(title) 지원.
사용: EQRULES=.. KATEX_DIR=.. CHROME=.. FIGDIR=그림폴더 CONTENT=모듈1,모듈2 python3 build_ybm.py 폼.hwpx 출력.hwpx
모듈의 P: [{'src','items','ans','sol'}], items 종류:
  ('p', 첫 문단) ('c', 이어지는 문단) ('center', 가운데 줄) ('eq', 수식만) ('box', [줄]) ('fig', 그림이름) ('ch', [선택지 5개])
"""
import copy, os, re, sys, json, zipfile, importlib, math, warnings
warnings.filterwarnings('ignore')
from lxml import etree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.environ['EQRULES'])
from eqstyle import sizes as eq_sizes
from PIL import Image

ALL = []
for m in os.environ['CONTENT'].split(','):
    mod = importlib.import_module(m)
    for pr in mod.P:
        if pr not in ALL: ALL.append(pr)
PROBS = [p for p in ALL if 'title' not in p]
FIG = os.environ.get('FIGDIR', '.')
WID = json.load(open(os.path.join(FIG, 'widths.json')))
SRC, OUT = sys.argv[1], sys.argv[2]
TITLE = os.environ.get('TITLE', '미적분Ⅰ')
RANGE = os.environ.get('RANGE', '도함수의 활용 ~ 정적분의 활용')
ORIGIN = os.environ.get('ORIGIN', '미래엔')
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
HC = '{http://www.hancom.co.kr/hwpml/2011/core}'
HH = '{http://www.hancom.co.kr/hwpml/2011/head}'
COLW = 29620
COLH = 84800          # 단 아래 끝(줄 위치 기준)
BLANK = 1600          # 빈 줄 높이

z = zipfile.ZipFile(SRC)
files = {i.filename: z.read(i.filename) for i in z.infolist()}
infos = z.infolist()
sec = etree.fromstring(files['Contents/section0.xml'])
head = etree.fromstring(files['Contents/header.xml'])
ps = sec.findall(HP + 'p')

# ---- 틀 ----
T_P0 = ps[0]
T_PROB = next(p for p in ps if p.find('.//' + HP + 'endNote') is not None)
T_NOTE = T_PROB.find('.//' + HP + 'endNote')
T_BEQ = next(T_PROB.find(HP + 'run[@charPrIDRef="47"]').iter(HP + 'equation'))
T_NEQ = next(T_NOTE.iter(HP + 'equation'))
T_PICP = next(p for p in ps[1:] if p.find('.//' + HP + 'pic') is not None)
T_NANS = T_NOTE.find(HP + 'subList').findall(HP + 'p')[0]

def strip_ls(e):
    for x in list(e.iter(HP + 'linesegarray')): x.getparent().remove(x)
    return e

def eqnorm(sc):
    sc = re.sub(r"(=|<|>|\bleq\b|\bgeq\b)\s*-\s*", r"\1 it-", sc)
    sc = sc.replace("it-{", "it- {")
    return re.sub(r"\s+", " ", sc).strip()

# ---- 수식 크기 ----
allscripts = set()
def collect(line):
    for p in re.findall(r"\$([^$]*)\$", line): allscripts.add(eqnorm(p))
for pr in PROBS:
    for k, v in pr['items']:
        if k in ('p', 'c', 'center'): collect(v)
        elif k == 'eq': allscripts.add(eqnorm(v))
        elif k in ('box', 'ch'): [collect(x) for x in v]
    [collect(x) for x in pr['sol']]; collect(pr['ans'])
SZ = eq_sizes(sorted(allscripts))

ids = [int(e.get('id')) for e in sec.iter() if (e.get('id') or '').isdigit() and len(e.get('id')) < 11]
nid = [max(ids) + 1]
def new_id():
    nid[0] += 1; return str(nid[0])

def make_eq(tmpl, sc, base):
    eq = copy.deepcopy(tmpl); eq.set('id', new_id())
    eq.find(HP + 'script').text = sc
    W, H, BL = SZ[sc]
    eq.set('baseUnit', str(base)); eq.set('baseLine', str(BL))
    s = eq.find(HP + 'sz'); s.set('width', str(round(W * base / 1000))); s.set('height', str(round(H * base / 1000)))
    return eq

def fill_run(run, line, eqt=None, base=1000):
    eqt = T_BEQ if eqt is None else eqt
    for i, part in enumerate(re.split(r'\$([^$]*)\$', line)):
        if i % 2: run.append(make_eq(eqt, eqnorm(part), base))
        elif part:
            t = etree.SubElement(run, HP + 't'); t.text = part
    if len(run) == 0 or run[-1].tag != HP + 't':
        etree.SubElement(run, HP + 't')

def new_p(pp, st='22', cb='0'):
    return etree.Element(HP + 'p', {'id': '2147483648', 'paraPrIDRef': pp, 'styleIDRef': st, 'pageBreak': '0', 'columnBreak': cb, 'merged': '0'})

def text_p(pp, line, char='47', eqt=None, base=1000, st='22'):
    p = new_p(pp, st); r = etree.SubElement(p, HP + 'run', {'charPrIDRef': char}); fill_run(r, line, eqt, base); return p

def blank_p(cb='0'):
    p = new_p('62', '22', cb); etree.SubElement(p, HP + 'run', {'charPrIDRef': '47'}); return p

# ---- 머리(header.xml)에 문단 모양·탭·테두리 추가 ----
pps = head.find('.//' + HH + 'paraProperties')
tabs = head.find('.//' + HH + 'tabProperties')
bfs = head.find('.//' + HH + 'borderFills')
def add_tab(positions):
    t = copy.deepcopy(tabs.find(HH + 'tabPr[@id="24"]'))
    tid = str(max(int(e.get('id')) for e in tabs.findall(HH + 'tabPr')) + 1); t.set('id', tid)
    sw = t.findall(HP + 'switch')
    for s in sw[1:]: t.remove(s)
    for i, pos in enumerate(positions):
        s = sw[0] if i == 0 else copy.deepcopy(sw[0])
        s.find('.//' + HP + 'case').find(HH + 'tabItem').set('pos', str(pos))
        s.find('.//' + HP + 'default').find(HH + 'tabItem').set('pos', str(pos * 2))
        if i: t.append(s)
    tabs.append(t); tabs.set('itemCnt', str(len(tabs.findall(HH + 'tabPr')))); return tid
def add_pp(src, tab=None, heading_none=False, prev=None):
    e = copy.deepcopy(pps.find(HH + 'paraPr[@id="%s"]' % src))
    pid = str(max(int(x.get('id')) for x in pps.findall(HH + 'paraPr')) + 1); e.set('id', pid)
    if tab: e.set('tabPrIDRef', tab)
    if heading_none:
        h = e.find(HH + 'heading'); h.set('type', 'NONE'); h.set('idRef', '0')
    if prev is not None:
        for pv in e.iter(HC + 'prev'): pv.set('value', str(prev))
    pps.append(e); pps.set('itemCnt', str(len(pps.findall(HH + 'paraPr')))); return pid
PP_CONT = '27'                                          # 문제 이어지는 문단(번호 없음)
PP_CH3 = add_pp('47', add_tab([9900, 19800]))           # 선택지 3개씩
PP_CH2 = add_pp('47', add_tab([14800]))                 # 선택지 2개씩
BF = '3'                                                # form의 조건 상자 테두리

# ---- 높이 어림 ----
def eqs(line): return [eqnorm(p) for p in re.findall(r"\$([^$]*)\$", line)]
def line_width(line):
    w = 0
    for i, part in enumerate(re.split(r'\$([^$]*)\$', line)):
        if i % 2: w += SZ[eqnorm(part)][0] + 112
        else: w += sum(1000 if ord(ch) > 0x2000 else 520 for ch in part)
    return w
def tall(line): return any(SZ[s][1] > 1600 for s in eqs(line))
def lines_h(line, width=COLW, lh=1650, th=2700):
    n = max(1, math.ceil(line_width(line) * 1.05 / (width - 300)))
    return n * lh + (th - lh if tall(line) else 0)

# ---- 그림 ----
bin_new = {}
def pic_p(name):
    fn = os.path.join(FIG, name + '.png'); im = Image.open(fn)
    W = WID[name]; H = round(W * im.height / im.width)
    iid = 'image%d' % (200 + len(bin_new) + 1)
    bin_new[iid] = open(fn, 'rb').read()
    p = strip_ls(copy.deepcopy(T_PICP))
    pic = p.find('.//' + HP + 'pic'); pic.set('id', new_id()); pic.set('instid', new_id())
    pic.find('.//' + HC + 'img').set('binaryItemIDRef', iid)
    pw, ph = im.width * 75, im.height * 75
    for tag, attrs in ((HP + 'orgSz', {'width': W, 'height': H}), (HP + 'sz', {'width': W, 'height': H}),
                       (HP + 'imgDim', {'dimwidth': pw, 'dimheight': ph}), (HP + 'imgClip', {'right': pw, 'bottom': ph})):
        el = pic.find(tag)
        for a, v in attrs.items(): el.set(a, str(v))
    ri = pic.find(HP + 'rotationInfo'); ri.set('centerX', str(W // 2)); ri.set('centerY', str(H // 2))
    rect = pic.find(HP + 'imgRect')
    for k, (x, y) in zip(('pt0', 'pt1', 'pt2', 'pt3'), ((0, 0), (W, 0), (W, H), (0, H))):
        pt = rect.find(HC + k); pt.set('x', str(x)); pt.set('y', str(y))
    sc = pic.find(HP + 'shapeComment')
    if sc is not None: sc.text = '그림입니다.'
    return p, H + 900

# ---- 상자(1칸 표) ----
TBL = '''<hp:tbl xmlns:hp="http://www.hancom.co.kr/hwpml/2011/paragraph" id="{id}" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="0" rowCnt="1" colCnt="1" cellSpacing="0" borderFillIDRef="{bf}" noAdjust="0"><hp:sz width="{w}" widthRelTo="ABSOLUTE" height="{h}" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="283" right="283" top="283" bottom="283"/><hp:inMargin left="510" right="510" top="141" bottom="141"/><hp:tr><hp:tc name="" header="0" hasMargin="1" protect="0" editable="0" dirty="0" borderFillIDRef="{bf}"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0"/><hp:cellAddr colAddr="0" rowAddr="0"/><hp:cellSpan colSpan="1" rowSpan="1"/><hp:cellSz width="{w}" height="{h}"/><hp:cellMargin left="850" right="850" top="420" bottom="420"/></hp:tc></hp:tr></hp:tbl>'''
def box_p(lines):
    w = COLW - 800
    h = sum(lines_h(x, w - 1700, 1700, 2700) for x in lines) + 840
    tbl = etree.fromstring(TBL.format(id=new_id(), bf=BF, w=w, h=h))
    sub = tbl.find('.//' + HP + 'subList')
    for l in lines: sub.append(text_p('27', l))
    p = new_p('27'); r = etree.SubElement(p, HP + 'run', {'charPrIDRef': '47'}); r.append(tbl); etree.SubElement(r, HP + 't')
    return p, h + 900

# ---- 선택지 ----
MARK = '①②③④⑤'
def choice_ps(chs):
    wmax = max(line_width(c) for c in chs) + 1300
    if wmax <= 9500: per, pp = 3, PP_CH3
    elif wmax <= 14400: per, pp = 2, PP_CH2
    else: per, pp = 1, '47'
    out, h = [], 0
    for s in range(0, len(chs), per):
        p = new_p(pp); r = etree.SubElement(p, HP + 'run', {'charPrIDRef': '47'})
        for i in range(s, min(s + per, len(chs))):
            t = etree.SubElement(r, HP + 't')
            if i > s:
                tb = etree.SubElement(t, HP + 'tab', {'width': '2000', 'leader': '0', 'type': '1'}); tb.tail = MARK[i] + ' '
            else: t.text = MARK[i] + ' '
            for j, part in enumerate(re.split(r'\$([^$]*)\$', chs[i])):
                if j % 2: r.append(make_eq(T_BEQ, eqnorm(part), 1000))
                elif part:
                    tt = etree.SubElement(r, HP + 't'); tt.text = part
        etree.SubElement(r, HP + 't')
        out.append(p)
        grp = chs[s:s + per]
        h += 2600 if any(tall(c) for c in grp) else 1750
        if per == 1: h += 1750 * (math.ceil(line_width(chs[s]) * 1.05 / (COLW - 300)) - 1)
    return out, h

# ---- 미주 ----
def make_note(n, pr):
    note = copy.deepcopy(T_NOTE); note.set('number', str(n)); note.set('instId', new_id())
    sub = note.find(HP + 'subList')
    for q in sub.findall(HP + 'p'): sub.remove(q)
    a = strip_ls(copy.deepcopy(T_NANS))
    a.find('.//' + HP + 'autoNum').set('num', str(n))
    runs = a.findall(HP + 'run')
    last = runs[-1]
    for c in list(last):
        if c.tag != HP + 'ctrl': last.remove(c)
    fill_run(last, '  [정답] ' + pr['ans'], T_NEQ, 1000)
    sub.append(a)
    for l in pr['sol']:
        sub.append(text_p('27', l, '27', T_NEQ, 1000, '22'))
    return note

# ---- 머리 글자 ----
for t in T_P0.iter(HP + 't'):
    if t.text == '기하': t.text = TITLE
    elif t.text == '공간좌표 ~ 도형의 방정식': t.text = RANGE
    elif t.text == '미래엔': t.text = ORIGIN

# ---- 문제 문단 만들기 ----
def build_problem(n, pr):
    out = []  # (문단, 높이)
    for k, v in pr['items']:
        if k == 'p':
            p = new_p('31')
            r0 = etree.SubElement(p, HP + 'run', {'charPrIDRef': '48'})
            ctrl = etree.SubElement(r0, HP + 'ctrl'); ctrl.append(make_note(n, pr))
            r = etree.SubElement(p, HP + 'run', {'charPrIDRef': '47'}); fill_run(r, v)
            out.append((p, lines_h('　　' + v, COLW, 1700, 2600)))
        elif k == 'c': out.append((text_p(PP_CONT, v), lines_h(v, COLW, 1700, 2600)))
        elif k == 'center': out.append((text_p('43', v), lines_h(v, COLW, 1700, 2800)))
        elif k == 'eq': out.append((text_p('43', '$' + v + '$'), 2800 if tall('$' + v + '$') else 1700))
        elif k == 'box': out.append(box_p(v))
        elif k == 'fig': out.append(pic_p(v))
        elif k == 'ch':
            cps, h = choice_ps(v)
            for i, q in enumerate(cps): out.append((q, h if i == 0 else 0))
    return out

for p in ps[1:]: sec.remove(p)
blocks, pending, n, titled = [], [], 0, []
for pr in ALL:
    if 'title' in pr:
        pending.append((text_p('43', pr['title']), 1600)); pending.append((text_p('27', ''), 1600))
        continue
    n += 1; blocks.append(pending + build_problem(n, pr)); titled.append(bool(pending)); pending = []
heights = [sum(h for _, h in b) for b in blocks]

# ---- 단 배치: 한 단에 문제 2개(위·가운데), 넘치면 1개 ----
TOP1 = 8250        # 첫 쪽(머리 상자 아래) 첫 줄 위치
col, y, cnt = 0, TOP1, 0
layout = []
MINGAP = 5         # 문제 사이 최소 빈 줄
def coltop(c): return 6650 if c < 2 else 0
def place(b):
    for p, _ in b: sec.append(p)
for n, (b, h) in enumerate(zip(blocks, heights), 1):
    if cnt == 1 and not titled[n - 1]:
        mid = (coltop(col) + COLH) // 2
        start = max(y + MINGAP * BLANK, mid)
        if start + h > COLH: start = y + MINGAP * BLANK
        if start + h <= COLH:
            nb = math.ceil((start - y) / BLANK)
            for i in range(nb): sec.append(blank_p())
            y += nb * BLANK; place(b); layout.append((col, n, 2, y, h)); y += h; cnt = 2
            continue
    if cnt >= 1:
        col += 1; b[0][0].set('columnBreak', '1'); y = coltop(col)
    place(b); layout.append((col, n, 1, y, h)); y += h; cnt = 1
    if y > COLH: print('넘침 경고', n, y)
print('단 수', col + 1, '쪽 수', (col + 2) // 2)
for c, n_, s_, yy, h in layout: print(c, n_, s_, yy, h, PROBS[n_ - 1]['src'])

# ---- 그림 파일과 목록 ----
used = set(re.findall(r'binaryItemIDRef="([^"]+)"', etree.tostring(sec, encoding=str)))
hpf = files['Contents/content.hpf'].decode('utf-8')
for m in re.finditer(r'<opf:item id="(image\d+)" href="(BinData/[^"]+)"[^>]*/>', hpf):
    if m.group(1) not in used:
        hpf = hpf.replace(m.group(0), ''); files.pop(m.group(2), None)
add = ''.join('<opf:item id="%s" href="BinData/%s.png" media-type="image/png" isEmbeded="1"/>' % (k, k) for k in bin_new)
hpf = hpf.replace('<opf:item id="section0"', add + '<opf:item id="section0"')
files['Contents/content.hpf'] = hpf.encode('utf-8')
for k, v in bin_new.items(): files['BinData/%s.png' % k] = v
files['Contents/section0.xml'] = etree.tostring(sec, xml_declaration=True, encoding='UTF-8', standalone=True)
files['Contents/header.xml'] = etree.tostring(head, xml_declaration=True, encoding='UTF-8', standalone=True)
pv = [TITLE + ' ' + RANGE] + [re.sub(r'\$[^$]*\$', '', pr['items'][0][1])[:60] for pr in PROBS[:5]]
files['Preview/PrvText.txt'] = '\r\n'.join(pv).encode('utf-8')

with zipfile.ZipFile(OUT, 'w') as zo:
    names = [i.filename for i in infos if i.filename in files]
    names += [n for n in files if n not in names]
    for nm in names:
        info = next((i for i in infos if i.filename == nm), None)
        ct = zipfile.ZIP_STORED if nm == 'mimetype' else zipfile.ZIP_DEFLATED
        zo.writestr(zipfile.ZipInfo(nm) if info is None else info, files[nm], compress_type=ct)
print('saved', OUT, 'problems', len(PROBS))
