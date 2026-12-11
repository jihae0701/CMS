# -*- coding: utf-8 -*-
"""수능특작 미적분Ⅰ: 남은 수식 표기·오류 고치기(손으로 친 해설 등)
    python3 m_fix.py 단원번호 입력.hwpx 출력.hwpx"""
import sys, re, html, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

U = int(sys.argv[1]); src, out = sys.argv[2], sys.argv[3]
eqstyle.DEFER = True
f = Fix(src)
FN = r'[a-zA-Z](?:`?\'|`?\s*prime)?\s*\([^()]*\)'      # f(x), g(1), f`'(a)


def gen(s):
    t = s
    t = re.sub(r'\blim_\{', 'lim _{', t)
    t = re.sub(r'\bit\s*(?=`->`)', '', t)                                   # x it `->` 0 → x `->` 0
    t = re.sub(r'\b(CAP|CUP|SUBSET|NSUBSET)\b', lambda m: m.group(1).lower(), t)
    t = re.sub(r'over \{([a-zA-Z])\}\s*(\([^()]*\))', r'over {\1\2}', t)      # {…} over {f}(x) → over {f(x)}
    t = re.sub(r'(?<![\w)}])\s*(' + FN + r')\s+over\s+(' + FN + r')', r' {\1} over {\2}', t)   # g(x) over f(x)
    t = re.sub(r'(?<![\w)}])\s*(' + FN + r')\s+over\s+\{', r' {\1} over {', t)               # f(a) over {a-3}
    t = re.sub(r'(?<![\w}])(\d+)\s+over\s+(\d+)(?![\w{.])', r'{\1} over {\2}', t)            # 3 over 4
    t = re.sub(r'(?<![\w}])(\d+)\s+over\s+(sqrt\s*\{[^{}]*\})', r'{\1} over {\2}', t)         # 1 over sqrt {2}
    t = re.sub(r'\|\s*\^\s*(\d)\b', r'| ^{\1}', t)
    t = re.sub(r'=it-', '= it-', t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


EXACT = {
    # 1단원
    '{overline {rm PI}}=overline {rm IQ}=t': 'overline {rm P I}=overline {rm IQ}=t',
    'rm PI Q': 'rm P I Q',
    '= { 2 LEFT ( {1} over {2} a + {7} over {5} RIGHT ) } over {1 over 2 a + {7} over {5}}': '= {2 LEFT ( {1} over {2} a+ {7} over {5} RIGHT )} over {{1} over {2} a+ {7} over {5}}',
    '2= 5 over 18a': '2= {5} over {18} a',
    '0nin B': '0 notin B',
    'lim _{x `->` 0} {f LEFT ( x+1 RIGHT )} = lim _{t `->` 1} {f} LEFT ( t RIGHT )': 'lim _{x `->` 0} f LEFT ( x+1 RIGHT ) = lim _{t `->` 1} f LEFT ( t RIGHT )',
    '= lim _{s `->` 2-} {f LEFT ( s ^{2} -s RIGHT )} =2': '= lim _{s `->` 2-} LEFT ( s ^{2} -s RIGHT ) =2',
    '= lim _{u `->` 2+} {f LEFT ( u ^{2} +u RIGHT )} =6': '= lim _{u `->` 2+} LEFT ( u ^{2} +u RIGHT ) =6',
    'lim _{x `->` 1+} {f LEFT ( x+1 RIGHT ) g} LEFT ( x RIGHT ) =6 TIMES `g LEFT ( 1 RIGHT ) =6 LEFT ( a+2 RIGHT )': 'lim _{x `->` 1+} f LEFT ( x+1 RIGHT ) g LEFT ( x RIGHT ) =6 TIMES g LEFT ( 1 RIGHT ) =6 LEFT ( a+2 RIGHT )',
    'lim _{x `->` -1+} {``f LEFT ( 1-x RIGHT ) g LEFT ( x RIGHT ) =} lim _{x `->` 1+} {``f LEFT ( x+1 RIGHT ) g LEFT ( x RIGHT )}': 'lim _{x `->` -1+} f LEFT ( 1-x RIGHT ) g LEFT ( x RIGHT ) = lim _{x `->` 1+} f LEFT ( x+1 RIGHT ) g LEFT ( x RIGHT )',
    '= LEFT { g LEFT ( 2 RIGHT ) RIGHT } ^{2} =16': 'LEFT { g LEFT ( 2 RIGHT ) RIGHT } ^{2} =16',
    # 2단원
    'f(4) = 3a over 2 = it-6': 'f(4)= {3a} over {2} = it-6',
    # 3단원
    'lim _{t `->` x} {f(t)-f(x)} over {t ^{2} -x ^{2}}=lim _{t `->` x} LEFT ({f(t)-f(x) over t-x}times{1 over t+x}RIGHT )': 'lim _{t `->` x} {f(t)-f(x)} over {t ^{2} -x ^{2}} = lim _{t `->` x} LEFT ( {f(t)-f(x)} over {t-x} times {1} over {t+x} RIGHT )',
    # 4단원
    'lim _{x `->` 0-}{f(x) = lim _{x `->` 0+}{f(x) =f(0)}}': 'lim _{x `->` 0-} f(x)= lim _{x `->` 0+} f(x)=f(0)',
    'lim _{x `->` 0-} {f(x)= lim _{x `->` 0-} {g(x)= lim _{x `->` 0-} {(-x ^{2} +ax+b)=b}}}': 'lim _{x `->` 0-} f(x)= lim _{x `->` 0-} g(x)= lim _{x `->` 0-} (-x ^{2} +ax+b)=b',
    '=lim _{x `->` 0+ } {(x ^{3} +cx -2 left|x-c right} ) = it-2c}': '= lim _{x `->` 0+} (x ^{3} +cx-2 LEFT | x-c RIGHT | )= it-2c',
    'p+q= it- 2b over 3a': 'p+q= it- {2b} over {3a}',
    'pq = c over 3a': 'pq= {c} over {3a}',
    'y= LEFT ( x-t _ RIGHT ) ^{3} -3 LEFT ( x-t RIGHT )': 'y= LEFT ( x-t RIGHT ) ^{3} -3 LEFT ( x-t RIGHT )',
    # 5단원
    '{1} over {7} x ^{2} LEFT ( x-7 ^ RIGHT ) =0': '{1} over {7} x ^{2} LEFT ( x-7 RIGHT ) =0',
}


def u1(s):
    """1단원 35 손으로 친 분수: 1 over 2t = 1/(2t), 3 over 4 LEFT(…) 등"""
    s = re.sub(r'(?<![\w}])1\s+over\s+(\d)t\b', r'{1} over {\1t}', s)
    s = re.sub(r'\{3 over 4 LEFT', '{{3} over {4} LEFT', s)
    return s


def fix(s):
    t = re.sub(r'  +', ' ', s).strip()
    t = EXACT.get(t, t)
    if U == 1:
        t = u1(t)
    t = gen(t)
    t = EXACT.get(t, t)
    return t if t != re.sub(r'  +', ' ', s).strip() else s


n = f.eq_map(fix, tag='수식 고침')
print('수식 고침', n)

# ---- 수식 속 한글을 글자로 나누기: 수식 하나를 '글⟦수식⟧…'로
SPLIT = {
    'LEFT ( 분모 RIGHT ) `->` 0': '(분모)⟦`->` 0⟧',
    'LEFT ( 분자 RIGHT ) `->` 0': '(분자)⟦`->` 0⟧',
    'g LEFT ( x RIGHT ) =x LEFT ( ax+b RIGHT ) ~ LEFT ( a neq 0,~a,~b는상수 RIGHT )': '⟦g LEFT ( x RIGHT ) =x LEFT ( ax+b RIGHT )⟧ (⟦a neq 0⟧, ⟦a,~b⟧는 상수)',
    'g LEFT ( x RIGHT ) =x ^{2} +ax+2` LEFT ( a는~상수 RIGHT )': '⟦g LEFT ( x RIGHT ) =x ^{2} +ax+2⟧ (⟦a⟧는 상수)',
    '3 TIMES LEFT ( 정수 RIGHT )': '⟦3 TIMES⟧(정수)',
    '2 TIMES LEFT ( 정수 RIGHT )': '⟦2 TIMES⟧(정수)',
    'f LEFT ( x RIGHT ) =x ^{3} +ax ^{2} +bx+1` LEFT ( a,~b는상수 RIGHT )': '⟦f LEFT ( x RIGHT ) =x ^{3} +ax ^{2} +bx+1⟧ (⟦a,~b⟧는 상수)',
    'f(x)=kx ^{3} ` LEFT ( k>0,~k는상수 RIGHT )': '⟦f(x)=kx ^{3}⟧ (⟦k>0⟧, ⟦k⟧는 상수)',
    'h LEFT ( x RIGHT ) = LEFT ( x+a RIGHT ) ^{2} LEFT ( x-1 RIGHT ) LEFT ( x+b RIGHT ) ` LEFT ( b는~상수 RIGHT )': '⟦h LEFT ( x RIGHT ) = LEFT ( x+a RIGHT ) ^{2} LEFT ( x-1 RIGHT ) LEFT ( x+b RIGHT )⟧ (⟦b⟧는 상수)',
}


def neweq(tmpl, script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


cnt = 0
for m in reversed(list(EQEL.finditer(f.x))):
    sm = H.SC.search(m.group(0))
    if not sm:
        continue
    sc = re.sub(r'  +', ' ', html.unescape(sm.group(2))).strip()
    if sc in SPLIT:
        rep = ''.join(('</hp:t>' + neweq(m.group(0), pc) + '<hp:t>') if i % 2 else eqstyle.esc(pc) for i, pc in enumerate(re.split(r'⟦(.*?)⟧', SPLIT[sc])))
        f.x = f.x[:m.start()] + '<hp:t>' + rep + '</hp:t>' + f.x[m.end():]; cnt += 1
f.x = f.x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear()
print('한글 나눔', cnt)

# ---- 단원별 글자
if U == 1:
    f.para(25, 'q', '실수', '   ⟦LEFT { a left| lim _{x `->` a} {f(x)+2x+1} over {f(x)+x} = {3} over {2} ,~a⟧는 실수⟦it RIGHT } = LEFT { -1,~0 RIGHT }⟧')
    f.raw(39, 'sol', '-이므로', '이므로')
    f.eq(39, 'sol', 's `->` 2', 's `->` 2-')
if U == 5:
    f.merge(32, 'sol', '갖')
    f.x = re.sub(r'(갖</hp:t>(?:(?!</hp:p>).){0,300}?)<hp:run charPrIDRef="\d+"><hp:t> </hp:t></hp:run>', r'\1', f.x, count=1, flags=re.S); H._PCACHE.clear()

f.x = eqstyle.flush(f.x)
f.save(out)
print(out, f.log[-6:])
