# -*- coding: utf-8 -*-
"""수능특작 대수: 내용·표기 고치기 공통 도구
    from su_fix import Fix
    f = Fix(path); f.eq_all(...); f.eq(n, part, old, new); f.text(...); f.autoeq(n, part, skip_first=True); f.merge(n, 'sol', 끝글); f.save(out)"""
import re, html, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hwpxedit as H, eqauto, eqstyle

EQEL = re.compile(r'<hp:equation\b.*?</hp:equation>', re.S)


class Fix:
    def __init__(self, path):
        self.path = path; self.x = H.load(path); self.log = []

    # ---- 수식 스크립트 일괄 바꾸기(문서 전체 또는 범위)
    def eq_map(self, func, spans=None, tag=''):
        x = self.x; out = []; last = 0; cnt = 0
        rng = spans or [(0, len(x))]
        pieces = []
        for a, b in rng:
            for m in EQEL.finditer(x, a, b):
                sm = H.SC.search(m.group(0))
                if not sm:
                    continue
                old = html.unescape(sm.group(2)); new = func(old)
                if new != old:
                    el = m.group(0); el = el[:sm.start(2)] + eqstyle.esc(new) + el[sm.end(2):]
                    el = eqauto.resize(el, new, eqstyle.sizes([new]))
                    pieces.append((m.start(), m.end(), el)); cnt += 1
        for s0, e0, el in sorted(pieces, reverse=True):
            x = x[:s0] + el + x[e0:]
        self.x = x; H._PCACHE.clear(); self.log.append((tag or 'eq_map', cnt))
        return cnt

    def eq(self, n, part, old, new, **kw):
        self.x = H.op_eq(self.x, H.region(self.x, n, part), old, new, kw.get('all', False), kw.get('first', False), kw.get('last', False), kw.get('nth'))
        H._PCACHE.clear(); self.log.append(('eq', n, part))

    def eqsub(self, n, part, find, rep):
        """범위에서 find가 든 수식 하나의 find → rep"""
        hits = []
        for a, b in H.region(self.x, n, part):
            for m in EQEL.finditer(self.x, a, b):
                sm = H.SC.search(m.group(0))
                if sm and find in html.unescape(sm.group(2)):
                    hits.append(html.unescape(sm.group(2)))
        if len(hits) != 1:
            raise ValueError('eqsub %d %s %r: %d곳' % (n, part, find, len(hits)))
        self.eq(n, part, hits[0], hits[0].replace(find, rep))

    def raw(self, n, part, old, new, count=1):
        """범위 안 XML 글 그대로 바꾸기(<hp:t> 글 등)"""
        spans = H.region(self.x, n, part)
        a, b = spans[0][0], spans[-1][1]
        seg = self.x[a:b]
        k = seg.count(old)
        if k < 1 or (count == 1 and k != 1):
            raise ValueError('raw %d %s %r: %d곳' % (n, part, old, k))
        self.x = self.x[:a] + seg.replace(old, new, count if count else -1) + self.x[b:]
        H._PCACHE.clear(); self.log.append(('raw', n, part, old[:20]))

    def text_all(self, old, new):
        """문서 전체 <hp:t> 글 안의 old → new"""
        cnt = [0]
        def f(m):
            t = m.group(1)
            if old in t:
                cnt[0] += t.count(old); t = t.replace(old, new)
            return '<hp:t>' + t + '</hp:t>'
        self.x = re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', f, self.x)
        H._PCACHE.clear(); self.log.append(('text_all', old, cnt[0]))

    # ---- 글 속 숫자·점 이름을 수식으로
    NUM = re.compile(r'\(?-?\d+(?:\.\d+)?(?:\s*(?:,|\+|-|=|<|>|×)\s*\(?-?\d+(?:\.\d+)?\)?)*\)?')
    PT = re.compile(r'(?<![A-Za-z가-힣])[A-Z]{1,4}(?![A-Za-z])')

    def _eq_el(self, script):
        tmpl = EQEL.search(self.x).group(0)
        el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
        sm = H.SC.search(el)
        el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
        return eqauto.resize(el, script, eqstyle.sizes([script]))

    @staticmethod
    def _numscript(v):
        v = v.strip()
        while v.endswith(','):
            v = v[:-1].rstrip()
        if v.startswith('(') and v.count('(') > v.count(')'):
            v = v[1:]
        if v.endswith(')') and v.count(')') > v.count('('):
            v = v[:-1]
        s = re.sub(r'\s*,\s*', ',~', v)
        s = re.sub(r'\s*×\s*', ' TIMES ', s)
        s = re.sub(r'(?<=[=<>(,~])-', ' it-', s) if False else s
        s = re.sub(r'\s+', '', s) if 'TIMES' not in s else s
        return v, s

    def autoeq(self, n, part, skip_first=False, points=True, nums=True, para_filter=None):
        spans = H.region(self.x, n, part)
        ps = H.paras_in(self.x, spans)
        if skip_first:
            ps = ps[1:]
        cnt = 0
        for s0, e0 in reversed(ps):
            p = self.x[s0:e0]
            if para_filter and not para_filter(p):
                continue
            if any(k in p for k in ('Clickhere', 'fieldBegin', '예제', '[Step')):
                continue
            def fix_t(m):
                nonlocal cnt
                t = m.group(1)
                if '<hp:tab' in t or '<hp:lineBreak' in t:
                    parts = re.split(r'(<hp:tab\b[^>]*/>|<hp:lineBreak/>)', t)
                else:
                    parts = [t]
                out = []
                for part_ in parts:
                    if part_.startswith('<hp:'):
                        out.append('<hp:t>' + part_ + '</hp:t>'); continue
                    txt = html.unescape(part_)
                    pat = []
                    if nums: pat.append(self.NUM.pattern)
                    if points: pat.append(self.PT.pattern)
                    rx = re.compile('|'.join('(?:%s)' % q for q in pat))
                    last = 0; buf = []
                    for w in rx.finditer(txt):
                        v = w.group(0)
                        # 제외: '다른 풀이 1', 번호 '(ⅰ)' 등
                        before = txt[max(0, w.start() - 6):w.start()]
                        if re.search(r'풀이\s*$|예제\s*$|Step\s*$', before):
                            continue
                        if re.fullmatch(r'[A-Z]{1,4}', v):
                            script = 'rm ' + v; core = v; st = w.start(); en = w.end()
                        else:
                            core, script = self._numscript(v)
                            st = w.start() + v.find(core); en = st + len(core)
                            if not re.search(r'\d', core):
                                continue
                        buf.append(eqstyle.esc(txt[last:st]))
                        buf.append('\x02' + script + '\x02'); last = en; cnt += 1
                    buf.append(eqstyle.esc(txt[last:]))
                    out.append('<hp:t>' + ''.join(buf) + '</hp:t>')
                res = ''.join(out)
                res = re.sub(r'\x02(.*?)\x02', lambda q: '</hp:t>' + self._eq_el(q.group(1)) + '<hp:t>', res)
                return res.replace('<hp:t></hp:t>', '')
            p2 = re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', fix_t, p)
            self.x = self.x[:s0] + p2 + self.x[e0:]
        H._PCACHE.clear(); self.log.append(('autoeq', n, part, cnt))
        return cnt

    def merge(self, n, part, end_text):
        """글이 end_text로 끝나는 문단과 다음 문단을 한 문단으로(다음 문단의 run을 앞 문단 끝에 붙임)"""
        ps = H.paras_in(self.x, H.region(self.x, n, part))
        for i, (s0, e0) in enumerate(ps[:-1]):
            if H.render(self.x[s0:e0]).strip().endswith(end_text):
                s1, e1 = ps[i + 1]
                p0, p1 = self.x[s0:e0], self.x[s1:e1]
                runs1 = re.search(r'^<hp:p\b[^>]*>(.*?)<hp:linesegarray>', p1, re.S).group(1)
                k = p0.rfind('<hp:linesegarray>')
                sep = '<hp:run charPrIDRef="%s"><hp:t> </hp:t></hp:run>' % re.search(r'<hp:run charPrIDRef="(\d+)"', p0).group(1)
                newp = p0[:k] + sep + runs1 + p0[k:]
                self.x = self.x[:s0] + newp + self.x[e0:s1] + self.x[e1:]
                H._PCACHE.clear(); self.log.append(('merge', n, end_text)); return
        raise ValueError('merge %d %r 못 찾음' % (n, end_text))

    def tq(self, n, part, old, markup, all_=False):
        """범위 <hp:t> 글 속 old(글자만)를 markup(글⟦수식⟧)으로. 수식은 같은 run 안에 들어가 글자 모양을 따른다."""
        spans = H.region(self.x, n, part) if n else [(0, len(self.x))]
        a, b = spans[0][0], spans[-1][1]
        eo = eqstyle.esc(old)
        hits = []
        for m in re.finditer(re.escape(eo), self.x[a:b]):
            s = a + m.start()
            if not any(s0 <= s < e0 for s0, e0 in spans):
                continue
            k = self.x.rfind('<', 0, s)
            if not (self.x.startswith('<hp:t>', k) or self.x.startswith('<hp:tab', k) or self.x.startswith('<hp:lineBreak', k)):
                continue
            hits.append(s)
        if not hits or (len(hits) > 1 and not all_):
            raise ValueError('tq %s %s %r: %d곳' % (n, part, old, len(hits)))
        tmpl = EQEL.search(self.x, a, b) or EQEL.search(self.x)
        def eqel(script):
            el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl.group(0), count=1)
            sm = H.SC.search(el)
            el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
            return eqauto.resize(el, script, eqstyle.sizes([script]))
        rep = ''.join(('</hp:t>' + eqel(pc) + '<hp:t>') if i % 2 else eqstyle.esc(pc) for i, pc in enumerate(re.split(r'⟦(.*?)⟧', markup)))
        for s in reversed(hits):
            self.x = self.x[:s] + rep + self.x[s + len(eo):]
        self.x = self.x.replace('<hp:t></hp:t>', '')
        H._PCACHE.clear(); self.log.append(('tq', n, part, old[:15], len(hits)))

    def para(self, n, part, find, markup, nth=None):
        """범위에서 render가 find를 포함하는 문단(하나)을 markup(글⟦수식⟧⇥⏎)으로 다시 짠다.
        글자 모양은 그 문단 첫 글 run, 수식 틀은 그 문단(없으면 범위)의 첫 수식."""
        spans = H.region(self.x, n, part)
        ps = [(s, e) for s, e in H.paras_in(self.x, spans) if find in H.render(self.x[s:e])]
        if nth is not None:
            ps = ps[nth:nth + 1]
        if len(ps) != 1:
            raise ValueError('para %d %s %r: %d곳' % (n, part, find, len(ps)))
        s0, e0 = ps[0]; p = self.x[s0:e0]
        body = re.search(r'^(<hp:p\b[^>]*>)(.*?)(<hp:linesegarray>.*)$', p, re.S)
        head, runs, tail = body.groups()
        lead = ''
        m0 = re.match(r'<hp:run charPrIDRef="\d+"><hp:ctrl>.*?</hp:ctrl>', runs, re.S)
        if m0 and '<hp:autoNum' in m0.group(0):        # 해설 첫 문단의 미주 번호는 남긴다
            lead = m0.group(0) + '</hp:run>'
        bad = re.sub(r'<hp:ctrl><hp:autoNum.*?</hp:ctrl>', '', runs, flags=re.S)
        if re.search(r'<hp:(ctrl|tbl|pic|rect|container|endNote)\b', bad):
            raise ValueError('para %d %r: 글·수식 아닌 개체' % (n, find))
        cp = re.search(r'<hp:run charPrIDRef="(\d+)">(?:<hp:ctrl>.*?</hp:ctrl>)?<hp:t>', runs, re.S)
        cp = cp.group(1) if cp else re.search(r'charPrIDRef="(\d+)"', runs).group(1)
        tab = re.search(r'<hp:tab\b[^>]*/>', self.x[spans[0][0]:spans[-1][1]]) or re.search(r'<hp:tab\b[^>]*/>', self.x)
        tmpl = EQEL.search(p) or EQEL.search(self.x, spans[0][0], spans[-1][1]) or EQEL.search(self.x)
        out = []
        for i, piece in enumerate(re.split(r'⟦(.*?)⟧', markup)):
            if i % 2:
                el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl.group(0), count=1)
                sm = H.SC.search(el)
                el = el[:sm.start(2)] + eqstyle.esc(piece) + el[sm.end(2):]
                out.append(eqauto.resize(el, piece, eqstyle.sizes([piece])))
            elif piece:
                t = eqstyle.esc(piece).replace('⇥', tab.group(0)).replace('⏎', '<hp:lineBreak/>')
                out.append('<hp:t>' + t + '</hp:t>')
        newruns = lead + '<hp:run charPrIDRef="%s">%s</hp:run>' % (cp, ''.join(out))
        if lead:
            newruns = lead[:-len('</hp:run>')] + ''.join(out) + '</hp:run>'
        ls = re.search(r'<hp:lineseg\b[^>]*/>', tail).group(0)
        tail = '<hp:linesegarray>' + ls + '</hp:linesegarray></hp:p>'
        self.x = self.x[:s0] + head + newruns + tail + self.x[e0:]
        H._PCACHE.clear(); self.log.append(('para', n, part, find[:15]))

    def save(self, out):
        import shutil
        if out != self.path:
            shutil.copy(self.path, out)
        H.save(out, self.x)
