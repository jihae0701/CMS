# -*- coding: utf-8 -*-
"""수식 규칙 2026-12-11판 입히기(대수 4~6단원, 미적분Ⅰ)
    python3 new_rules.py 과목(d|m) 단원 입력.hwpx 출력.hwpx
- 각도 ^{circ}·DEG → ' °'(U+00B0)
- 삼각함수 뒤 `(sin` theta, cos`(…)), 첨자·지수가 붙은 sin ^{2} 등은 그대로
- bold 풀기, 수식 속 탭 빼기, BULLET → CDOT, ldots → cdots
- 짝이 맞는 left{ right} / left[ right] → LEFT { RIGHT } / LEFT [ RIGHT ], 첨자 앞 ` 지움
- 짝 없는 '|'로 쓴 절댓값 → left| … right|
- 여집합 ^{c}·^{rm C} → ^{∁}
- (미적분) 남은 rarrow → x `->` a"""
import sys, re, html, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

SUBJ, U, src, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
eqstyle.DEFER = True
f = Fix(src)


def unbold(s):
    while True:
        m = re.search(r'\bbold\s*\{', s)
        if not m:
            return s
        d = 0
        for j in range(m.end() - 1, len(s)):
            d += {'{': 1, '}': -1}.get(s[j], 0)
            if d == 0:
                break
        s = s[:m.start()] + s[m.end():j] + s[j + 1:]


def pairs(s):
    for o, c, O, C in ((r'left\s*\{', r'right\s*\}', 'LEFT { ', ' RIGHT }'),
                       (r'left\s*\[', r'right\s*\]', 'LEFT [ ', ' RIGHT ]')):
        lo = len(re.findall(r'(?<![A-Za-z])' + o, s)); lc = len(re.findall(r'(?<![A-Za-z])' + c, s))
        if lo and lo == lc:
            s = re.sub(r'(?<![A-Za-z])' + o, O, s); s = re.sub(r'(?<![A-Za-z])' + c, C, s)
    return s


def absval(s):
    if re.search(r'\b(left|right|LEFT|RIGHT)\s*\|', s) or '|' not in s:
        return s
    if s.count('|') % 2:
        return s
    return re.sub(r'\|([^|]+)\|', lambda m: ' left| ' + m.group(1).strip() + ' right| ', s)


def rule(s):
    t = s
    t = unbold(t)
    t = t.replace('\t', ' ')
    t = re.sub(r'\bBULLET\b', 'CDOT', t)
    t = re.sub(r'\b(ldots|LDOTS)\b', 'cdots', t)
    t = re.sub(r'\s*\^\s*\{\s*circ\s*\}', ' °', t)
    t = re.sub(r'\s*\bDEG\b', ' °', t)
    t = re.sub(r'\^\s*(\{\s*(rm\s*)?c\s*\}|\{\s*rm\s*C\s*\}|c\b)', '^{∁}', t)
    t = re.sub(r'[`~]+\s*(?=[\^_])', ' ', t)
    t = pairs(t)
    t = absval(t)
    if SUBJ == 'm' and 'RARROW' not in t:
        t = re.sub(r'\s*`*\s*(?:->|\brarrow(?![A-Za-z]))\s*`*\s*', ' `->` ', t)
    # 삼각함수 뒤 `
    if not re.search(r'\b(sin|cos|tan)\s*(\^|_)', t):
        t = re.sub(r'\b(sin|cos|tan)\s*(?![`\s]*[\^_])`*\s*(?=[A-Za-z0-9({\\])', r'\1` ', t)
    t = re.sub(r'  +', ' ', t).strip()
    return t


def fix(s):
    t = rule(s)
    return t if t != re.sub(r'  +', ' ', s).strip() else s


print('수식', f.eq_map(fix, tag='새 규칙'))


def neweq(tmpl, script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def split(table):
    cnt = 0
    for m in reversed(list(EQEL.finditer(f.x))):
        sm = H.SC.search(m.group(0))
        if not sm:
            continue
        sc = re.sub(r'  +', ' ', html.unescape(sm.group(2))).strip()
        if sc in table:
            rep = ''.join(('</hp:t>' + neweq(m.group(0), pc) + '<hp:t>') if i % 2 else eqstyle.esc(pc) for i, pc in enumerate(re.split(r'⟦(.*?)⟧', table[sc])))
            f.x = f.x[:m.start()] + '<hp:t>' + rep + '</hp:t>' + f.x[m.end():]; cnt += 1
    f.x = f.x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear()
    return cnt


if SUBJ == 'd' and U == 6:
    print('한글 나눔', split({
        'sum _{k=1} ^{m+1} {k} over {2 ^{k}} =2- {m+2} over {2 ^{m}} +`(나)': '⟦sum _{k=1} ^{m+1} {k} over {2 ^{k}} =2- {m+2} over {2 ^{m}} +⟧(나)',
        '=2-`(다)': '⟦=2-⟧(다)',
    }))
if SUBJ == 'd' and U == 5:
    def span(n, s1, endtxt, markup):
        """문제 n: 스크립트가 s1인 수식부터 그 뒤 글 endtxt까지를 markup(글⟦수식⟧⏎)으로"""
        sp = H.region(f.x, n, 'q')
        hits = [m for a0, b0 in sp for m in EQEL.finditer(f.x, a0, b0)
                if H.SC.search(m.group(0)) and html.unescape(H.SC.search(m.group(0)).group(2)).strip() == s1]
        assert len(hits) == 1, (n, s1, len(hits))
        m = hits[0]; tmpl = m.group(0)
        e = m.end()
        while True:
            e = f.x.find(eqstyle.esc(endtxt), e + 1); assert e > 0
            k = f.x.rfind('<', 0, e)
            if f.x.startswith('<hp:t>', k) or f.x.startswith('<hp:lineBreak', k):
                break
        e += len(eqstyle.esc(endtxt))
        assert '</hp:run>' not in f.x[m.start():e]
        rep = ''.join(('</hp:t>' + neweq(tmpl, pc) + '<hp:t>') if i % 2 else eqstyle.esc(pc).replace('⏎', '<hp:lineBreak/>') for i, pc in enumerate(re.split(r'⟦(.*?)⟧', markup)))
        # 앞: 수식 자리(글 밖) → <hp:t>를 열고 닫기, 뒤: endtxt는 <hp:t> 안이므로 열린 채로 이어짐
        f.x = f.x[:m.start()] + '<hp:t>' + rep + f.x[e:]
        f.x = f.x.replace('<hp:t></hp:t>', ''); H._PCACHE.clear(); f.log.append(('span', n, s1))
    span(36, 'A=', '}', '⟦A= LEFT { a _{k} left| a _{k}⟧는 수열 ⟦LEFT { a _{n} RIGHT }⟧의 항, ⟦1 leq a _{k} leq 20 RIGHT }⟧')
    span(36, 'B=', '자연수}', '⟦B= LEFT { b _{k} left| b _{k}⟧는 수열 ⟦LEFT { b _{n} RIGHT }⟧의 항, ⟦k⟧는 ⟦1 leq k leq 10⟧인 자연수⟦it RIGHT }⟧')
    span(38, 'A=', '자연수}', '⟦A= LEFT { {a _{k}} ^{2} left| a _{k}⟧는 수열 ⟦LEFT { a _{n} RIGHT }⟧의 항, ⟦k⟧는 ⟦1 leq k leq 10⟧인 자연수⟦it RIGHT }⟧')
    span(38, 'B=', '자연수}', '⟦B= LEFT { LEFT ( -1 RIGHT ) ^{k} a _{k} left| a _{k}⟧는 수열 ⟦LEFT { a _{n} RIGHT }⟧의 항, ⟦k⟧는 ⟦1 leq k leq 10⟧인 자연수⟦it RIGHT }⟧')
    f.eqsub(38, 'q', 'alpha_10', 'alpha _{10}')
    f.eqsub(38, 'q', 'beta _10', 'beta _{10}')
    f.eqsub(38, 'q', 'alpha _{1} over {alpha} _{2} = LEFT ( beta _{1} over {beta} _{2} RIGHT )', '{alpha _{1}} over {alpha _{2}} = LEFT ( {beta _{1}} over {beta _{2}} RIGHT )')

f.x = eqstyle.flush(f.x)
f.save(out)
print(out, f.log)
