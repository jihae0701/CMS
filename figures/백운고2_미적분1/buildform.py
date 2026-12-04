"""기하 폼(hwpx)을 그대로 본떠 새 문제·미주를 채운다.
사용: python buildform.py 폼.hwpx 출력.hwpx  (CONTENT=모듈 이름, FIGDIR=그림 폴더)"""
import copy, os, re, sys, json, zipfile, importlib, math, warnings
warnings.filterwarnings('ignore')
from lxml import etree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.environ['EQRULES'])
from eqstyle import sizes as eq_sizes
from PIL import Image

C = importlib.import_module(os.environ.get('CONTENT', 'bwcontent'))
FIG = os.environ.get('FIGDIR', '.')
SRC, OUT = sys.argv[1], sys.argv[2]
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
HC = '{http://www.hancom.co.kr/hwpml/2011/core}'
HH = '{http://www.hancom.co.kr/hwpml/2011/head}'
BASE = 1000
COLW = 29620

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
T_CHOICE = next(p for p in ps if p.get('paraPrIDRef') == '31' and '①' in ''.join(p.itertext()))
T_TBLP = next(p for p in ps if p.find('.//' + HP + 'tbl') is not None and p is not T_P0)
T_PICP = next(p for p in ps[1:] if p.find('.//' + HP + 'pic') is not None)
T_BEQ = T_PROB.find(HP + 'run[@charPrIDRef="49"]/' + HP + 'equation')
T_NEQ = next(T_NOTE.iter(HP + 'equation'))
note_ps = T_NOTE.find(HP + 'subList').findall(HP + 'p')
T_NANS, T_NSOL = note_ps[0], note_ps[1]
TAB = copy.deepcopy(T_CHOICE.find('.//' + HP + 'tab'))

def eqnorm(sc):
    sc = re.sub(r"(=|<|>|\bleq\b|\bgeq\b)\s*-\s*", r"\1 it-", sc)
    return re.sub(r"\s+", " ", sc).strip()

# ---- 수식 크기 ----
allscripts = set()
def collect(line):
    for p in re.findall(r"\$([^$]*)\$", line): allscripts.add(eqnorm(p))
for pr in C.P:
    for k, v in pr['items']:
        if k in ('p', 'c', 'center'): collect(v)
        elif k == 'eq': allscripts.add(eqnorm(v))
        elif k in ('box', 'ch'): [collect(x) for x in v]
    [collect(x) for x in pr['sol']]
SZ = eq_sizes(sorted(allscripts))

ids = [int(e.get('id')) for e in sec.iter() if (e.get('id') or '').isdigit()]
nid = [max(ids) + 1]
def new_id():
    nid[0] += 1; return str(nid[0])

def make_eq(tmpl, sc):
    eq = copy.deepcopy(tmpl); eq.set('id', new_id())
    eq.find(HP + 'script').text = sc
    W, H, BL = SZ[sc]
    eq.set('baseUnit', str(BASE)); eq.set('baseLine', str(BL))
    s = eq.find(HP + 'sz'); s.set('width', str(round(W * BASE / 1000))); s.set('height', str(round(H * BASE / 1000)))
    return eq

def fill_run(run, line, eqt):
    for i, part in enumerate(re.split(r'\$([^$]*)\$', line)):
        if i % 2: run.append(make_eq(eqt, eqnorm(part)))
        elif part:
            t = etree.SubElement(run, HP + 't'); t.text = part
    if len(run) == 0 or run[-1].tag != HP + 't':
        etree.SubElement(run, HP + 't')

def new_p(pp, st='22', cb='0'):
    return etree.Element(HP + 'p', {'id': '0', 'paraPrIDRef': pp, 'styleIDRef': st, 'pageBreak': '0', 'columnBreak': cb, 'merged': '0'})

def text_p(pp, line, char='49', eqt=None, st='22'):
    p = new_p(pp, st); r = etree.SubElement(p, HP + 'run', {'charPrIDRef': char}); fill_run(r, line, eqt if eqt is not None else T_BEQ); return p

# ---- 높이 어림(문제 하나가 단에서 차지하는 높이, HWPUNIT) ----
def line_width(line):
    w = 0
    for i, part in enumerate(re.split(r'\$([^$]*)\$', line)):
        if i % 2: w += SZ[eqnorm(part)][0] * BASE / 1000 + 112
        else: w += sum(1000 if ord(ch) > 0x2000 else 520 for ch in part)
    return w
def line_h(line):
    tall = any(SZ[eqnorm(p)][1] > 1700 for p in re.findall(r"\$([^$]*)\$", line))
    return 2300 if tall else 1600
def est_lines(line, width=COLW):
    return max(1, math.ceil(line_width(line) / (width - 400)))

def est_height(pr):
    h = 0
    for k, v in pr['items']:
        if k in ('p', 'c'): h += est_lines(v) * line_h(v)
        elif k == 'center': h += line_h(v)
        elif k == 'eq': h += max(1600, SZ[eqnorm(v)][1] + 700)
        elif k == 'box': h += sum(est_lines(x, COLW - 1600) * (line_h(x) + 200) for x in v) + 1300
        elif k == 'ch': h += 2300 if any(SZ[eqnorm(p)][1] > 1700 for x in v for p in re.findall(r"\$([^$]*)\$", x)) else 1700
        elif k == 'fig':
            im = Image.open(os.path.join(FIG, v + '.png')); w = json.load(open(os.path.join(FIG, 'widths.json')))[v]
            h += round(w * im.height / im.width) + 800
    return h

# ---- 문단 모양 추가(간격 띄우기용) ----
pps = head.find('.//' + HH + 'paraProperties')
base_pp = pps.find(HH + 'paraPr[@id="43"]')
max_pp = max(int(e.get('id')) for e in pps.findall(HH + 'paraPr'))
spacer_ids = {}
def spacer_pp(prev):
    prev = int(round(prev / 100.0) * 100)
    if prev in spacer_ids: return spacer_ids[prev]
    global max_pp
    max_pp += 1
    e = copy.deepcopy(base_pp); e.set('id', str(max_pp))
    for pv in e.iter(HC + 'prev'): pv.set('value', str(prev))
    pps.append(e); pps.set('itemCnt', str(len(pps.findall(HH + 'paraPr'))))
    spacer_ids[prev] = str(max_pp); return str(max_pp)

# ---- 그림 ----
bin_new = {}
def pic_p(name):
    fn = os.path.join(FIG, name + '.png'); im = Image.open(fn)
    W = json.load(open(os.path.join(FIG, 'widths.json')))[name]; H = round(W * im.height / im.width)
    iid = 'image%d' % (100 + len(bin_new) + 1)
    bin_new[iid] = open(fn, 'rb').read()
    p = copy.deepcopy(T_PICP)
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
    for e in p.iter(HP + 'linesegarray'): e.getparent().remove(e)
    return p

# ---- 조건 상자 ----
def box_p(lines):
    p = copy.deepcopy(T_TBLP)
    tbl = p.find('.//' + HP + 'tbl'); tbl.set('id', new_id())
    sub = tbl.find('.//' + HP + 'subList')
    tp = sub.findall(HP + 'p')[0]
    for q in sub.findall(HP + 'p'): sub.remove(q)
    run_char = tp.find(HP + 'run').get('charPrIDRef')
    for l in lines:
        q = new_p(tp.get('paraPrIDRef'), tp.get('styleIDRef')); r = etree.SubElement(q, HP + 'run', {'charPrIDRef': run_char}); fill_run(r, l, T_BEQ); sub.append(q)
    h = sum(est_lines(x, COLW - 1600) * (line_h(x) + 200) for x in lines) + 300
    tbl.find(HP + 'sz').set('height', str(h)); tbl.find('.//' + HP + 'cellSz').set('height', str(h - 130))
    for e in p.iter(HP + 'linesegarray'): e.getparent().remove(e)
    return p

# ---- 보기 ----
def choice_p(chs):
    p = new_p(T_CHOICE.get('paraPrIDRef'), T_CHOICE.get('styleIDRef')); r = etree.SubElement(p, HP + 'run', {'charPrIDRef': '49'})
    for i, c in enumerate(chs):
        t = etree.SubElement(r, HP + 't')
        if i: t.append(copy.deepcopy(TAB)); t[-1].tail = '①②③④⑤'[i] + ' '
        else: t.text = '① '
        for j, part in enumerate(re.split(r'\$([^$]*)\$', c)):
            if j % 2: r.append(make_eq(T_BEQ, eqnorm(part)))
            elif part:
                tt = etree.SubElement(r, HP + 't'); tt.text = part
    etree.SubElement(r, HP + 't')
    return p

# ---- 미주 ----
def make_note(n, pr):
    note = copy.deepcopy(T_NOTE); note.set('number', str(n)); note.set('instId', new_id())
    sub = note.find(HP + 'subList')
    for q in sub.findall(HP + 'p'): sub.remove(q)
    a = copy.deepcopy(T_NANS)
    for e in a.iter(HP + 'linesegarray'): e.getparent().remove(e)
    a.find('.//' + HP + 'autoNum').set('num', str(n))
    a.find('.//' + HP + 't').text = '  [정답] ' + pr['ans']
    sub.append(a)
    for l in pr['sol']:
        sub.append(text_p(T_NSOL.get('paraPrIDRef'), l, T_NSOL.find(HP + 'run').get('charPrIDRef'), T_NEQ, T_NSOL.get('styleIDRef')))
    return note

# ---- 본문 다시 쓰기 ----
for p in ps[1:]: sec.remove(p)
for t in T_P0.iter(HP + 't'):
    if t.text and '공간좌표' in t.text: t.text = C.RANGE
heights = []
for n, pr in enumerate(C.P, 1):
    first = True
    for k, v in pr['items']:
        if k == 'p':
            p = new_p('41', '22', '1' if (n > 1 and n % 2 == 1) else '0')
            r0 = etree.SubElement(p, HP + 'run', {'charPrIDRef': '47'})
            ctrl = etree.SubElement(r0, HP + 'ctrl'); ctrl.append(make_note(n, pr))
            r = etree.SubElement(p, HP + 'run', {'charPrIDRef': '49'}); fill_run(r, v, T_BEQ)
        elif k == 'c': p = text_p('27', v)
        elif k == 'center': p = text_p('42', v)
        elif k == 'eq': p = text_p('42', '$' + v + '$')
        elif k == 'box': p = box_p(v)
        elif k == 'fig': p = pic_p(v)
        elif k == 'ch': p = choice_p(v)
        sec.append(p)
    h = est_height(pr); heights.append(h)
    if n % 2 == 1 and n < len(C.P):
        sec.append(new_p(spacer_pp(max(2500, 30000 - h))))
print('heights', heights)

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
# 미리보기 글자
pv = [C.RANGE] + [re.sub(r'\$[^$]*\$', '', pr['items'][0][1])[:60] for pr in C.P[:5]]
files['Preview/PrvText.txt'] = '\r\n'.join(pv).encode('utf-8')

with zipfile.ZipFile(OUT, 'w') as zo:
    names = [i.filename for i in infos if i.filename in files and files[i.filename] is not None]
    names += [n for n in files if n not in names and files[n] is not None]
    for nm in names:
        info = next((i for i in infos if i.filename == nm), None)
        ct = zipfile.ZIP_STORED if nm == 'mimetype' else zipfile.ZIP_DEFLATED
        zo.writestr(zipfile.ZipInfo(nm) if info is None else info, files[nm], compress_type=ct)
print('saved', OUT, 'notes', len(C.P), 'new paraPr', spacer_ids)
