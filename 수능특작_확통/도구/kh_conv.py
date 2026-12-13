# -*- coding: utf-8 -*-
"""확통 수식 약속 (사용자, 2026-12-13)
    python3 kh_conv.py 입력.hwpx 출력.hwpx [--nofunc]
- 확률·기댓값·분산·분포: rm P it (X=x), rm E it (X), rm V it (X), rm B it (n,~p), rm N it (m,~sigma ^{2})
  (LEFT ( … RIGHT ) 꼴은 rm P it LEFT ( … RIGHT ))
- 순열·조합·중복조합: {it}_{n} rm P _{it r}, {it}_{n} rm C _{it r}, {it}_{n} rm H _{it r}
  중복순열: {it}_{n} SMALLPROD _{it r}
--nofunc: 순열·조합만 (4단원은 rm P(it …) 꼴로 이미 맞춤)"""
import sys, re
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle
eqstyle.DEFER = True
NOFUNC = '--nofunc' in sys.argv

HEAD = re.compile(r'(?:\{\s*rm\s*([PEVBN])\s*\}|(?<![A-Za-z_])(?:rm\s*)?([PEVBN]))[\s`]*(?:it\s*)?(LEFT\s*\(|\()')

def func(t):
    out = []; i = 0
    while True:
        m = HEAD.search(t, i)
        if not m:
            out.append(t[i:]); break
        pre = t[:m.start()].rstrip()
        if re.search(r'_\{[^{}]*\}$', pre) or re.search(r'\b(?:rm|it)\s*$', pre) and not re.search(r'rm\s*$', t[:m.start()] + 'x')[0:0]:
            pass
        F = m.group(1) or m.group(2)
        big = m.group(3).startswith('LEFT')
        j = m.end(); depth = 1; end = None
        while j < len(t):
            if re.match(r'LEFT\s*[(\[{]|LEFT\s*\|', t[j:]) and t.startswith('LEFT', j):
                depth += 1; j += 4; continue
            if t.startswith('RIGHT', j) and re.match(r'RIGHT\s*[)\]}|]', t[j:]):
                if big and depth == 1 and re.match(r'RIGHT\s*\)', t[j:]):
                    inner = t[m.end():j]; end = j + re.match(r'RIGHT\s*\)', t[j:]).end(); break
                depth -= 1; j += 5; continue
            c = t[j]
            if c in '({': depth += 1
            elif c in ')}':
                depth -= 1
                if depth == 0:
                    if big: break
                    inner = t[m.end():j]; end = j + 1; break
            j += 1
        if end is None:
            out.append(t[i:m.end()]); i = m.end(); continue
        body = inner.strip()
        body = re.sub(r'^it\s+', '', body); body = re.sub(r'^it(?=[A-Z{])', '', body)
        new = ('rm %s it LEFT ( %s RIGHT )' if big else 'rm %s it (%s)') % (F, body)
        seg = t[i:m.start()]
        if re.search(r'[0-9A-Za-z)}]$', ''.join(out) + seg): new = ' ' + new
        out.append(seg); out.append(new); i = end
    return re.sub(r'  +', ' ', ''.join(out))

COMB = re.compile(r'\{\s*(?:it|rm)?\s*\}\s*(?:LSUB\s*\{([^{}]*)\}|_\{((?:[^{}]|\{[^{}]*\})*)\})\s*(?:rm\s*)?(C|P|H|SMALLPROD)\s*(?:it\s*)?(?:_\{\s*\}\s*)?(?:\{\s*\}\s*)?_\{\s*(?:it\s*)?((?:[^{}]|\{[^{}]*\})*?)\s*\}')
CMD = set('TIMES times over OVER CDOTS cdots LDOTS ldots LEFT RIGHT left right sum SUM prime rm it bold LEQ GEQ leq geq le ge NEQ neq cap cup DIV div sqrt SMALLPROD LSUB bar hat vec lim log ln sin cos tan cases pile matrix pmatrix rarrow larrow vert EMPTYSET IN NOTIN SUBSET subset inf INF int from to dyad rightarrow LRARROW lrarrow therefore because'.split())
def needs_it(rest):
    # 이어지는 같은 묶음 안에 변수 글자가 있으면 rm이 이어지지 않게 it를 넣어야 함
    rest = COMB.sub(' 0 ', rest)
    depth = 0; k = 0
    while k < len(rest):
        c = rest[k]
        if c == '{': depth += 1
        elif c == '}':
            if depth == 0: break
            depth -= 1
        k += 1
    for w in re.findall(r'[A-Za-z]+', rest[:k]):
        if w in ('rm',): return False
        if w == 'it': return False
        if w not in CMD: return True
    return False

def comb(t):
    def rep(m):
        n = (m.group(1) or m.group(2)).strip()
        n = re.sub(r'^it\s+', '', n)
        r = m.group(4).strip()
        sym = m.group(3)
        tail = ' it' if sym != 'SMALLPROD' and needs_it(m.string[m.end():]) else ''
        return ' {it}_{%s} %s _{it %s}%s ' % (n, sym if sym == 'SMALLPROD' else 'rm ' + sym, r, tail)
    return re.sub(r'  +', ' ', COMB.sub(rep, t)).strip()

FIX = {'V( {bar{X)}}': 'V( {bar{X}} )'}   # 원래 깨진 괄호

def rule(s):
    t = re.sub(r'\s+', ' ', s).strip()
    t0 = t
    for a, b in FIX.items(): t = t.replace(a, b)
    u = comb(t)
    if not NOFUNC:
        u = func(u)
    u = u.strip()
    return s if u == t0 else u

if __name__ == '__main__':
    f = Fix(sys.argv[1])
    print('수식', f.eq_map(rule, tag='kh_conv'))
    f.save(sys.argv[2]); print(sys.argv[2], f.log)
