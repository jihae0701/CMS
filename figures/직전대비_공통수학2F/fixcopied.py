"""옮겨 온 미주 수식을 hwp-equation-rules 약속으로 표기만 고친다(뜻은 그대로).
사용: python3 fixcopied.py 입력.hwpx 구역번호 출력.hwpx"""
import re, sys, os, zipfile
from lxml import etree
sys.path.insert(0, os.environ['EQRULES'])
from eqstyle import sizes as eq_sizes
SRC, SEC, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
HP = '{http://www.hancom.co.kr/hwpml/2011/paragraph}'
NL = r'(?<![A-Za-z])'; NR = r'(?![A-Za-z])'

def fix(s):
    o = s
    s = re.sub(r'\s*`*\s*->\s*`*\s*', '`` rarrow ``', s)
    s = re.sub(r'^`` rarrow', 'rarrow', s)
    s = re.sub(NL + r'le' + NR, ' leq ', s); s = re.sub(NL + r'ge' + NR, ' geq ', s); s = re.sub(NL + r'ne' + NR, ' != ', s)
    s = re.sub(NL + r'rm(?=[A-Za-z])', 'rm ', s)
    s = re.sub(NL + r'bar\s*\{', 'overline {', s)
    s = re.sub(NL + r'sim(?=[a-z])', 'sim ', s)
    s = re.sub(NL + r'(subset|supset|notin|cap|cup)(?=[A-Za-z0-9])', r'\1 ', s)
    s = re.sub(r'(?<![A-Za-z])times(?=sqrt|[a-z]\()', 'times ', s)
    s = re.sub(r'\s*' + NL + r'(over|times)' + NR + r'\s*', r' \1 ', s)
    s = re.sub(r'(?<=[0-9)}])\s*(sqrt|pi|DEG|cdot)' + NR, r' \1', s)
    s = re.sub(r'\^\s*-\s*1(?![0-9])', '^{-1}', s)
    s = re.sub(r'\^\s*C' + NR, '^{∁}', s)
    s = re.sub(r'(=|<|>|\bleq\b|\bgeq\b)\s*-\s*(?!>)', r'\1 it-', s)
    s = s.replace('it-{', 'it- {')
    # 중괄호 짝: cases 닫는 } 빠짐, 남는 } 하나
    if s.count('{') - s.count('}') == 1 and 'cases{' in s and not s.rstrip().endswith('={'): s = s.rstrip() + '}'
    s = s.replace('{5}over{2}sqrt{3}} RIGHT', '{5}over{2}sqrt{3} RIGHT').replace('{5} over {2} sqrt{3}} RIGHT', '{5} over {2} sqrt{3} RIGHT')
    s = re.sub(r'\s+', ' ', s).strip()
    return s if s != re.sub(r'\s+', ' ', o).strip() else o

z = zipfile.ZipFile(SRC); infos = z.infolist(); f = {i.filename: z.read(i.filename) for i in infos}
name = 'Contents/section%d.xml' % SEC
sec = etree.fromstring(f[name])
eqs = []
for nt in sec.iter(HP + 'endNote'):
    for e in nt.iter(HP + 'equation'):
        sc = e.findtext(HP + 'script') or ''
        new = fix(sc)
        if new != sc: eqs.append((e, sc, new))
SZ = eq_sizes(sorted({n for _, _, n in eqs}))
for e, old, new in eqs:
    e.find(HP + 'script').text = new
    base = int(e.get('baseUnit')); W, H, BL = SZ[new]
    s = e.find(HP + 'sz'); s.set('width', str(round(W * base / 1000))); s.set('height', str(round(H * base / 1000))); e.set('baseLine', str(BL))
    print(repr(old), '→', repr(new))
f[name] = etree.tostring(sec, xml_declaration=True, encoding='UTF-8', standalone=True)
with zipfile.ZipFile(OUT, 'w') as zo:
    for i in infos:
        zo.writestr(i, f[i.filename], compress_type=zipfile.ZIP_STORED if i.filename == 'mimetype' else zipfile.ZIP_DEFLATED)
print('고친 수식', len(eqs))
