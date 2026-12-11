# -*- coding: utf-8 -*-
"""수능특작 대수: 기준(수능특작 확통 1단원) 편집 상태로 맞추기
    python3 su_build.py 기준.hwpx 대상.hwpx 출력.hwpx "단원명" 시작쪽 정답.json
1) 맨 앞: 기준의 머리말 2개(홀수: 제목+과목명, 짝수: 제목+로고) + 쪽 번호 새로 시작 + 노트 표 8개, 그 뒤 대상의 예제 1
2) STEP 제목 [Step n]
3) 문제 첫 문단: 단 맨 위면 위 5pt, 가운데면 0 / 바로 밑이 선지면 아래 6pt, 상자·그림이면 0 (기준 문단 모양 36·52·53·54), 글자 하는체 10pt
4) 선지 문단: 기준 문단 모양 33(탭), 글자 하는체 10pt, 탭 하나로
5) 조건 상자 글자 굴림 10pt
6) 해설(미주): 글자 굴림 10pt, 양쪽 정렬, 첫 줄 '[정답] …'(정답 그림·'JYJ 수학교실' 묶음 지움, '[풀이]' 줄 지움)
7) 끝의 정답 목록 지우고 정답을 json으로"""
import sys, re, json, zipfile, shutil, random, copy
from lxml import etree
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from make_unit import HeaderImport, write_header, top_paras

BASE, TGT, OUT, NAME, START, ANS = sys.argv[1:7]
SUBJ = sys.argv[7] if len(sys.argv) > 7 else '대수'
bz, tz = zipfile.ZipFile(BASE), zipfile.ZipFile(TGT)
bx = bz.read('Contents/section0.xml').decode()
tx = tz.read('Contents/section0.xml').decode()
th_text = tz.read('Contents/header.xml').decode()
hi = HeaderImport(etree.fromstring(bz.read('Contents/header.xml')), etree.fromstring(tz.read('Contents/header.xml')))
log = {}


def elem_end(s, start, tag):
    depth = 0
    for t in re.finditer(r'<(/?)hp:%s\b[^>]*?(/?)>' % tag, s[start:]):
        if t.group(2) == '/':
            if depth == 0:
                return start + t.end()
            continue
        depth += 1 if t.group(1) == '' else -1
        if depth == 0:
            return start + t.end()


def children(r):
    i = r.index('>') + 1; end = r.rindex('</hp:run>'); out = []
    while i < end:
        m = re.compile(r'<hp:(\w+)\b[^>]*?(/?)>').search(r, i)
        if not m or m.start() >= end:
            break
        e = m.end() if m.group(2) == '/' else elem_end(r, m.start(), m.group(1))
        out.append((m.group(1), r[m.start():e])); i = e
    return out


def remap(s):
    s = re.sub(r'borderFillIDRef="(\d+)"', lambda m: 'borderFillIDRef="%s"' % hi.borderFill(m.group(1)), s)
    s = re.sub(r'paraPrIDRef="(\d+)"', lambda m: 'paraPrIDRef="%s"' % hi.paraPr(m.group(1)), s)
    s = re.sub(r'charPrIDRef="(\d+)"', lambda m: 'charPrIDRef="%s"' % hi.charPr(m.group(1)), s)
    s = re.sub(r'styleIDRef="\d+"', 'styleIDRef="0"', s)
    s = re.sub(r'(<hp:(?:tbl|pic|rect|container)\b[^>]*\bid=")\d+(")', lambda m: m.group(1) + str(random.randint(1000000000, 2000000000)) + m.group(2), s)
    return s


# ---------------------------------------------------------------- 1) 맨 앞
bp = top_paras(bx)[0]; b0 = bx[bp[0]:bp[1]]
r1s = b0.index('</hp:run>', b0.index('<hp:secPr')) + len('</hp:run>')
r1e = elem_end(b0, r1s, 'run')
brun = b0[r1s:r1e]
kids = children(brun)
hdr = [c for t, c in kids if t == 'ctrl' and '<hp:header' in c]
notes = [c for t, c in kids if t == 'tbl' and 'rowCnt="28"' in c]
assert len(hdr) == 2 and len(notes) == 12, (len(hdr), len(notes))
hdr = [h.replace('<hp:t>여러 가지 순열</hp:t>', '<hp:t>%s</hp:t>' % NAME).replace('<hp:t>확률과 통계</hp:t>', '<hp:t>%s</hp:t>' % SUBJ) for h in hdr]
# 짝수 쪽 머리말의 로고 그림: 대상에 새 그림 파일로
bhpf = bz.read('Contents/content.hpf').decode(); thpf = tz.read('Contents/content.hpf').decode()
logo_id = re.search(r'binaryItemIDRef="(\w+)"', hdr[1]).group(1)
lhref = re.search(r'<opf:item id="%s" href="([^"]+)"[^>]*>' % logo_id, bhpf)
used = [int(n) for n in re.findall(r'id="image(\d+)"', thpf)]
new_id = 'image%d' % (max(used) + 1)
ext = lhref.group(1).rsplit('.', 1)[1]
new_href = 'BinData/%s.%s' % (new_id, ext)
item = re.sub(r'id="%s" href="[^"]+"' % logo_id, 'id="%s" href="%s"' % (new_id, new_href), lhref.group(0))
thpf = thpf.replace('</opf:manifest>', item + '</opf:manifest>', 1)
hdr[1] = hdr[1].replace('binaryItemIDRef="%s"' % logo_id, 'binaryItemIDRef="%s"' % new_id)
newnum = '<hp:ctrl><hp:newNum num="%s" numType="PAGE"/></hp:ctrl>' % START
# 대상 첫 문단: 구역 설정 run + 예제 1
tp = top_paras(tx)[0]; t0 = tx[tp[0]:tp[1]]
t1s = t0.index('</hp:run>', t0.index('<hp:secPr')) + len('</hp:run>')
secrun_part = t0[:t1s]  # 문단 머리 + 구역 설정 run
t1e = elem_end(t0, t1s, 'run')
trun = t0[t1s:t1e]
tkids = children(trun)
ex1 = ''.join(c for t, c in tkids if t != 'ctrl' or '<hp:newNum' not in c)
cp_run = re.match(r'<hp:run charPrIDRef="(\d+)">', trun).group(1)
front_run = '<hp:run charPrIDRef="%s">' % cp_run + ''.join(remap(h) for h in hdr) + newnum + ''.join(remap(n) for n in notes[:8]) + ex1 + '</hp:run>'
# 줄 배치: 기준의 노트 표 줄 8개 + 예제 줄
bls = re.findall(r'<hp:lineseg [^>]*/>', b0[b0.rfind('<hp:linesegarray>'):])
tls = re.findall(r'<hp:lineseg [^>]*/>', t0[t0.rfind('<hp:linesegarray>'):])
lsa = '<hp:linesegarray>' + ''.join(bls[:8]) + ''.join(re.sub(r'textpos="\d+"', 'textpos="%d"' % (8 * 8 + 8 + i), l) for i, l in enumerate(tls)) + '</hp:linesegarray>'
newp0 = secrun_part + front_run + lsa + '</hp:p>'
tx = tx[:tp[0]] + newp0 + tx[tp[1]:]
log['front'] = 'header 2, notes 8, newNum %s' % START
# 대상의 옛 머리말·쪽 번호 지움
n_old = 0
for m in list(re.finditer(r'<hp:ctrl><hp:header\b', tx))[2:][::-1]:
    e = elem_end(tx, m.start(), 'ctrl'); tx = tx[:m.start()] + tx[e:]; n_old += 1
olds = [m for m in re.finditer(r'<hp:ctrl><hp:newNum num="(\d+)" numType="PAGE"/></hp:ctrl>', tx)]
for m in olds[1:][::-1]:
    tx = tx[:m.start()] + tx[m.end():]
log['old_header_removed'] = n_old; log['old_newnum_removed'] = len(olds) - 1

# ---------------------------------------------------------------- 2) STEP 제목
tx, n = re.subn(r'<hp:t>\[STEP (\d)\]', r'<hp:t>[Step \1]', tx); log['step'] = n

# ---------------------------------------------------------------- 공통: 기준 모양 가져오기
PP = {k: hi.paraPr(v) for k, v in {'choice': '33', 'sol': '39'}.items()}
CP = {k: hi.charPr(v) for k, v in {'q': '39', 'cond': '41', 'sol': '46', 'mark': '38'}.items()}
NS = {'hh': 'http://www.hancom.co.kr/hwpml/2011/head', 'hc': 'http://www.hancom.co.kr/hwpml/2011/core', 'hp': 'http://www.hancom.co.kr/hwpml/2011/paragraph'}
CLONES = {}


def clone_pp(src, prev, nxt):
    """대상 문단 모양 src를 복사해 양쪽 정렬·문단 위/아래 간격(pt)만 바꾼 새 모양"""
    key = (src, prev, nxt)
    if key in CLONES:
        return CLONES[key]
    tl = hi.lst(hi.T, 'paraProperties')
    e = copy.deepcopy(tl.find('hh:paraPr[@id="%s"]' % src, NS))
    e.find('hh:align', NS).set('horizontal', 'JUSTIFY')
    for mg in e.iter('{%s}margin' % NS['hh']):
        inner = mg.getparent().tag.endswith('case')
        mg.find('hc:prev', NS).set('value', str(prev * (100 if inner else 200)))
        mg.find('hc:next', NS).set('value', str(nxt * (100 if inner else 200)))
    nid = str(max(int(x.get('id')) for x in tl.findall('hh:paraPr', NS)) + 1)
    e.set('id', nid); tl.append(e); hi.added.append(('paraProperties', None, e))
    CLONES[key] = nid
    return nid


SPACING = {'top6': (5, 6), 'mid6': (0, 6), 'top0': (5, 0), 'mid0': (0, 0)}
# 번호 문단: 기준처럼 둘째 줄부터 번호 너비만큼 들여 쓰지 않음(autoIndent 0)
th_text = re.sub(r'(<hh:numbering id="2"[^>]*>.*?<hh:paraHead [^>]*level="1"[^>]*?)autoIndent="1"', r'\1autoIndent="0"', th_text, count=1, flags=re.S)
log['pp'] = PP; log['cp'] = CP


def strip_notes(p):
    return re.sub(r'<hp:endNote\b.*?</hp:endNote>', '', p, flags=re.S)


def plain(p):
    q = strip_notes(p)
    q = re.sub(r'<hp:equation\b.*?</hp:equation>', 'E', q, flags=re.S)
    return re.sub(r'<[^>]+>', '', ''.join(re.findall(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>', q))).strip()


def set_run_cp(p, cp, skip_note=True):
    """문단 p의 run 글자 모양을 cp로(미주 기호가 든 run은 그대로, 미주 안은 건드리지 않음)"""
    out, i = [], 0
    for m in re.finditer(r'<hp:run charPrIDRef="(\d+)"(/?)>', p):
        pass
    # 미주 내용을 자리표로 빼고 바꾼 뒤 되돌림
    keep = []
    def hold(m):
        keep.append(m.group(0)); return '\x00%d\x00' % (len(keep) - 1)
    q = re.sub(r'<hp:endNote\b.*?</hp:endNote>', hold, p, flags=re.S)
    q = re.sub(r'<hp:run charPrIDRef="\d+">(?!<hp:ctrl>\x00)', '<hp:run charPrIDRef="%s">' % cp, q)
    q = re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], q)
    return q


def set_pp(p, pid):
    return re.sub(r'^(<hp:p\b[^>]*?paraPrIDRef=")\d+(")', r'\g<1>%s\2' % pid, p, count=1)


# ---------------------------------------------------------------- 3)~5) 문제·선지·조건 상자
paras = top_paras(tx)
rep = []
stat = {'top6': 0, 'mid6': 0, 'top0': 0, 'mid0': 0, 'choice': 0, 'cond': 0}
for i, (a, b) in enumerate(paras):
    p = tx[a:b]
    if '<hp:endNote ' in p or '<hp:endNote>' in p:   # 문제 첫 문단(구역 설정 문단의 endNotePr는 제외)
        if i == 0:
            continue
        own = p[p.rfind('<hp:linesegarray>'):]
        vp = int(re.search(r'vertpos="(\d+)"', own).group(1))
        nxt = tx[paras[i + 1][0]:paras[i + 1][1]] if i + 1 < len(paras) else ''
        boxed = any(t in nxt for t in ('<hp:tbl', '<hp:pic', '<hp:container')) or '<hp:pic' in strip_notes(p)
        key = ('top' if vp < 3000 else 'mid') + ('0' if boxed else '6')
        stat[key] += 1
        src = re.search(r'paraPrIDRef="(\d+)"', p).group(1)
        q = set_pp(p, clone_pp(src, *SPACING[key])); q = set_run_cp(q, CP['q'])
        q = re.sub(r'<hp:run charPrIDRef="\d+"><hp:ctrl><hp:endNote', '<hp:run charPrIDRef="%s"><hp:ctrl><hp:endNote' % CP['mark'], q)
        rep.append((a, b, q))
    else:
        t = plain(p)
        if t.startswith(('①', '②', '③', '④', '⑤')) and '<hp:tbl' not in p:
            q = set_pp(p, PP['choice']); q = set_run_cp(q, CP['q'])
            # 탭 앞뒤 빈칸 지우고 탭 하나로
            q = re.sub(r'<hp:t>((?:[^<]|<hp:tab\b[^>]*/>|<hp:lineBreak/>)*)</hp:t>',
                       lambda z: '<hp:t>' + re.sub(r' *(<hp:tab\b[^>]*/>)(?: *<hp:tab\b[^>]*/>)* *', r'\1', z.group(1)).rstrip() + '</hp:t>', q)
            q = q.replace('<hp:t></hp:t>', '<hp:t/>')
            stat['choice'] += 1
            rep.append((a, b, q))
        elif '<hp:tbl' in p and ('(가)' in t or 'ㄱ.' in t or re.search(r'rowCnt="4" colCnt="3"', p)) and '예제' not in t and 'Step' not in t:
            # 조건 상자(표) 안 글자
            q = re.sub(r'<hp:run charPrIDRef="\d+">(?=<hp:t>|<hp:equation|<hp:tab)', '<hp:run charPrIDRef="%s">' % CP['cond'], p)
            stat['cond'] += 1
            rep.append((a, b, q))
for a, b, q in reversed(rep):
    tx = tx[:a] + q + tx[b:]
log['paras'] = stat

# ---------------------------------------------------------------- 6) 해설
import collections
_bm = re.search(r'<hp:script[^>]*>\s*1\s*</hp:script></hp:equation><hp:t>\)\s*</hp:t>(?:(?!</hp:p>).)*?binaryItemIDRef="(image\d+)"', tx, re.S)
BADGE = _bm.group(1) if _bm else collections.Counter(re.findall(r'binaryItemIDRef="(image\d+)"', ''.join(re.findall(r'<hp:endNote\b.*?</hp:endNote>', tx, re.S)))).most_common(1)[0][0]
log['badge'] = BADGE
ans_from_notes = []
def fix_note(m):
    e = m.group(0)
    k = len(ans_from_notes) + 1
    # 'JYJ 수학교실' 묶음 개체, 정답 그림 지움
    e = re.sub(r'<hp:container\b.*?</hp:container>', '', e, flags=re.S)
    e = re.sub(r'<hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="%s".*?</hp:pic>' % BADGE, '<hp:t>[정답] </hp:t>', e, flags=re.S)
    ps = [(x.start(), elem_end(e, x.start(), 'p')) for x in re.finditer(r'<hp:p\b', e)]
    # 첫 문단이 비고 둘째 문단이 정답이면(묶음 지운 자리) 합침
    def text_of(seg):
        return ''.join(re.findall(r'<hp:t>([^<]*)</hp:t>', re.sub(r'<hp:equation\b.*?</hp:equation>', 'E', seg, flags=re.S))).strip()
    first = e[ps[0][0]:ps[0][1]]
    if not text_of(first) and '<hp:equation' not in first and len(ps) > 1:
        second = e[ps[1][0]:ps[1][1]]
        body = re.search(r'<hp:run charPrIDRef="\d+">(.*)</hp:run>', second, re.S)
        inner = re.findall(r'<hp:run charPrIDRef="\d+">(.*?)</hp:run>', second, re.S)
        content = ''.join(inner)
        first2 = re.sub(r'(</hp:ctrl>)(.*?)(</hp:run>)', lambda q: q.group(1) + '<hp:t> [정답] </hp:t>' + content + q.group(3), first, count=1, flags=re.S)
        e = e[:ps[0][0]] + first2 + e[ps[1][1]:]
        ps = [(x.start(), elem_end(e, x.start(), 'p')) for x in re.finditer(r'<hp:p\b', e)]
        first = e[ps[0][0]:ps[0][1]]
    # 첫 줄 '[정답]' 붙이기
    ft = text_of(first)
    if '[정답]' not in ft:
        first = re.sub(r'(</hp:autoNum></hp:ctrl>)<hp:t> ?', r'\1<hp:t> [정답] ', first, count=1)
    first = re.sub(r'\[정답\]\s*\[정답\]', '[정답]', first)
    first = re.sub(r'<hp:t> \[정답\] </hp:t><hp:t>\s*', '<hp:t> [정답] ', first)
    e = e[:ps[0][0]] + first + e[ps[0][1]:]
    ps = [(x.start(), elem_end(e, x.start(), 'p')) for x in re.finditer(r'<hp:p\b', e)]
    ans_from_notes.append(text_of(e[ps[0][0]:ps[0][1]]).replace('[정답]', '').strip())
    # '[풀이]' 줄 지움
    for s0, e0 in reversed(ps[1:]):
        if text_of(e[s0:e0]) == '[풀이]':
            e = e[:s0] + e[e0:]
    # 글자 굴림 10pt, 문단 양쪽 정렬(정렬이 왼쪽·양쪽이고 들여쓰기 없는 문단만)
    e = re.sub(r'<hp:run charPrIDRef="\d+"', '<hp:run charPrIDRef="%s"' % CP['sol'], e)
    def ppfix(q):
        pid = q.group(2)
        if pid in LJ:
            return q.group(1) + PP['sol'] + q.group(3)
        return q.group(0)
    e = re.sub(r'(<hp:p\b[^>]*?paraPrIDRef=")(\d+)(")', ppfix, e)
    return e

# 대상 header에서 '왼쪽/양쪽 정렬, 들여쓰기·여백 0' 문단 모양
LJ = set()
for m in re.finditer(r'<hh:paraPr id="(\d+)"[^>]*>(.*?)</hh:paraPr>', th_text, re.S):
    b = m.group(2)
    al = re.search(r'horizontal="(\w+)"', b).group(1)
    g = dict(re.findall(r'<hc:(intent|left|right) value="(-?\d+)"', b))
    if al in ('LEFT', 'JUSTIFY') and all(v == '0' for v in g.values()):
        LJ.add(m.group(1))
tx = re.sub(r'<hp:endNote\b.*?</hp:endNote>', fix_note, tx, flags=re.S)
log['notes'] = len(ans_from_notes)

# ---------------------------------------------------------------- 7) 끝의 정답 목록
paras = top_paras(tx)
cut = None
for i, (a, b) in enumerate(paras):
    p = tx[a:b]
    if re.search(r'<hp:equation\b.*?<hp:script[^>]*>\s*1\s*</hp:script>.*?</hp:equation><hp:t>\)', p, re.S) and BADGE in p and '<hp:endNote' not in p:
        cut = i          # 마지막 '1)' 문단(정답 목록 시작)
answers = {}
if cut is not None:
    for a, b in paras[cut:]:
        p = tx[a:b]
        m = re.search(r'<hp:script[^>]*>\s*(\d+)\s*</hp:script>.*?</hp:equation><hp:t>\)', p, re.S)
        if m:
            q = re.sub(r'<hp:pic\b.*?</hp:pic>', '', p, flags=re.S)
            q = re.sub(r'<hp:equation\b.*?<hp:script[^>]*>(.*?)</hp:script>.*?</hp:equation>', lambda z: '⟦' + z.group(1).strip() + '⟧', q, flags=re.S)
            t = ''.join(re.findall(r'<hp:t>([^<]*)</hp:t>|⟦[^⟧]*⟧', q))
            t = re.sub(r'<[^>]+>', '', q); t = re.sub(r'\s+', '', t)
            answers[m.group(1)] = re.sub(r'^⟦\d+⟧\)', '', t)
    # 마지막 문단 하나는 남김(빈 문단으로)
    a0 = paras[cut][0]; zlast = paras[-1]
    lastp = tx[zlast[0]:zlast[1]]
    blank = re.sub(r'<hp:run\b.*</hp:run>', '<hp:run charPrIDRef="%s"/>' % CP['q'], re.sub(r'pageBreak="1"', 'pageBreak="0"', lastp), flags=re.S)
    tx = tx[:a0] + blank + tx[zlast[1]:]
log['answers_cut'] = len(answers)
json.dump({'answers_list': answers, 'answers_notes': ans_from_notes, 'log': log}, open(ANS, 'w'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- 저장
th_new = write_header(th_text, hi.added)
items = [(i, tz.read(i.filename)) for i in tz.infolist()]
with zipfile.ZipFile(OUT, 'w') as zo:
    for info, data in items:
        if info.filename == 'Contents/section0.xml':
            data = tx.encode()
        elif info.filename == 'Contents/header.xml':
            data = th_new.encode()
        elif info.filename == 'Contents/content.hpf':
            data = thpf.encode()
        zo.writestr(info, data, compress_type=info.compress_type)
    zo.writestr(new_href, bz.read(lhref.group(1)))
print(json.dumps(log, ensure_ascii=False))
