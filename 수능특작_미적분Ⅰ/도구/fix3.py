# -*- coding: utf-8 -*-
"""새 규칙 2차: ㉠ 나눔, vert → left| right|, 글자 { } → LEFT { RIGHT }, lbrace/rbrace, PREC/SUCC, 낱개 오류
    python3 fix3.py 과목(d|m) 단원 입력.hwpx 출력.hwpx"""
import sys, re, html, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

SUBJ, U, src, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
eqstyle.DEFER = True
f = Fix(src)
N = lambda s: re.sub(r'\s+', ' ', s).strip()


def scr(el):
    sm = H.SC.search(el)
    return N(html.unescape(sm.group(2))) if sm else None


def neweq(tmpl, script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def render(tmpl, markup):
    return ''.join(('</hp:t>' + neweq(tmpl, pc) + '<hp:t>') if i % 2 else eqstyle.esc(pc)
                   for i, pc in enumerate(re.split(r'⟦(.*?)⟧', markup)))


def clean():
    f.x = f.x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear()


def seq(s1, pre, endtxt, markup, want=1):
    """스크립트 s1 수식(바로 앞 글자 pre)부터 뒤 글 endtxt까지를 markup으로. endtxt None이면 수식 끝까지"""
    hits = []
    for m in EQEL.finditer(f.x):
        if scr(m.group(0)) == N(s1) and f.x[:m.start()].endswith(eqstyle.esc(pre) + '</hp:t>'):
            hits.append(m)
    assert len(hits) == want, (s1, pre, len(hits))
    for m in reversed(hits):
        p = m.start() - len('</hp:t>') - len(eqstyle.esc(pre))
        if endtxt is None:
            e = m.end(); tail = '</hp:t>'
        elif endtxt.startswith('EQ:'):
            e2 = [q for q in EQEL.finditer(f.x, m.end()) if scr(q.group(0)) == N(endtxt[3:])][0]
            e = e2.end(); tail = '</hp:t>'
        else:
            e = m.end()
            while True:
                e = f.x.find(eqstyle.esc(endtxt), e + 1); assert e > 0
                k = f.x.rfind('<', 0, e)
                if f.x.startswith('<hp:t>', k) or f.x.startswith('<hp:lineBreak', k):
                    break
            e += len(eqstyle.esc(endtxt)); tail = ''
        assert '</hp:run>' not in f.x[p:e], s1
        f.x = f.x[:p] + render(m.group(0), markup) + tail + f.x[e:]
    clean(); f.log.append(('seq', s1, len(hits)))


# ── 1. 낱개: 글자 중괄호로 쓴 조건제시법, 글자 속 수식 조각
if SUBJ == 'm' and U == 4:
    seq('k`vert`k', '{', '극값이다.}', '⟦LEFT { k left| k⟧는 함수 ⟦f(x)⟧의 극값이다.⟦it RIGHT }⟧')
    seq('0', '(ⅲ) a>', None, '(ⅲ) ⟦a>0⟧')

# ── 2. 글자 { ⟦X⟧ } → ⟦LEFT { X RIGHT }⟧ (수식 하나 또는 둘)
BR = re.compile(r'\{</hp:t>((?:</hp:run><hp:run charPrIDRef="\d+">)?)((?:<hp:equation\b(?:(?!</hp:equation>).)*</hp:equation>){1,2})((?:</hp:run><hp:run charPrIDRef="\d+">)?)<hp:t>\}', re.S)
nb = 0
while True:
    m = BR.search(f.x)
    if not m:
        break
    els = EQEL.findall(m.group(2))
    ss = [scr(e) for e in els]
    if len(ss) == 2:
        assert ss[1] == 'n', ss          # 수열 {⟦b _{n}⟧⟦n⟧} → 군더더기 n
        ss = ss[:1]
    f.x = f.x[:m.start()] + '</hp:t>' + m.group(1) + neweq(els[0], 'LEFT { ' + ss[0] + ' RIGHT }') + m.group(3) + '<hp:t>' + f.x[m.end():]
    nb += 1
clean(); print('글자 중괄호', nb)

# 이어 붙은 lim 수식 합치기: ⟦lim _{…}⟧⟦LEFT { … RIGHT }⟧(⟦=…⟧)
LM = re.compile(r'(<hp:equation\b(?:(?!</hp:equation>).)*</hp:equation>)(?:</hp:run><hp:run charPrIDRef="\d+">)?(<hp:equation\b(?:(?!</hp:equation>).)*</hp:equation>)', re.S)
nm = 0
pos = 0
while True:
    m = LM.search(f.x, pos)
    if not m:
        break
    a, b = scr(m.group(1)), scr(m.group(2))
    if a and b and re.search(r'\blim _\{[^{}]*\}$', a) and b.startswith('LEFT {'):
        f.x = f.x[:m.start()] + neweq(m.group(1), a + ' ' + b) + f.x[m.end():]; nm += 1
        pos = m.start()
    else:
        pos = m.start() + len(m.group(1))
H._PCACHE.clear(); print('lim 합침', nm)
if SUBJ == 'm' and U == 2:
    seq('A=', '집합 ', '}', '⟦A= LEFT { -3,~-2,~-1,~1,~2,~3 RIGHT }⟧')
if SUBJ == 'm' and U == 6:
    f.x, k = re.subn(r'(RIGHT \| dx\}</hp:script>(?:(?!</hp:equation>).)*</hp:equation>)<hp:t>\}', r'\1<hp:t>', f.x, count=1, flags=re.S); assert k == 1
if SUBJ == 'm' and U == 5:
    seq("t`vert`g'(t)=0", '{', 'EQ:LEFT { t`vert`t GEQ 1 RIGHT }', "⟦LEFT { t left| g'(t)=0,~t⟧는 실수⟦it RIGHT } = LEFT { 0 RIGHT } cup LEFT { t left| t GEQ 1 RIGHT }⟧")


# ── 3. 스크립트 규칙
CPB = re.compile(r'(\bP\s*(?:LEFT\s*)?\(\s*(?!\||vert\b|left\b|LEFT\b)[^()|]*?)\s*(?:\||\bvert\b)\s*(?=[^()|]*\))')
ODD = []


def vert(t):
    t = re.sub(r'\bleft\s*vert(?![A-Za-z])\s*', 'left| ', t)
    t = re.sub(r'\s*\bright\s*vert(?![A-Za-z])', ' right|', t)
    t = CPB.sub(lambda m: m.group(1) + ' \u27eaV\u27eb ', t)      # 조건부확률 P(B|A) → P(B vert A)
    vs = [v for v in re.finditer(r'[`~\s]*(?:(?<![A-Za-z])vert(?![A-Za-z])|\|)[`~\s]*', t)
          if not re.search(r'\b(left|right|LEFT|RIGHT)\s*$', t[:v.start()] + re.match(r'[`~\s]*', t[v.start():]).group(0))]
    if vs:
        setb = bool(re.search(r'LEFT \{|lbrace', t))
        if setb and len(vs) % 2 == 1:
            v = vs[0]
            t = t[:v.start()] + ' left| ' + t[v.end():]
        elif len(vs) % 2:
            ODD.append(t)
        else:
            for i, v in reversed(list(enumerate(vs))):
                t = t[:v.start()] + (' left| ' if i % 2 == 0 else ' right| ') + t[v.end():]
    return t.replace('\u27eaV\u27eb', 'vert')


EXACT = {
    'd= {{-a _{1} +root{a _{1} ^{2} +32} } over {16} ~~ CDOTS CDOTS㉠}': 'd= {-a _{1} + sqrt {a _{1} ^{2} +32}} over {16} cdots cdots ㉠',
    'f(x)=vert`x`vert^{3-6} x ^{2}+9 vert`x`vert': 'f(x)= left| x right| ^{3} -6x ^{2} +9 left| x right|',
    'y=(vert`x`vert-1)^{2(x+2)}': 'y= LEFT ( left| x right| -1 RIGHT ) ^{2} (x+2)',
}


def rule(s):
    t = N(s)
    t = EXACT.get(t, t)
    t = t.replace('roota', 'sqrt {a}')
    if re.search(r'\b(PREC|SUCC)\b', t):
        t = re.sub(r'\bPREC\b', '<', t); t = re.sub(r'\bSUCC\b', '>', t)
        t = re.sub(r'([<>]) ?-', r'\1 it-', t)
    t = re.sub(r'^rm (?=\d)', '', t)
    t = t.replace('’', ' prime ')
    t = re.sub(r'\bLEFT\s*\|', 'left|', t); t = re.sub(r'\bRIGHT\s*\|', 'right|', t)
    lb, rb = len(re.findall(r'\blbrace\b', t)), len(re.findall(r'\brbrace\b', t))
    if lb == rb:
        t = re.sub(r'\blbrace\b', 'LEFT {', t); t = re.sub(r'\brbrace\b', 'RIGHT }', t)
    elif t == 'rbrace':
        t = 'it RIGHT }'
    else:
        t = re.sub(r'\blbrace\b', 'LEFT {', t); t = re.sub(r'\brbrace\b', 'RIGHT }', t)
    t = re.sub(r'\b(LEFT|left)\s+LEFT \{', 'LEFT {', t); t = re.sub(r'\b(RIGHT|right)\s+RIGHT \}', 'RIGHT }', t)
    t = vert(t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


print('수식', f.eq_map(lambda s: (lambda t: t if t != N(s) else s)(rule(s)), tag='새 규칙2'))

# ── 4. ㉠ 나눔
MK = re.compile(r'^(.*?)[\s`~]*(?:CDOTS|cdots)(?:[\s`~]*(?:it\s*)?(?:CDOTS|cdots))?[\s`~]*([㉠-㉦])$')
nk = 0
for m in reversed(list(EQEL.finditer(f.x))):
    s = scr(m.group(0))
    if not s or not re.search(r'[㉠-㉦]', s) or re.search(r'cases|pile|matrix', s):
        continue
    k = MK.match(s); k2 = re.fullmatch(r'([㉠-㉦]) ?([-+]) ?([㉠-㉦])', s)
    if k:
        main = re.sub(r'[\s`~]+$', '', k.group(1))
        mk = ('⟦%s⟧ ' % main if main else '') + '⟦cdots cdots⟧' + k.group(2)
    elif k2:
        mk = '%s⟦%s⟧%s' % k2.groups()
    else:
        raise SystemExit('㉠ 못 나눔: ' + s)
    f.x = f.x[:m.start()] + '<hp:t>' + render(m.group(0), mk) + '</hp:t>' + f.x[m.end():]; nk += 1
clean(); print('㉠ 나눔', nk)

f.x = eqstyle.flush(f.x)
f.save(out)
for o in ODD: print('막대 홀수:', o)
print(out, f.log)
