# 확통 3단원 예제 2~4 정답 넣기 + 예제 속 붙어 쓴 수식 고침
import sys, re, zipfile, os, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle
eqstyle.DEFER = True
src, dst = sys.argv[1], sys.argv[2]
def rule(s):
    t = s.strip()
    m = re.fullmatch(r'(\d+)\s*over\s*(\d+)', t)
    if m: return '{%s} over {%s}' % m.groups()
    return {'q over {p}': '{q} over {p}', 'ab ge0': 'ab GEQ 0', 'f(1)f(3)ge f(5)': 'f(1)f(3) GEQ f(5)'}.get(t, s)
f = Fix(src); print('수식', f.eq_map(rule, tag='u3ex')); f.save(dst + '.a')
z = zipfile.ZipFile(dst + '.a'); s = z.read('Contents/section0.xml').decode()
tmpl = re.search(r'<hp:equation id="\d+"[^>]*>(?:(?!</hp:equation>).)*?<hp:script>\d\d</hp:script></hp:equation>', s, flags=re.S).group(0)
ids = set(re.findall(r' id="(\d+)"', s))
def neweq(script):
    while True:
        n = str(random.randint(1100000000, 1999999999))
        if n not in ids: ids.add(n); break
    e = re.sub(r'id="\d+"', 'id="%s"' % n, tmpl, count=1)
    return re.sub(r'<hp:script>\d\d</hp:script>', '<hp:script>%s</hp:script>' % script, e)
LS = '<hp:linesegarray><hp:lineseg textpos="0" vertpos="0" vertsize="1100" textheight="1100" baseline="935" spacing="660" horzpos="0" horzsize="28323" flags="393216"/></hp:linesegarray>'
def block(ans):
    empty = '<hp:p id="0" paraPrIDRef="32" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="36"/>%s</hp:p>' % LS
    if ans in '①②③④⑤':
        body = '<hp:run charPrIDRef="36"><hp:t>정답 : </hp:t></hp:run><hp:run charPrIDRef="25"><hp:t>%s</hp:t></hp:run>' % ans
    else:
        body = '<hp:run charPrIDRef="36"><hp:t>정답 : </hp:t>%s<hp:t/></hp:run>' % neweq(ans)
    return empty + '<hp:p id="0" paraPrIDRef="43" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">%s%s</hp:p>' % (body, LS)
ANS = {2: '⑤', 3: '22', 4: '④'}
for k in (4, 3, 2):            # 뒤에서부터
    i = s.find('예제 %d' % k); a = s.rfind('<hp:tbl ', 0, i)
    depth = 0
    for m in re.finditer(r'<hp:tbl\b|</hp:tbl>', s[a:]):
        depth += 1 if m.group(0) == '<hp:tbl' else -1
        if depth == 0: b = a + m.end(); break
    t = s[a:b]
    j = t.rfind('<hp:cellAddr colAddr="0" rowAddr="1"/>')
    assert '정답' not in t, k
    k2 = t.rfind('</hp:subList>', 0, j)
    t = t[:k2] + block(ANS[k]) + t[k2:]
    s = s[:a] + t + s[b:]
zo = zipfile.ZipFile(dst, 'w')
for it in z.infolist():
    d = z.read(it.filename)
    if it.filename == 'Contents/section0.xml': d = s.encode()
    zo.writestr(it, d, compress_type=it.compress_type)
zo.close(); os.remove(dst + '.a'); print(dst, f.log)
