# -*- coding: utf-8 -*-
"""2단원 사용자 편집(2026-12-13)과 같은 서식으로 맞춤
    python3 fmt_apply.py 입력.hwpx 출력.hwpx
- 본문(표·상자·미주 밖) 하는체 글자 → 10pt
- 조건·보기 상자(그리기 글상자) 글자 → 굴림 10pt, 문단 양쪽 정렬·어절 단위 줄바꿈,
  (가)(나)(다)·ㄱ.ㄴ.ㄷ.로 시작하는 문단은 내어쓰기 2252, 꼬리표 뒤 두 칸 → 한 칸
- 수식 글꼴 HYhwpEQ → HancomEQN
- '.  (단,' → '. (단,'"""
import sys, re, zipfile, os
src, dst = sys.argv[1], sys.argv[2]
NOBOX = '--nobox' in sys.argv   # 1단원(기준 파일)은 상자를 그대로 둠
z = zipfile.ZipFile(src)
h = z.read('Contents/header.xml').decode()
s = z.read('Contents/section0.xml').decode()

def fonts(lang):
    seg = h.split('lang="%s"' % lang)[1].split('</hh:fontface>')[0]
    return dict(re.findall(r'<hh:font id="(\d+)" face="([^"]+)"', seg))
HF = fonts('HANGUL')
LANGS = ['HANGUL', 'LATIN', 'HANJA', 'JAPANESE', 'OTHER', 'SYMBOL', 'USER']
GUL = {}
for L in LANGS:
    ids = [k for k, v in fonts(L).items() if v == '굴림']
    assert ids, L
    GUL[L.lower()] = ids[0]
CH = {m.group(1): m.group(0) for m in re.finditer(r'<hh:charPr id="(\d+)".*?</hh:charPr>', h, flags=re.S)}
PA = {m.group(1): m.group(0) for m in re.finditer(r'<hh:paraPr id="(\d+)".*?</hh:paraPr>', h, flags=re.S)}
newc, newp = [], []
nextc = [max(map(int, CH)) + 1]; nextp = [max(map(int, PA)) + 1]
cc, pc = {}, {}

def face(cid):
    return HF[re.search(r'<hh:fontRef hangul="(\d+)"', CH[cid]).group(1)]

def char(cid, gulim):
    key = (cid, gulim)
    if key in cc: return cc[key]
    t = CH[cid]
    t2 = re.sub(r'height="\d+"', 'height="1000"', t, count=1)
    if gulim and face(cid) != '굴림':
        t2 = re.sub(r'<hh:fontRef [^>]*/>', '<hh:fontRef ' + ' '.join('%s="%s"' % (k, v) for k, v in GUL.items()) + '/>', t2)
        for tag, val in [('ratio', '100'), ('spacing', '0'), ('relSz', '100'), ('offset', '0')]:
            t2 = re.sub(r'<hh:%s [^>]*/>' % tag, '<hh:%s ' % tag + ' '.join('%s="%s"' % (k, val) for k in GUL) + '/>', t2)
    if t2 == t:
        cc[key] = cid; return cid
    nid = str(nextc[0]); nextc[0] += 1
    newc.append(re.sub(r'id="\d+"', 'id="%s"' % nid, t2, count=1)); CH[nid] = newc[-1]
    cc[key] = nid; return nid

def para(pid, label):
    key = (pid, label)
    if key in pc: return pc[key]
    t = PA[pid]
    t2 = t
    al = re.search(r'horizontal="(\w+)"', t).group(1)
    if al in ('LEFT', 'JUSTIFY'):
        t2 = re.sub(r'horizontal="\w+"', 'horizontal="JUSTIFY"', t2, count=1)
    t2 = t2.replace('breakNonLatinWord="BREAK_WORD"', 'breakNonLatinWord="KEEP_WORD"')
    if label and al != 'CENTER':
        parts = t2.split('<hp:default>')
        if len(parts) == 2:
            parts[0] = re.sub(r'<hc:intent value="-?\d+"', '<hc:intent value="-2252"', parts[0])
            parts[1] = re.sub(r'<hc:intent value="-?\d+"', '<hc:intent value="-4504"', parts[1])
            t2 = '<hp:default>'.join(parts)
        else:
            t2 = re.sub(r'<hc:intent value="-?\d+"', '<hc:intent value="-2252"', t2)
    if t2 == t:
        pc[key] = pid; return pid
    nid = str(nextp[0]); nextp[0] += 1
    newp.append(re.sub(r'id="\d+"', 'id="%s"' % nid, t2, count=1)); PA[nid] = newp[-1]
    pc[key] = nid; return nid

LABEL = re.compile(r'^\s*(\((가|나|다|라|마)\)|[ㄱㄴㄷㄹ]\.)')
out = []; i = 0; stack = []
tok = re.compile(r'<hp:(tbl|drawText|endNote|footNote)\b[^>]*>|</hp:(tbl|drawText|endNote|footNote)>|<hp:p [^>]*>|<hp:run charPrIDRef="(\d+)"')
stat = {'body': 0, 'box_run': 0, 'box_para': 0}
for m in tok.finditer(s):
    g = m.group(0)
    if m.group(1):
        stack.append(m.group(1)); continue
    if m.group(2):
        stack.pop(); continue
    if 'endNote' in stack or 'footNote' in stack:
        continue
    inbox = bool(stack) and stack[-1] == 'drawText' and not NOBOX
    top = not stack
    if g.startswith('<hp:p '):
        if inbox:
            end = s.find('</hp:p>', m.end())
            txt = ''.join(re.findall(r'<hp:t>([^<]*)', s[m.end():end]))
            pid = re.search(r'paraPrIDRef="(\d+)"', g).group(1)
            npid = para(pid, bool(LABEL.match(txt)))
            if npid != pid:
                out.append(s[i:m.start()]); out.append(g.replace('paraPrIDRef="%s"' % pid, 'paraPrIDRef="%s"' % npid)); i = m.end(); stat['box_para'] += 1
        continue
    cid = m.group(3)
    if inbox:
        nid = char(cid, True); k = 'box_run'
    elif top and face(cid) == '하는체 Regular':
        nid = char(cid, False); k = 'body'
    else:
        continue
    if nid != cid:
        out.append(s[i:m.start()]); out.append('<hp:run charPrIDRef="%s"' % nid); i = m.end(); stat[k] += 1
out.append(s[i:]); s = ''.join(out)

# 상자 속 꼬리표 띄어쓰기
def boxtext(mm):
    t = mm.group(0)
    t = re.sub(r'(<hp:p [^>]*><hp:run charPrIDRef="\d+"><hp:t>)\s+(\((?:가|나|다|라|마)\)|[ㄱㄴㄷㄹ]\.)', r'\1\2', t)
    t = re.sub(r'(\((?:가|나|다|라|마)\)|[ㄱㄴㄷㄹ]\.) {2,}', r'\1 ', t)
    return t
parts = re.split(r'(<hp:endNote\b.*?</hp:endNote>)', s, flags=re.S)
for k in range(0, len(parts), 2):
    if not NOBOX:
        parts[k] = re.sub(r'<hp:drawText\b.*?</hp:drawText>', boxtext, parts[k], flags=re.S)
    parts[k] = parts[k].replace('.  (단,', '. (단,')
s = ''.join(parts)
neq = s.count('font="HYhwpEQ"')
s = s.replace('font="HYhwpEQ"', 'font="HancomEQN"')

if newc:
    h = h.replace('</hh:charProperties>', ''.join(newc) + '</hh:charProperties>')
if newp:
    h = h.replace('</hh:paraProperties>', ''.join(newp) + '</hh:paraProperties>')
h = re.sub(r'<hh:charProperties itemCnt="\d+">', '<hh:charProperties itemCnt="%d">' % len(CH), h)
h = re.sub(r'<hh:paraProperties itemCnt="\d+">', '<hh:paraProperties itemCnt="%d">' % len(PA), h)
zo = zipfile.ZipFile(dst + '.tmp', 'w')
for it in z.infolist():
    d = z.read(it.filename)
    if it.filename == 'Contents/header.xml': d = h.encode()
    if it.filename == 'Contents/section0.xml': d = s.encode()
    zo.writestr(it, d, compress_type=it.compress_type)
zo.close(); os.replace(dst + '.tmp', dst)
print(os.path.basename(dst), stat, '새 글자모양', len(newc), '새 문단모양', len(newp), '수식 글꼴', neq)
