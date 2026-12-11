# -*- coding: utf-8 -*-
"""autoconv 뒤 2차 정리
- 조건제시법 left{ x vert … right} → LEFT { x left| … RIGHT }, 부등호 둘레 ` 없애기
- '(' ⟦a⟧ ', ' ⟦b⟧ ')' / '(' ⟦a,~b⟧ ')' → ⟦(a,~b)⟧
- 선지 번호 뒤 한 칸(번호와 수식이 다른 run일 때도)
- 한글과 한글 사이 강제 줄바꿈 → 빈칸
    python3 autofix2.py 파일.hwpx"""
import sys, re, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hwpxedit as H, eqauto, eqstyle

EQ = r'<hp:equation\b(?:(?!</hp:equation>).)*?</hp:equation>'


def setb(s):
    t = s
    t = re.sub(r'(?i)\bleft\s*\{\s*`*\s*([a-z])\s*`*\s*(?:left\s*\||vert|\|)\s*`*\s*', r'LEFT { \1 left| ', t)
    if 'LEFT { ' in t and ' left| ' in t:
        t = re.sub(r'\s*`*\s*\bright\s*\}', ' RIGHT }', t)
        t = re.sub(r'\s*`*\s*\bright\s*$', ' RIGHT }', t)
    t = re.sub(r'\s*`+\s*(leq|geq|LEQ|GEQ|le|ge)\s*`+\s*', r' \1 ', t)
    t = re.sub(r'\ble\b', 'leq', t); t = re.sub(r'\bge\b', 'geq', t)
    return t


def _grp(t, i):
    d = 0; j = i
    while j < len(t):
        d += {'{': 1, '}': -1}.get(t[j], 0); j += 1
        if d == 0:
            return j
    return -1


PTSUB = r"[A-Z]'*(?:\s*_\s*\{?\s*\w+\s*\}?)?"


def ptnorm(c):
    c = re.sub(r"([A-Z]'*)\s*_\s*\{?\s*(\w+)\s*\}?", r'\1 _{\2} ', c)
    return re.sub(r'\s+', ' ', c).strip().replace('} ', '}').replace('}', '} ').strip()


def geo2(t):
    t = re.sub(r'\bbar\s+([A-Z]{1,3})\b', r'bar{\1}', t)
    t = re.sub(r'\bbar\s*\{', 'bar{', t)
    # bar{…} → overline {rm …}  (안의 rm·it·` 지움, 첨자 든 것은 두기)
    out = ''; i = 0
    while True:
        k = t.find('bar{', i)
        if k < 0 or (k > 0 and t[k - 1].isalpha() and t[k - 4:k] != 'over' ):
            if k < 0:
                return out + t[i:]
            out += t[i:k + 4]; i = k + 4; continue
        e = _grp(t, k + 3)
        inner = t[k + 4:e - 1]
        core = re.sub(r'\b(?:rm|it)\b|`', ' ', inner)
        core = re.sub(r'\s+', ' ', core).strip()
        core = re.sub(r'\{\s*(\w+)\s*\}', r'{\1}', core)
        sq = ''
        m2 = re.fullmatch(r"([A-Z' ]+?)\s*\^\{2\}", core)
        if m2:
            core = m2.group(1).strip(); sq = ' ^{2}'
        m3 = re.fullmatch(r"(?:%s\s*)+" % PTSUB, core) if '_' in core else None
        if m3:
            core = ptnorm(core)
        if m3 or sq:
            rep = 'overline {rm %s}' % core
            if sq:
                rep = '{' + rep + '}' + sq
            out += t[i:k] + rep; i = e; continue
        if '_' in core or '^' in core or not re.fullmatch(r"[A-Z][A-Z' ]*(?:prime)?(?: ?[A-Z' ]*(?:prime)?)*", core):
            out += t[i:e]; i = e; continue
        core = core.replace(' prime', "'").replace(' ', '')
        rep = 'overline {rm %s}' % core
        a = k; b = e
        out += t[i:a] + rep; i = b
        m = re.match(r'\s*\^\s*\{?2\}?', t[i:])
        if m and not (out.endswith('{' + rep) and t[i:i + 1] == '}'):
            out = out[:-len(rep)] + '{' + rep + '} ^{2}'; i += m.end()


def angle2(t):
    t = re.sub(r"ANGLE\s*`*\s*(?:rm\s*`*\s*)?([A-Z])\s*`*\s*([A-Z])\s*`*\s*([A-Z])", r'angle {rm \1\2\3}', t)
    t = re.sub(r"ANGLE\s*`*\s*(?:rm\s*`*\s*)?([A-Z])(?![A-Za-z])\s*`?", r'angle {rm \1} ', t)
    t = re.sub(r'\s*`\s*\^\{circ\}', '^{circ}', t)
    t = re.sub(r"(?:ANGLE|\bangle)\s+((?:%s\s*){3})" % PTSUB, lambda m: 'angle {rm ' + ptnorm(m.group(1)) + '} ', t)
    return t


def script(el):
    return html.unescape(H.SC.search(el).group(2))


def with_script(el, sc):
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(sc) + el[sm.end(2):]
    return eqauto.resize(el, sc, eqstyle.sizes([sc]))


def main(path):
    x = H.load(path); n = {}
    eqstyle.DEFER = True
    # 1. 수식 정리
    def f(m):
        el = m.group(0); sm = H.SC.search(el)
        if not sm:
            return el
        old = html.unescape(sm.group(2)); new = setb(old)
        if 'bar{' in new:
            new = geo2(new)
        if 'ANGLE' in new or re.search(r'\bangle [A-Z]', new):
            new = angle2(new)
        if new != old:
            n['set'] = n.get('set', 0) + 1
            return with_script(el, new)
        return el
    x = re.sub(EQ, f, x, flags=re.S)
    # 2. 괄호 묶기:  …(</hp:t>EQ[<hp:t>, </hp:t>EQ]<hp:t>)…
    pat = re.compile(r'\(</hp:t>(' + EQ + r')(?:<hp:t>,\s*</hp:t>(' + EQ + r'))?<hp:t>\)', re.S)
    def g(m):
        a = script(m.group(1)).strip()
        if m.group(2):
            sc = '(' + a + ',~' + script(m.group(2)).strip() + ')'
        else:
            if ',' not in a:      # (⟦p⟧) 같은 것은 두기
                return m.group(0)
            sc = '(' + a + ')'
        n['paren'] = n.get('paren', 0) + 1
        return '</hp:t>' + with_script(m.group(1), sc) + '<hp:t>'
    x = pat.sub(g, x).replace('<hp:t></hp:t>', '')
    # 3. 선지 번호 뒤 한 칸
    x, k = re.subn(r'([①②③④⑤])</hp:t>(</hp:run><hp:run\b[^>]*>)(?=<hp:equation)', r'\1 </hp:t>\2', x); n['choice_sp'] = k
    # 4. 한글-줄바꿈-한글
    x, k = re.subn(r'([가-힣])<hp:lineBreak/>([가-힣])', r'\1 \2', x); n['lb'] = k
    # 5. 한글 사이 여러 칸 → 한 칸, 붙여 쓴 말
    def sp(m):
        t = re.sub(r'(?<=[가-힣,.])  +(?=[가-힣])', ' ', m.group(1))
        for a, b in (('일때', '일 때'), ('할때', '할 때')):
            t = t.replace(a, b)
        return '<hp:t>' + t + '</hp:t>'
    x = re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', sp, x)
    # 6. 해설 첫 줄 '[정답] 그림 ④⏎…' → '[정답] ④⏎그림…'
    def ans(m):
        n['ans'] = n.get('ans', 0) + 1
        return m.group(1) + m.group(3) + '<hp:lineBreak/></hp:t>' + m.group(2) + '<hp:t>'
    x = re.sub(r'(\[정답\] </hp:t>)(<hp:pic\b.*?</hp:pic>)<hp:t>([①②③④⑤])<hp:lineBreak/>', lambda m: m.group(1)[:-len('</hp:t>')] + m.group(3) + '<hp:lineBreak/></hp:t>' + m.group(2) + '<hp:t>', x, flags=re.S)
    x = eqstyle.flush(x)
    H.save(path, x)
    print(path, n)




TOK = r'(?:\d+(?:\.\d+)?|[A-Za-z]|pi|theta|alpha|beta|gamma|omega)'


def latex2(s):
    t = s
    t = re.sub(r'\bleft\s*\{\s*([a-z])\s*_\s*\{?\s*([a-z])\s*\}?\s*right\s*\}?', r'LEFT { \1 _{\2} RIGHT }', t)
    t = re.sub(r'\bsin\s*\^\s+x', 'sin ^{2} x', t)
    t = re.sub(r'(\d?)(?<![A-Za-z])(?:sqrt|root)\s*(\d+)', lambda m: (m.group(1) + ' ' if m.group(1) else '') + 'sqrt {' + m.group(2) + '}', t)
    t = re.sub(r'([A-Za-z0-9)}\]])\s*_\s*([A-Za-z0-9])(?![A-Za-z0-9{])', r'\1 _{\2}', t)
    t = re.sub(r'([A-Za-z0-9)}\]])\s*`?\s*\^\s*([A-Za-z0-9])(?![A-Za-z0-9{])', r'\1 ^{\2}', t)
    t = re.sub(r'(?<![{\w])(%s)\s+over\s+(%s)(?![\w{])' % (TOK, TOK), r'{\1} over {\2}', t)
    t = re.sub(r'(?<![{\w])(%s)\s+over\s+(?=\{)' % TOK, r'{\1} over ', t)
    t = re.sub(r'(?<=\})\s+over\s+(%s)(?![\w{])' % TOK, r' over {\1}', t)
    t = re.sub(r'\bleft\s*\(', 'LEFT (', t); t = re.sub(r'\bright\s*\)', 'RIGHT )', t)
    t = re.sub(r'\bangle\s+rm\s+', 'angle ', t); t = re.sub(r'\(\s*angle', '(angle', t)
    if 'bar' in t:
        t = geo2(t)
    if re.search(r'ANGLE|\bangle [A-Z]', t):
        t = angle2(t)
    t = re.sub(r'\s*`+\s*$', '', t)
    t = re.sub(r' {2,}', ' ', t).strip()
    return t


def main2(path):
    x = H.load(path); eqstyle.DEFER = True; cnt = [0]
    def f(m):
        el = m.group(0); sm = H.SC.search(el)
        if not sm:
            return el
        old = html.unescape(sm.group(2)); new = latex2(old)
        if new != old:
            cnt[0] += 1
            return with_script(el, new)
        return el
    x = re.sub(EQ, f, x, flags=re.S)
    x = eqstyle.flush(x); H.save(path, x); print(path, 'latex2', cnt[0])


if __name__ == '__main__':
    if sys.argv[1] == '--latex':
        for p in sys.argv[2:]:
            main2(p)
    else:
        for p in sys.argv[1:]:
            main(p)
