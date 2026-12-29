# -*- coding: utf-8 -*-
"""내신 hwp에서 뽑은 글(hwp5text.py 결과 *.txt)을 문항으로 나눠 json으로 저장.
python3 -I naesin.py 글폴더 출력.json "설명"
- 기호 id = 파일이름-차례, q = 문제 글(해설이 있으면 이어서), ans = 원문 정답(검산 전), unit = 낱말로 가른 대략값."""
import re, glob, json, os, sys, collections
HEAD = re.compile(r'^\[20\d\d년 [^\]]*고사 [^\]]*\]$')
WR = re.compile(r'^\s*[\[<(〈【]?\s*(논술형|서답형|서술형|주관식|단답형)(?!\s*\d+\s*문항)[^\n]{0,12}')
JUNK = re.compile(r'^(--|\S*고등학교|1학년|공통|공통수학 ?1|선택형.*점|서답형.*점|\*지문\*|\[그림\]|\[표\]|20\d\d년?|1학기|중간고사|기말고사|[가-힣 ]{2,16} ~ [가-힣 ]{2,16}|논술형.*점|기말|중간|\d\.\d점|이 름|점 수|성명|과목코드|\s)+$')
CH = str.maketrans('➀➁➂➃➄❶❷❸❹❺', '①②③④⑤①②③④⑤')

def norm(l):
    l = l.translate(CH)
    return re.sub(r'\$\s*([①-⑤])\s*\$', r'\1', l) if '정답' in l else l      # 보기 줄은 '$..$ ② $..$'라 건드리지 않는다

def split(t):
    L = [norm(l) for l in t.split('\n') if l.strip()]
    its, cur = [], []
    if sum(bool(HEAD.match(l)) for l in L) > 8:
        for l in L:
            if HEAD.match(l):
                if '정답' in l: continue
                if cur: its.append(cur)
                cur = []
            else: cur.append(l)
        its.append(cur); return its      # 머리말만 있는 첫 덩이는 아래 '문제 글' 검사에서 빠진다
    for l in L:
        if WR.match(l) and cur: its.append(cur); cur = []
        cur.append(l)
        if re.search(r'⑤\s*\S', l) and not re.search('정답|답은|따라서', l): its.append(cur); cur = []
    if cur: its.append(cur)
    return its

ANS = [re.compile(p) for p in (r'^\s*(?:\[그림\]\s*)?\[?\s*정답\s*\]?\s*:?\s*(.+)$', r'^\s*\[답\]\s*(.+)$', r'^\s*답\s*[\.:]\s*(.+)$', r'^\s*(?:\[그림\]\s*)?([①-⑤])\s*$', r'^\s*([1-5]번)\s*$')]
def clean(it):
    ans, o = '', []
    for l in it:
        if not ans:
            for p in ANS:
                m = p.match(l)
                if m:
                    ans = m.group(1).strip()
                    if re.fullmatch('[1-5]번', ans): ans = '①②③④⑤'[int(ans[0]) - 1]
                    break
            if ans: continue
        if JUNK.match(l) and '[그림]' not in l: continue
        o.append(l)
    # '[답]·[풀이]'가 문제보다 앞에 오는 파일(흥진고): 풀이의 마지막 줄 뒤를 문제로 보고 앞으로 옮긴다
    if o and o[0].strip() == '[풀이]':
        e = [i for i, l in enumerate(o) if re.search(r'답은|이다\.\s*$|한다\.\s*$|된다\.\s*$', l) and i < len(o) - 1]
        q = [i for i, l in enumerate(o) if re.search(r'\?|구하시오|구하여라|서술하시오', l)]
        e = [i for i in e if q and i < q[-1]]
        if e: o = o[e[-1] + 1:] + o[:e[-1] + 1]
    return '\n'.join(o), ans

def unit(q):
    h = '\n'.join(q.split('\n')[:4])
    if re.search(r'행렬|pmatrix', h): return '행렬'
    if re.search(r'순열|조합|경우의 수|방법의 수|약수의 개수|rm ?[PC] ?_|[PC] ?_ ?\{?\d|``?_|배열|나열|일렬|\d ?!', h) and not re.search('방정식|부등식', h): return '경우의 수·순열과 조합'
    if re.search(r'집합|명제|필요조건|충분조건|함수.*circ|역함수|유리함수|무리함수|일대일|f ?\^ ?\{?-1|circ', h): return '공통수학2(집합·명제·함수)'
    if re.search(r'좌표|직선|두 점|세 점|원의 방정식|원 \$|평행이동|대칭이동|내분|외분|무게중심', h) and not re.search('부등식', h): return '이차함수' if '이차함수' in h and not re.search('무게중심|내분|외분', h) else '도형(공통수학2)'
    if '부등식' in h: return '부등식'
    if re.search(r'나머지|항등식|나누어떨어|나눈|인수정리|조립제법', h): return '항등식·나머지정리'
    if '인수분해' in h: return '인수분해'
    if '이차함수' in h or '최댓값' in h and 'x' in h: return '이차함수'
    if re.search(r'삼차|사차|연립|omega|세 근|\^ ?\{?[34]\}?[^=]*=', h): return '여러 가지 방정식'
    if re.search(r'복소수|허수|켤레|``?i\b|root ?\{?-1', h): return '복소수'
    if '이차방정식' in h or '근' in h: return '이차방정식'
    if re.search('다항식|전개|값', h): return '다항식의 연산(?)'
    return '?'

if __name__ == '__main__':
    d, outp, note = sys.argv[1:4]; items = []; files = []
    for f in sorted(glob.glob(os.path.join(d, '*.txt'))):
        k = os.path.basename(f)[:-4]; files.append(k); r = []
        for it in split(open(f, encoding='utf8').read()):
            q, a = clean(it)
            if re.search(r'구하|\?|서술|쓰시오|풀|하면\s*\[', q): r.append((q, a))
        print(k, len(r), '정답없음', [i for i, x in enumerate(r, 1) if not x[1]])
        items += [dict(id=f'{k}-{i}', src=k, unit=unit(q), q=q, ans=a) for i, (q, a) in enumerate(r, 1)]
    json.dump(dict(note=note, files=files, items=items), open(outp, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(collections.Counter(x['unit'] for x in items), len(items))
