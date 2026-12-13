# 확통 5단원 7번·28번 빠진 확률질량함수 식 다시 넣기 (해설에서 복원)
import sys, re, zipfile, os, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle
eqstyle.DEFER = True
src, dst = sys.argv[1], sys.argv[2]
EQ7 = 'rm P it (X = x)=a(5-x) ( x = 1,~2,~3,~4)'
EQ28 = 'rm P it (X = x)=a LEFT ( {it}_{3} rm H _{it x} - {it}_{2} rm H _{it x} RIGHT ) it ( x = 1,~2,~3,~CDOTS ,~n)'
z = zipfile.ZipFile(src); s = z.read('Contents/section0.xml').decode()
tmpl = re.search(r'<hp:equation id="\d+"[^>]*>(?:(?!</hp:equation>).)*?<hp:script>rm P it \(X = x\)= \{a\} over \{x \^\{2\} \+1\}[^<]*</hp:script></hp:equation>', s, flags=re.S).group(0)
ids = set(re.findall(r' id="(\d+)"', s))
def neweq(script):
    while True:
        n = str(random.randint(1100000000, 1999999999))
        if n not in ids: ids.add(n); break
    e = re.sub(r'id="\d+"', 'id="%s"' % n, tmpl, count=1)
    return re.sub(r'<hp:script>[^<]*</hp:script>', '<hp:script>%s</hp:script>' % script, e)
ens = [m for m in re.finditer(r'<hp:endNote\b.*?</hp:endNote>', s, re.S)]
# 뒤(28번)부터
e = ens[27].end(); old = '의 확률질량함수가<hp:lineBreak/>이다. </hp:t>'
i = s.index(old, e); assert i - e < 4000
s = s[:i] + '의 확률질량함수가 <hp:lineBreak/>  </hp:t>' + neweq('PMF28') + '<hp:t><hp:lineBreak/>이다. </hp:t>' + s[i + len(old):]
e = ens[6].end(); old = '의 확률질량함수가 </hp:t>'
i = s.index(old, e); assert i - e < 4000
s = s[:i] + '의 확률질량함수가 <hp:lineBreak/>  </hp:t>' + neweq('PMF7') + '<hp:t/>' + s[i + len(old):]
zo = zipfile.ZipFile(dst + '.a', 'w')
for it in z.infolist():
    d = z.read(it.filename)
    if it.filename == 'Contents/section0.xml': d = s.encode()
    zo.writestr(it, d, compress_type=it.compress_type)
zo.close()
def rule(t):
    if t == 'PMF7': return EQ7
    if t == 'PMF28': return EQ28
    return t.replace(' kP(X=k)', ' k rm P it (X=k)')
f = Fix(dst + '.a'); print('수식', f.eq_map(rule, tag='u5pmf')); f.save(dst); os.remove(dst + '.a'); print(dst, f.log)
