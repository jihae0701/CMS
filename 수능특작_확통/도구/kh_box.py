# -*- coding: utf-8 -*-
"""확통: 보기.hwpx의 보기 상자·표준정규분포표로 바꾸기
    python3 kh_box.py 보기.hwpx 입력.hwpx 출력.hwpx 단원
- 'ㄱ.'으로 시작하는 글상자를 담은 4×3 상자 → 보기 상자(4×5, 왼쪽 위 '보기' 그림, 그림자 칸). 글상자는 그대로 옮김
- 표준정규분포표 그림·표 → 보기.hwpx의 표(〈표준정규분포표〉 제목 줄 + z·P 머리 줄 + 값 줄), 글자처럼 취급"""
import sys, re, zipfile, random, copy
from lxml import etree
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from make_unit import HeaderImport, write_header
import eqauto, eqstyle

BOGI, SRC, OUT, U = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
eqstyle.DEFER = True
bz, tz = zipfile.ZipFile(BOGI), zipfile.ZipFile(SRC)
bx = bz.read('Contents/section0.xml').decode()
tx = tz.read('Contents/section0.xml').decode()
th_text = tz.read('Contents/header.xml').decode()
thpf = tz.read('Contents/content.hpf').decode()
hi = HeaderImport(etree.fromstring(bz.read('Contents/header.xml')), etree.fromstring(tz.read('Contents/header.xml')))
log = {}

A = [('0.5', '0.1915'), ('1.0', '0.3413'), ('1.5', '0.4332'), ('2.0', '0.4772')]
B = [('1.0', '0.3413'), ('1.5', '0.4332'), ('2.0', '0.4772'), ('2.5', '0.4938')]
ZPIC = {6: {'image5': A, 'image6': A, 'image7': A, 'image8': A, 'image9': B, 'image11': A, 'image12': B, 'image13': A,
            'image15': A, 'image16': B, 'image17': A, 'image19': B,
            'image21': [('0.5', '0.19'), ('0.6', '0.23'), ('0.7', '0.26'), ('0.8', '0.29'), ('0.9', '0.32')],
            'image30': A, 'image32': A,
            'image34': [('0.2', '0.0793'), ('0.7', '0.2580'), ('1.2', '0.3849'), ('1.7', '0.4554')]},
        7: {'image8': A, 'image12': B, 'image13': A, 'image14': B, 'image19': A,
            'image20': [('1.00', '0.3413'), ('1.25', '0.3944'), ('1.50', '0.4332'), ('1.75', '0.4599')],
            'image27': A,
            'image28': [('1.22', '0.3888'), ('1.96', '0.4750'), ('2.45', '0.4929'), ('2.58', '0.4951')]}}.get(U, {})


def elem_end(s, start, tag):
    depth = 0
    for t in re.finditer(r'<(/?)hp:%s\b[^>]*?(/?)>' % tag, s[start:]):
        if t.group(2) == '/':
            if depth == 0:
                return start + t.end()
            continue
        depth += 1 if t.group(1) == '' else -1
        if depth == 0:
            return start + t.end()


def remap(s):
    s = re.sub(r'borderFillIDRef="(\d+)"', lambda m: 'borderFillIDRef="%s"' % hi.borderFill(m.group(1)), s)
    s = re.sub(r'paraPrIDRef="(\d+)"', lambda m: 'paraPrIDRef="%s"' % hi.paraPr(m.group(1)), s)
    s = re.sub(r'charPrIDRef="(\d+)"', lambda m: 'charPrIDRef="%s"' % hi.charPr(m.group(1)), s)
    s = re.sub(r'styleIDRef="\d+"', 'styleIDRef="0"', s)
    return s


def newids(s):
    return re.sub(r'(<hp:(?:tbl|pic|rect|container|equation)\b[^>]*\bid=")\d+(")', lambda m: m.group(1) + str(random.randint(1000000000, 2000000000)) + m.group(2), s)


btbls = [m.start() for m in re.finditer(r'<hp:tbl\b', bx)]
T_BOGI = bx[btbls[0]:elem_end(bx, btbls[0], 'tbl')]
T_Z = bx[btbls[5]:elem_end(bx, btbls[5], 'tbl')]
assert '표준정규분포표' in T_Z and 'rowCnt="4" colCnt="5"' in T_BOGI

# '보기' 그림을 대상에
logo = re.search(r'binaryItemIDRef="(\w+)"', T_BOGI).group(1)
bhpf = bz.read('Contents/content.hpf').decode()
lit = re.search(r'<opf:item id="%s" href="([^"]+)"[^>]*>' % logo, bhpf)
used = [int(n) for n in re.findall(r'id="image(\d+)"', thpf)]
NEWIMG = 'image%d' % (max(used) + 1); ext = lit.group(1).rsplit('.', 1)[1]; NEWHREF = 'BinData/%s.%s' % (NEWIMG, ext)
need_logo = False


def setscript(el, script):
    sm = re.search(r'(<hp:script>)(.*?)(</hp:script>)', el, re.S)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def ztable(vals):
    """보기.hwpx 표준정규분포표를 값 줄 수에 맞게"""
    t = T_Z
    trs = [(m.start(), elem_end(t, m.start(), 'tr')) for m in re.finditer(r'<hp:tr>', t)]
    rows = [t[a:b] for a, b in trs]
    title, head, first, mid, last = rows[0], rows[1], rows[2], rows[3], rows[5]
    n = len(vals)
    body = []
    for i, (z, p) in enumerate(vals):
        r = first if i == 0 else (last if i == n - 1 else mid)
        r = re.sub(r'rowAddr="\d+"', 'rowAddr="%d"' % (i + 2), r)
        eqs = [m for m in re.finditer(r'<hp:equation\b.*?</hp:equation>', r, re.S)]
        assert len(eqs) == 2
        e0 = setscript(eqs[0].group(0), z); e1 = setscript(eqs[1].group(0), p)
        r = r[:eqs[0].start()] + e0 + r[eqs[0].end():eqs[1].start()] + e1 + r[eqs[1].end():]
        body.append(r)
    head_eq = re.search(r'<hp:equation\b.*?</hp:equation>', head, re.S)
    hs = 'rm P LEFT ( 0 LEQ it Z LEQ z RIGHT )'
    head = head[:head_eq.start()] + setscript(re.findall(r'<hp:equation\b.*?</hp:equation>', head, re.S)[1], hs) + head[head_eq.end():] if False else head
    out = t[:trs[0][0]] + title + head + ''.join(body) + t[trs[-1][1]:]
    out = re.sub(r'rowCnt="\d+"', 'rowCnt="%d"' % (n + 2), out, count=1)
    hgt = 1182 + 1633 * (n + 1)
    out = re.sub(r'(<hp:sz width="\d+" widthRelTo="\w+" height=")\d+', lambda m: m.group(1) + str(hgt), out, count=1)
    # 글자처럼(문단 안 제자리)
    out = re.sub(r'textWrap="SQUARE"', 'textWrap="TOP_AND_BOTTOM"', out, count=1)
    out = re.sub(r'<hp:pos treatAsChar="0"([^>]*)vertAlign="TOP" horzAlign="RIGHT" vertOffset="\d+"', r'<hp:pos treatAsChar="1"\1vertAlign="TOP" horzAlign="LEFT" vertOffset="0"', out, count=1)
    out = re.sub(r'<hp:outMargin left="850" right="0" top="0" bottom="283"/>', '<hp:outMargin left="0" right="0" top="0" bottom="0"/>', out, count=1)
    return newids(remap(out))


# 1) 표준정규분포표 그림
nz = 0
for im, vals in ZPIC.items():
    ms = [m for m in re.finditer(r'<hp:pic\b', tx) if re.search(r'binaryItemIDRef="%s"' % im, tx[m.start():elem_end(tx, m.start(), 'pic')])]
    assert len(ms) == 1, (im, len(ms))
    a = ms[0].start(); b = elem_end(tx, a, 'pic')
    tx = tx[:a] + ztable(vals) + tx[b:]; nz += 1
log['z_pic'] = nz

# 2) 이미 표로 된 표준정규분포표(머리 칸 z)
nt = 0
pos = 0
while True:
    m = re.compile(r'<hp:tbl\b').search(tx, pos)
    if not m:
        break
    a = m.start(); b = elem_end(tx, a, 'tbl'); t = tx[a:b]
    if '<hp:tbl' in t[5:] or '표준정규분포표' in t:
        pos = a + 5; continue
    sc = [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<hp:script>(.*?)</hp:script>', t, re.S)]
    if len(sc) >= 6 and sc[0] == 'z' and 'Z' in sc[1] and len(sc) % 2 == 0:
        vals = [(sc[i], sc[i + 1]) for i in range(2, len(sc), 2)]
        tx = tx[:a] + ztable(vals) + tx[b:]; nt += 1
    pos = a + 5
log['z_tbl'] = nt

# 3) 보기 상자
nb = 0
pos = 0
while True:
    m = re.compile(r'<hp:tbl\b[^>]*rowCnt="4" colCnt="3"').search(tx, pos)
    if not m:
        break
    a = m.start(); b = elem_end(tx, a, 'tbl'); t = tx[a:b]
    rs = re.search(r'<hp:rect\b', t)
    if not rs:
        pos = a + 5; continue
    rect = t[rs.start():elem_end(t, rs.start(), 'rect')]
    rtxt = re.sub(r'<[^>]+>', '', re.sub(r'<hp:equation\b.*?</hp:equation>', 'E', rect, flags=re.S))
    if not rtxt.strip().startswith('ㄱ.'):
        pos = a + 5; continue
    nt_ = remap(T_BOGI)
    nt_ = nt_.replace('binaryItemIDRef="%s"' % logo, 'binaryItemIDRef="%s"' % NEWIMG); need_logo = True
    trs = re.search(r'<hp:rect\b', nt_); te = elem_end(nt_, trs.start(), 'rect')
    old_h = int(re.search(r'<hp:curSz width="\d+" height="(\d+)"', nt_[trs.start():te]).group(1))
    new_h = int(re.search(r'<hp:curSz width="\d+" height="(\d+)"', rect).group(1))
    nt_ = nt_[:trs.start()] + rect + nt_[te:]
    th = int(re.search(r'<hp:sz width="\d+" widthRelTo="\w+" height="(\d+)"', nt_).group(1))
    nt_ = re.sub(r'(<hp:sz width="\d+" widthRelTo="\w+" height=")\d+', lambda q: q.group(1) + str(th - old_h + new_h), nt_, count=1)
    nt_ = newids(nt_)
    tx = tx[:a] + nt_ + tx[b:]; nb += 1
    pos = a + len(nt_)
log['bogi'] = nb

tx = eqstyle.flush(tx)
if need_logo:
    item = re.sub(r'id="%s" href="[^"]+"' % logo, 'id="%s" href="%s"' % (NEWIMG, NEWHREF), lit.group(0))
    thpf = thpf.replace('</opf:manifest>', item + '</opf:manifest>', 1)
th_new = write_header(th_text, hi.added)
items = [(i, tz.read(i.filename)) for i in tz.infolist()]
with zipfile.ZipFile(OUT, 'w') as zo:
    for info, data in items:
        if info.filename == 'Contents/section0.xml':
            data = tx.encode()
        elif info.filename == 'Contents/header.xml':
            data = th_new.encode()
        elif info.filename == 'Contents/content.hpf':
            data = thpf.encode()
        zo.writestr(info, data, compress_type=info.compress_type)
    if need_logo:
        zo.writestr(NEWHREF, bz.read(lit.group(1)))
print(OUT, log)
