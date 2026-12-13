# -*- coding: utf-8 -*-
"""조합·순열·중복조합 기호 앞 빈 {} 빠진 것 고침 (확통)
    python3 kh_comb.py 입력.hwpx 출력.hwpx
- '_{4} C _{1}', 'rm _{5} P _{4}', '^{7} _{7} C', ',~_{9} C' → '{}_{4} C _{1}' 꼴
- 'rm { ... }'로 통째 감싼 식, 'rm C it _{..}' 꼴 정리, '+ CDOTS {}_' → '+ it CDOTS it + {}_'
- 2단원 5번: 연산 기호 앞 ` 지움, 해설 'sum _{n=11} ^{6}' → 'sum _{n=1} ^{6}'"""
import sys, re
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle
eqstyle.DEFER = True
f = Fix(sys.argv[1])
N = lambda s: re.sub(r'\s+', ' ', s).strip()
PAT = re.compile(r'(?:\brm\s*)?_\{([^{}]*)\}\s*(?:rm\s*)?([CPH])\s*(?:it\s*)?_\{(?:it\s*)?')
FIVE = '_{4} C _{1} TIMES 3+'

def comb(t):
    out = []; i = 0
    for m in PAT.finditer(t):
        pre = t[:m.start()].rstrip()
        if pre.endswith('{}') or (pre.endswith('rm') and False):
            continue
        out.append(t[i:m.start()]); out.append(' {}_{%s} %s _{' % (m.group(1), m.group(2))); i = m.end()
    out.append(t[i:])
    return ''.join(out)

def rule(s):
    t = N(s)
    if not re.search(r'_\{[^{}]*\}\s*(?:rm\s*)?[CPH]\b', t):
        return s
    five = FIVE in t.replace('rm { ', '')
    t = re.sub(r'^rm \{ (.*) \}$', r'\1', t) if re.search(r'_\{[^{}]*\}\s*(?:rm\s*)?[CPH]', t) and t.startswith('rm {') else t
    t = re.sub(r'\bsum _\{it n=1\}', 'sum _{n=1}', t)
    t = re.sub(r'\{(?:it|rm)\}\s*(?=_\{)', '', t)
    t = comb(t)
    t = re.sub(r'(\{\}_\{[^{}]*\} [CPH] _\{)\s*it\s+', r'\1', t)
    t = re.sub(r'`\s*\{\}_', ' {}_', t)
    t = re.sub(r'\{\}_\{([^{}]*)\}\s*rm\s*([CPH])\s*it\s*_\{', r'{}_{\1} \2 _{', t)
    t = re.sub(r'  +', ' ', t)
    t = re.sub(r'\bsum _\{n=11\} \^\{6\}', 'sum _{n=1} ^{6}', t)
    t = re.sub(r'\+ (?:it )?CDOTS (?:it )?(?=\{\}_)', '+ it CDOTS it + ', t)
    if five:
        t = re.sub(r'`\s*(?=[+-])', ' ', t)
    t = re.sub(r'\(\s+\{\}', '( {}', t)
    t = re.sub(r'  +', ' ', t).strip()
    return s if t == N(s) else t

print('수식', f.eq_map(rule, tag='kh_comb'))
f.save(sys.argv[2])
print(sys.argv[2], f.log)
