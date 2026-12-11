# -*- coding: utf-8 -*-
"""확통 eqcheck 항목 고침(규칙 입힌 뒤 마지막)
    python3 kh_eq2.py 입력.hwpx 출력.hwpx
- 관계 기호 뒤 음수 '= it-2', 합의 줄임표 '+ it CDOTS it +', 수·문자 뒤 붙은 명령 띄움('6TIMES' → '6 TIMES'),
  계승 등호 '6!=720' → '6! =720', 함수 'f:X rarrow X' → 'f`:`X`` rarrow ``X', 분수 '{a}over b' → '{a} over {b}',
  목록 속 'y'(줄임표가 깨진 것) → cdots
- 수식 속 한글 → 수식 밖 글자로 나눔: '(단,~r=0,~CDOTS,~6)' → '(단, ⟦r=0,~CDOTS,~6⟧)'"""
import sys, re, html, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

eqstyle.DEFER = True
f = Fix(sys.argv[1])
N = lambda s: re.sub(r'\s+', ' ', s).strip()
CMDS = r'(?:TIMES|times|over|sqrt|CDOTS|cdots|LEQ|GEQ|leq|geq|DIV|cap|cup|left|right|LEFT|RIGHT)'


def rule(s):
    t = N(s)
    multi = re.search(r'\b(cases|pile|matrix|pmatrix|eqalign)\b|#', t)
    t = re.sub(r'(=|<|>|\bleq\b|\bgeq\b|\bLEQ\b|\bGEQ\b)\s*-\s*(?=[0-9A-Za-z{(])', r'\1 it-', t)
    t = re.sub(r'\+\s*(?:it\s*)?CDOTS\s*(?:it\s*)?\+', '+ it CDOTS it +', t)
    t = re.sub(r'(?<![A-Za-z\\])([0-9]+|[A-Za-z])(%s)\b' % CMDS, lambda m: m.group(0) if re.search(r'\b(rm|it|bold)$', t[:m.start(2)]) else m.group(1) + ' ' + m.group(2), t)
    t = re.sub(r'([0-9])!\s*=', r'\1! =', t)
    t = re.sub(r'^f\s*`?:`?\s*([A-Z])\s*`*\s*rarrow\s*`*\s*([A-Z])$', r'f`:`\1`` rarrow ``\2', t)
    t = re.sub(r'\}\s*over\b', '} over', t)
    t = re.sub(r'\bover\s+([0-9.]+|[a-z])(?![A-Za-z0-9.{])', r'over {\1}', t)
    t = re.sub(r',~\s*y\s*,~', ',~ cdots ,~', t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


print('수식', f.eq_map(lambda s: (lambda t: t if t != N(s) else s)(rule(s)), tag='kh_eq2'))

EXACT = {
    'e=e prime +1`(a prime ,~b prime ,~c prime ,~d prime ,~e prime 은음이아닌정수)':
        '⟦e=e prime +1⟧ (⟦a prime ,~b prime ,~c prime ,~d prime ,~e prime⟧은 음이 아닌 정수)',
}


def neweq(tmpl, script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def ksplit(s):
    """한글 든 수식 → ⟦⟧ 표기. 조건제시법·여러 줄 수식은 그대로(None)"""
    if s in EXACT:
        return EXACT[s]
    # 막대가 빠진 조건제시법: LEFT { x``x는 … → LEFT { x left| x는 …
    s = re.sub(r'(LEFT\s*\{\s*)([a-z])[\s`]*\2(?=[\s`~]*[가-힣])', r'\1\2 left| \2', s)
    setb = bool(re.search(r'LEFT\s*\{[^{}]*left\s*\|', s))
    if (re.search(r'\bleft\s*\|', s) and not setb) or re.search(r'\b(cases|pile|matrix)\b|#', s):
        return None
    pre = post = ''
    if s.startswith('(') and s.endswith(')'):
        pre, post, s = '(', ')', s[1:-1]
    out = []
    for i, p in enumerate(re.split(r'([가-힣]+(?:[\s`~,]*[가-힣]+)*[\s`~,]*)', s)):
        if i % 2:
            out.append(re.sub(r'[`~\s]+', ' ', p).replace(' ,', ','))
        else:
            p = p.strip(' `~')
            if p:
                out.append('⟦' + p + '⟧')
    if setb and out and re.fullmatch(r'⟦\s*RIGHT\s*\}\s*⟧', out[-1]):
        out[-1] = '⟦it right⟧'
        if len(out) > 1 and not out[-2].startswith('⟦'):
            out[-2] = out[-2].rstrip()
    for i in range(1, len(out)):
        if not out[i].startswith('⟦') and out[i - 1].startswith('⟦') and re.match(r'(이하|이상|미만|초과|또는|그리고)', out[i]):
            out[i] = ' ' + out[i]
    return pre + ''.join(out).rstrip() + post


nk = 0
for m in reversed(list(EQEL.finditer(f.x))):
    sm = H.SC.search(m.group(0))
    if not sm:
        continue
    s = N(html.unescape(sm.group(2)))
    if not re.search(r'[가-힣]', s):
        continue
    mk = ksplit(s)
    if not mk:
        continue
    body = ''.join(neweq(m.group(0), pc) if i % 2 else ('<hp:t>' + eqstyle.esc(pc) + '</hp:t>' if pc else '')
                   for i, pc in enumerate(re.split(r'⟦(.*?)⟧', mk)))
    f.x = f.x[:m.start()] + body + f.x[m.end():]; nk += 1
    print('  한글 나눔:', s, '→', mk)
H._PCACHE.clear()
print('한글 나눔', nk)
f.x = eqstyle.flush(f.x)
f.save(sys.argv[2])
print(sys.argv[2], f.log)
