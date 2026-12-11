# -*- coding: utf-8 -*-
"""수능특작 미적분Ⅰ: 문서 전체 수식 표기 맞추기
    python3 m_glob.py 입력.hwpx 출력.hwpx
- 화살표: lim 아래첨자·'x→0일 때' 모두 'x `->` 0'(미적분 시리즈 약속), rarrow·``->``·붙은 숫자 정리
- 첨자 앞 ` ~ 지움(ax` ^{3} → ax ^{3})
- 여집합 ^{C} → ^{∁}
- 짝이 맞는 소문자 left{ right} / left| right| / left[ right] / left( right) → 대문자
- in·notin 앞뒤 띄움(0inA → 0 in A, 0nin B → 0 notin B)"""
import sys, re
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle

ARROW = re.compile(r'\s*`*\s*(?:->|\brarrow\b)\s*`*\s*')


def pairs(s):
    for o, c, O, C in ((r'left\s*\{', r'right\s*\}', 'LEFT { ', ' RIGHT }'),
                       (r'left\s*\[', r'right\s*\]', 'LEFT [ ', ' RIGHT ]'),
                       (r'left\s*\(', r'right\s*\)', 'LEFT ( ', ' RIGHT )')):
        lo = len(re.findall(r'(?<![A-Za-z])' + o, s)); lc = len(re.findall(r'(?<![A-Za-z])' + c, s))
        if lo and lo == lc:
            s = re.sub(r'(?<![A-Za-z])' + o, O, s); s = re.sub(r'(?<![A-Za-z])' + c, C, s)
    # 절댓값 left| … right| (조건제시법 left|는 right|가 없으므로 그대로)
    lo = len(re.findall(r'(?<![A-Za-z])left\s*\|', s)); lc = len(re.findall(r'(?<![A-Za-z])right\s*\|', s))
    if lo and lo == lc and 'LEFT {' not in s:
        s = re.sub(r'(?<![A-Za-z])left\s*\|', 'LEFT | ', s); s = re.sub(r'(?<![A-Za-z])right\s*\|', ' RIGHT |', s)
    return s


def glob(s):
    t = s
    if 'RARROW' not in t:
        t = ARROW.sub(' `->` ', t)
    t = re.sub(r'[`~]+\s*(?=[\^_])', ' ', t)
    t = re.sub(r'\^\s*\{\s*C\s*\}', '^{∁}', t)
    t = pairs(t)
    t = re.sub(r'(?<=[0-9A-Za-z)}])\s*(?<![A-Za-z])\b(nin|notin)\s*(?=[A-Za-z0-9({])', ' notin ', t)
    t = re.sub(r'(?<=[0-9)}])\s*\b(in|IN)\s*(?=[A-Z(])', ' in ', t)
    t = re.sub(r'(?<=[0-9])(in|IN)(?=[A-Z])', r' in ', t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    eqstyle.DEFER = True
    f = Fix(src)
    n = f.eq_map(glob, tag='미적분 표기')
    f.x = eqstyle.flush(f.x) if hasattr(eqstyle, 'flush') else f.x
    f.save(out)
    print(out, '바뀐 수식', n)
