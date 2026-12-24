# -*- coding: utf-8 -*-
"""CLIMATH(m) 공통수학1 본책 3단원: 오타·표기 고침과 114번 그림 바꾸기 (2026-12-24, 사용자 '그림과 오타 모두 고쳐서').
사용: python3 -I fix3_0104.py <3. 인수분해.hwpx> <나올 파일> <m1u3_114.png>
글이 줄어든 만큼 같은 문단의 줄 나눔 정보(lineseg textpos)도 옮긴다."""
import sys, re, zipfile, struct
from lxml import etree
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'; HC = '{http://www.hancom.co.kr/hwpml/2011/core}'
SRC, OUT, PNG = sys.argv[1:4]
z = zipfile.ZipFile(SRC); root = etree.fromstring(z.read('Contents/section0.xml')); log = []


def owner(e): return next(a for a in e.iterancestors() if a.tag == HP + 'p')


def upto(p, stop, attr, k):
    """문단 p에서 stop의 글(attr) k번째 글자 앞까지의 글자 수(개체·제어 8, 줄바꿈 1)"""
    n = 0
    for r in p.findall(HP + 'run'):
        for c in r:
            if c.tag != HP + 't': n += 8; continue
            if c is stop and attr == 'text': return n + k
            n += len(c.text or '')
            for i in c:
                n += 8 if i.tag == HP + 'tab' else 1
                if i is stop and attr == 'tail': return n + k
                n += len(i.tail or '')
    raise AssertionError('자리 없음')


def put(e, attr, k, x, y):
    s = getattr(e, attr); assert s[k:k + len(x)] == x
    t = e if e.tag == HP + 't' else e.getparent(); p = owner(t); at = upto(p, e, attr, k)
    setattr(e, attr, s[:k] + y + s[k + len(x):]); d = len(y) - len(x)
    for g in p.findall(HP + 'linesegarray/' + HP + 'lineseg'):
        if d and int(g.get('textpos')) > at: g.set('textpos', str(int(g.get('textpos')) + d))
    log.append((x, y, ''.join(p.itertext()).replace('수식입니다.', '')[:46]))


def spots(pat):
    for t in list(root.iter(HP + 't')):
        for e, a in [(t, 'text')] + [(c, 'tail') for c in t]:
            for m in reversed(list(re.finditer(pat, getattr(e, a) or ''))): yield t, e, a, m


def all_(pat, y, n, ok=lambda t: True):
    h = [(e, a, m.start(), m[0], m.expand(y)) for t, e, a, m in spots(pat) if ok(t)]
    assert len(h) == n, (pat, len(h), n)
    for q in h: put(*q)


def prev(t):
    q = t.getprevious()
    return (q.findtext(HP + 'script') or '') if q is not None and q.tag == HP + 'equation' else None


def josa(script, x, y, n=1):
    """바로 앞 수식이 script인 글의 첫 조사 x → y"""
    h = [t for t in root.iter(HP + 't') if prev(t) is not None and re.sub(r'\s', '', prev(t)) == script and re.match(x + r'(?![가-힣])', t.text or '')]
    assert len(h) == n, (script, x, len(h), n)
    for t in h: put(t, 'text', 0, x, y)


def script(x, y, n=1):
    h = [e for e in root.iter(HP + 'script') if x in (e.text or '')]; assert len(h) == n, (x, len(h))
    for e in h: e.text = e.text.replace(x, y); log.append((x, y, '수식'))


# 1) 조사
josa('a`:`b`:`c', '을', '를'); josa('3x^{5}+7x^{4}+11x^{3}+11x^{2}+7x+3', '를', '을'); josa('2n^{3}-n^{2}+7n', '가', '이')
josa('f(x)', '을', '를'); josa('alpha', '을', '를'); josa('x-1', '를', '을'); josa('x+1', '를', '을')
josa('x^{5}-3x^{4}+x^{3}+x^{2}-3x+1', '를', '을'); josa('2n^2-n+7', '를', '을'); josa('x-1', '는', '은'); josa('x^{2}-(260-a^{2})', '가', '이')
# 2) 115번 그림표: D만 직육면체
h = [t for t in root.iter(HP + 't') if (t.text or '').strip() == '정육면체' and (t.getnext() is not None) and (t.getnext().findtext(HP + 'script') or '').strip() == 'D']
assert len(h) == 1; put(h[0], 'text', h[0].text.index('정'), '정육면체', '직육면체')
# 3) 띄어쓰기·표현
all_(r'인수분해 (?=[되하할된될한])', '인수분해', 20); all_('안된다', '안 된다', 1)
all_('만족하는', '만족시키는', 3); all_('만족할 때', '만족시킬 때', 2); all_('모두 고르시오', '있는 대로 고르시오', 1); all_('의 인수인 것을', '의 인수인 것만을', 1)
# 4) 수식
script('＋７', '+7'); script('10 over x-1', '{10} over {x-1}'); script('over{x^2 +x-2}', 'over {x^2 +x-2}')
script('12^2 times(', '12^2 times ('); script('6=6times1', '6=6 times 1'); script('6=(-1)times(-6)', '6=(-1) times (-6)')
# 글이 길어진 두 문단: 첫 줄이 단을 넘지 않게 둘째 줄 시작을 앞당김
for word, cut in ((' 구한다. (인수를', '한다'), ('에서 있는 대로 고르시오', '있는 대로')):
    h = [t for t in root.iter(HP + 't') if word in (t.text or '')]; assert len(h) == 1, (word, len(h))
    p = owner(h[0]); p.findall(HP + 'linesegarray/' + HP + 'lineseg')[1].set('textpos', str(upto(p, h[0], 'text', h[0].text.index(cut))))
# 5) 114번 그림: 그리기 개체 묶음 → 그림. 글이 비켜 가는 폭은 그대로
c = next(e for e in root.iter(HP + 'container') if e.get('id') == '2008260351')
pw, ph = struct.unpack('>II', open(PNG, 'rb').read(24)[16:24]); W = 7000; H = round(W * ph / pw); L = 850 + 7530 - W
ns = 'xmlns:hp="%s" xmlns:hc="%s"' % (HP[1:-1], HC[1:-1]); I = 'e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"'
pic = etree.fromstring('''<hp:pic %s id="2008260351" zOrder="1110" numberingType="PICTURE" textWrap="SQUARE" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" href="" groupLevel="0" instid="934518528" reverse="0"><hp:offset x="0" y="0"/><hp:orgSz width="{W}" height="{H}"/><hp:curSz width="{W}" height="{H}"/><hp:flip horizontal="0" vertical="0"/><hp:rotationInfo angle="0" centerX="{X}" centerY="{Y}" rotateimage="1"/><hp:renderingInfo><hc:transMatrix {I}/><hc:scaMatrix {I}/><hc:rotMatrix {I}/></hp:renderingInfo><hc:img binaryItemIDRef="image3" bright="0" contrast="0" effect="REAL_PIC" alpha="0"/><hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="{W}" y="0"/><hc:pt2 x="{W}" y="{H}"/><hc:pt3 x="0" y="{H}"/></hp:imgRect><hp:imgClip left="0" right="{W}" top="0" bottom="{H}"/><hp:inMargin left="0" right="0" top="0" bottom="0"/><hp:imgDim dimwidth="{W}" dimheight="{H}"/><hp:effects/><hp:sz width="{W}" widthRelTo="ABSOLUTE" height="{H}" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="0" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="RIGHT" vertOffset="0" horzOffset="85"/><hp:outMargin left="{L}" right="0" top="0" bottom="0"/><hp:shapeComment>그림입니다.</hp:shapeComment></hp:pic>'''.replace('%s', ns).format(W=W, H=H, X=W // 2, Y=H // 2, I=I, L=L))
pic.tail = c.tail; c.getparent().replace(c, pic); etree.cleanup_namespaces(pic)
hpf = z.read('Contents/content.hpf').decode('utf8'); a = '<opf:item id="image2" href="BinData/image2.jpg" media-type="image/jpg" isEmbeded="1"/>'; assert hpf.count(a) == 1 and 'image3' not in hpf
hpf = hpf.replace(a, a + '<opf:item id="image3" href="BinData/image3.png" media-type="image/png" isEmbeded="1"/>')
xml = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist():
        d = {'Contents/section0.xml': xml, 'Contents/content.hpf': hpf.encode('utf8')}.get(i.filename) or z.read(i.filename)
        o.writestr(i, d, i.compress_type)
        if i.filename == 'BinData/image2.jpg': o.write(PNG, 'BinData/image3.png')
for l in log: print(*l, sep=' | ')
print('고친 곳', len(log), '그림', W, H)
