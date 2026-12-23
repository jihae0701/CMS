# -*- coding: utf-8 -*-
"""기본서 단원 hwpx에서 고른 번호의 문항만 뽑아 새 hwpx로 만든다(원래 번호·해설 미주·바탕쪽 그대로, 한 단에 두 문항).
사용: python3 -I extract_items.py <단원.hwpx> <출력.hwpx> <번호,번호,…> [고침표.json]
고침표: [["번호", "t|script", "찾을 글", "바꿀 글"], …] — 추출본에만 적용, 꼭 1번 있어야 함. '^글$'은 글 칸 전체가 같을 때만.
"""
import sys, re, json, copy, zipfile
from lxml import etree
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
SRC, OUT, NOS = sys.argv[1:4]
NOS = [int(x) for x in NOS.split(',')]
FIX = json.load(open(sys.argv[4], encoding='utf8')) if len(sys.argv) > 4 else []
HALF = 41500                      # 단 안 두 번째 문항이 시작하는 높이
z = zipfile.ZipFile(SRC)
root = etree.fromstring(z.read('Contents/section0.xml'))
P = root.findall(HP + 'p')


def in_note(e):
    return any(a.tag == HP + 'endNote' for a in e.iterancestors())


def txt(p):
    return ''.join(''.join(t.itertext()) for t in p.iter(HP + 't') if not in_note(t)).strip()


def number(p):
    m = re.match(r'^(\d{3})( ?대표문제)?$', txt(p))
    return int(m[1]) if m else None


def has_body(p):
    return bool(txt(p)) or any(p.find('.//' + HP + t) is not None for t in ('equation', 'tbl', 'pic', 'rect', 'container'))


def segs(p):
    return p.findall(HP + 'linesegarray/' + HP + 'lineseg')


def height(p):
    a = segs(p)
    return int(a[-1].get('vertpos')) + int(a[-1].get('vertsize')) + int(a[-1].get('spacing')) - int(a[0].get('vertpos'))


def move(p, v):
    a = segs(p); d = v - int(a[0].get('vertpos'))
    for s in a:
        s.set('vertpos', str(int(s.get('vertpos')) + d))


start = {number(p): i for i, p in enumerate(P) if number(p)}
blank = next(p for p in P if p.get('paraPrIDRef') == '19' and not has_body(p))
tail = next(i for i in range(len(P) - 1, 0, -1) if P[i].find('.//' + HP + 'rect') is not None and P[i].get('pageBreak') == '1')

# 첫 문단: 구역 설정·단 설정은 그대로, 'STEP 1 개념' 띠 대신 해설 쪽에 쓰는 단원 띠
first = copy.deepcopy(P[0]); band = P[tail]
sec = first.find('.//' + HP + 'secPr')
sec.find(HP + 'endNotePr/' + HP + 'numbering').set('newNum', str(NOS[0]))
for r in first.findall(HP + 'run')[1:]:
    first.remove(r)
at = 1
for r in band.findall(HP + 'run'):
    first.insert(at, copy.deepcopy(r)); at += 1
old = first.find(HP + 'linesegarray'); new = copy.deepcopy(band.find(HP + 'linesegarray'))
first.replace(old, new)
out = [first]; v = height(first)

for k, n in enumerate(NOS):
    a = start[n]; b = a + 1
    while b < len(P) and number(P[b]) is None and P[b].get('pageBreak') == '0' and '유형' not in txt(P[b]):
        b += 1
    while not has_body(P[b - 1]):
        b -= 1
    blk = [copy.deepcopy(p) for p in P[a:b]]
    notes = [e for p in blk for e in p.iter(HP + 'endNote')]
    assert [e.get('number') for e in notes] == [str(n)], (n, [e.get('number') for e in notes])
    for who, tag, x, y in FIX:
        if int(who) != n:
            continue
        hit = 0
        for p in blk:
            for e in p.iter(HP + tag):
                for o in [e] + (list(e) if tag == 't' else []):
                    for at_ in (('text',) if o is e else ('tail',)):
                        s = getattr(o, at_) or ''
                        if x[:1] == '^' and x[-1:] == '$':
                            if s == x[1:-1]:
                                hit += 1; setattr(o, at_, y)
                        elif x in s:
                            hit += s.count(x); setattr(o, at_, s.replace(x, y))
        assert hit == 1, ('고침 자리', n, x, hit)
    # 원래 번호가 유지되도록 문항마다 미주 새 번호
    run = blk[0].findall(HP + 'run')[-1]
    c = etree.SubElement(run, HP + 'ctrl')
    etree.SubElement(c, HP + 'newNum', num=str(n), numType='ENDNOTE')
    etree.SubElement(run, HP + 't')
    for p in blk:
        for q in p.iter(HP + 'newNum'):
            assert q.get('num') == str(n) or q.get('numType') != 'ENDNOTE'
    if k % 2 == 0 and k:
        blk[0].set('columnBreak', '1'); v = 0
    if k % 2 == 1:
        assert v < HALF, ('앞 문항이 반 단을 넘음', n, v)
        while v + height(blank) / 2 < HALF:
            q = copy.deepcopy(blank); move(q, v); v += height(q); out.append(q)
    for p in blk:
        move(p, v); v += height(p); out.append(p)
    assert v < 86000, ('단을 넘음', n, v)
out += P[tail:]
for p in P:
    root.remove(p)
for p in out:
    root.append(p)
xml = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
prv = '\r\n'.join(t for t in (txt(p) for p in out) if t)[:1000].encode('utf8')
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist():
        d = z.read(i.filename)
        if i.filename == 'Contents/section0.xml': d = xml
        if i.filename == 'Preview/PrvText.txt': d = prv
        o.writestr(i, d, zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
print('문항', len(NOS), '문단', len(out))
