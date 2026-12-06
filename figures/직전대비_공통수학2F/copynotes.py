"""다른 hwpx 파일의 미주 풀이를 대상 파일의 한 구역 미주로 옮긴다.
사용: python3 copynotes.py 대상.hwpx 구역번호 원본.hwpx 원본구역번호 출력.hwpx
- 대상 미주의 [정답] 문단(자동 번호가 있는 문단)까지는 그대로 두고, 그 뒤 빈 문단을 지운 다음
  원본 미주의 [정답] 문단 뒤 문단들을 옮겨 붙인다.
- 문단 모양은 대상의 [정답] 문단 모양을 본떠 원본의 들여쓰기만 살린 새 모양을 만들고,
  글자 모양은 CHARMAP(원본→대상)으로 바꾼다. 그림은 BinData와 목록에 새로 넣는다."""
import copy, re, sys, zipfile, os
from lxml import etree

TGT, TSEC, SRC, SSEC, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
CHARMAP = dict(x.split(':') for x in os.environ.get('CHARMAP', '11:18,5:18,8:49').split(','))
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
HC = '{http://www.hancom.co.kr/hwpml/2011/core}'
HH = '{http://www.hancom.co.kr/hwpml/2011/head}'

zt = zipfile.ZipFile(TGT); tinfos = zt.infolist(); tf = {i.filename: zt.read(i.filename) for i in tinfos}
zs = zipfile.ZipFile(SRC); sf = {i.filename: zs.read(i.filename) for i in zs.infolist()}
tsec_name = 'Contents/section%d.xml' % TSEC
tsec = etree.fromstring(tf[tsec_name]); thead = etree.fromstring(tf['Contents/header.xml'])
ssec = etree.fromstring(sf['Contents/section%d.xml' % SSEC]); shead = etree.fromstring(sf['Contents/header.xml'])

tnotes = list(tsec.iter(HP + 'endNote')); snotes = list(ssec.iter(HP + 'endNote'))
assert len(tnotes) == len(snotes), (len(tnotes), len(snotes))

def is_empty(p):
    return not ''.join(p.itertext()).strip() and p.find('.//' + HP + 'equation') is None and p.find('.//' + HP + 'pic') is None
def ans_index(ps):
    return next(i for i, p in enumerate(ps) if p.find('.//' + HP + 'autoNum') is not None)
def ans_text(p):
    t = ''.join(x.text or '' for x in p.iter(HP + 't'))
    eqs = [re.sub(r'[\s`]', '', e.findtext(HP + 'script') or '') for e in p.iter(HP + 'equation')]
    return re.sub(r'\s', '', t.split('[정답]')[-1]) + '|' + '|'.join(eqs)

# 새 id
allids = [int(e.get('id')) for k, v in tf.items() if k.startswith('Contents/section') for e in etree.fromstring(v).iter() if (e.get('id') or '').isdigit() and len(e.get('id')) < 11]
nid = [max(allids) + 10]
def new_id():
    nid[0] += 1; return str(nid[0])
zmax = [max(int(e.get('zOrder')) for k, v in tf.items() if k.startswith('Contents/section') for e in etree.fromstring(v).iter() if e.get('zOrder'))]

# 문단 모양: 대상 [정답] 문단 모양을 본떠 원본 들여쓰기를 옮긴 새 모양
tpps = thead.find('.//' + HH + 'paraProperties')
spps = shead.find('.//' + HH + 'paraProperties')
base_pp = ans_pp = tnotes[0].find(HP + 'subList').findall(HP + 'p')[ans_index(tnotes[0].find(HP + 'subList').findall(HP + 'p'))]
BASE_PP, BASE_ST = ans_pp.get('paraPrIDRef'), ans_pp.get('styleIDRef')
ppmap = {}
def map_pp(spid):
    if spid in ppmap: return ppmap[spid]
    s = spps.find(HH + 'paraPr[@id="%s"]' % spid)
    e = copy.deepcopy(tpps.find(HH + 'paraPr[@id="%s"]' % BASE_PP))
    pid = str(max(int(x.get('id')) for x in tpps.findall(HH + 'paraPr')) + 1); e.set('id', pid)
    for tag in ('intent', 'left', 'right'):
        sv = [x.get('value') for x in s.iter(HC + tag)]
        for i, x in enumerate(e.iter(HC + tag)):
            x.set('value', sv[min(i, len(sv) - 1)])
    al = s.find(HH + 'align'); e.find(HH + 'align').set('horizontal', al.get('horizontal'))
    h = e.find(HH + 'heading'); h.set('type', 'NONE'); h.set('idRef', '0'); h.set('level', '0')
    tpps.append(e); tpps.set('itemCnt', str(len(tpps.findall(HH + 'paraPr'))))
    ppmap[spid] = pid; return pid

# 그림
hpf = tf['Contents/content.hpf'].decode('utf-8')
shpf = sf['Contents/content.hpf'].decode('utf-8')
imgmap = {}
def map_img(sid):
    if sid in imgmap: return imgmap[sid]
    m = re.search(r'<opf:item id="%s" href="(BinData/[^"]+)" media-type="([^"]+)"' % sid, shpf)
    href, mt = m.group(1), m.group(2); ext = href.rsplit('.', 1)[1]
    used = [int(x) for x in re.findall(r'id="image(\d+)"', hpf)]
    nid_ = 'image%d' % (max(used + [0]) + 1)
    globals()['hpf'] = hpf.replace('<opf:item id="section0"', '<opf:item id="%s" href="BinData/%s.%s" media-type="%s" isEmbeded="1"/><opf:item id="section0"' % (nid_, nid_, ext, mt))
    tf['BinData/%s.%s' % (nid_, ext)] = sf[href]
    imgmap[sid] = nid_; return nid_

report = []
for n, (tn, sn) in enumerate(zip(tnotes, snotes), 1):
    tsub = tn.find(HP + 'subList'); tps = tsub.findall(HP + 'p')
    sps = sn.find(HP + 'subList').findall(HP + 'p')
    ti, si = ans_index(tps), ans_index(sps)
    if ans_text(tps[ti]) != ans_text(sps[si]):
        print('정답 다름', n, ans_text(tps[ti]), ans_text(sps[si]))
    rest = tps[ti + 1:]
    assert all(is_empty(p) for p in rest), 'EN%d 이미 내용 있음' % n
    for p in rest: tsub.remove(p)
    body = sps[si + 1:]
    while body and is_empty(body[-1]): body = body[:-1]
    while body and is_empty(body[0]): body = body[1:]
    for p in body:
        q = copy.deepcopy(p)
        for x in list(q.iter(HP + 'linesegarray')): x.getparent().remove(x)
        q.set('id', '2147483648'); q.set('paraPrIDRef', map_pp(p.get('paraPrIDRef'))); q.set('styleIDRef', BASE_ST)
        for r in q.iter(HP + 'run'):
            c = r.get('charPrIDRef'); assert c in CHARMAP, ('글자 모양 대응 없음', c)
            r.set('charPrIDRef', CHARMAP[c])
        for e in q.iter():
            if e.tag in (HP + 'equation', HP + 'pic', HP + 'tbl', HP + 'rect', HP + 'container'):
                e.set('id', new_id())
                if e.get('instid'): e.set('instid', new_id())
                zmax[0] += 1; e.set('zOrder', str(zmax[0]))
            if e.tag == HC + 'img':
                e.set('binaryItemIDRef', map_img(e.get('binaryItemIDRef')))
        tsub.append(q)
    report.append((n, len(body)))

tf[tsec_name] = etree.tostring(tsec, xml_declaration=True, encoding='UTF-8', standalone=True)
tf['Contents/header.xml'] = etree.tostring(thead, xml_declaration=True, encoding='UTF-8', standalone=True)
tf['Contents/content.hpf'] = hpf.encode('utf-8')
with zipfile.ZipFile(OUT, 'w') as zo:
    names = [i.filename for i in tinfos] + [k for k in tf if k not in [i.filename for i in tinfos]]
    for nm in names:
        info = next((i for i in tinfos if i.filename == nm), None)
        ct = zipfile.ZIP_STORED if nm == 'mimetype' else zipfile.ZIP_DEFLATED
        zo.writestr(info if info is not None else zipfile.ZipInfo(nm), tf[nm], compress_type=ct)
print('옮긴 문단 수', report, '새 문단 모양', ppmap, '그림', imgmap)
