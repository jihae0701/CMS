# -*- coding: utf-8 -*-
"""확통 원본 수식 오류·표기 고침(kh_merge 뒤, 규칙 입히기 앞)
    python3 kh_fix.py 단원 입력.hwpx 출력.hwpx
공통: 전각 기호(× － ＝ ＋ ∩ ⁵), OVER·RM·IT, rm P( it X → P(X, 조합·순열 LSUB 표기 → {}_{n} C _{r},
      앞 {} 빠진 _{n} C _{r}, 중복순열 PI → SMALLPROD, 분모로 들어간 '=' (over {σ =0} → over {σ} =0),
      끝에 남은 '}' 하나, left{x left|x → LEFT { x left| x, 닫는 조각 it right}, LEFT . P LEFT ( … RIGHT ) RIGHT },
      한글만 든 수식(ㄱ, ㄴ, ㄷ) → 글자
단원별: 글자와 수식이 엉킨 곳을 span()으로 다시 씀"""
import sys, re, html, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

U, src, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
eqstyle.DEFER = True
f = Fix(src)
N = lambda s: re.sub(r'\s+', ' ', s).strip()
SUP = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9'}


def scr(el):
    sm = H.SC.search(el)
    return N(html.unescape(sm.group(2))) if sm else None


def neweq(tmpl, script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def body(tmpl, markup):
    """⟦수식⟧ 섞인 글을 run 안 내용으로"""
    o = []
    for i, pc in enumerate(re.split(r'⟦(.*?)⟧', markup)):
        if i % 2:
            o.append(neweq(tmpl, pc))
        elif pc:
            o.append('<hp:t>' + eqstyle.esc(pc) + '</hp:t>')
    return ''.join(o)


BND = r'(?:</hp:t>|<hp:t>|<hp:t/>|</hp:run><hp:run charPrIDRef="\d+">)*'


def span(old, new, want=1):
    """덤프 모양 old(⟦수식⟧ 섞인 한 문단 안 조각)를 new로"""
    pcs = re.split(r'⟦(.*?)⟧', old)
    rx = []
    for i, pc in enumerate(pcs):
        if i % 2:
            toks = [re.escape(eqstyle.esc(t)) for t in pc.split()]
            rx.append(r'<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>\s*' + r'\s*'.join(toks) + r'\s*</hp:script></hp:equation>')
        elif pc:
            rx.append(re.escape(eqstyle.esc(pc)))
    pat = re.compile(BND.join(rx), re.S)
    hits = list(pat.finditer(f.x))
    assert len(hits) == want, (old, len(hits))
    for m in reversed(hits):
        tmpl = EQEL.search(m.group(0)).group(0)
        pre = '</hp:t>' if pcs[0] else ''
        post = '<hp:t>' if pcs[-1] else ''
        f.x = f.x[:m.start()] + pre + body(tmpl, new) + post + f.x[m.end():]
    f.x = f.x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear()
    f.log.append(('span', old[:20], len(hits)))


def strip_last_brace(t):
    if t.startswith('{') and t.endswith('}') and t.count('}') == t.count('{') + 1:
        return t[:-1].rstrip()
    return t


SUB = {'₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9'}
BOUND_BEFORE = re.compile(r'(?:\bover|\bOVER|\^|_|\bsqrt|\bbar|\boverline|\broot|\bof|\bLEFT|\bRIGHT|\bleft|\bright|\brm|\bit)\s*$')


def flatten(t):
    """다른 변환기가 만든 {=}·{× LEFT (}·{{5}} 같은 군더더기 묶음 풀기"""
    for _ in range(20):
        changed = False
        for m in re.finditer(r'\{([^{}]*)\}', t):
            inner = m.group(1); a, b = m.start(), m.end()
            before, after = t[:a], t[b:]
            if before.endswith('{') and after.startswith('}'):
                t = before + inner + after; changed = True; break       # {{X}} → {X}
            if BOUND_BEFORE.search(before) or re.match(r'\s*(over|OVER)\b', after):
                continue
            if inner.strip() == '':
                continue
            t = before + ' ' + inner + ' ' + after; changed = True; break
        if not changed:
            break
    return t


def dedouble(t):
    """{ {X} } → {X} (X 안에 묶음이 있어도)"""
    def match(i):
        d = 0
        for j in range(i, len(t)):
            d += {'{': 1, '}': -1}.get(t[j], 0)
            if d == 0:
                return j
        return -1
    i = 0
    while i < len(t):
        if t[i] == '{':
            k = i + 1
            while k < len(t) and t[k] == ' ':
                k += 1
            if k < len(t) and t[k] == '{':
                j = match(k)
                if j > 0:
                    l = j + 1
                    while l < len(t) and t[l] == ' ':
                        l += 1
                    if l < len(t) and t[l] == '}' and match(i) == l:
                        t = t[:i] + t[k:j + 1] + t[l + 1:]
                        continue
        i += 1
    return t


def rule(s):
    t = N(s.replace('\ue04d', ' | '))      # 한글 글꼴 전용 세로줄 문자
    t = re.sub(r'([₀-₉]+)\s*([CPH])\s*([₀-₉]+)', lambda m: ' {}_{%s} %s _{%s} ' % (''.join(SUB[c] for c in m.group(1)), m.group(2), ''.join(SUB[c] for c in m.group(3))), t)
    t = t.replace('×', ' TIMES ').replace('－', '-').replace('＝', '=').replace('＋', '+').replace('÷', ' DIV ')
    t = t.replace('∩', ' cap ').replace('∪', ' cup ')
    t = re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '^{' + ''.join(SUP[c] for c in m.group(1)) + '}', t)
    if re.search(r'\bOVER\b|\{\s*[=+]\s*\}|\{\s*TIMES', t):
        t = dedouble(flatten(t))
    t = re.sub(r'\bOVER\b', 'over', t)
    # rm P(IT X) → P(X): 확률·평균·분산·분포 기호는 보통 글꼴로
    t = re.sub(r'\b(?:rm|RM)\s*([PVEBN])\s*(\(|LEFT\s*\(|left\s*\()\s*(?:it\b|IT\b)?\s*', lambda m: m.group(1) + ' ' + re.sub(r'\s+', ' ', m.group(2)) + ' ', t)
    t = re.sub(r'\bIT\b\s*', '', t)
    t = re.sub(r'(\(|LEFT\s*\()\s*it\s+(?=[A-Z])', r'\1 ', t)
    t = re.sub(r'\bRM\b', 'rm', t)
    if len(re.findall(r'\bleft\s*\(', t)) + len(re.findall(r'\bLEFT\s*\(', t)) == len(re.findall(r'\bright\s*\)', t)) + len(re.findall(r'\bRIGHT\s*\)', t)):
        t = re.sub(r'\bleft\s*\(', 'LEFT (', t); t = re.sub(r'\bright\s*\)', 'RIGHT )', t)
    # 조합·순열 LSUB
    t = re.sub(r'(?:\brm\s*)?\b(C|P|H)\s*LSUB\s*\{([^{}]*)\}\s*_\s*\{([^{}]*)\}', r'{}_{\2} \1 _{\3}', t)
    t = re.sub(r'(?:\brm\s*)?LSUB\s*\{([^{}]*)\}\s*(C|P|H)\s*_\s*\{([^{}]*)\}', r'{}_{\1} \2 _{\3}', t)
    t = re.sub(r'\bSMALLPROD\s*LSUB\s*\{([^{}]*)\}\s*_\s*\{([^{}]*)\}', r'{}_{\1} SMALLPROD _{\2}', t)
    t = re.sub(r'(\{\}_\{[^{}]*\})\s*PI\s*(?=_)', r'\1 SMALLPROD ', t)
    t = re.sub(r'(\{\}_\{[^{}]*\}\s*(?:C|P|H|SMALLPROD)\s*_\{)\s*it\s+', r'\1', t)
    # 앞 {} 빠진 _{n} C _{r}
    t = re.sub(r'(^|[=+\-({]|TIMES|times|\bover)\s*(?<!\{\})_\s*\{([^{}]*)\}\s*(C|P|H|SMALLPROD)\s*_', r'\1 {}_{\2} \3 _', t)
    # 분모로 들어간 '='
    def ov(m):
        a, b = m.group(1), m.group(2)
        if a.strip() and a.count('(') == a.count(')') and not re.search(r'\b(LEFT|left)\s*$', a):
            return 'over {' + a.rstrip() + '} ' + b.strip()
        return m.group(0)
    t = re.sub(r'over\s*\{([^{}=]*?)\s*(=[^{}]*)\}', ov, t)
    t = re.sub(r',\s*$', '', t) if re.search(r'over \{[^{}]*\} =[^{}]*,\s*$', t) else t
    t = strip_last_brace(t)
    t = re.sub(r'\bleft\s*\{\s*([a-z])\s*left\s*\|\s*', r'LEFT { \1 left| ', t)
    t = re.sub(r'^it\s*right\s*\}?$', 'it right', t)
    t = re.sub(r'\bLEFT\s*\.\s*(P\s*LEFT\s*\(.*RIGHT\s*\))\s*RIGHT\s*\}$', r'\1', t)
    t = re.sub(r'\bP\s*LEFT\s*\(\s*((?:(?!over|LEFT|RIGHT)[^()])*?)\s*RIGHT\s*\)', r'P(\1)', t)
    t = EXACT.get(N(t), t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


EXACT = {
    'A^{C': 'A^{C}',
    'n((A CUP B ) ^{C} =4}': 'n((A cup B)^{C})=4',
    'E ( {bar{Y}} = E(Y) = m': 'E ( {bar{Y}} )= E(Y) = m',
}


print('수식', f.eq_map(lambda s: (lambda t: t if t != N(s) else s)(rule(s)), tag='kh_fix'))

# 한글만 든 수식 → 글자
nk = 0
def kor(m):
    global nk
    s = scr(m.group(0))
    if s and re.fullmatch(r'[ㄱ-ㅎ가-힣,\s`~]+', s):
        nk += 1
        return '<hp:t>' + eqstyle.esc(re.sub(r'[`~\s]*,[`~\s]*', ', ', s)) + '</hp:t>'
    return m.group(0)
f.x = EQEL.sub(kor, f.x); f.x = f.x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear()
print('한글 수식 → 글자', nk)

# ── 단원별
if U == 2:
    span('⟦X= LEFT { x`vert `x는`6`이하의`자연수 RIGHT }⟧', '⟦X= LEFT { x left| x⟧는 ⟦6⟧ 이하의 자연수⟦it right⟧')
    span('⟦Y= LEFT { x`vert `x는`-9 LEQ x LEQ 9인`정수 RIGHT }⟧', '⟦Y= LEFT { x left| x⟧는 ⟦-9 LEQ x LEQ 9⟧인 정수⟦it right⟧')
if U == 3:
    span('⟦n⟧ (⟦(A CUP B ) ^{C} =4}⟧', '⟦n((A cup B)^{C})=4⟧')
if U == 4:
    span('⟦S⟧={(⟦a⟧, ⟦b )| 1 LEQ a LEQ 4,`1 LEQ b LEQ 4⟧, ⟦a⟧, ⟦b⟧는 자연수}',
         '⟦S= LEFT { (a,~b) left| 1 LEQ a LEQ 4,~1 LEQ b LEQ 4,~a⟧, ⟦b⟧는 자연수⟦it right⟧')
    span('⟦= {(1,`1),`(1,`2),`(1,`3),`(1,`4)⟧', '⟦= LEFT { (1,~1),~(1,~2),~(1,~3),~(1,~4)⟧')
    span('⟦(4,`1),`(4,`2),`(4,`3),`(4,`4)}⟧', '⟦(4,~1),~(4,~2),~(4,~3),~(4,~4) RIGHT }⟧', want=2)
    span('⟦A={(1,`4),`(2,`2),`(2,`4),`(3,`4)⟧', '⟦A= LEFT { (1,~4),~(2,~2),~(2,~4),~(3,~4)⟧')
    # •{⟦f(n) vert n = 2,`3,`4,`5}={1,`2,`3}⟧ → ⟦LEFT { f(n) left| n=2,~3,~4,~5 RIGHT } = LEFT { 1,~2,~3 RIGHT }⟧
    pat = re.compile(r'\{</hp:t>(%s)(<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>)\s*f\(n\)\s*vert\s*n\s*=\s*([^{}<]*?)\}\s*=\s*\{([^{}<]*)\}\s*(</hp:script></hp:equation>)' % BND, re.S)
    nf = 0
    def fn(m):
        global nf
        nf += 1
        s = 'LEFT { f(n) left| n=%s RIGHT } = LEFT { %s RIGHT }' % (m.group(3).strip(), m.group(4).strip())
        el = m.group(2) + eqstyle.esc(s) + m.group(5)
        return '</hp:t>' + m.group(1) + eqauto.resize(el, s, eqstyle.sizes([s]))
    f.x = pat.sub(fn, f.x); H._PCACHE.clear(); print('f(n) 집합', nf)
if U == 5:
    span('⟦B{12⟧, ⟦{1} over {4}⟧}', '⟦B LEFT ( 12,~ {1} over {4} RIGHT )⟧')
if U == 6:
    span('⟦N(10,`5⟧(ⅱ)`)', '⟦N(10,~5^{2})⟧')
    span('⟦(x = 0,`1,`2,`y,`400)⟧', '(⟦x=0,~1,~2,~ cdots ,~400⟧)')
if U == 7:
    pass

f.x = eqstyle.flush(f.x)
f.save(out)
print(out, f.log)
