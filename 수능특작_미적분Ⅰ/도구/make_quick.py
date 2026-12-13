# -*- coding: utf-8 -*-
"""수능특작 과목별 빠른 정답 파일 만들기
    python3 make_quick.py 틀.hwpx 기준원본.hwpx 빠른정답.json 과목명 시작쪽 출력.hwpx 단원명1 단원명2 ...
틀: 확통 1단원 완성본(바탕쪽·머리말·쪽 번호 틀). 기준원본: 확통 1단원 원본(끝의 '빠른 정답' 제목 상자·정답 표 모양).
- 머리말의 단원명 → '빠른 정답', 과목명 → 과목명
- 첫 문단: 구역·단·머리말·새 쪽 번호만 남기고 '빠른 정답' 제목 상자
- 단원마다: 단원명 줄(굵게) + 정답 표(한 줄에 5문항, 번호 칸 회색 — 기준원본 표 모양). 번호·숫자 정답은 수식, ①~⑤는 글자"""
import sys, re, json, random, zipfile, html
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
import su_fix  # noqa: tools 경로
import eqauto, eqstyle

TPL, REF, JS, SUBJ, START, OUT = sys.argv[1:7]
UNITS = sys.argv[7:]
z = zipfile.ZipFile(TPL)
x = z.read('Contents/section0.xml').decode()
r = zipfile.ZipFile(REF).read('Contents/section0.xml').decode()
ans = json.load(open(JS))
assert len(UNITS) == len(ans), (len(UNITS), len(ans))


def rid():
    return str(random.randint(1000000000, 2100000000))


def top_paras(s):
    out = []; d = 0
    for m in re.finditer(r'<(/?)hp:p\b[^>]*?(/?)>', s):
        if m.group(2) == '/':
            continue
        if m.group(1) == '':
            if d == 0:
                st = m.start()
            d += 1
        else:
            d -= 1
            if d == 0:
                out.append((st, m.end()))
    return out


# ── 기준원본의 제목 상자·정답 표
rp = top_paras(r)
k = [i for i, (a, b) in enumerate(rp) if '빠른 정답' in r[a:b]][-1]
title_p = r[rp[k][0]:rp[k][1]]
grid_p = r[rp[k + 1][0]:rp[k + 1][1]]
title_tbl = re.search(r'<hp:tbl\b.*</hp:tbl>', title_p, re.S).group(0)
g = re.search(r'<hp:tbl\b.*</hp:tbl>', grid_p, re.S).group(0)
g_open = re.match(r'<hp:tbl\b[^>]*>', g).group(0)
g_head = g[len(g_open):g.find('<hp:tr>')]            # sz·pos·margin
cells = re.findall(r'<hp:tc\b.*?</hp:tc>', g.split('</hp:tr>')[0], re.S)
num_tc, ans_tc = cells[0], cells[1]                  # 회색 번호 칸, 정답 칸
eq_tmpl = re.search(r'<hp:equation\b.*?</hp:equation>', num_tc, re.S).group(0)
grid_pre = grid_p[:grid_p.find('<hp:tbl')]
grid_post = grid_p[grid_p.find('</hp:tbl>') + 9:]


def eq(script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + rid() + q.group(2), eq_tmpl, count=1)
    sm = re.search(r'(<hp:script>)(.*?)(</hp:script>)', el, re.S)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def cell(tc, col, row, content):
    """content: None(빈 칸) | ('t', 글자) | ('eq', 수식)"""
    run = re.search(r'(<hp:run charPrIDRef="\d+">)(.*?)(</hp:run>)', tc, re.S)
    if content is None:
        inner = '<hp:t/>'
    elif content[0] == 't':
        inner = '<hp:t>' + eqstyle.esc(content[1]) + '</hp:t>'
    else:
        inner = eq(content[1]) + '<hp:t/>'
    tc = tc[:run.start(2)] + inner + tc[run.end(2):]
    tc = re.sub(r'<hp:cellAddr colAddr="\d+" rowAddr="\d+"/>', '<hp:cellAddr colAddr="%d" rowAddr="%d"/>' % (col, row), tc)
    return tc


def answer(a):
    a = a.strip()
    if re.fullmatch(r'[①②③④⑤]+(?:,\s*[①②③④⑤]+)*', a):
        return ('t', a)
    return ('eq', a)


def grid(lst):
    rows = (len(lst) + 4) // 5
    trs = []
    for rr in range(rows):
        tcs = []
        for c in range(5):
            i = rr * 5 + c
            if i < len(lst):
                tcs.append(cell(num_tc, 2 * c, rr, ('eq', str(i + 1))))
                tcs.append(cell(ans_tc, 2 * c + 1, rr, answer(lst[i])))
            else:
                tcs.append(cell(num_tc, 2 * c, rr, None))
                tcs.append(cell(ans_tc, 2 * c + 1, rr, None))
        trs.append('<hp:tr>' + ''.join(tcs) + '</hp:tr>')
    op = re.sub(r'\bid="\d+"', 'id="%s"' % rid(), g_open, count=1)
    op = re.sub(r'rowCnt="\d+"', 'rowCnt="%d"' % rows, op)
    head = re.sub(r'(<hp:sz width="\d+" widthRelTo="ABSOLUTE" height=")\d+', lambda q: q.group(1) + str(1900 * rows), g_head)
    return grid_pre + op + head + ''.join(trs) + '</hp:tbl>' + grid_post


LS = '<hp:linesegarray><hp:lineseg textpos="0" vertpos="0" vertsize="1100" textheight="1100" baseline="935" spacing="660" horzpos="0" horzsize="29620" flags="393216"/></hp:linesegarray>'


def label(text):
    return ('<hp:p id="0" paraPrIDRef="25" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
            '<hp:run charPrIDRef="34"><hp:t>' + eqstyle.esc(text) + '</hp:t></hp:run>' + LS + '</hp:p>')


def blank():
    return '<hp:p id="0" paraPrIDRef="25" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="37"/>' + LS + '</hp:p>'


# ── 틀 문서: 첫 문단(구역·머리말·쪽 번호)만 남기고 본문 바꾸기
tp = top_paras(x)
first = x[tp[0][0]:tp[0][1]]
# 첫 문단 안의 표(제목 상자·노트)를 모두 빼고 '빠른 정답' 제목 상자 하나
nn = re.search(r'<hp:ctrl><hp:newNum [^>]*/></hp:ctrl>', first)
assert nn, 'newNum 못 찾음'
endp = first.rfind('<hp:t/></hp:run>', 0, first.rfind('<hp:linesegarray>'))
assert endp > nn.end()
tt = re.sub(r'(<hp:tbl\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + rid() + q.group(2), title_tbl, count=1)
first = first[:nn.end()] + tt + first[endp:]
first = first[:first.rfind('<hp:linesegarray>')] + '<hp:linesegarray><hp:lineseg textpos="0" vertpos="0" vertsize="3286" textheight="3286" baseline="2793" spacing="0" horzpos="0" horzsize="29620" flags="393216"/></hp:linesegarray></hp:p>'
first = re.sub(r'<hp:newNum num="\d+"', '<hp:newNum num="%s"' % START, first)
parts = [first]
for i, (u, k) in enumerate(zip(UNITS, sorted(ans, key=int))):
    parts.append(label(u))
    parts.append(grid(ans[k]))
    parts.append(blank())
x = x[:tp[0][0]] + ''.join(parts) + x[tp[-1][1]:]

# 머리말: 단원명 → 빠른 정답, 과목명
unit1 = re.search(r'<hp:header\b.*?</hp:header>', x, re.S).group(0)
texts = re.findall(r'<hp:t>([^<]*)</hp:t>', unit1)
old_unit = [t for t in texts if re.match(r'\d+\. ', t)][0]
old_subj = [t for t in texts if t not in ('수능특작', old_unit)]
def hdr(m):
    h = m.group(0).replace('<hp:t>%s</hp:t>' % old_unit, '<hp:t>빠른 정답</hp:t>')
    for s in old_subj:
        h = h.replace('<hp:t>%s</hp:t>' % s, '<hp:t>%s</hp:t>' % SUBJ)
    return h
x = re.sub(r'<hp:header\b.*?</hp:header>', hdr, x, flags=re.S)
x = eqstyle.flush(x)

# 쓰이지 않는 그림(노트·문제 그림)은 남겨도 열리지만 크기를 줄이려 지움 — 머리말 로고 등 쓰이는 것만 남김
hpf = z.read('Contents/content.hpf').decode()
used = set(re.findall(r'binaryItemIDRef="([^"]+)"', x))
for part in ('Contents/header.xml', 'Contents/masterpage0.xml', 'Contents/masterpage1.xml'):
    if part in z.namelist():
        used |= set(re.findall(r'binaryItemIDRef="([^"]+)"', z.read(part).decode()))
items = dict(re.findall(r'<opf:item id="([^"]+)" href="([^"]+)"', hpf))
drop = {href for iid, href in items.items() if href.startswith('BinData/') and iid not in used}
hpf = re.sub(r'<opf:item id="([^"]+)" href="(BinData/[^"]+)"[^>]*/>', lambda m: '' if m.group(2) in drop else m.group(0), hpf)
with zipfile.ZipFile(OUT, 'w') as zo:
    for info in z.infolist():
        if info.filename in drop:
            continue
        data = z.read(info.filename)
        if info.filename == 'Contents/section0.xml':
            data = x.encode()
        elif info.filename == 'Contents/content.hpf':
            data = hpf.encode()
        zo.writestr(info, data, compress_type=info.compress_type)
print(OUT, '단원', len(UNITS), '문항', sum(len(v) for v in ans.values()), '그림 뺌', len(drop), '머리말', old_unit, old_subj, '→', SUBJ)
