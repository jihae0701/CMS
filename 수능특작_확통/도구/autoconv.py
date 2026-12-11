# -*- coding: utf-8 -*-
"""문제·해설 글 속 숫자·점 이름을 수식으로 + 공통 수식 표기 정리 + 공통 글자 고침.
    python3 autoconv.py 입력.hwpx 출력.hwpx [기록.txt]
- 숫자 덩어리: 'log 2=0.3010', '1+8+27+64=100', '-56<-55.92<-55', '1, 8, 27, 64', '(2, 1)', '2>1' …
- 점 이름: 대문자 1~3자(A, AB, OP) → rm, 바로 뒤 좌표 '(…)'도 함께.
- 건너뜀: 예제·Step 상자, 누름틀(○○ 대비), '[Step n]', '다른 풀이 n', 문단 맨 앞 '(n)'.
- 새로 만든 수식이 기존 수식과 바로 붙으면 하나로 합침."""
import sys, re, html, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hwpxedit as H, eqauto, eqstyle

EQEL = re.compile(r'<hp:equation\b.*?</hp:equation>', re.S)
NEWID = 2100000000

NUM = r'-?\d+(?:\.\d+)?'
OP = r'\s*(?:[-+×=<>]|≤|≥)\s*'
CHUNK = r'(?:log\s*)?%s(?:%s(?:log\s*)?%s)*' % (NUM, OP, NUM)
LIST = r'%s(?:\s*,\s*%s)*' % (CHUNK, CHUNK)
PAREN = r'\(\s*%s\s*\)' % LIST
PTN = r'(?<![A-Za-z가-힣\[])[A-Z]{1,4}(?![A-Za-z\]])(?:\s*%s)?' % PAREN
TOKEN = re.compile(r'(?P<pt>%s)|(?P<par>%s(?:\s*,\s*%s)*)|(?P<num>(?:^[=<>]\s*)?(?<![0-9A-Za-z_.])%s(?![0-9A-Za-z_.]))' % (PTN, PAREN, PAREN, LIST))


def script_of(v, kind):
    s = v.strip()
    s = re.sub(r'\s*,\s*', ',~', s)
    s = s.replace('×', ' TIMES ').replace('≤', ' leq ').replace('≥', ' geq ')
    s = re.sub(r'log\s*(?=\d)', 'log`', s)
    s = re.sub(r'(?<=[=<>(~])\s*-', ' it-', s) if False else s
    s = re.sub(r'(?<=[^ ])\s+(?=[-+=<>])|(?<=[-+=<>])\s+', '', s) if 'TIMES' not in s else s
    if kind == 'pt':
        s = 'rm ' + s
    s = re.sub(r'([=<>])-', r'\1 it-', s)
    return s


def skip_spans(x):
    """예제·Step 상자 표, 누름틀 문단의 범위"""
    out = []
    for m in re.finditer(r'<hp:tbl\b', x):
        e = H.find_unique if False else None
        depth, i = 0, m.start()
        for t in re.finditer(r'<(/?)hp:tbl\b[^>]*?(/?)>', x[m.start():]):
            if t.group(2) == '/':
                continue
            depth += 1 if t.group(1) == '' else -1
            if depth == 0:
                end = m.start() + t.end(); break
        seg = x[m.start():end]
        txt = ''.join(re.findall(r'<hp:t>([^<]*)', seg))
        if '예제' in txt or 'Step' in txt or 'STEP' in txt:
            out.append((m.start(), end))
    for m in re.finditer(r'<hp:fieldBegin\b', x):
        e = x.find('<hp:fieldEnd', m.start())
        out.append((m.start(), e))
    return out


def convert(x, regions, log):
    skips = skip_spans(x)
    tmpl = EQEL.search(x, regions[0][0]).group(0)
    cnt = [0]

    def mk(script):
        el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(NEWID + random.randint(0, 40000000)) + q.group(2), tmpl, count=1)
        sm = H.SC.search(el)
        el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
        return eqauto.resize(el, script, eqstyle.sizes([script]))

    pieces = []
    for a, b in regions:
        for m in re.finditer(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', x[a:b]):
            s0 = a + m.start()
            if any(p <= s0 < q for p, q in skips):
                continue
            raw = m.group(1)
            # 문단 맨 앞인지(앞에 같은 문단의 글·수식이 없는지)
            pstart = x.rfind('<hp:p ', 0, s0)
            para_head = not re.search(r'<hp:t>[^<]|<hp:equation', x[pstart:s0])
            parts = re.split(r'(<hp:tab\b[^>]*/>|<hp:lineBreak/>)', raw)
            out = []; changed = False
            for pi, part in enumerate(parts):
                if part.startswith('<hp:'):
                    out.append(part); continue
                txt = html.unescape(part)
                buf = []; last = 0
                for t in TOKEN.finditer(txt):
                    v = t.group(0); kind = t.lastgroup
                    before = txt[max(0, t.start() - 8):t.start()]
                    if re.search(r'(풀이|예제|Step|STEP|단계)\s*$', before):
                        continue
                    if kind == 'par' and pi == 0 and para_head and t.start() == 0 and re.fullmatch(r'\(\d\)', v.strip()):
                        continue
                    if kind == 'num' and re.fullmatch(r'\d{4}', v) and re.match(r'\s*(년|대비|학년도)', txt[t.end():]):
                        continue
                    if kind == 'num' and re.match(r'\s*\)', txt[t.end():]) and t.start() == 0:
                        continue
                    if kind == 'pt' and re.match(r'[A-Z]+', v).group(0) in ('I', 'GDP', 'GNP', 'CPI', 'KTX', 'TV', 'PC', 'UN', 'OK', 'PM', 'AM', 'CO', 'DNA', 'LED', 'CCTV', 'USB', 'IT', 'AI'):
                        continue
                    sc = script_of(v, kind)
                    buf.append(eqstyle.esc(txt[last:t.start()]))
                    buf.append('\x02' + sc + '\x02'); last = t.end(); changed = True; cnt[0] += 1
                    log.append(v + '  →  ' + sc)
                buf.append(eqstyle.esc(txt[last:]))
                out.append(''.join(buf))
            if changed:
                body = '<hp:t>' + ''.join(out) + '</hp:t>'
                body = re.sub('\x02(.*?)\x02', lambda q: '</hp:t>' + mk(q.group(1)) + '<hp:t>', body)
                body = body.replace('<hp:t></hp:t>', '')
                pieces.append((s0, a + m.end(), body))
    for s0, e0, body in reversed(pieces):
        x = x[:s0] + body + x[e0:]
    return x, cnt[0]


def merge_new(x, log):
    """새 수식(id ≥ NEWID)이 앞뒤 수식과 바로 붙어 있으면 합침"""
    pat = re.compile(r'(<hp:equation\b[^>]*\bid="(\d+)"(?:(?!</hp:equation>).)*?<hp:script>)([^<]*)(</hp:script></hp:equation>)<hp:equation\b[^>]*\bid="(\d+)"(?:(?!</hp:equation>).)*?<hp:script>([^<]*)</hp:script></hp:equation>', re.S)
    n = 0
    while True:
        done = True
        for m in pat.finditer(x):
            if int(m.group(2)) >= NEWID or int(m.group(5)) >= NEWID:
                a, b = html.unescape(m.group(3)), html.unescape(m.group(6))
                sc = (a.rstrip() + ' ' + b.lstrip()).strip()
                sc = re.sub(r'\s+([=<>])\s*-(?=\d)', r'\1 it-', sc) if False else sc
                el = m.group(1)[:-len('<hp:script>')] + '<hp:script>' + eqstyle.esc(sc) + m.group(4)
                el = re.sub(r'(\bid=")\d+(")', lambda q: q.group(1) + str(NEWID + random.randint(0, 40000000)) + q.group(2), el, count=1)
                el = eqauto.resize(el, sc, eqstyle.sizes([sc]))
                x = x[:m.start()] + el + x[m.end():]
                log.append('합침: ' + a + ' | ' + b); n += 1; done = False
                break
        if done:
            break
    # 새 id를 보통 범위로
    x = re.sub(r'(<hp:equation\b[^>]*\bid=")(\d+)(")', lambda q: q.group(1) + (str(random.randint(1000000000, 2000000000)) if int(q.group(2)) >= NEWID else q.group(2)) + q.group(3), x)
    return x, n


# ---------------------------------------------------------------- 공통 수식 표기
def geo(s):
    s = re.sub(r'\{bar\{\s*`?\s*rm\s*`?\s*([A-Z]+)\s*\}\}', r'overline {rm \1}', s)
    s = re.sub(r'(?<![A-Za-z])(?:rm|RM)\s*(?=\{|=|ANGLE|bar|$)', '', s)
    s = re.sub(r'^RM', '', s)
    s = re.sub(r'\{bar\{([A-Z]+)\}\}', r'overline {rm \1}', s)
    s = re.sub(r'bar\{([A-Z]+)\}', r'overline {rm \1}', s)
    s = re.sub(r'ANGLE\s*([A-Z]{3})', r'angle {rm \1}', s)
    s = re.sub(r'\s*˚', '^{circ}', s)
    s = re.sub(r'\s*°', '^{circ}', s)
    s = re.sub(r'\s*DEG\b\s*', '^{circ}', s)
    s = re.sub(r'\b(tan|sin|cos)(\d)', r'\1 \2', s)
    s = re.sub(r'overline \{rm ([A-Z]+)\}\s*\^\{2\}', r'{overline {rm \1}} ^{2}', s)
    return s.strip()


def unwrap_empty(t):
    # _{{}_{X}} / _{{}^{X}} → _{X}
    while True:
        m = re.search(r'([_^])\{\{\}[_^]\{', t)
        if not m:
            return t
        i = m.end(); d = 1; j = i
        while j < len(t) and d:
            d += {'{': 1, '}': -1}.get(t[j], 0); j += 1
        inner = t[i:j - 1]
        k = j
        while k < len(t) and t[k] == ' ':
            k += 1
        if k < len(t) and t[k] == '}':
            t = t[:m.start()] + m.group(1) + '{' + inner + '}' + t[k + 1:]
        else:
            return t


def glob(s):
    t = re.sub(r' {2,}', ' ', s).strip()
    t = unwrap_empty(t)
    t = re.sub(r'\{(\d+)`\}', r'{\1}', t)
    t = t.replace('CDOTS it CDOTS', 'CDOTS CDOTS').replace('–', '-').replace('，', ',')
    if re.search(r'bar\{|ANGLE|˚|°|DEG|\bRM', t):
        t = geo(t)
    t = re.sub(r'^\s*(?:rm|RM)\s*=', '=', t)
    t = re.sub(r'\b(log|lim)\s*`+\s*_', r'\1 _', t)
    t = re.sub(r'LEFT \{\s*`?\s*([a-z])\s*`?\s*(?:\||vert)\s*`?\s*', r'LEFT { \1 left| ', t)
    t = re.sub(r'`\s*,\s*~', ',~', t)
    t = re.sub(r',`(?!\s*$)', ',~', t)
    return t


def eq_map(x, func):
    pieces = []
    for m in EQEL.finditer(x):
        sm = H.SC.search(m.group(0))
        if not sm:
            continue
        old = html.unescape(sm.group(2)); new = func(old)
        if new != old:
            el = m.group(0); el = el[:sm.start(2)] + eqstyle.esc(new) + el[sm.end(2):]
            el = eqauto.resize(el, new, eqstyle.sizes([new]))
            pieces.append((m.start(), m.end(), el))
    for s0, e0, el in reversed(pieces):
        x = x[:s0] + el + x[e0:]
    return x, len(pieces)


def text_all(x, old, new):
    def f(m):
        return '<hp:t>' + m.group(1).replace(old, new) + '</hp:t>'
    return re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', f, x)


def main():
    src, out = sys.argv[1], sys.argv[2]
    logf = sys.argv[3] if len(sys.argv) > 3 else None
    import shutil
    if out != src:
        shutil.copy(src, out)
    x = H.load(out); log = []
    eqstyle.DEFER = True
    for a, b in (('㈎', '(가)'), ('㈏', '(나)'), ('㈐', '(다)'), ('(iii)', '(ⅲ)'), ('(ii)', '(ⅱ)'), ('(iv)', '(ⅳ)'), ('(vi)', '(ⅵ)'), ('(v)', '(ⅴ)'), ('(i)', '(ⅰ)'),
                 ('，', ', '), ('{다른 풀이 1}', '[다른 풀이 1]'), ('{다른 풀이 2}', '[다른 풀이 2]'), ('{다른 풀이}', '[다른 풀이]'), ('{참고}', '[참고]')):
        x = text_all(x, a, b)
    x = re.sub(r'([①②③④⑤])</hp:t>(?=<hp:equation)', r'\1 </hp:t>', x)
    x = re.sub(r' +(<hp:lineBreak/>)', r'\1', x)
    x = re.sub(r'(</hp:autoNum></hp:ctrl>)<hp:t>\s*</hp:t><hp:t>\s*\[정답\]', r'\1<hp:t> [정답]', x)
    for a, b in (('년후', '년 후'), ('이라하면', '이라 하면'), ('라하면', '라 하면'), ('라하자', '라 하자'), ('라할 때', '라 할 때')):
        x = text_all(x, a, b)
    x = re.sub(r'(</hp:equation>(?:</hp:run><hp:run\b[^>]*>)?<hp:t>)(사이|중에서|중 )', r'\1 \2', x)
    # 글 '=' 하나 뒤의 수식 → 수식 안으로
    def eqpre(m):
        el = m.group(2); sm = H.SC.search(el); sc = m.group(1) + html.unescape(sm.group(2))
        el = el[:sm.start(2)] + eqstyle.esc(sc) + el[sm.end(2):]
        return eqauto.resize(el, sc, eqstyle.sizes([sc]))
    x = re.sub(r'<hp:t>([=<>])</hp:t>(<hp:equation\b.*?</hp:equation>)', eqpre, x, flags=re.S)
    x, k1 = eq_map(x, glob)
    ens = H.endnotes(x)
    first = H.inner_para(x, ens[0][0])[0]
    regions = [(first, len(x))]          # 1번 문제부터 끝까지(미주 포함)
    x, k2 = convert(x, regions, log)
    x, k3 = merge_new(x, log)
    x = eqstyle.flush(x)
    H.save(out, x)
    print(out, '수식 정리', k1, '글→수식', k2, '합침', k3)
    if logf:
        open(logf, 'w', encoding='utf-8').write('\n'.join(log))


if __name__ == '__main__':
    main()
