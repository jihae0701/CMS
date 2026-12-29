import sys,zipfile,re; sys.path.insert(0,'scr')
from lxml import etree
from data83 import D
H='{http://www.hancom.co.kr/hwpml/2011/paragraph}'
MAP={4:lambda n:n-sum(n>x for x in(5,6,84,85,86)),7:lambda n:n-(n>4)}
def m8(n):
    o=[x for x in range(1,99) if x not in(57,58,59,60,61,78,79,87)]; i=o.index(80); o[i:i]=[57,61]; return o.index(n)+1
MAP[8]=m8
u=int(sys.argv[1]); f=MAP.get(u,lambda n:n)
keep={f(int(k.split('-')[1])) for k in D if k.startswith(f'{u}-')}
z=zipfile.ZipFile(f'out83/{u:02d}.hwpx'); r=etree.fromstring(z.read('Contents/section0.xml')); n=0
for p in r.findall(H+'p'):
    e=p.find('.//'+H+'endNote')
    if e is not None: n=int(e.find('.//'+H+'autoNum').get('num'))
    ink=''.join(p.itertext()).strip() or p.find('.//'+H+'pic') is not None
    if n not in keep or not ink or ''.join(x.text or '' for x in p.iter(H+'t')).find('유형')>=0 and e is None: r.remove(p); continue
    p.set('columnBreak','0'); p.set('pageBreak','0')
    if e is not None:
        for t in e.iter(H+'t'):
            if '[정답]' in (t.text or ''): t.text=f'<<{u}-{n}>>'+t.text
o=zipfile.ZipFile(f'pv/{u:02d}.hwpx','w')
for i in z.infolist(): o.writestr(i,etree.tostring(r) if i.filename=='Contents/section0.xml' else z.read(i.filename))
o.close(); print(u,sorted(keep))
