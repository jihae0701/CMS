# -*- coding: utf-8 -*-
"""확통 수식 규칙(2026-12-11판) 중 new_rules·fix3에 없는 것
    python3 kh_eq.py 입력.hwpx 출력.hwpx
- 쉼표 뒤 ~ (첨자·cases 줄 안 쉼표 포함, ,``` → ,~)
- rm 뒤 빈칸(rmAB → rm AB), 대문자 집합 기호 → 소문자(CUP→cup, SMALLINTER→cap, SUBSET→subset, NSUBSET→nsubset, SIM→sim)
- 여집합 ^{C} → ^{∁}
- 함수 f`:`X -> X → f`:`X`` rarrow ``X
- 수식 바로 뒤 '이상·이하·미만·초과·또는·그리고' 앞 한 칸"""
import sys, re
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle, hwpxedit as H

eqstyle.DEFER = True
f = Fix(sys.argv[1])
N = lambda s: re.sub(r'\s+', ' ', s).strip()


def rule(s):
    t = N(s)
    t = re.sub(r'\brm(?=[A-Z])', 'rm ', t)
    for a, b in (('SMALLINTER', 'cap'), ('SMALLUNION', 'cup'), ('NSUBSET', 'nsubset'), ('SUBSET', 'subset'), ('CUP', 'cup'), ('SIM', 'sim')):
        t = re.sub(r'\b%s\b' % a, b, t)
    t = re.sub(r'\^\s*\{\s*C\s*\}|\^\s*C\b', '^{∁}', t)
    t = re.sub(r'^(f\s*`?:`?\s*[A-Z])\s*`*\s*->\s*`*\s*([A-Z])$', lambda m: re.sub(r'\s', '', m.group(1)) + '`` rarrow ``' + m.group(2), t)
    # 쉼표 뒤 ~ (쉼표 뒤 ` 묶음·빈칸 → ~, 이미 ~면 그대로)
    def com(m):
        if re.match(r'\d', t[max(0, m.start() - 1):m.start()] or 'x') and re.match(r'\d{3}(?!\d)', t[m.end():]):
            return m.group(0)          # 10,000 같은 자릿점
        return ',~'
    t = re.sub(r',(?:\s*`+\s*|\s+(?!~)|(?![~\s]))', com, t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


n = f.eq_map(lambda s: (lambda t: t if t != N(s) else s)(rule(s)), tag='확통 규칙')
k = 0
for w in ('이상', '이하', '미만', '초과', '또는', '그리고'):
    f.x, c = re.subn(r'(</hp:equation>)<hp:t>%s' % w, r'\1<hp:t> %s' % w, f.x); k += c
H._PCACHE.clear()
f.x = eqstyle.flush(f.x)
f.save(sys.argv[2])
print(sys.argv[2], '수식', n, '띄움', k)
