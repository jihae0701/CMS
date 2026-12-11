# -*- coding: utf-8 -*-
"""확통: 글자 기호로 끊긴 수식 잇기
    python3 kh_merge.py 입력.hwpx 출력.hwpx
⟦P(A)⟧=⟦1 over 2⟧, ⟦0⟧≤⟦x⟧, ⟦P(|⟧⟦bar X⟧|=⟦2)⟧ 처럼 수식 사이 글자가 기호뿐(= < > ≤ ≥ + - × ( ) |, 빈칸 섞임)이거나
아무것도 없으면 한 수식으로 합친다. 수식 바로 앞뒤 글자 '|' 하나로 막대 짝이 맞으면 그것도 넣는다."""
import sys, re, html
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import eqstyle, eqauto, hwpxedit as H

eqstyle.DEFER = True
f = Fix(sys.argv[1])
N = lambda s: re.sub(r'\s+', ' ', s).strip()
RB = r'(?:</hp:run><hp:run charPrIDRef="\d+">)?'
OPCH = '=<>≤≥+\\-−×()|＝ '
GAP = re.compile(r'(%s)(?:<hp:t>([^<]*)</hp:t>)?(%s)(?=<hp:equation\b)' % (RB, RB))
MAP = {'≤': ' LEQ ', '≥': ' GEQ ', '×': ' TIMES ', '−': '-', '＝': '='}


def scr(el):
    sm = H.SC.search(el)
    return N(html.unescape(sm.group(2))) if sm else None


def setscr(el, s):
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(s) + el[sm.end(2):]
    return eqauto.resize(el, s, eqstyle.sizes([s]))


def newid(el):
    import random
    return re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), el, count=1)


def opsep(t, depth=0):
    t = html.unescape(t)
    if depth > 0 and re.fullmatch(r'\s*,\s*(?:…\s*,\s*)?', t):
        return True                      # N(m⟧, ⟦σ^2⟧) 처럼 괄호 안 쉼표
    return t.strip() and all(c in OPCH for c in t)


def depth(s):
    return s.count('(') - s.count(')')


# 수식 앞 글자 묶음이 기호 하나뿐(줄 첫머리 '=', '-')이면 수식 안으로
LEAD = re.compile(r'(?<!</hp:equation>)(<hp:t>)\s*(=|-|\+|&lt;|&gt;|≤|≥)\s*</hp:t>(%s)(<hp:equation\b(?:(?!</hp:equation>).)*</hp:equation>)' % RB, re.S)


x = f.x
nl = 0
def lead(m):
    global nl
    s = scr(m.group(4))
    if s is None:
        return m.group(0)
    nl += 1
    return m.group(3) + setscr(m.group(4), N(html.unescape(m.group(2)) + ' ' + s))
x = LEAD.sub(lead, x)
out = []; last = 0; pos = 0; cnt = 0; log = []
while True:
    m = EQEL.search(x, pos)
    if not m:
        break
    els = [m.group(0)]; seps = []; rbs = []; e = m.end()
    while True:
        g = GAP.match(x, e)
        if not g:
            break
        t = g.group(2)
        cur = ' '.join(scr(q) or '' for q in els) + ''.join(seps)
        if t is not None and not opsep(t, depth(cur)):
            break
        m2 = EQEL.match(x, g.end())
        els.append(m2.group(0)); seps.append(html.unescape(t or '')); rbs += [g.group(1), g.group(3)]
        e = m2.end()
    ss = [scr(el) for el in els]
    if None in ss:
        pos = e; continue
    parts = [ss[0]]
    for sp, s in zip(seps, ss[1:]):
        if re.fullmatch(r'\s*,\s*…\s*,\s*', sp):
            sp = ',~ cdots ,~'
        parts += [''.join(MAP.get(c, c) for c in sp), s]
    new = N(' '.join(parts))
    changed = len(els) > 1
    chunk = x[last:m.start()]
    d = depth(new)
    # 여는 괄호가 글자로 밀려난 것: P(⟦A ) = …⟧ → ⟦P(A ) = …⟧
    g = re.search(r'([A-Za-z]?\()</hp:t>(%s)$' % RB, chunk)
    if d < 0 and g:
        new = g.group(1) + new; chunk = chunk[:g.start()] + '</hp:t>' + g.group(2); d += 1; changed = True
    # 닫는 괄호가 글자로 밀려난 것: ⟦P(Y LEQ sqrt n⟧) → ⟦P(Y LEQ sqrt n)⟧
    g = re.compile(r'(%s)<hp:t>(\)+)' % RB).match(x, e)
    if d > 0 and g:
        k = min(d, len(g.group(2)))
        new += ')' * k; d -= k; changed = True
        x = x[:g.start()] + g.group(1) + '<hp:t>' + g.group(2)[k:] + x[g.end():]
    # 괄호 속 설명: ⟦m(m⟧은 홀수) → ⟦m⟧ (⟦m⟧은 홀수)
    post = ''
    g = re.compile(r'(%s)<hp:t>\s*(?:은|는|인|이|가)' % RB).match(x, e)
    if d > 0 and g:
        dd = 0
        for j in range(len(new) - 1, -1, -1):
            dd += {')': 1, '(': -1}.get(new[j], 0)
            if dd < 0:
                break
        head, var = new[:j].rstrip(' `~'), new[j + 1:].strip(' `~')
        if head and var:
            new = head; post = '<hp:t> (</hp:t>' + setscr(newid(els[-1]), var); d = 0; changed = True
    # 글자 '(단, ' 의 닫는 괄호가 수식에 들어간 것: (단, ⟦σ>0)⟧ → (단, ⟦σ>0⟧)
    if d < 0 and new.endswith(')'):
        pt = x[max(x.rfind('<hp:p ', 0, m.start()), 0):m.start()]
        pt = re.sub(r'<[^>]*>', '', re.sub(r'<hp:equation\b.*?</hp:equation>', '', pt, flags=re.S))
        if depth(pt) > 0:
            new = new[:-1].rstrip(); post = '<hp:t>)</hp:t>'; changed = True
    if changed:
        out.append(chunk); out.append(setscr(els[0], new) + post + ''.join(r for r in rbs if r))
        last = e; cnt += 1; log.append(new + ('  ‖' + re.sub(r'<[^>]*>', '', post) if post else ''))
    pos = e
out.append(x[last:]); x = ''.join(out)

# 앞뒤 글자 '|' 하나
nb = 0
def barfix(m):
    global nb
    pre, el, post = m.group(1), m.group(2), m.group(3)
    s = scr(el)
    if s is None or len(re.findall(r'\||(?<![A-Za-z])vert(?![A-Za-z])', s)) % 2 == 0 or (pre and post):
        return m.group(0)
    nb += 1; log.append(('|' + s) if pre else (s + '|'))
    return ('</hp:t>' if pre else '') + setscr(el, ('| ' + s) if pre else (s + ' |')) + ('<hp:t>' if post else '')
x = re.sub(r'(\|</hp:t>)?(<hp:equation\b(?:(?!</hp:equation>).)*</hp:equation>)(<hp:t>\|)?',
           lambda m: barfix(m) if (m.group(1) or m.group(3)) else m.group(0), x, flags=re.S)
f.x = x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear()
f.x = eqstyle.flush(f.x)
f.save(sys.argv[2])
for l in log: print('  ', l)
print(sys.argv[2], '앞기호', nl, '합침', cnt, '막대', nb)
