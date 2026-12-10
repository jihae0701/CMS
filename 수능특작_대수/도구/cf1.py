# -*- coding: utf-8 -*-
"""수능특작 대수 1. 지수와 로그 — 내용·표기 고치기"""
import sys, re, html
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

src, out = sys.argv[1], sys.argv[2]
f = Fix(src)

# ---------- 1. 문서 전체 수식 스크립트 정리
EXACT = {
    # 예제 1·3·4·5
    'beta ^2 +gamma^2 over alpha': '{beta ^{2} +gamma ^{2}} over {alpha}',
    'x= log_2 ``3 `,~ 2^y =24': 'x=log _{2} 3,~2 ^{y} =24',
    'log_a ``b ``:``log_bc ``ac= 2log_a `` bc ``:``5': 'log _{a} b`:`log _{bc} ac=2log _{a} bc`:`5',
    '5 over 2 log_a ``b - log_a ``c': '{5} over {2} log _{a} b-log _{a} c',
    'log ``2 = 0.3010': 'log`2=0.3010',
    '2 sqrt { 2}': '2 sqrt {2}',
    'log root {5} of { 500}': 'log root {5} of {500}',
    'alpha times 2^{- 5 over 4}': 'alpha times 2 ^{- {5} over {4}}',
    # 30: 선지
    # 36
    '–2 ^{{n} over {3}}': '-2 ^{{n} over {3}}',
    '(-1`,~2 ^{5} )`,~(-2`,~2 ^{4} )`,~(-2 ^{2} `,~2 ^{3} `)`,~(-2 ^{3} `,~2 ^{2} `)`,~2 ^{4} `,~2)`,~': '(-1,~2 ^{5} ),~(-2,~2 ^{4} ),~(-2 ^{2} ,~2 ^{3} ),~',
    '(-(-2 ^{5} `,~1)': '(-2 ^{3} ,~2 ^{2} ),~(-2 ^{4} ,~2),~(-2 ^{5} ,~1)',
    # 37
    'rm {1} over {2} log _{it 2n} m+ {1} over {2} log _{it 2n} (m+1) TIMES rm log _{it m+1} m= {3} over {2}': '{1} over {2} log _{2n} m+ {1} over {2} log _{2n} (m+1) TIMES log _{m+1} m= {3} over {2}',
    'rm {1} over {2} log _{it 2n} m+ {1} over {2} log _{it 2n} m= {3} over {2}': '{1} over {2} log _{2n} m+ {1} over {2} log _{2n} m= {3} over {2}',
    # 24
    'k=1,`m=2 ^{9} ,': 'k=1,~m=2 ^{9}',
    'k=1,`m=2 ^{2} ,': 'k=1,~m=2 ^{2}',
    'm+n` GEQ ``6': 'm+n GEQ 6',
    # 20
    '=`-80`log` {10} over {2}': '= it-80`log` {10} over {2}',
    '=-`80(`log`10`-log`2)': '= it-80(log`10-log`2)',
    # 31
    'A _{m} =`left{x vert `0`<`x`leq`100': 'A _{m} = LEFT { x left| 0<x leq 100',
    # 33
    '5`': '5',
    # 43
    '3 TIMES S``^{2}': '3 TIMES S ^{2}',
}


def geo(s):
    s = re.sub(r'\{bar\{\s*`?\s*rm\s*`?\s*([A-Z]+)\s*\}\}', r'overline {rm \1}', s)
    s = re.sub(r'(?<![A-Za-z])(?:rm|RM)\s*(?=\{|=|ANGLE|bar|$)', '', s)
    s = re.sub(r'^RM', '', s)
    s = re.sub(r'\{bar\{([A-Z]+)\}\}', r'overline {rm \1}', s)
    s = re.sub(r'bar\{([A-Z]+)\}', r'overline {rm \1}', s)
    s = re.sub(r'ANGLE\s*([A-Z]{3})', r'angle {rm \1}', s)
    s = re.sub(r'\s*˚', '^{circ}', s)
    s = re.sub(r'\s*DEG\b\s*', '^{circ}', s)
    s = re.sub(r'\b(tan|sin|cos)(\d)', r'\1 \2', s)
    s = re.sub(r'overline \{rm ([A-Z]+)\}\s*\^\{2\}', r'{overline {rm \1}} ^{2}', s)   # 선분의 제곱
    return s.strip()


def glob(s):
    t = re.sub(r' {2,}', ' ', s).strip()
    if t in EXACT:
        return EXACT[t]
    t = t.replace('log _{{}^{6}}', 'log _{6}')
    t = re.sub(r'\{(\d+)`\}', r'{\1}', t)
    t = t.replace('CDOTS it CDOTS', 'CDOTS CDOTS')
    if re.search(r'bar\{|ANGLE|˚|DEG|\bRM', t):
        t = geo(t)
    t = re.sub(r'`\s*,\s*~', ',~', t)         # 쉼표 뒤는 ~
    t = re.sub(r',`(?!\s*$)', ',~', t)
    return t


f.eq_map(glob, tag='전체 수식')

# 34: ⟦n⟧⟦=0⟧ → ⟦n=0⟧
m = re.search(r'(<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>)n(</hp:script></hp:equation>)<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>=0</hp:script></hp:equation>', f.x, re.S)
el = m.group(1) + 'n=0' + m.group(2); el = eqauto.resize(el, 'n=0', eqstyle.sizes(['n=0']))
f.x = f.x[:m.start()] + el + f.x[m.end():]; H._PCACHE.clear()

# ---------- 2. 글자
f.text_all('의 제곱근 중 양의 실수인 것을', '제곱근 중 양의 실수인 것을')   # 예제 2
f.text_all('선문', '선분')
f.text_all('㈎', '(가)'); f.text_all('㈏', '(나)'); f.text_all('㈐', '(다)')
for a, b in (('(iii)', '(ⅲ)'), ('(ii)', '(ⅱ)'), ('(iv)', '(ⅳ)'), ('(i)', '(ⅰ)')):
    f.text_all(a, b)
f.text_all('이때，', '이때,')
f.text_all('{다른 풀이 1}', '[다른 풀이 1]'); f.text_all('{다른 풀이 2}', '[다른 풀이 2]')
# 선지 번호 뒤 한 칸(기준 파일 '① ⟦…⟧')
f.x = re.sub(r'([①②③④⑤])</hp:t>(?=<hp:equation)', r'\1 </hp:t>', f.x)
f.x = re.sub(r'([①②③④⑤])(<hp:tab\b[^>]*/>)', r'\1 \2', f.x)   # (없음 대비)
H._PCACHE.clear()

# ---------- 3. 숫자·점 이름을 수식으로
f.tq(15, 'sol', '[정답] 100', '[정답] ⟦100⟧')
f.tq(15, 'sol', '하므로 100 이하의', '하므로 ⟦100⟧ 이하의')
f.tq(15, 'sol', '값은 1, 8, 27, 64이다.', '값은 ⟦1,~8,~27,~64⟧이다.')
f.para(15, 'sol', '1+8+27+64=100', '⟦1+8+27+64=100⟧')
f.tq(16, 'sol', '[정답] 5', '[정답] ⟦5⟧')
f.para(16, 'sol', '-3, -2, 2, 3, 4', '⟦-3,~-2,~2,~3,~4⟧')
f.tq(16, 'sol', '그 개수는 5이다.', '그 개수는 ⟦5⟧이다.')
f.para(18, 'q', '① 1', '① ⟦1⟧⇥② ⟦2⟧⇥③ ⟦3⟧')
f.para(18, 'q', '④ 4', '④ ⟦4⟧⇥⑤ ⟦5⟧')
f.tq(18, 'sol', '=5', '⟦=5⟧')
f.tq(20, 'sol', '따라서 -56<-55.92<-55이므로', '따라서 ⟦-56< it-55.92< it-55⟧이므로')
f.tq(20, 'sol', '값은 -56이다.', '값은 ⟦-56⟧이다.')
f.tq(21, 'sol', '짝수일 때 0, ', '짝수일 때 ⟦0⟧, ')
f.tq(21, 'sol', '홀수일 때 1이고, ', '홀수일 때 ⟦1⟧이고, ')
f.tq(21, 'sol', '짝수일 때 1, ', '짝수일 때 ⟦1⟧, ')
f.tq(21, 'sol', '홀수일 때 2이다.', '홀수일 때 ⟦2⟧이다.')
f.tq(21, 'sol', '경우는 1+2=3에서', '경우는 ⟦1+2=3⟧에서')
f.tq(21, 'sol', '이므로 2 이상 10 이하의 홀수', '이므로 ⟦2⟧ 이상 ⟦10⟧ 이하의 홀수')
f.tq(21, 'sol', '값은 3, 5, 7, 9이다.', '값은 ⟦3,~5,~7,~9⟧이다.')
f.para(21, 'sol', '3+5+7+9=24', '⟦3+5+7+9=24⟧')
f.tq(24, 'sol', '최솟값은 6이다.', '최솟값은 ⟦6⟧이다.')
f.raw(24, 'sol', '<hp:t> 즉 ', '<hp:t>, 즉 ')
f.tq(26, 'sol', '는 10 이하의', '는 ⟦10⟧ 이하의')
f.para(26, 'sol', '(2, 1), (4, 1)', '⟦(2,~1),~(4,~1),~(8,~1),~(1,~4),~(2,~4),~(8,~4)⟧')
f.tq(26, 'sol', '그 개수는 6이다.', '그 개수는 ⟦6⟧이다.')
f.tq(28, 'sol', '두 점 A(', '두 점 ⟦rm A⟧(')
f.tq(28, 'sol', '), B', '), ⟦rm B⟧')
f.para(30, 'q', '① ⟦(log _{6} 2) ^{2}⟧', '① ⟦(log _{6} 2) ^{2}⟧⇥② ⟦2(log _{6} 2) ^{2}⟧⇥③ ⟦3(log _{6} 2) ^{2}⟧')
f.para(30, 'q', '④ 4', '④ ⟦4(log _{6} 2) ^{2}⟧⇥⑤ ⟦5(log _{6} 2) ^{2}⟧')
f.tq(31, 'q', '2 이상의 자연수', '⟦2⟧ 이상의 자연수')
f.tq(31, 'q', '는 자연수}라 할 때', '는 자연수⟦it RIGHT }⟧라 할 때')
f.tq(31, 'q', '2 이상 100 이하의', '⟦2⟧ 이상 ⟦100⟧ 이하의')
f.tq(31, 'q', '합은 45이다.', '합은 ⟦45⟧이다.')
f.tq(31, 'sol', '5+6+7+8+9+10=45', '⟦5+6+7+8+9+10=45⟧')
f.tq(35, 'q', '2 이상의 자연수', '⟦2⟧ 이상의 자연수')

# 30: 점 이름(문제·해설)
PT = re.compile(r'(?<![A-Za-z가-힣\[])([A-Z]{1,4})(?![A-Za-z\]])')
for part in ('q', 'sol'):
    spans = H.region(f.x, 30, part)
    a, b = spans[0][0], spans[-1][1]
    seg = f.x[a:b]
    def tfix(mm):
        t = mm.group(1)
        if 'hp:' in t.replace('<hp:tab', '').replace('<hp:lineBreak', '') and '<' in t:
            pass
        return '<hp:t>' + PT.sub(lambda q: '\x02' + q.group(1) + '\x02', t) + '</hp:t>'
    seg2 = re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', tfix, seg)
    tmpl = EQEL.search(seg).group(0)
    import random
    def mk(q):
        sc = 'rm ' + q.group(1)
        el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda z: z.group(1) + str(random.randint(1000000000, 2100000000)) + z.group(2), tmpl, count=1)
        sm = H.SC.search(el); el = el[:sm.start(2)] + eqstyle.esc(sc) + el[sm.end(2):]
        return '</hp:t>' + eqauto.resize(el, sc, eqstyle.sizes([sc])) + '<hp:t>'
    seg2 = re.sub('\x02([A-Z]+)\x02', mk, seg2).replace('<hp:t></hp:t>', '')
    f.x = f.x[:a] + seg2 + f.x[b:]; H._PCACHE.clear()

# 36: '에서⟦' 띄우기
sp = H.region(f.x, 36, 'sol')[0]
k = f.x.find('에서</hp:t><hp:equation', sp[0], sp[1])
f.x = f.x[:k] + '에서 ' + f.x[k + 2:]; H._PCACHE.clear()

# ---------- 4. 문장 중간 끊긴 문단 잇기
f.merge(33, 'sol', '모두 ⟦1⟧보다')
f.merge(33, 'sol', 'neq b⟧로')
f.merge(33, 'sol', '정수가')
f.merge(44, 'sol', '⟦l⟧의 값에')
f.merge(44, 'sol', '⟦p=1⟧,')

f.save(out)
for l in f.log:
    print(l)
