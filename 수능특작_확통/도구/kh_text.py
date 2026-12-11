# -*- coding: utf-8 -*-
"""확통: 문제·해설 글 속 숫자·영문자를 수식으로 (autoconv.convert를 확통에 맞게)
    python3 kh_text.py 입력.hwpx 출력.hwpx [기록.txt]
- 숫자 덩어리 '1, 3, 5', '1+8=9', '(2, 1)' → 수식(쉼표 ,~)
- 영문 대문자 1~2자(사건 A, 확률변수 X) → 그대로 기울임 수식, '점 P'는 rm P
- 영문 소문자 한 자(a, n) → 수식
- (i)·(ii)·(iii)·(iv) → (ⅰ)·(ⅱ)·(ⅲ)·(ⅳ)
- 건너뜀: 누름틀(○○ 대비), '예제 n', '[Step n]', 'n년'·'n 대비'·'n학년도', 문단 맨 앞 '(n)'
- 새 수식이 앞뒤 수식과 바로 붙으면 합침"""
import sys, re, html, random, os
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import hwpxedit as H, eqauto, eqstyle
import autoconv as A

A.PTN = r'(?<![A-Za-z가-힣\[ⅰ-ⅻ])[A-Z]{1,2}(?![A-Za-z\]])(?:\s*%s)?' % A.PAREN
A.TOKEN = re.compile(r'(?P<pt>%s)|(?P<par>%s(?:\s*,\s*%s)*)|(?P<num>(?:^[=<>]\s*)?(?<![0-9A-Za-z_.])(?<![ⅰ-ⅻ])(?<![ⅰ-ⅻ]-)(?<!참고 )(?<!풀이 )%s(?![0-9A-Za-z_.])|(?<![A-Za-z가-힣ⅰ-ⅻ])[a-z](?![A-Za-z]))' % (A.PTN, A.PAREN, A.PAREN, A.LIST))
_script = A.script_of


def script_of(v, kind):
    s = _script(v, 'num' if kind == 'pt' else kind)
    return s


A.script_of = script_of
A.skip_spans = lambda x: [(m.start(), x.find('<hp:fieldEnd', m.start())) for m in re.finditer(r'<hp:fieldBegin\b', x)]

src, out = sys.argv[1], sys.argv[2]
eqstyle.DEFER = True
f = Fix(src)
x = f.x
x = re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', lambda m: '<hp:t>' + re.sub(r'\((iii|ii|iv|i)-(\d)', lambda q: '(' + {'i': 'ⅰ', 'ii': 'ⅱ', 'iii': 'ⅲ', 'iv': 'ⅳ'}[q.group(1)] + '-' + q.group(2), re.sub(r'\{(참고|다른 풀이(?: \d)?)\}', r'[\1]', re.sub(r'\{(참고|다른 풀이)\}\s*(\d)', r'[\1 \2]', m.group(1)))) + '</hp:t>', x)
for a, b in (('(iii)', '(ⅲ)'), ('(ii)', '(ⅱ)'), ('(iv)', '(ⅳ)'), ('(vi)', '(ⅵ)'), ('(v)', '(ⅴ)'), ('(i)', '(ⅰ)')):
    x = A.text_all(x, a, b)

# 건너뛸 낱말 앞뒤: convert 안의 before 검사에 더해, 결과에서 되돌림
ens = H.endnotes(x)
first = H.inner_para(x, ens[0][0])[0]
log = []
x, k = A.convert(x, [(first, len(x))], log)
# 되돌리기: '예제 ⟦2⟧', '⟦2015⟧ 대비', '⟦2014⟧년', 'Step ⟦1⟧', 'Level ⟦1⟧'
EQ1 = r'<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>([^<]*)</hp:script></hp:equation>'
x = re.sub(r'((?:예제|Step|STEP|Level|LEVEL|유형)\s*</hp:t>)' + EQ1 + r'(<hp:t>)', lambda m: m.group(1)[:-len('</hp:t>')] + html.unescape(m.group(2)) + '', x, flags=re.S)
x = re.sub(r'<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>(-?\d{4})</hp:script></hp:equation>(?=(?:</hp:run><hp:run[^>]*>)?<hp:t>\s*(?:대비|년|학년도))', lambda m: '<hp:t>' + m.group(1) + '</hp:t>', x, flags=re.S)
x = re.sub(r'(점\s*</hp:t>' + EQ1[:EQ1.index('([^<]*)')] + r')([A-Z])(</hp:script>)', r'\1rm \2\3', x, flags=re.S)
x = re.sub(r'\[(참고|다른 풀이)\]?</hp:t>(?:</hp:run><hp:run[^>]*>)?<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>\s*(\d)\s*\]?\s*</hp:script></hp:equation>', r'[\1 \2]</hp:t>', x, flags=re.S)
x, k3 = A.merge_new(x, log)
f.x = x; H._PCACHE.clear()
f.x = eqstyle.flush(f.x)
f.save(out)
if len(sys.argv) > 3:
    open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(log))
print(out, '글→수식', k, '합침', k3)
