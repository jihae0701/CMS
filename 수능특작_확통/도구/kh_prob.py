# -*- coding: utf-8 -*-
"""확률 P 표기 약속 (사용자, 2026-12-13, 4단원)
    python3 kh_prob.py 입력.hwpx 출력.hwpx
- 확률 P(…)는 'rm P(it …)': P는 바로, 사건은 기울임.  예) rm P(it A cap B), {rm P(it A)} over …
- 조건부확률 막대: 한 식에 두 개면 앞은 'left |', 뒤는 'right|' (사이에 분수 등이 없을 때)
    rm P(it A left | B)= rm P( it B right| A) + {1} over {4}
  하나뿐이거나 짝지을 수 없으면 'vert':  rm P(it B vert A)
- '{rm P} ( itB)' 같은 손 입력도 같은 꼴로 맞춤. 점 P('rm P' 뒤에 괄호 없음), 순열 {}_{n} P _{r}은 그대로."""
import sys, re
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle
eqstyle.DEFER = True

HEAD = re.compile(r'(?:\{\s*rm\s*P\s*\}|(?<![A-Za-z_])(?:rm\s*)?P)\s*(LEFT\s*\(|\()')
BAR = '\x00'

def conv(t):
    out = []; i = 0; changed = False
    while True:
        m = HEAD.search(t, i)
        if not m:
            out.append(t[i:]); break
        pre = t[:m.start()].rstrip()
        if re.search(r'_\{[^{}]*\}$', pre):          # 순열 꼴은 건너뜀
            out.append(t[i:m.end()]); i = m.end(); continue
        big = m.group(1).startswith('LEFT')
        # 짝 괄호 찾기
        j = m.end(); depth = 1
        while j < len(t) and depth:
            if t.startswith('LEFT', j) and re.match(r'LEFT\s*[(\[{|]', t[j:]): depth += 1; j += 4; continue
            if t.startswith('RIGHT', j) and re.match(r'RIGHT\s*[)\]}|]', t[j:]):
                if depth == 1 and big:
                    k = re.match(r'RIGHT\s*\)', t[j:]).end(); inner = t[m.end():j]; close = ' RIGHT )'; end = j + k; depth = 0; break
                depth -= 1; j += 5; continue
            c = t[j]
            if c in '({': depth += 1
            elif c in ')}':
                depth -= 1
                if depth == 0 and not big:
                    inner = t[m.end():j]; close = ')'; end = j + 1; break
            j += 1
        if depth:
            out.append(t[i:m.end()]); i = m.end(); continue
        body = inner.strip()
        body = re.sub(r'^it\s*', '', body)
        body = re.sub(r'^it(?=[A-Z])', '', body)
        body = re.sub(r'`*\s*(?:left\s*\||right\s*\||left\s*vert|right\s*vert|\bvert\b)\s*`*', ' %s ' % BAR, body)
        body = re.sub(r'\s+', ' ', body).strip()
        new = ('rm P LEFT ( it ' if big else 'rm P(it ') + body + close
        seg = t[i:m.start()]
        if re.search(r'[0-9A-Za-z)}]$', ''.join(out) + seg): new = ' ' + new
        out.append(seg); out.append(new); i = end
    r = ''.join(out)
    # 막대 짝짓기
    parts = r.split(BAR)
    if len(parts) > 1:
        bars = ['vert'] * (len(parts) - 1)
        k = 0
        while k < len(bars) - 1:
            between = parts[k + 1]
            if not re.search(r'\bover\b|\bLEFT\b|\bRIGHT\b|\bsqrt\b|#|\{', between):
                bars[k] = 'left |'; bars[k + 1] = 'right|'; k += 2
            else:
                k += 1
        r = parts[0] + ''.join(b + p for b, p in zip(bars, parts[1:]))
    r = re.sub(r'  +', ' ', r)
    return r

EXACT = {'P(A)= {1} over {3} ,~P(A ^{C )=} {2} over {3 }': 'P(A)= {1} over {3} ,~P(A ^{∁} )= {2} over {3}'}   # 원래 깨진 식

def rule(s):
    s0 = s
    s = EXACT.get(re.sub(r'\s+', ' ', s).strip(), s)
    if not HEAD.search(s):
        return s
    t = conv(s)
    return s0 if re.sub(r'\s+', ' ', t).strip() == re.sub(r'\s+', ' ', s).strip() else t

if __name__ == '__main__':
    f = Fix(sys.argv[1])
    print('수식', f.eq_map(rule, tag='kh_prob'))
    f.save(sys.argv[2]); print(sys.argv[2], f.log)
