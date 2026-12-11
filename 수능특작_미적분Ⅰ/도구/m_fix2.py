# -*- coding: utf-8 -*-
"""수능특작 미적분Ⅰ: 굵은 수식 풀기, 해설 다시 쓰기(2단원 40~42), 4단원 1 겹친 해설 지우기
    python3 m_fix2.py 단원번호 입력.hwpx 출력.hwpx"""
import sys, re, html, random
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix, EQEL
import hwpxedit as H, eqauto, eqstyle

U = int(sys.argv[1]); src, out = sys.argv[2], sys.argv[3]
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


def fix(s):
    t = unbold(s)
    t = re.sub(r'^\{\s*(\{(?:[^{}]|\{[^{}]*\})*\})\s*\}$', r'\1', t)      # {{…}} 겉 묶음
    t = t.replace(',~`', ',~').replace('a, ``b', 'a,~b')
    t = t.replace('( vert x` vert neq a)', '( LEFT | x RIGHT | neq a)')
    t = re.sub(r'  +', ' ', t).strip()
    return t if t != re.sub(r'  +', ' ', s).strip() else s


print('수식', f.eq_map(fix, tag='굵게 풀기'))
f.x = f.x.replace('‌', '')


def neweq(tmpl, script):
    el = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(random.randint(1000000000, 2100000000)) + q.group(2), tmpl, count=1)
    sm = H.SC.search(el)
    el = el[:sm.start(2)] + eqstyle.esc(script) + el[sm.end(2):]
    return eqauto.resize(el, script, eqstyle.sizes([script]))


def rewrite(n, lines):
    """해설 n: 첫 문단([정답] 줄)만 두고 나머지 문단을 lines(글⟦수식⟧)로 새로 짠다"""
    spans = H.region(f.x, n, 'sol')
    seg = f.x[spans[0][0]:spans[-1][1]]
    assert not re.search(r'<hp:(pic|tbl|rect|container)\b', seg), '그림·표 있음'
    ps = H.paras_in(f.x, spans)
    tp = None
    for s0, e0 in ps[1:]:
        p = f.x[s0:e0]
        if EQEL.search(p) and '<hp:t>' in p and not re.search(r'<hp:(ctrl|tab)\b', p):
            tp = p; break
    head = re.match(r'<hp:p\b[^>]*>', tp).group(0)
    cp = re.search(r'<hp:run charPrIDRef="(\d+)"><hp:t>', tp).group(1)
    tmpl = EQEL.search(tp).group(0)
    ls = re.search(r'<hp:lineseg\b[^>]*/>', tp).group(0)
    out = []
    for line in lines:
        body = []
        for i, piece in enumerate(re.split(r'⟦(.*?)⟧', line)):
            if i % 2:
                body.append(neweq(tmpl, piece))
            elif piece:
                body.append('<hp:t>' + eqstyle.esc(piece) + '</hp:t>')
        out.append(head + '<hp:run charPrIDRef="%s">%s</hp:run>' % (cp, ''.join(body)) + '<hp:linesegarray>' + ls + '</hp:linesegarray></hp:p>')
    a, b = ps[1][0], ps[-1][1]
    f.x = f.x[:a] + ''.join(out) + f.x[b:]
    H._PCACHE.clear(); f.log.append(('rewrite', n, len(lines)))


def drop_from(n, text):
    """해설 n에서 글이 text로 시작하는 문단부터 끝까지 지움"""
    ps = H.paras_in(f.x, H.region(f.x, n, 'sol'))
    for k, (s0, e0) in enumerate(ps):
        if H.render(f.x[s0:e0]).strip().startswith(text):
            f.x = f.x[:s0] + f.x[ps[-1][1]:]
            H._PCACHE.clear(); f.log.append(('drop', n, len(ps) - k)); return
    raise ValueError('drop %d %r' % (n, text))


C = ' ⟦CDOTS CDOTS⟧ '
if U == 2:
    rewrite(40, [
        '전체집합을 ⟦11⟧ 이하의 자연수 전체의 집합이라 할 때, ⟦lim _{x `->` n+} f(x)=f(n)⟧, 즉 ⟦x=n⟧에서의 우극한과 함숫값 ⟦f(n)⟧이 서로 같은 자연수 ⟦n⟧의 집합을 ⟦A⟧라 하면 ⟦A ^{∁}⟧은 ⟦lim _{x `->` n+} f(x) neq f(n)⟧, 즉 ⟦x=n⟧에서의 우극한과 함숫값 ⟦f(n)⟧이 서로 다른 자연수 ⟦n⟧의 집합이다.',
        '조건 (나)에 의하여 집합 ⟦A⟧의 원소는 ⟦12⟧와 서로소가 아닌 ⟦11⟧ 이하의 자연수이므로',
        '⟦A= LEFT { 2,~3,~4,~6,~8,~9,~10 RIGHT }⟧, ⟦A ^{∁} = LEFT { 1,~5,~7,~11 RIGHT }⟧',
        '또 ⟦lim _{x `->` n-} f(x)=f(n)⟧, 즉 ⟦x=n⟧에서의 좌극한과 함숫값 ⟦f(n)⟧이 서로 같은 자연수 ⟦n⟧의 집합을 ⟦B⟧라 하면 ⟦B ^{∁}⟧은 ⟦lim _{x `->` n-} f(x) neq f(n)⟧, 즉 ⟦x=n⟧에서의 좌극한과 함숫값 ⟦f(n)⟧이 서로 다른 자연수 ⟦n⟧의 집합이다.',
        '조건 (다)에 의하여 집합 ⟦B⟧의 원소는 ⟦11⟧ 이하의 소수이므로',
        '⟦B= LEFT { 2,~3,~5,~7,~11 RIGHT }⟧, ⟦B ^{∁} = LEFT { 1,~4,~6,~8,~9,~10 RIGHT }⟧',
        '조건 (가)에 의하여 열린구간 ⟦(0,~1)⟧, ⟦(1,~2)⟧, ⟦(2,~3)⟧, ⟦CDOTS⟧, ⟦(10,~11)⟧에서 함수 ⟦f(x)⟧가 연속이므로 함수 ⟦f(x)⟧가 닫힌구간 ⟦[m,~m+1]⟧에서 연속이려면',
        '⟦lim _{x `->` m+} f(x)=f(m)⟧이고 ⟦lim _{x `->` (m+1)-} f(x)=f(m+1)⟧',
        '이어야 한다.',
        '따라서 ⟦m in A⟧이고 ⟦m+1 in B⟧이어야 하므로 구하는 ⟦10⟧ 이하의 자연수 ⟦m⟧의 값은 ⟦2,~4,~6,~10⟧이고, 그 합은',
        '⟦2+4+6+10=22⟧',
    ])
    rewrite(41, [
        '⟦h(x)=f(x)-x⟧라 하면',
        '⟦lim _{x `->` INF } {g(x)} over {x} = lim _{x `->` INF } {f(x)-x} over {x(x ^{2} -a ^{2} )} = lim _{x `->` INF } {h(x)} over {x ^{3} -a ^{2} x} =1⟧',
        '이므로 함수 ⟦h(x)⟧는 최고차항의 계수가 ⟦1⟧인 삼차함수이다.',
        '함수 ⟦g(x)⟧가 ⟦x=a⟧에서 연속이므로 ⟦lim _{x `->` a} g(x)=g(a)⟧이다.',
        '즉, ⟦lim _{x `->` a} {f(x)-x} over {x ^{2} -a ^{2}} = lim _{x `->` a} {h(x)} over {(x+a)(x-a)} =4⟧' + C + '㉠',
        '㉠에서 ⟦x `->` a⟧일 때 (분모)⟦`->` 0⟧이고 극한값이 존재하므로 (분자)⟦`->` 0⟧이어야 한다.',
        '삼차함수 ⟦h(x)⟧는 실수 전체의 집합에서 연속이므로',
        '⟦lim _{x `->` a} h(x)=h(a)=0⟧',
        '또한 함수 ⟦g(x)⟧가 ⟦x= it-a⟧에서 연속이므로 ⟦lim _{x `->` -a} g(x)=g(-a)⟧이다.',
        '즉, ⟦lim _{x `->` -a} {f(x)-x} over {x ^{2} -a ^{2}} = lim _{x `->` -a} {h(x)} over {(x+a)(x-a)} =2⟧' + C + '㉡',
        '㉡에서 ⟦x `->` -a⟧일 때 (분모)⟦`->` 0⟧이고 극한값이 존재하므로 (분자)⟦`->` 0⟧이어야 한다.',
        '삼차함수 ⟦h(x)⟧는 실수 전체의 집합에서 연속이므로',
        '⟦lim _{x `->` -a} h(x)=h(-a)=0⟧',
        '따라서 ⟦h(-a)=h(a)=0⟧이고 함수 ⟦h(x)⟧는 최고차항의 계수가 ⟦1⟧인 삼차함수이므로',
        '⟦h(x)=(x+a)(x-a)(x+b)⟧ (⟦b⟧는 상수)' + C + '㉢',
        '로 놓을 수 있다.',
        '㉢을 ㉠에 대입하면',
        '⟦lim _{x `->` a} {h(x)} over {(x+a)(x-a)} = lim _{x `->` a} {(x+a)(x-a)(x+b)} over {(x+a)(x-a)}⟧',
        '    ⟦= lim _{x `->` a} (x+b)⟧',
        '    ⟦=a+b=4⟧' + C + '㉣',
        '㉢을 ㉡에 대입하면',
        '⟦lim _{x `->` -a} {h(x)} over {(x+a)(x-a)} = lim _{x `->` -a} {(x+a)(x-a)(x+b)} over {(x+a)(x-a)}⟧',
        '    ⟦= lim _{x `->` -a} (x+b)⟧',
        '    ⟦= it-a+b=2⟧' + C + '㉤',
        '㉣, ㉤을 연립하여 풀면 ⟦a=1⟧, ⟦b=3⟧',
        '따라서 ⟦h(x)=(x+1)(x-1)(x+3)⟧이므로',
        '⟦f(x)=h(x)+x⟧',
        '    ⟦=(x+1)(x-1)(x+3)+x⟧',
        '    ⟦=x ^{3} +3x ^{2} -3⟧',
        '이고',
        '⟦sum _{n=1} ^{5} f(n)= sum _{n=1} ^{5} (n ^{3} +3n ^{2} -3)⟧',
        '    ⟦= sum _{n=1} ^{5} n ^{3} +3 sum _{n=1} ^{5} n ^{2} - sum _{n=1} ^{5} 3⟧',
        '    ⟦= LEFT ( {5 TIMES 6} over {2} RIGHT ) ^{2} +3 TIMES {5 TIMES 6 TIMES 11} over {6} -3 TIMES 5⟧',
        '    ⟦=225+165-15=375⟧',
    ])
    A = 'LEFT | f(x)+c RIGHT |'
    rewrite(42, [
        'ㄱ. ⟦a=b=2⟧이면 ⟦-1 LEQ x<1⟧일 때,',
        '⟦f(x)= {cases{2&(-1 LEQ x<0)#2-x ^{2}&(0 LEQ x<1)}}⟧',
        '이므로 함수 ⟦f(x)⟧는 두 열린구간 ⟦(-1,~0)⟧, ⟦(0,~1)⟧에서 연속이다.',
        '또한',
        '⟦lim _{x `->` 0-} f(x)= lim _{x `->` 0-} 2=2⟧',
        '⟦lim _{x `->` 0+} f(x)= lim _{x `->` 0+} (2-x ^{2} )=2⟧',
        '⟦f(0)=2⟧',
        '에서 ⟦lim _{x `->` 0} f(x)=f(0)⟧이므로 함수 ⟦f(x)⟧는 ⟦x=0⟧에서 연속이다.',
        '따라서 ⟦a=b=2⟧이면 함수 ⟦f(x)⟧는 열린구간 ⟦(-1,~1)⟧에서 연속이다. (참)',
        'ㄴ. 조건 (나)에 의하여 함수 ⟦y=f(x)⟧의 그래프는 ⟦-1 LEQ x<1⟧일 때의 함수 ⟦y=f(x)⟧의 그래프를 ⟦x⟧축의 방향으로 ⟦2n⟧ (⟦n⟧은 정수)만큼 평행이동한 그래프가 반복하여 나타난다.',
        '따라서 함수 ⟦f(x)⟧가 ⟦x=2⟧에서 연속이려면 ⟦x=0⟧에서 연속이어야 하고, 함수 ⟦f(x)⟧가 ⟦x=3⟧에서 연속이려면 ⟦x=1⟧에서 연속이어야 한다.',
        '함수 ⟦f(x)⟧가 ⟦x=0⟧에서 연속이려면',
        '⟦lim _{x `->` 0-} f(x)= lim _{x `->` 0-} a=a⟧',
        '⟦lim _{x `->` 0+} f(x)= lim _{x `->` 0+} (b-x ^{2} )=b⟧',
        '⟦f(0)=b⟧',
        '에서 ⟦a=b⟧' + C + '㉠',
        '함수 ⟦f(x)⟧가 ⟦x=1⟧에서 연속이려면',
        '⟦lim _{x `->` 1-} f(x)= lim _{x `->` 1-} (b-x ^{2} )=b-1⟧',
        '⟦lim _{x `->` 1+} f(x)= lim _{x `->` -1+} f(x)= lim _{x `->` -1+} a=a⟧',
        '⟦f(1)=f(-1)=a⟧',
        '에서 ⟦a=b-1⟧, 즉 ⟦b=a+1⟧' + C + '㉡',
        '㉠, ㉡에서 등식 ⟦a=a+1⟧을 만족시키는 ⟦a⟧의 값은 존재하지 않는다. (거짓)',
        'ㄷ. ⟦b=2⟧이면 ⟦-1 LEQ x<1⟧일 때,',
        '⟦f(x)= {cases{a&(-1 LEQ x<0)#2-x ^{2}&(0 LEQ x<1)}}⟧',
        '함수 ⟦%s⟧가 실수 전체의 집합에서 연속이려면 ⟦x=0⟧과 ⟦x=1⟧에서 모두 연속이어야 한다.' % A,
        '함수 ⟦%s⟧가 ⟦x=0⟧에서 연속이려면' % A,
        '⟦lim _{x `->` 0-} %s = lim _{x `->` 0-} LEFT | a+c RIGHT | = LEFT | a+c RIGHT |⟧' % A,
        '⟦lim _{x `->` 0+} %s = lim _{x `->` 0+} LEFT | (2-x ^{2} )+c RIGHT | = LEFT | 2+c RIGHT |⟧' % A,
        '⟦LEFT | f(0)+c RIGHT | = LEFT | 2+c RIGHT |⟧',
        '에서 ⟦LEFT | a+c RIGHT | = LEFT | 2+c RIGHT |⟧' + C + '㉢',
        '함수 ⟦%s⟧가 ⟦x=1⟧에서 연속이려면' % A,
        '⟦lim _{x `->` 1-} %s = lim _{x `->` 1-} LEFT | (2-x ^{2} )+c RIGHT | = LEFT | 1+c RIGHT |⟧' % A,
        '⟦lim _{x `->` 1+} %s = lim _{x `->` -1+} %s = lim _{x `->` -1+} LEFT | a+c RIGHT | = LEFT | a+c RIGHT |⟧' % (A, A),
        '⟦LEFT | f(1)+c RIGHT | = LEFT | f(-1)+c RIGHT | = LEFT | a+c RIGHT |⟧',
        '에서 ⟦LEFT | 1+c RIGHT | = LEFT | a+c RIGHT |⟧' + C + '㉣',
        '㉢, ㉣에서 ⟦LEFT | 2+c RIGHT | = LEFT | 1+c RIGHT |⟧이므로',
        '⟦2+c=1+c⟧ 또는 ⟦2+c= it-1-c⟧',
        '그런데 ⟦2+c=1+c⟧를 만족시키는 ⟦c⟧의 값은 존재하지 않고, ⟦2+c= it-1-c⟧에서 ⟦c= it- {3} over {2}⟧',
        '⟦c= it- {3} over {2}⟧을 ㉢에 대입하면 ⟦LEFT | a- {3} over {2} RIGHT | = {1} over {2}⟧이므로',
        '⟦a- {3} over {2} = {1} over {2}⟧ 또는 ⟦a- {3} over {2} = it- {1} over {2}⟧',
        '⟦a=2⟧ 또는 ⟦a=1⟧',
        '(ⅰ) ⟦a=2,~c= it- {3} over {2}⟧일 때, ⟦a-c= {7} over {2}⟧',
        '(ⅱ) ⟦a=1,~c= it- {3} over {2}⟧일 때, ⟦a-c= {5} over {2}⟧',
        '(ⅰ), (ⅱ)에서 ⟦a-c⟧의 최댓값은 ⟦{7} over {2}⟧, 최솟값은 ⟦{5} over {2}⟧이고 그 합은',
        '⟦{7} over {2} + {5} over {2} =6⟧ (참)',
        '이상에서 옳은 것은 ㄱ, ㄷ이다.',
    ])
if U == 4:
    drop_from(1, '[해설]')
    f.eq(1, 'sol', 'a= it-61', 'a= it-6')

f.x = eqstyle.flush(f.x)
f.save(out)
print(out, f.log)
