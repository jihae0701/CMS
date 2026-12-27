"""대수실전 단원 PDF의 '보이는 결함'을 글자 위치·글자 코드만 바꿔 고친다(본문 내용은 바꾸지 않는다).

show(page_stream) 는 글자를 찍는 명령마다 절대 위치를 계산하고,
move(stream, f) 는 f(x, y, 순번, 명령)이 돌려준 (dx, dy)만큼 그 글자만 옮긴다.
"""
import re

NUM = r'[-+]?\d*\.?\d+'
TM = re.compile(rb'^((?:' + NUM.encode() + rb' ){6})Tm$')
TD = re.compile(rb'^(' + NUM.encode() + rb') (' + NUM.encode() + rb') T[dD]$')
SHOW = re.compile(rb'T[jJ]$')


def walk(s):
    """(줄 번호, 종류, 행렬) — 종류: tm, td, show"""
    m, tl = [1, 0, 0, 1, 0, 0], 0
    for i, ln in enumerate(re.split(rb'\r\n|\r|\n', s)):
        t = ln.strip()
        if t == b'BT':
            m = [1, 0, 0, 1, 0, 0]
        a = TM.match(t)
        if a:
            m = [float(v) for v in a[1].split()]
            yield i, 'tm', list(m), t
            continue
        a = TD.match(t)
        if a:
            x, y = float(a[1]), float(a[2])
            tl = -y if t.endswith(b'TD') else tl
            m = m[:4] + [m[4] + x * m[0] + y * m[2], m[5] + x * m[1] + y * m[3]]
            yield i, 'td', list(m), t
            continue
        if t == b'T*':
            m = m[:4] + [m[4] - tl * m[2], m[5] - tl * m[3]]
            yield i, 'td', list(m), t
            continue
        assert not t.endswith((b'T*', b"'", b' TL')), t
        if SHOW.search(t):
            yield i, 'show', list(m), t


def move(s, f):
    """Tm/TD 를 모두 절대 위치(Tm)로 바꾸면서 f(x, y) → (dx, dy) 를 더한다."""
    L = re.split(rb'\r\n|\r|\n', s)
    n = 0
    for i, k, m, t in walk(s):
        if k in ('tm', 'td'):
            dx, dy = f(m[4], m[5])
            if k == 'td' or dx or dy:
                n += bool(dx or dy)
                L[i] = b' '.join(('%.4f' % v).rstrip('0').rstrip('.').encode() or b'0'
                                 for v in m[:4] + [m[4] + dx, m[5] + dy]) + b' Tm'
    return b'\n'.join(L), n


ROMAN = {'log': b'<004b004e>8.9<0046>', 'tan': b'<00530040>-10.1<004d>', 'cos': b'<0042004e>31<0052>'}
ITAL = {'log': (b'02ea', b'02ed', b'02e6'), 'tan': (b'02f2', b'02e0', b'02ec'), 'cos': (b'02e2', b'02ed', b'02f1')}
TC = {'log': b'-.0226 Tc', 'tan': b'-.0448 Tc', 'cos': b'-.0005 Tc'}


def upright(s, spots):
    """기울임꼴로 찍힌 함수 이름을 바로 세운다.

    spots: (이름, x, y, 앞 간격, 뒤로 밀 거리, 다음 글자가 같은 묶음이면 그 x 또는 None, 줄 오른쪽 끝 또는 None)
    줄 오른쪽 끝을 주면(양쪽 정렬된 줄) 밀린 거리를 그 끝까지 고르게 줄여 0으로 만든다.
    """
    s, _ = move(s, lambda x, y: (0, 0))
    L = s.split(b'\n')
    ops = list(walk(s))
    todo = []
    for name, x, y, pre, dn, nxt, end in spots:
        pat = re.compile(rb'(?:-?[\d.]+)?'.join([rb'<?((?:[0-9a-f]{4})*)' + ITAL[name][0] + rb'>?',
                                                 rb'<?' + ITAL[name][1] + rb'>?',
                                                 rb'<?' + ITAL[name][2] + rb'((?:[0-9a-f]{4})*)>?']))
        c = [(i, m) for i, k, m, t in ops if k == 'show' and abs(m[5] - y) < .6 and x - 45 < m[4] < x + 1
             and pat.search(t) and i not in [q[0] for q in todo if abs(q[2][1] - x) < 1]]
        c = max(c, key=lambda q: q[1][4])
        todo.append((c[0], c[1], (name, x, y, pre, dn, nxt), pat))
    # 뒤에 오는 글자 밀기
    def f(px, py):
        d = 0
        for name, x, y, pre, dn, nxt, end in spots:
            if abs(py - y) <= 12.5 and x + 1 < px < (end or x + 200):
                d += dn
                if end:
                    last = max(q[1] for q in spots if abs(q[2] - y) < 1)
                    if x == last:
                        d *= max(0, (end - px) / (end - last))
        return d, 0
    n = 0
    for i, k, m, t in ops:
        if k in ('tm', 'td'):
            d = f(m[4], m[5])[0]
            if d:
                n += 1
                L[i] = b' '.join(b'%.4f' % v for v in m[:4] + [m[4] + d, m[5]]) + b' Tm'
    # 글자 바꾸기
    for i, m, (name, x, y, pre, dn, nxt), pat in todo:
        t = L[i]
        g = pat.search(t)
        base = sum(q[4] for q in spots if abs(q[2] - y) < 1 and q[1] < x - 1)
        out = []
        head = t[:g.start()] + (b'<' + g[1] + b'>' if g[1] else b'')
        head = head.rstrip()
        if head not in (b'', b'['):
            out.append(head.lstrip(b'[').join([b'[', b'] TJ']))
        tail = g[2] or b''
        rest = t[g.end():].rstrip(b'TJj ').rstrip(b']')
        rest = re.sub(rb'^-?[\d.]+', b'', rest)
        M = lambda px, up=0: b' '.join(b'%.4f' % v for v in m[:4] + [px, m[5] + up]) + b' Tm'
        prev = next(l for l in reversed(L[:i]) if l.endswith(b' Tc'))
        out += [M(x + base + pre, .45 if name == 'log' else .6), TC[name], b'[' + ROMAN[name] + b']TJ', prev]
        if tail or rest:
            assert nxt, (t, tail, rest)
            out += [M(nxt + base + dn), b'[' + (b'<' + tail + b'>' if tail else b'') + rest + b']TJ']
        L[i] = b'\n'.join(out)
    return b'\n'.join(L), n


def band(rows, x_val):
    """빠른 정답: rows = [(원래 기준선, 새 기준선, 새 분수선 옮김)] 아래 줄 전체를 함께 내린다."""
    def f(x, y):
        if x < 289:
            return 0, 0
        for lo, hi, dl, dv in rows:
            if lo <= y < hi:
                return 0, (dv if x > x_val else dl)
        return 0, 0
    return f


def fix(u, p, s):
    """단원 u, 쪽 p 의 내용 스트림을 고쳐서 돌려준다. (고친 스트림, 설명) 또는 (s, None)"""
    k = (str(u), p)
    if k == ('2', 8):     # 유형 03: 번호가 동그라미 밑에 숨고 제목이 왼쪽 끝에 붙음 → 다른 유형과 같은 자리
        f = lambda x, y: ((13.86 if x < 50 else 4.62) if abs(y - 763.16) < .1 and 45 < x < 100 else 0, 0)
        s, n = move(s, f); assert n == 2, n
        return s, "유형 03 번호·제목 자리"
    if k == ('5', 1):
        s, _ = upright(s, [('log', 180.6, 441.14, 0, 1.86, None, None), ('log', 109.02, 419.30, 0, 1.86, None, None),
                           ('log', 416.04, 408.80, 0, 1.86, None, None)])
        return s, 'log 3곳 바로 세움'
    if k == ('5', 3):
        s, _ = upright(s, [('log', 222.6, 572.78, 0, 2.4, 233.53, None), ('log', 452.88, 727.34, 0, 2.4, None, None)])
        return s, 'log 2곳 바로 세움'
    if k == ('5', 8):
        s, _ = upright(s, [('log', 143.58, 354.80, 0, 1.86, None, None)])
        return s, '18번 log 바로 세움'
    if k == ('5', 10):
        s, _ = upright(s, [('log', 507.9, 413.84, 0, 1.86, None, None)])
        return s, '30번 log 바로 세움'
    if k == ('7', 13):
        s, _ = upright(s, [('log', 437.22, 549.02, 0, 1.86, None, 557.5)])
        return s, '42번 log 바로 세움'
    if k == ('8', 8):
        s, n = re.subn(rb'80\.88 0 0 9 465\.96 401\.9', b'85.2 0 0 9 465.96 401.9', s)
        assert n == 1                  # 19번 분모가 길어지는 만큼 분수선도 늘임
        s, _ = upright(s, [('tan', 78.74, 350.30, 1.5, 1.5, 92.10, None), ('tan', 137.36, 350.30, 1.5, 1.5, 150.72, 297.5),
                           ('tan', 483.72, 397.22, 1.5, 2.7, None, 557.5)])
        return s, '17·19번 tan 3곳 바로 세움'
    if k == ('8', 9):
        s, _ = upright(s, [('cos', 197.58, 523.58, 1.5, 2.8, 209.70, None)])
        return s, '21번 cos 바로 세움'
    if k == ('8', 13):    # 39번 상자 식이 오른쪽 테두리에 닿음
        f = lambda x, y: (-2 if 59 < x < 294 and 728 < y < 737 else 0, 0)
        s, n = move(s, f); assert n > 20
        return s, '39번 상자 안 식을 가운데로'
    if k == ('10', 13):   # 32번 PD=a, PE=b 의 a, b 만 곧은 글자
        for a, b in ((b'<0040>Tj', b'<02e0>Tj'), (b'<0041>Tj', b'<02e1>Tj')):
            assert s.count(a) == 1
            s = s.replace(a, b)
        return s, '32번 a, b 기울임꼴로'
    if k == ('q', 4):     # 43·44번 분수 줄이 좁아 45번까지 겹침
        s, n = move(s, band([(658, 672.5, -3.85, -.1), (641, 657, -12.05, -8.25), (80, 641, -14.55, -14.55)], 322))
        return s, '4단원 43~45번 줄 간격'
    if k == ('q', 5):     # 43·46번
        s, n = move(s, band([(703, 720, -3.75, -.05), (674, 703, -8.1, -8.1), (656.5, 674, -11.85, -8.15), (80, 656.5, -14.6, -14.6)], 341))
        return s, '5단원 43~47번 줄 간격'
    return s, None
