# -*- coding: utf-8 -*-
"""수능특작 확통: 앞(머리말 2·쪽 번호·노트 8)만 기준(확통 1단원)처럼 + 끝의 빠른 정답 지움(json으로)
    (su_build.py의 1)·7)만. 본문은 이미 기준 모양)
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
SUBJ = sys.argv[7] if len(sys.argv) > 7 else '확률과 통계'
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
ex1 = ''.join(c for t, c in tkids if not (t == 'ctrl' and ('<hp:newNum' in c or '<hp:header' in c)) and not (t == 'tbl' and 'rowCnt="28"' in c))
n_tnotes = sum(1 for t, c in tkids if t == 'tbl' and 'rowCnt="28"' in c)
cp_run = re.match(r'<hp:run charPrIDRef="(\d+)">', trun).group(1)
front_run = '<hp:run charPrIDRef="%s">' % cp_run + ''.join(remap(h) for h in hdr) + newnum + ''.join(remap(n) for n in notes[:8]) + ex1 + '</hp:run>'
# 줄 배치: 기준의 노트 표 줄 8개 + 예제 줄
bls = re.findall(r'<hp:lineseg [^>]*/>', b0[b0.rfind('<hp:linesegarray>'):])
tls = re.findall(r'<hp:lineseg [^>]*/>', t0[t0.rfind('<hp:linesegarray>'):])
lsa = '<hp:linesegarray>' + ''.join(bls[:8]) + ''.join(re.sub(r'textpos="\d+"', 'textpos="%d"' % (8 * 8 + 8 + i), l) for i, l in enumerate(tls[n_tnotes:])) + '</hp:linesegarray>'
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


# ---------------------------------------------------------------- 7) 끝의 빠른 정답
paras = top_paras(tx)
cut = [i for i, (a, b) in enumerate(paras) if '빠른 정답' in re.sub(r'<hp:script>.*?</hp:script>', '', tx[a:b], flags=re.S)]
assert cut, '빠른 정답 없음'
cut = cut[-1]
answers = {}
rest = tx[paras[cut][0]:]
for tc in re.findall(r'<hp:tc\b.*?</hp:tc>', rest, re.S):
    pass
cells = []
for tc in re.findall(r'<hp:tc\b.*?</hp:tc>', rest, re.S):
    q = re.sub(r'<hp:equation\b.*?<hp:script[^>]*>(.*?)</hp:script>.*?</hp:equation>', lambda z: z.group(1).strip(), tc, flags=re.S)
    q = re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>', '', q, flags=re.S)
    cells.append(re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', q)))
cells = [c for c in cells if c and c != '빠른정답']
for k in range(0, len(cells) - 1, 2):
    if cells[k].isdigit():
        answers[cells[k]] = cells[k + 1]
zlast = paras[-1]; lastp = tx[zlast[0]:zlast[1]]
blank = re.sub(r'<hp:run\b.*</hp:run>', '<hp:run charPrIDRef="%s"/>' % re.search(r'<hp:run charPrIDRef="(\d+)"', lastp).group(1), re.sub(r'pageBreak="1"', 'pageBreak="0"', lastp), flags=re.S)
tx = tx[:paras[cut][0]] + blank + tx[zlast[1]:]
log['answers_cut'] = len(answers)
notes_ans = []
for e in re.findall(r'<hp:endNote\b.*?</hp:endNote>', tx, re.S):
    p0 = e[:e.find('</hp:p>')]
    q = re.sub(r'<hp:equation\b.*?<hp:script[^>]*>(.*?)</hp:script>.*?</hp:equation>', lambda z: z.group(1).strip(), p0, flags=re.S)
    t = ''.join(re.findall(r'<hp:t>([^<]*)</hp:t>|(?<=>)([^<>]+)(?=<)', q)[0]) if False else re.sub(r'<[^>]+>', '', re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>', '', q, flags=re.S))
    notes_ans.append(re.sub(r'\s+', '', t).replace('[정답]', ''))
log['notes'] = len(notes_ans)
json.dump({'answers_list': answers, 'answers_notes': notes_ans, 'log': log}, open(ANS, 'w'), ensure_ascii=False, indent=1)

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
