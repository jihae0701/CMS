# -*- coding: utf-8 -*-
"""유형서(CMStory) 단원 hwpx에서 맨 끝 '단원종합문제'만 남긴 새 hwpx를 만든다. 문항 번호·쪽 배치·바탕쪽·해설 미주는 책 그대로, 쪽 번호만 1부터.
사용: python3 -I extract_final.py <단원.hwpx> <출력.hwpx>
"""
import sys, re, copy, zipfile
from lxml import etree
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
SRC, OUT = sys.argv[1:3]
z = zipfile.ZipFile(SRC)
root = etree.fromstring(z.read('Contents/section0.xml'))
P = root.findall(HP + 'p')
raw = lambda p: etree.tostring(p, method='c14n')


def txt(p):
    return ''.join(t.text or '' for t in p.iter(HP + 't') if not any(a.tag == HP + 'endNote' for a in t.iterancestors()))


s = [i for i, p in enumerate(P) if re.sub(r'\s', '', txt(p)) == '단원종합문제']
assert len(s) == 1 and '1' in (P[s[0]].get('pageBreak'), P[s[0]].get('columnBreak')), s
s = s[0]; tail = P[s:]; before = [raw(p) for p in tail[1:]]
notes = [e for p in tail for e in p.iter(HP + 'endNote')]
# 번호 = 한글이 실제로 찍는 번호(구역의 미주 시작 번호 + 차례). number 속성은 옛 번호가 남아 있을 수 있음
st = int(P[0].find('.//' + HP + 'secPr/' + HP + 'endNotePr/' + HP + 'numbering').get('newNum'))
new = [n for n in root.iter(HP + 'newNum') if n.get('numType') == 'ENDNOTE']
assert len(new) <= 1 and all(n in list(P[0].iter(HP + 'newNum')) for n in new)
if new: st = int(new[0].get('num'))                                    # 유형 제목 네모 안의 '새 번호'가 우선
b4 = sum(1 for p in P[:s] for _ in p.iter(HP + 'endNote'))
nos = list(range(st + b4, st + b4 + len(notes)))
old = [int(e.get('number')) for e in notes]

# 새 첫 문단 = 단원종합문제 띠 + 원래 첫 문단의 구역·단·꼬리말·쪽 번호 설정(유형 제목 네모는 뺌)
first = P[0]; head = tail[0]; head.set('pageBreak', '0'); head.set('columnBreak', '0'); at = 0
for r in first.findall(HP + 'run'):
    for c in list(r):
        if c.tag not in (HP + 'secPr', HP + 'ctrl'):
            r.remove(c)
    if len(r):
        first.remove(r); head.insert(at, r); at += 1
sec = head.find('.//' + HP + 'secPr'); assert sec is not None
sec.find(HP + 'visibility').set('hideFirstMasterPage', '0')             # 첫 쪽에도 책처럼 위쪽 단원 이름·바탕쪽이 나오게
sec.find(HP + 'endNotePr/' + HP + 'numbering').set('newNum', str(nos[0]))
for n in list(head.iter(HP + 'newNum')):
    if n.get('numType') == 'PAGE': n.set('num', '1')
    else: n.getparent().getparent().remove(n.getparent())
c = etree.SubElement(sec.getparent(), HP + 'ctrl'); etree.SubElement(c, HP + 'newNum', num=str(nos[0]), numType='ENDNOTE')
for p in P[:s]:
    root.remove(p)
assert [raw(p) for p in root.findall(HP + 'p')[1:]] == before          # 문항·해설은 한 글자도 안 바뀜
for e, n in zip(notes, nos):
    e.set('number', str(n))
    for a in e.iter(HP + 'autoNum'):
        if a.get('numType') == 'ENDNOTE': a.set('num', str(n))

xml = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
files = {i.filename: z.read(i.filename) for i in z.infolist()}
files['Contents/section0.xml'] = xml
prv = [txt(p).strip() for p in tail]
files['Preview/PrvText.txt'] = '\r\n'.join(t for t in prv if t)[:1000].encode('utf8')
# 안 쓰는 그림 빼기
used = set(re.findall(r'binaryItemIDRef="([^"]+)"', ''.join(v.decode() for k, v in files.items() if k.startswith('Contents/') and k.endswith('.xml'))))
hpf = files['Contents/content.hpf'].decode(); gone = 0
for m in re.finditer(r'<opf:item id="([^"]+)" href="(BinData/[^"]+)"[^>]*/>', hpf):
    if m[1] not in used:
        hpf = hpf.replace(m[0], ''); del files[m[2]]; gone += 1
files['Contents/content.hpf'] = hpf.encode()
ids = set(re.findall(r'<opf:item id="([^"]+)" href="BinData', hpf)); assert used <= ids, used - ids
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist():
        if i.filename in files and i.filename != 'Preview/PrvImage.png':          # 옛 첫 쪽 그림 미리보기는 뺌
            o.writestr(i, files[i.filename], zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
print('%d문항 %03d~%03d, 뺀 그림 %d, 남은 그림 %d' % (len(nos), nos[0], nos[-1], gone, len(ids)) + (' (파일 속 옛 번호 %d~)' % old[0] if old != nos else ''))
