# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 사용자 완성본 고치기 (2026-12-17, 사용자 '대수C 미적분2 파일 완성본 확정 … 모두 고쳐서 넣기').

python mi2c_finalfix.py <받은 완성본.hwpx> <출력.hwpx> <단원 번호>

- 고칠 곳은 아래 FIX[단원] 목록. 문항 n의 범위 = 미주 n이 든 문단 시작 ~ 미주 n+1이 든 문단 시작
  (물음·미주(정답과 풀이)·보기·그 뒤의 개념/유형 머리말까지).
- 동작:
  ('eq', n, 옛, 새[, 개수])   문항 n 범위의 수식 글에서 옛 → 새 (개수 없으면 꼭 1번, '*'이면 1번 이상 모두)
                             수식 글 전체가 옛 글과 같은 수식이 있으면 그 수식만 통째로 바꿈
  ('t', n, 옛, 새[, 개수])    문항 n 범위의 본문 글(<hp:t>)에서 옛 → 새
  ('eq2t', n, 수식글)        수식 글(앞뒤 빈칸 빼고)이 이것인 수식을 같은 글의 본문 글로 바꿈(예: 수식 '(' → 글자 '(')
  ('eqafter', n, 수식글, 끼울 XML 조각)  그 수식 바로 뒤에 조각을 넣음({EQ:글}은 새 수식)
  ('tsplit', n, 본문글, 앞글, 수식글, 뒷글)  본문 글 하나를 '앞글 + 새 수식 + 뒷글'로
  ('mark', n)               채점 표시 ①②③와 그 앞 'cdots' 수식을 지움
  ('eqre', n, 정규식, 바꿀글) 수식 글에 정규식 바꾸기(1번 이상). n=0이면 파일 전체
  ('tre', n, 정규식, 바꿀글)   본문 글(<hp:t> 안)에 정규식 바꾸기(1번 이상)
  ('pic', n, 그림id, png, 너비)  문항 n의 그림(binaryItemIDRef=그림id)을 다시 그린 png로 바꿈(BinData·content.hpf·크기)
  ('pans', n, [조각…])       미주 첫 문단(정답 줄)의 미주 번호 뒤를 새 조각으로('$…'는 수식, 그 밖은 글)
  ('prepl', n, 정규식, [[조각…], …])  미주 안 문단 가운데 글이 정규식에 맞는 꼭 1개를 새 문단(들)로
  ('padd', n, 정규식|None, [[조각…], …])  그 문단 뒤에(None이면 미주 맨 끝에) 새 문단(들)을 넣음(풀이 문단 서식 34/22/58)
  ('pdel', n, 정규식)          미주 안 그 문단을 지움
  ('stem', n, [조각…])       미주가 든 문단의 물음 글을 새 조각으로(문항 바꾸기)
  ('pall', n, [[조각…], …])   정답 줄 뒤 풀이 문단을 모두 새 문단으로
  ('xre', n, 정규식, 바꿀글)     문항 n 범위의 XML에 정규식 바꾸기(1번 이상)
  ('over', n)                 'a over b'에서 묶음({ })이 빠진 분수·지수, 붙은 글자(overdx·sqrtx·lna)를 풀어 씀(6단원)
  ('gcopy', n, m, [i…])       미주 n의 풀이를 (고치기 전) 미주 m의 i번째 문단들로 바꿈(정답 줄은 그대로)
  ('pkeep', n, [i…])          미주 n에서 정답 줄과 i번째 문단만 남김
  ('pset', n, i, [조각…])      미주 n의 i번째 문단을 새 조각으로(글 안 \n=줄바꿈, \t=탭), ('ppr', n, i, 문단모양)
  ('pinline', n)              미주 n의 떠 있는 그림을 글 뒤 가운데 문단으로 옮김(('pinline', n, 'stay')는 그 문단 바로 뒤에)
  ('newpic', n, i, 본그림id, 새id, png, 너비)  미주 n의 i번째 문단을 새 그림 문단으로(i가 문단 수와 같으면 맨 끝에), ('picins', …)는 i번째 문단 뒤에 끼움
  ('tblcol', n, k, [(칸, {줄: 수식글}, 너비)…])  미주 n의 k번째 표를 그 표의 칸들로 다시 짬(증감표)
  ('pich', n, 그림id, 너비)     높이가 0인 그림을 비율대로 다시
  ('cellset', n, k, {(줄, 칸): 조각})  그 칸을 새 수식($…)·글·곡선 화살표('UP∪' 'UP∩' 'DN∪' 'DN∩', mi2c_arrows.json)로
  ('tcell', n, k, {옛: 새})     미주 n의 k번째 표 안의 수식·글을 한꺼번에 바꿈
- 바뀐 수식은 gen.eq_sizes(KaTeX 측정, eqcache.json)로 폭·높이·기준선을 다시 넣음.
"""
import sys, os, re, zipfile, html, json, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from eqmeasure import measure

# gen.py는 불러오면 바로 실행되므로, 같은 크기 계산(eq_sizes·eq_xml)만 옮겨 씀(eqcache.json 같이 씀)
CACHE = os.path.join(HERE, "eqcache.json")
EQ = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def eq_sizes(scripts):
    todo = sorted(s for s in scripts if s not in EQ)
    if not todo:
        return
    res, latex = measure(todo)
    for sc, r, lx in zip(todo, res, latex):
        if r[3]:
            print("수식 측정 근사:", sc, lx, r[3][:120])
            r = [0.62 * len(sc) * 16 / 1.6, 18, 14, None]
        w, h, asc = r[0], r[1], r[2]
        W = int(68.8 * w + 61)
        if h > 20.5:
            H = int(max(1125, 57.14 * h + 303))
        elif "sqrt" in sc or "root" in sc:
            H = 1538
        elif "_" in sc:
            H = 1350
        elif "^" in sc:
            H = 1313
        else:
            H = 1125
        BL = int(max(50, min(90, 111.7 * (asc / h) - 2.6))) if h else 85
        EQ[sc] = (W, H, BL)
    json.dump(EQ, open(CACHE, "w"), ensure_ascii=False)


def eq_xml(sc, eid):
    W, H, BL = EQ[sc]
    return ('<hp:equation id="%d" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" '
            'lock="0" dropcapstyle="None" version="Equation Version 60" baseLine="%d" textColor="#000000" baseUnit="1100" '
            'lineMode="CHAR" font="HancomEQN"><hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
            '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
            'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
            '<hp:outMargin left="56" right="56" top="0" bottom="0"/><hp:shapeComment>수식입니다.</hp:shapeComment>'
            '<hp:script>%s</hp:script></hp:equation>') % (eid, BL, W, H, esc(sc))


AT = r'(?:\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|sqrt ?\w|d ?theta|theta|pi|d[xyt]|(?:\d+|[a-z])(?:\^(?:\w|\{[^{}]*\}))?)'


def fix_over(t):
    """묶음이 빠진 분수·지수 풀어 쓰기(6단원 6·7·9~14·30·40번)"""
    for a, b in (("2x+1 over {", "{2x+1} over {"), ("2x+2y over {", "{2x+2y} over {"), ("over2t-2", "over {2t-2}"), ("over -2-2", "over {-2-2}"),
                 ("overdx", "over dx"), ("overdt", "over dt"), ("overk", "over k"), ("overe", "over e"), ("sqrtx", "sqrt x"), ("lna ", "ln a "), ("sintheta", "sin theta")):
        t = t.replace(a, b)
    t = re.sub(r"(?<![a-z])over(?=\d)", "over ", t)
    t = re.sub(r"(?<=[\d}])over\b", " over", t)
    t = re.sub(r"e\^(-[a-z]*[a-z\d]|[a-z]{2,})", r"e^{\1}", t)
    while True:
        g = lambda v: v if v.startswith("{") else "{" + v + "}"
        n = re.sub(r"(?<![A-Za-z\\])(%s) +over +(%s)(?!\w)" % (AT, AT), lambda m: "\1" + g(m.group(1)) + "\2" + g(m.group(2)), t)
        if n == t:
            break
        t = n
    return t.replace("\1", "").replace("\2", " over ")


gen = types.SimpleNamespace(eq_sizes=eq_sizes, EQ=EQ)
CLONE = {104, 206, 210, 211, 6, 7, 8, 9, 10}
LIKEP = {208: (35, 1), 51: (4, 1)}   # 단원: (미주 번호, 문단 차례) — 그 문단 서식으로 새 풀이 문단(공통수학2 310번: 풀이 없음)      # 새 풀이 문단을 그 자리 문단 서식으로 만드는 단원(미적분Ⅱ 1~4단원은 34/22/58 고정)

ARROW = json.load(open(os.path.join(HERE, "mi2c_arrows.json")))      # 증감표의 곡선 화살표(7단원 5번 표에서)


def tops(x):
    out, depth = [], 0
    for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", x):
        if m.group(0).startswith("<hp:p "):
            if depth == 0:
                start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append((start, m.end()))
    return out

def regions(x):
    starts = []
    for s, e in tops(x):
        starts += [s] * len(re.findall(r"<hp:endNote\b", x[s:e]))
    return {i + 1: (s, starts[i + 1] if i + 1 < len(starts) else len(x)) for i, s in enumerate(starts)}

EQRE = re.compile(r"<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script([^>]*)>(.*?)</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>", re.S)
TRE = re.compile(r"<hp:t>((?:[^<]|<hp:lineBreak/>)*)</hp:t>")   # 글 안의 줄바꿈 표시도 그대로 둠
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

PARA = re.compile(r"<hp:p [^>]*>(?:(?!<hp:p ).)*?</hp:p>", re.S)        # 안쪽(다른 문단을 품지 않은) 문단


def ptext(p):
    p = EQRE.sub(lambda m: "$" + html.unescape(m.group(2)) + "$", p)
    return html.unescape(re.sub(r"<[^>]+>", "", p))


U1 = "1. 수열의 극한"
MK8 = r'<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>(?:⇢|CDOTS CDOTS) [①②③]</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>'
FIX = {
8: [    # 부정적분: 사용자 판(59문항). `mi2c_tick.py`로 수식 속 `를 줄인 파일에 씀
    ('pans', 2, [" 정답 (1) ", "${4} over {5} x sqrt {4} of {x} +C", "   (2) ", "$- {1} over {x} +C"]),
    ('pdel', 2, r"^\(2\) \$int \{sqrt \{5\}"), ('pdel', 2, r"^\s*\$= \{1\} over \{\{2\} over \{5\}"), ('pdel', 2, r"^\s*\$= \{5\} over \{7\}"),
    ('t', 2, "(3) ", "(2) "),
    # 3번 (1): 물음은 x+1/x인데 풀이가 x+1/x³ 것
    ('pans', 3, [" 정답 (1) ", "${1} over {2} x ^{2} + ln LEFT | x RIGHT | +C", "   (2) ", "$ln LEFT | x RIGHT | + {1} over {x} - {1} over {3x ^{3}} +C",
                 "   (3) ", "$5 ln LEFT | x RIGHT | + {2} over {x} +C"]),
    ('prepl', 3, r"^\(1\) ", [["(1) ", "$int {LEFT ( x+ {1} over {x} RIGHT ) `dx}", "$= {1} over {2} x ^{2} + ln LEFT | x RIGHT | +C"]]),
    ('pdel', 3, r"x \^\{-2\} \+C\$$"), ('pdel', 3, r"^\s*\$= \{1\} over \{2\} x \^\{2\} - \{1\} over \{2x \^\{2\}\} \+C\$$"),
    ('eq', 3, "= ln LEFT | x RIGHT | + {2} over {x} +C", "=5 ln LEFT | x RIGHT | + {2} over {x} +C"),
    ('pans', 4, [" 정답 (1) ", "${2} over {3} x sqrt {x} +2 sqrt {x} +C", "   (2) ", "${4} over {5} x ^{2} sqrt {x} -2 sqrt {x} +C"]),
    ('eq', 4, "= int {LEFT ( x ^{{1} over {2}} -x ^{- {1} over {2}} RIGHT ) dx}", "= int {LEFT ( x ^{{1} over {2}} +x ^{- {1} over {2}} RIGHT ) dx}"),
    ('pdel', 4, r"^\(2\) \$int \{LEFT"), ('pdel', 4, r"=6x \^"), ('pdel', 4, r"=6 sqrt"), ('t', 4, "(3) ", "(2) "),
    ('eq', 5, "4 ^{2} CDOT {4 ^{x}} over {ln 4} +C= {4 ^{x+2}} over {ln 4} +C", "=4 ^{2} CDOT {4 ^{x}} over {ln 4} +C= {4 ^{x+2}} over {ln 4} +C"),
    ('eq', 6, "int {LEFT ( 2 ^{x} -1 RIGHT ) `dx}", "int {LEFT ( 2 ^{x} -1 RIGHT ) ^{2} `dx}"),
    ('eq', 11, "x= {t+1} over {3} ,~ {dx} over {dt} = {1} over {5}", "x= {t+1} over {5} ,~ {dx} over {dt} = {1} over {5}"),
    ('eq', 11, "= {1} over {5} t ^{{5} over {2}} + {2} over {3} t ^{{3} over {2}} C= {2} over {5} t ^{2} sqrt {t} + {2} over {3} t sqrt {t} +C",
               "= {2} over {5} t ^{{5} over {2}} + {2} over {3} t ^{{3} over {2}} +C= {2} over {5} t ^{2} sqrt {t} + {2} over {3} t sqrt {t} +C"),
    ('pans', 12, [" 정답 (1) ", "${1} over {4} (x ^{2} -1) ^{4} +C", "   (2) ", "${1} over {2} e ^{x ^{2}} +C"]),
    ('eq', 12, "{dx} over {dt} =2x", "{dt} over {dx} =2x", 2),
    ('pans', 13, [" 정답 (1) ", "${1} over {2} LEFT ( ln x RIGHT ) ^{2} +C", "   (2) ", "$ln LEFT | x ^{2} +5x-1 RIGHT | +C", "   (3) ", "$- ln LEFT | cos `x RIGHT | +C"]),
    ('prepl', 13, r"^\(1\) ", [["(1) ", "$ln x=t", "로 놓으면 ", "${dt} over {dx} = {1} over {x}", "이므로"]]),
    ('eq', 13, "int {{sin `x} over {cos `x} `dx} = it - int {{LEFT ( cos `x RIGHT ) '} over {cos `x} dx}", "= int {{sin `x} over {cos `x} `dx} = it - int {{LEFT ( cos `x RIGHT ) '} over {cos `x} dx}"),
    ('prepl', 14, r"^\(1\) ", [["(1) ", "${x+4} over {x+3} =1+ {1} over {x+3}", "이므로"]]),
    # 15번 (2): 분자 6
    ('eq', 15, "{1} over {LEFT ( x - 3 RIGHT ) LEFT ( x + 3 RIGHT ) } = {1} over {x- 3} - {1} over {x + 3}", "{6} over {LEFT ( x-3 RIGHT ) LEFT ( x+3 RIGHT )} = {1} over {x-3} - {1} over {x+3}"),
    ('eq', 15, "int {{1} over {LEFT ( x - 3 RIGHT ) LEFT ( x + 3 RIGHT )} } dx", "int {{6} over {LEFT ( x-3 RIGHT ) LEFT ( x+3 RIGHT )}} dx"),
    ('prepl', 16, r"연립하여 풀면", [["따라서 ", "$a+b=3,~-a+b=1", "이므로 두 식을 연립하여 풀면 ", "$a=1,~b=2"]]),
    ('eqre', 0, r"^(?:boldy=x\^\{n\}|bold\{y=x\^\{n\})$", "bold{y=x^{n}}"), ('eqre', 0, r"^boldn$", "bold{n}"),   # 개념 01·유형 01 제목
    ('eqre', 20, r"\brm C\b", "C"), ('eqre', 24, r"\brm C\b", "C"), ('eqre', 29, r"\brm C\b", "C"), ('eqre', 34, r"\brm C\b", "C"),
    ('eq', 27, "= int {LEFT ( 5 - 2 sec ^{2} x RIGHT )} dx = 5x - 5 tan `x + C", "= int {LEFT ( 5 - 2 sec ^{2} x RIGHT )} dx = 5x - 2 tan `x + C"),
    ('eqre', 30, r"^int \{LEFT \( 2 x \+ 1 RIGHT \)(.*?)`dx = a (.*) \+ C$", r"int {LEFT ( 2x+1 RIGHT )\1`dx} = a \2 + C"),   # 닫는 중괄호 빠짐
    # 32번: 물음은 2/√(3x+1)인데 풀이가 1/√(3x+1) 것
    ('pans', 32, [" 정답 ", "$5"]),
    ('eq', 32, "f LEFT ( x RIGHT ) = int {{2} over {sqrt {3x + 1}} `dx = int {{1} over {sqrt {t}} CDOT {1} over {3}} dt} it",
               "f LEFT ( x RIGHT ) = int {{2} over {sqrt {3x+1}} `dx} = int {{2} over {sqrt {t}} CDOT {1} over {3}} `dt"),
    ('eq', 32, "= {1} over {3} int {t ^{- {1} over {2}}} dt = {2} over {3} sqrt {3x + 1} + C", "= {2} over {3} int {t ^{- {1} over {2}}} dt = {4} over {3} sqrt {3x+1} + C"),
    ('eq', 32, "{2} over {3} + C = 1", "{4} over {3} + C = 1"), ('eq', 32, "THEREFORE ~~C = {1} over {3}", "THEREFORE ~~C = it - {1} over {3}"),
    ('eq', 32, "f LEFT ( x RIGHT ) = {2} over {3} sqrt {3x + 1} + {1} over {3}", "f LEFT ( x RIGHT ) = {4} over {3} sqrt {3x+1} - {1} over {3}"),
    ('eq', 32, "f LEFT ( 5 RIGHT ) = 3", "f LEFT ( 5 RIGHT ) = 5"),
    ('xre', 36, r"(?:<hp:tab [^>]*/>)?……\s*[①②]", ""),
    ('tre', 40, r"이[ \xa0]때,", "이때,"),
    ('tre', 40, r"의 최댓값[ \xa0]?$", "의 최댓값을 "), ('tre', 40, r"^, 최솟값[ \xa0]?$", ", 최솟값을 "),
    # 채점 표시 ①②③(수식) 지움
    ('xre', 22, MK8, ''),
    ('xre', 26, MK8, ''),
    ('xre', 40, MK8, ''),
    ('xre', 42, MK8, ''),
    ('xre', 45, MK8, ''),
    ('eq', 42, "f(x)=e ^{5x} +2", "f(x)=e ^{5x+2}"),
    ('pans', 44, [" 정답 ", "$- ln 3"]),
    ('eq', 50, "2e ^{2 pi} + 2 sqrt {2} pi +4", "2e ^{2 pi} + 2 sqrt {2 pi} +4"),
    ('eq', 50, "= lim _{x- pi} {f(2x)-f(2 pi )} over {2x-2 pi} times 2", "= lim _{x rarrow pi} {f(2x)-f(2 pi )} over {2x-2 pi} times 2"),
    ('eq', 50, "f prime (2 pi ) =e ^{2 pi} + sqrt {2} pi +2", "f prime (2 pi ) =e ^{2 pi} + sqrt {2 pi} +2"),
    ('eq', 50, "2 f prime (2 pi ) =2e ^{2 pi} +2 sqrt {2} pi +4", "2 f prime (2 pi ) =2e ^{2 pi} +2 sqrt {2 pi} +4"),
    ('eqre', 51, r"sqrt \{1\}-x", "sqrt {1-x}"),
    ('eq', 55, "f left ( {pi} over {2} right ) = {pi} over {2+1}", "f left ( {pi} over {2} right ) = {pi} over {2} +1"),
    ('t', 54, "는 적분상수)", "는 적분상수이다.)"),
    ('t', 55, "일 때, ", ", "), ('t', 55, "를 만족시킨다. ", "를 만족시킬 때, "),
    ('t', 58, "입니다.", "이다."),
],
1: [
    ('eq', 2, "a ^{n} = {(-1) ^{n}} over {(-1) ^{2n}}", "a _{n} = {(-1) ^{n}} over {(-1) ^{2n}}"),
    ('eq2t', 3, "("), ('eq2t', 3, ")"), ('eq2t', 4, "("), ('eq2t', 4, ")"),
    ('eq', 4, "= {2a-1} over {a+2} `", "= {2 alpha -1} over {alpha +2} `"),
    ('t', 13, " 답.  (1) ", " 정답 (1) "),
    ('eq', 13, "sqrt n+2", "sqrt {n+2}", '*'), ('eq', 13, "sqrt n-2", "sqrt {n-2}", '*'), ('eq', 13, "sqrt n+1", "sqrt {n+1}", '*'),
    ('eq', 14, "sqrt n+2", "sqrt {n+2}", '*'),
    ('eq', 15, "sqrt {4n+`}", "sqrt {4n+1}"),
    ('eq', 15, "{1} over {sqrt {4+0} sqrt {4}}", "{1} over {sqrt {4+0} + sqrt {4}}"),
    ('eq', 17, "{LEFT . n ^{2} - LEFT ( n ^{2} -3n RIGHT . RIGHT )}", "{n ^{2} - LEFT ( n ^{2} -3n RIGHT )}"),
    ('eq', 18, "{LEFT ( sqrt {2n+1} - sqrt {2n} LEFT ( sqrt {2n+1} + sqrt {2n} RIGHT ) RIGHT .}",
               "{LEFT ( sqrt {2n+1} - sqrt {2n} RIGHT ) LEFT ( sqrt {2n+1} + sqrt {2n} RIGHT )}"),
    ('t', 22, "(수렴)(2) ", "(수렴)  (2) "), ('t', 22, "(수렴)(3) ", "(수렴)  (3) "),
    ('eq', 26, "{r LEFT ( r ^{n-1} RIGHT )} over {r-1}", "{r LEFT ( r ^{n} -1 RIGHT )} over {r-1}"),
    ('eq', 28, "r^2n", "r^{2n}"),                                   # 개념 07 상자
    ('t', 32, "이다,", "이다."),
    ('eq', 33, "LEFT {a_{n},`b_{n}RIGHT }", "LEFT {a_{n}b_{n}RIGHT }"),
    ('eq', 33, "a_2n-1", "a_{2n-1}"),
    ('eqafter', 35, "= {5} over {2}  TIMES  {5} over {2} = {25} over {4} `", "<hp:t>    </hp:t>{EQ:CDOTS  CDOTS }<hp:t> ㉡</hp:t>"),
    ('eqre', 42, r"^(\s*)= it-3(\s*)$", r"\1= it-3`````therefore ~a=4\2"),   # 물음(…= it-3)은 그대로
    ('eq', 43, "{a} over {sqrt{1+{a} over {n}+1}}", "{a} over {sqrt{1+{a} over {n}}+1}"),
    ('eq', 44, "sqrt{1+2+3+cdots(n-1)}", "sqrt{1+2+3+ it cdots it +(n-1)}"),
    ('eq', 44, "sqrt{n(n+1) over {2}}", "sqrt{{n(n+1)} over {2}}"),
    ('eq', 56, "bold{{r^n}", "bold{r^n}"),                           # 유형 06 제목
    ('eq', 59, "4+{10 times 11} over {2}=59", "=4+{10 times 11} over {2}=59"),
    ('eq', 60, "= {left| `x` right|` ^{n} +0} over {1+0}", "= {left| `x` right| +0} over {1+0}"),
    ('eq', 66, "64-4(16-n)=4n", "=64-4(16-n)=4n"),
    ('t', 72, "따라서 항상 수렴하는 것은 ㄱ, ㄷ이다", "따라서 항상 수렴하는 것은 ㄱ, ㄷ이다."),
    ('eq', 73, "rmC_{ it n}", "rm C_{ it n}"),
    ('pic', 46, "image8", "그림/mi2p_U01_46.png", 14079),   # D3·Dn 이름이 잘못 붙은 그림 → 그림 약속대로 다시(사용자 '응')
],
2: [
    # 8번 (2): 문제 Σ(√(n+2)−√n)에 맞는 풀이로
    ('eq', 8, "S _{n} `=` {3} over {2} + LEFT ( {3} over {2} RIGHT ) ^{2} + LEFT ( {3} over {2} RIGHT ) ^{3} +``cdots ``+ LEFT ( {3} over {2} RIGHT ) ^{n}",
              "S _{n} `=` LEFT ( sqrt {3} -1 RIGHT ) + LEFT ( sqrt {4} - sqrt {2} RIGHT ) +``cdots ``+ LEFT ( sqrt {n+1} - sqrt {n-1} RIGHT ) + LEFT ( sqrt {n+2} - sqrt {n} RIGHT )"),
    ('eq', 8, "=` {{3} over {2} LEFT { LEFT ( {3} over {2} RIGHT ) ^{n} -1 RIGHT }} over {{3} over {2} -1} `=`3 LEFT { LEFT ( {3} over {2} RIGHT ) ^{n} -1 RIGHT }",
              "=` sqrt {n+2} + sqrt {n+1} - sqrt {2} -1"),
    ('eq', 8, "therefore ~~ lim _{n `rarrow `inf} {} S _{n} `=` lim _{n `rarrow `inf} {} 3 LEFT { LEFT ( {3} over {2} RIGHT ) ^{n} -1 RIGHT } `=`inf",
              "therefore ~~ lim _{n `rarrow `inf} {} S _{n} `=` lim _{n `rarrow `inf} {} LEFT ( sqrt {n+2} + sqrt {n+1} - sqrt {2} -1 RIGHT ) `=`inf"),
    ('t', 14, "(2) 첫재항이 ", "(2) 첫째항이 "),
    # 26번
    ('eq', 26, "sum _{ n=1} ^{inf } 1 over { left ( alpha _n -1 right ) left ( beta _n -1 right )",
               "sum _{n=1} ^{inf} {1} over {LEFT ( alpha _{n} -1 RIGHT ) LEFT ( beta _{n} -1 RIGHT )}"),
    ('eq', 26, "= sum _{ n=1} ^{inf } 1 over { alpha _n beta _n - left ( alpha _n + beta _n right ) +1 ",
               "= sum _{n=1} ^{inf} {1} over {alpha _{n} beta _{n} - LEFT ( alpha _{n} + beta _{n} RIGHT ) +1}"),
    ('eq', 26, "= sum _{ n=1} ^{inf } 1 over { n^2 +2n - (n+1 ) +1 ", "= sum _{n=1} ^{inf} {1} over {n ^{2} +2n- LEFT ( n+1 RIGHT ) +1}"),
    ('eq', 26, "= sum _{ n=1} ^{inf }  1 over { n (n+1) } = sum _{ n=1} ^{inf } left ( 1 over n - 1 over n+1 right )",
               "= sum _{n=1} ^{inf} {1} over {n LEFT ( n+1 RIGHT )} = sum _{n=1} ^{inf} LEFT ( {1} over {n} - {1} over {n+1} RIGHT )"),
    ('eq', 26, "= lim _{ n `->`inf} {  sum _{ k=1} ^{n  } } left ( 1 over k - 1 over k+1 right )",
               "= lim _{n `rarrow `inf} sum _{k=1} ^{n} LEFT ( {1} over {k} - {1} over {k+1} RIGHT )"),
    ('eq', 26, "= lim _{ n `->`inf} { left { left ( 1 - 1 over 2 right ) + left (1 over 2 - 1 over 3 right ) + left ( 1 over 3 - 1 over 4 right ) }",
               "= lim _{n `rarrow `inf} lbrace LEFT ( 1- {1} over {2} RIGHT ) + LEFT ( {1} over {2} - {1} over {3} RIGHT ) + LEFT ( {1} over {3} - {1} over {4} RIGHT )"),
    ('eq', 26, "+` cdots ` + left ( 1 over n - 1 over n+1 right ) right }", "+` cdots `+ LEFT ( {1} over {n} - {1} over {n+1} RIGHT ) rbrace"),
    ('eq', 26, "= lim _{ n `->`inf} { left ( 1 - 1 over n+1 right ) = 1 }", "= lim _{n `rarrow `inf} LEFT ( 1- {1} over {n+1} RIGHT ) =1"),
    ('eq', 26, "sum _{ n=1} ^{inf } 1 over { left ( alpha _n - 1 right ) left ( beta _n -1 right )",
               "sum _{n=1} ^{inf} {1} over {LEFT ( alpha _{n} -1 RIGHT ) LEFT ( beta _{n} -1 RIGHT )}"),
    # 27번
    ('eq', 27, "1 over 2 ", "{1} over {2}"),
    ('eq', 27, "a_n+2 = a_n+1 + a_n ", "a _{n+2} =a _{n+1} +a _{n}", '*'),
    ('eq', 27, "a_n = a_n+2 - a_n+1 ", "a _{n} =a _{n+2} -a _{n+1}"),
    ('eq', 27, "a_n over {  a_n+1 a_n+2 } = { a_n+2 - a_n+1 } over { a_n+1 a_n+2 } = 1 over a_n+1 - 1 over a_n+2 ",
               "{a _{n}} over {a _{n+1} a _{n+2}} = {a _{n+2} -a _{n+1}} over {a _{n+1} a _{n+2}} = {1} over {a _{n+1}} - {1} over {a _{n+2}}"),
    ('eq', 27, "sum _{ n=1} ^{inf } a_n over { a_n+1 a_n+2", "sum _{n=1} ^{inf} {a _{n}} over {a _{n+1} a _{n+2}}", '*'),
    ('eq', 27, "= sum _{ n=1} ^{inf } left (1 over a_n+1 - 1 over a_n+2 right )", "= sum _{n=1} ^{inf} LEFT ( {1} over {a _{n+1}} - {1} over {a _{n+2}} RIGHT )"),
    ('eq', 27, "= lim _{ n`->`inf} { sum _{ k=1} ^{n } } left ( 1 over a_k+1 - 1 over a_k+2 right )",
               "= lim _{n `rarrow `inf} sum _{k=1} ^{n} LEFT ( {1} over {a _{k+1}} - {1} over {a _{k+2}} RIGHT )"),
    ('eq', 27, "= lim _{ n `->`inf} {left { left ( 1 over a_2 - 1 over a_3 right ) + left ( 1 over a_3 - 1 over a_4 right ) + left ( 1 over a_4 - 1 over a_5 right )  }",
               "= lim _{n `rarrow `inf} lbrace LEFT ( {1} over {a _{2}} - {1} over {a _{3}} RIGHT ) + LEFT ( {1} over {a _{3}} - {1} over {a _{4}} RIGHT ) + LEFT ( {1} over {a _{4}} - {1} over {a _{5}} RIGHT )"),
    ('eq', 27, "+ `  cdots ` + left ( 1 over a_n+1 - 1 over a_n+2 right ) right }", "+` cdots `+ LEFT ( {1} over {a _{n+1}} - {1} over {a _{n+2}} RIGHT ) rbrace"),
    ('eq', 27, "= lim _{ n `->` inf } { left ( 1 over a_2 - 1 over a_n+2 right ) }", "= lim _{n `rarrow `inf} LEFT ( {1} over {a _{2}} - {1} over {a _{n+2}} RIGHT )"),
    ('eq', 27, "lim _{ n `->` inf} {a_n  } = lim _{ n `->` inf} {a_n+2 = inf }", "lim _{n `rarrow `inf} a _{n} = lim _{n `rarrow `inf} a _{n+2} = inf"),
    ('eq', 27, "= 1 over a_2 = 1 over 2 ", "= {1} over {a _{2}} = {1} over {2}"),
    # 28번
    ('eq', 28, "= sum _{ k=2} ^{n } log ` left ( 1 - 1 over a_k right ) = sum _{ k=2} ^{n } log ` {a_k -1 } over a_k",
               "= sum _{k=2} ^{n} log ` LEFT ( 1- {1} over {a _{k}} RIGHT ) = sum _{k=2} ^{n} log ` {a _{k} -1} over {a _{k}}"),
    ('eq', 28, "= sum _{ k=2} ^{n } log ` { k^2 -1 } over k^2  = sum _{ k=2} ^{n } log ` left ( k-1 over k times k+1 over k right )",
               "= sum _{k=2} ^{n} log ` {k ^{2} -1} over {k ^{2}} = sum _{k=2} ^{n} log ` LEFT ( {k-1} over {k} times {k+1} over {k} RIGHT )"),
    ('eq', 28, "= log ` left ( 1 over 2 times 3 over 2  right )+ log` left ( 2 over 3 times 4 over 3 right )+ log ` left ( 3 over 4 times 5 over 4 right )",
               "= log ` LEFT ( {1} over {2} times {3} over {2} RIGHT ) + log ` LEFT ( {2} over {3} times {4} over {3} RIGHT ) + log ` LEFT ( {3} over {4} times {5} over {4} RIGHT )"),
    ('eq', 28, "+ ` cdots ` + log ` left ( n-1 over n times n+1 over n right )", "+ ` cdots ` + log ` LEFT ( {n-1} over {n} times {n+1} over {n} RIGHT )"),
    ('eq', 28, "= log ` left { left ( 1 over 2 times 3 over 2 right ) left ( 2 over 3 times 4 over 3 right ) left ( 3 over   4 times 5 over 4  right )",
               "= log ` lbrace LEFT ( {1} over {2} times {3} over {2} RIGHT ) LEFT ( {2} over {3} times {4} over {3} RIGHT ) LEFT ( {3} over {4} times {5} over {4} RIGHT )"),
    ('eq', 28, "` cdots ` left ( n-1 over n times n+1 over n right ) right }", "` cdots ` LEFT ( {n-1} over {n} times {n+1} over {n} RIGHT ) rbrace"),
    ('eq', 28, "= log ` n+1 over 2n", "= log ` {n+1} over {2n}"),
    ('eq', 28, "therefore~ sum _{ n=2 } ^{inf  } log ` left ( 1 - 1 over a_n right )", "therefore ~ sum _{n=2} ^{inf} log ` LEFT ( 1- {1} over {a _{n}} RIGHT )"),
    ('eq', 28, "= lim _{ n `->` inf} { S_n }", "= lim _{n `rarrow `inf} S _{n}"),
    ('eq', 28, "= lim _{ n `->` inf} {log ` n+1 over 2n }", "= lim _{n `rarrow `inf} log ` {n+1} over {2n}"),
    ('eq', 28, "= log ` 1 over 2 = - log ` 2 ", "= log ` {1} over {2} = it- log ` 2"),
    ('eq', 28, "sum _{ n=2} ^{inf } log ` left (1 - 1 over a_n right )", "sum _{n=2} ^{inf} log ` LEFT ( 1- {1} over {a _{n}} RIGHT )"),
    # 29번
    ('eq', 29, "11over4`", "{11} over {4}"),
    ('eq', 29, "sum_n=1^inf{{3n+1}over3^n}= 4over3 + 7over3^2 + 10over3^3 +` cdots`",
               "sum _{n=1} ^{inf} {3n+1} over {3 ^{n}} = {4} over {3} + {7} over {3 ^{2}} + {10} over {3 ^{3}} +` cdots"),
    ('eq', 29, "S= 4over3 + 7over3^2 + 10over3^3 +`cdots", "S= {4} over {3} + {7} over {3 ^{2}} + {10} over {3 ^{3}} +` cdots"),
    ('eq', 29, "cdotscdots", "cdots cdots", '*'),
    ('eq', 29, "1over3 S= 4over3^2 + 7over3^3 + 10over3^4 +`cdots", "{1} over {3} S= {4} over {3 ^{2}} + {7} over {3 ^{3}} + {10} over {3 ^{4}} +` cdots"),
    ('eq', 29, "2over3 S", "{2} over {3} S"),
    ('eq', 29, "= 4over3 + 3over3^2 + 3over3^3 +`cdots", "= {4} over {3} + {3} over {3 ^{2}} + {3} over {3 ^{3}} +` cdots"),
    ('eq', 29, "= 4over3 + 1over3 + 1over3^2 + `cdots", "= {4} over {3} + {1} over {3} + {1} over {3 ^{2}} +` cdots"),
    ('eq', 29, "= 4over3 + {1over3}over{1- 1over3}= 11over6`", "= {4} over {3} + {{1} over {3}} over {1- {1} over {3}} = {11} over {6}"),
    ('eq', 29, "therefore~S= 11over6 times 3over2 = 11over4`", "therefore ~S= {11} over {6} times {3} over {2} = {11} over {4}"),
    ('eq', 29, "sum_{n=1}^inf{3n+1 over3^n}`", "sum _{n=1} ^{inf} {3n+1} over {3 ^{n}}"),
    ('eq', 30, "sum _{k=1} ^{inf} LEFT ( sqrt {k+1} - sqrt {k} RIGHT )", "sum _{k=1} ^{n} LEFT ( sqrt {k+1} - sqrt {k} RIGHT )"),
    ('eq', 31, "= lim _{n` -> ` INF } {{1} over {2} = {1} over {2}}", "= lim _{k` -> ` INF } {{1} over {2} = {1} over {2}}"),
    ('eq', 31, "THEREFORE ~ lim _{n` -> ` INF } {S  _{2k}}", "THEREFORE ~ lim _{k` -> ` INF } {S  _{2k}}"),
    ('eq', 32, "= lim _{n` -> ` INF } {1=1}", "= lim _{k` -> ` INF } {1=1}"),
    ('eq', 32, "THEREFORE ~ lim _{n` -> ` INF } {S  _{2k}}", "THEREFORE ~ lim _{k` -> ` INF } {S  _{2k}}"),
    ('tsplit', 32, "   (2) 수렴, 1", "   (2) 수렴, ", "1", ""),
    ('tsplit', 32, "    따라서 주어진 급수는 수렴하고, 그 합은 1이다.", "    따라서 주어진 급수는 수렴하고, 그 합은 ", "1", "이다."),
    ('mark', 36), ('mark', 40), ('mark', 41), ('mark', 43), ('mark', 47),
    ('t', 38, "03", "05"),          # STEP 2 유형 번호: 04 다음 03 → 05, 05 → 06, 06 → 07
    ('t', 44, "05", "06"),
    ('t', 47, "06", "07"),
    ('t', 44, "인 등부급수이므로 ㉠에서", "인 등비급수이므로 ㉠에서"),
    ('eq', 47, "{1} over {450x} = 6", "{1} over {450} x = 6"),
    ('eqre', 48, r"\bitn\b", "it n"),
    ('eqre', 49, r"\bitn\b", "it n"), ('eqre', 49, r"\brmP", "rm P"), ('eqre', 49, r"\bRMOP", "rm OP"),
    ('eqre', 49, r"\bRMP", "rm P"), ('eqre', 49, r"\bRMO\b", "rm O"),
    ('t', 54, "입니다.", "이다."), ('t', 56, "입니다.", "이다.", '*'), ('t', 57, "입니다.", "이다."),
    ('t', 59, "입니다.", "이다."), ('t', 59, "인 등비수열입니다.", "인 등비수열이다."),
    ('t', 60, "은 모두 수렴합니다.", "은 모두 수렴한다."),
    ('eq', 60, "sum _{n-1} ^{inf} beta ^{n}", "sum _{n=1} ^{inf} beta ^{n}"),
    ('eqre', 0, r"\b(?:it|IT)cdots\b", "it cdots"),   # 0 = 파일 전체: 붙은 'itcdots' 띄우기
    ('pic', 49, "image8", "그림/mi2p_U02_49.png", 14079),   # 스캔 bmp → 그림 약속대로 다시 그림(옆 문항 그림과 같은 너비)
],
30: [   # (지난 판) 저장소 판(2026-12-15 빌드)을 다시 점검(사용자 '3단원도 다시 확인후 올려줘', 2026-12-18)
    ('eq', 10, "lim _{x `rarrow `0} {{e ^{3x} -1} over {2}}", "lim _{x `rarrow `0} {{e ^{3x} -1} over {x}}"),   # 문제 오타(답 3은 over x)
    ('eq', 12, "lim _{x `rarrow `0} {{e ^{2x} -2 ^{x}} over {x} = lim _{x `rarrow `0} {{LEFT ( e ^{2x} -1 RIGHT ) - LEFT ( 2 ^{x} -1 RIGHT )} over {x}}}# ~~~~~~~~~~= lim _{x `rarrow `0} {LEFT ( {e ^{2x} -1} over {2x} CDOT 2- {2 ^{x} -1} over {x} RIGHT )}# ~~~~~~~~~~=2- ln 2 pile {`#`}",
               "lpile{lim _{x `rarrow `0} {{e ^{2x} -2 ^{x}} over {x}} = lim _{x `rarrow `0} {{LEFT ( e ^{2x} -1 RIGHT ) - LEFT ( 2 ^{x} -1 RIGHT )} over {x}} # ~~~~~~~~~~= lim _{x `rarrow `0} LEFT ( {e ^{2x} -1} over {2x} CDOT 2- {2 ^{x} -1} over {x} RIGHT ) # ~~~~~~~~~~=2- ln 2}"),   # 맨 바깥 '#' 줄바꿈 → lpile
    ('eq', 19, "}= {2 cdot LEFT ( {2} over {3} RIGHT ) ^{x} -1}", "}= lim _{x `rarrow `inf} {2 cdot LEFT ( {2} over {3} RIGHT ) ^{x} -1}"),
    ('eq', 22, "= rm log it rm _{3} ` LEFT (", "= log _{3} ` LEFT ("),
    ('tre', 0, r"[\s\u00a0]*……\s*[①②③]", ""),            # 채점 표시 '…… ①②③' 지움(20·24·40·45·49·51)
    ('t', 51, "가 모든 실수 ", "가 "), ('eq', 51, "x", "x=1"),   # 문제는 x=1에서 미분가능
    ('eq', 52, "lim _{x `rarrow `0} {2 ^{-x} +1} over {-x}", "lim _{x `rarrow `0} {2 ^{-x} -1} over {-x}"),
    ('eq', 52, "{e ^{t} -(t ^{2} -2t+1)} over {t}", "{e ^{t} -(t ^{2} +2t+1)} over {t}"),
    ('eq', 52, "lim _{t `rarrow `-} {e ^{t} -1}", "lim _{t `rarrow `0} {e ^{t} -1}"),
    ('eq', 52, "{(4 ^{x} -a) log _{2} (1+x)}", "{(4 ^{x} -1) log _{2} (1+x)}"),   # 문제 오타(답 2는 4^x-1)
    ('eq', 54, "= {1} over {left (1-{{1} over {x} right ) ^{x}}}", "= {1} over {left (1- {1} over {x} right ) ^{x}}"),
    ('eq', 55, "x ln LEFT {1+5f(x) RIGHT }", "lim _{x `rarrow `inf} x ln LEFT {1+5f(x) RIGHT }"),
    ('eq', 55, "xf(x) times ln {LEFT {1+5f(x) RIGHT }} over {5f(x)}", "xf(x) times {ln LEFT {1+5f(x) RIGHT }} over {5f(x)}"),
    ('eq', 57, "=( log _{2} 8+ log _{2} x{)'}", "=( log _{2} 8+ log _{2} x)'"),
    ('eq', 57, "{x+3} over {x ln `2}", "{x+3} over {ln `2}"),            # 정답 (4): (x²+3x)·1/(x ln2) = (x+3)/ln2
    ('eq', 57, "{x+3} over {x ln 2}", "{x+3} over {ln 2}"),
    ('eq', 60, "f(x)= 4 ln 2 +2", "f(x)=4 ln x+2"),
    ('eq', 62, "lim _{x `rarrow `it-inf} ae ^{bx} - inf", "lim _{x `rarrow `it-inf} ae ^{bx} = inf"),
    ('tre', 59, "입니다\\.", "이다."), ('tre', 59, "이어야 합니다\\.", "이어야 한다."),
    ('tre', 60, "이어야 합니다\\.", "이어야 한다."),
    ('tre', 61, "연속입니다\\.", "연속이다."),
    ('tre', 62, "아니어야 합니다\\.", "아니어야 한다."), ('tre', 62, "이어야 합니다\\.", "이어야 한다."), ('tre', 62, "않습니다\\.", "않는다."),
    ('tre', 62, "없습니다\\.", "없다."), ('tre', 62, "ㄱ, ㄴ, ㄷ입니다\\.", "ㄱ, ㄴ, ㄷ이다."),
],
3: [   # 사용자 새 판(63문항, 2026-12-18 '이걸로 다시 점검해줘') — 물음이 정본: 정답·풀이를 물음에 맞춤
    # 머리말 굵은 e 수식 괄호
    ('eq', 9, "BOLDe", "bold{e}"), ('eq', 27, "bold{e", "bold{e}"), ('eq', 33, "bold{e", "bold{e}"),
    # 6번 (3) 새 물음: 수식 약속 + 정답·풀이 넣기
    ('eq', 6, "lim_{x`rarrow`1}{x^{1over1-x}}`", "lim _{x `rarrow `1} {x ^{{1} over {1-x}}}"),
    ('pans', 6, [" 정답 (1) ", "$e", "   (2) ", "$e", "   (3) ", "${1} over {e}"]),
    ('padd', 6, None, [["(3) ", "$x-1=t", "로 놓으면 ", "$x `rarrow `1", "일 때 ", "$t `rarrow `0", "이므로"],
                       ["$lim _{x `rarrow `1} {x ^{{1} over {1-x}}}", "$= lim _{t `rarrow `0} {(1+t) ^{- {1} over {t}}}",
                        "$= lim _{t `rarrow `0} {LEFT { (1+t) ^{{1} over {t}} RIGHT } ^{-1}} =e ^{-1} = {1} over {e}"]]),
    # 7번 (3)
    ('eq', 7, "lim_{x`rarrow`1}{x^{2over3x-3}}`", "lim _{x `rarrow `1} {x ^{{2} over {3x-3}}}"),
    ('pans', 7, [" 정답 (1) ", "${1} over {e}", "   (2) ", "$e ^{3}", "   (3) ", "$e ^{{2} over {3}}"]),
    ('padd', 7, None, [["(3) ", "$x-1=t", "로 놓으면 ", "$x `rarrow `1", "일 때 ", "$t `rarrow `0", "이므로"],
                       ["$lim _{x `rarrow `1} {x ^{{2} over {3x-3}}}", "$= lim _{t `rarrow `0} {(1+t) ^{{2} over {3t}}}",
                        "$= lim _{t `rarrow `0} {LEFT { (1+t) ^{{1} over {t}} RIGHT } ^{{2} over {3}}} =e ^{{2} over {3}}"]]),
    # 10번: (2) 물음이 over 2x → 답 3/2, (3)·(4) 새 물음
    ('eq', 10, "lim_{x`rarrow`0}{{ln(1+2x)}over{e^3x -1}}`", "lim _{x `rarrow `0} {{ln (1+2x)} over {e ^{3x} -1}}"),
    ('eq', 10, "lim_{x`rarrow`1}{{e^x-1 -1}over{x-1}}`", "lim _{x `rarrow `1} {{e ^{x-1} -1} over {x-1}}"),
    ('pans', 10, [" 정답 (1) ", "$2", "   (2) ", "${3} over {2}", "   (3) ", "${2} over {3}", "   (4) ", "$1"]),
    ('prepl', 10, r"^\(2\) ", [["(2) ", "$lim _{x `rarrow `0} {{e ^{3x} -1} over {2x}} = lim _{x `rarrow `0} {{e ^{3x} -1} over {3x}} cdot {3} over {2} = 1 cdot {3} over {2} = {3} over {2}"]]),
    ('padd', 10, None, [["(3) ", "$lim _{x `rarrow `0} {{ln (1+2x)} over {e ^{3x} -1}}",
                         "$= lim _{x `rarrow `0} {{ln (1+2x)} over {2x} cdot {3x} over {e ^{3x} -1} cdot {2} over {3}}",
                         "$=1 cdot 1 cdot {2} over {3} = {2} over {3}"],
                        ["(4) ", "$x-1=t", "로 놓으면 ", "$x `rarrow `1", "일 때 ", "$t `rarrow `0", "이므로"],
                        ["$lim _{x `rarrow `1} {{e ^{x-1} -1} over {x-1}} = lim _{t `rarrow `0} {{e ^{t} -1} over {t}} =1"]]),
    # 11번: 풀이를 약속대로 다시 쓰고 (5)·(6)은 물음에 맞게(풀이가 다른 물음 것이었음)
    ('prepl', 11, r"^\(1\) ", [["(1) ", "$lim _{x `rarrow `0} {{ln (1+2x)} over {6x}}", "$= lim _{x `rarrow `0} {{ln (1+2x)} over {2x} times {1} over {3}}", "$=1 times {1} over {3} = {1} over {3}"]]),
    ('prepl', 11, r"^\(2\) ", [["(2) ", "$lim _{x `rarrow `0} {{e ^{4x} -1} over {2x}}", "$= lim _{x `rarrow `0} {{e ^{4x} -1} over {4x} times 2}", "$=1 times 2=2"]]),
    ('prepl', 11, r"^\(3\) ", [["(3) ", "$lim _{x `rarrow `0} {{ln (1+x)} over {ln (1+3x)}}",
                                "$= lim _{x `rarrow `0} LEFT { {ln (1+x)} over {x} times {3x} over {ln (1+3x)} times {1} over {3} RIGHT }",
                                "$=1 times 1 times {1} over {3} = {1} over {3}"]]),
    ('prepl', 11, r"^\(4\) ", [["(4) ", "$lim _{x `rarrow `0} {{1-e ^{x}} over {ln (x+1)}}",
                                "$= lim _{x `rarrow `0} LEFT { - {e ^{x} -1} over {x} times {x} over {ln (x+1)} RIGHT }", "$=(-1) times 1=-1"]]),
    ('prepl', 11, r"^\(5\) ", [["(5) ", "$x+1=t", "로 놓으면 ", "$x `rarrow `-1", "일 때 ", "$t `rarrow `0", "이므로"],
                               ["$lim _{x `rarrow `-1} {{ln (x+2)} over {x+1}} = lim _{t `rarrow `0} {{ln (1+t)} over {t}} =1"]]),
    ('prepl', 11, r"^\(6\) ", [["(6) ", "$lim _{x `rarrow `-1} {{x ^{3} +e ^{x+1}} over {x+1}}",
                                "$= lim _{x `rarrow `-1} LEFT { {x ^{3} +1} over {x+1} + {e ^{x+1} -1} over {x+1} RIGHT }"],
                               ["$= lim _{x `rarrow `-1} (x ^{2} -x+1)+ lim _{x `rarrow `-1} {{e ^{x+1} -1} over {x+1}}"],
                               ["이때 ", "$x+1=t", "로 놓으면 ", "$x `rarrow `-1", "일 때 ", "$t `rarrow `0", "이므로 ",
                                "$lim _{x `rarrow `-1} {{e ^{x+1} -1} over {x+1}} = lim _{t `rarrow `0} {{e ^{t} -1} over {t}} =1"],
                               ["따라서 구하는 값은 ", "$3+1=4"]]),
    ('eq', 11, "lim_{x`rarrow`0}{{ln(1+2x)}over{6x}`", "lim _{x `rarrow `0} {{ln (1+2x)} over {6x}}"),
    ('eq', 11, "lim_{x`rarrow`0}{{e^4x -1}over2x}`", "lim _{x `rarrow `0} {{e ^{4x} -1} over {2x}}"),
    ('eq', 11, "lim_{x`rarrow`0}{{ln(1+x)}over{ln(1+3x)}}`", "lim _{x `rarrow `0} {{ln (1+x)} over {ln (1+3x)}}"),
    ('eq', 11, "lim_{x`rarrow`0}{{1-e^x}over{ln(x+1)}}`", "lim _{x `rarrow `0} {{1-e ^{x}} over {ln (x+1)}}"),
    ('eq', 11, "lim_{x`rarrow`-1}{{ln(x+2)}over{x+1}}`", "lim _{x `rarrow `-1} {{ln (x+2)} over {x+1}}"),
    ('eq', 11, "lim_{x`rarrow`-1}{{x^3 +e^x+1}over{x+1}}`", "lim _{x `rarrow `-1} {{x ^{3} +e ^{x+1}} over {x+1}}"),
    ('pans', 11, [" 정답 (1) ", "${1} over {3}", "   (2) ", "$2", "   (3) ", "${1} over {3}", "   (4) ", "$-1", "   (5) ", "$1", "   (6) ", "$4"]),
    # 12번 (3)·(4) 새 물음
    ('eq', 12, "lim_{x`rarrow`0}{{3^x -2^x }over{x}}`", "lim _{x `rarrow `0} {{3 ^{x} -2 ^{x}} over {x}}"),
    ('eq', 12, "lim_{x`rarrow`3}{{log(x-2)}over{x-3}}`", "lim _{x `rarrow `3} {{log (x-2)} over {x-3}}"),
    ('pans', 12, [" 정답 (1) ", "${1} over {ln 5}", "   (2) ", "$ln 2", "   (3) ", "$ln {3} over {2}", "   (4) ", "${1} over {ln 10}"]),
    ('padd', 12, None, [["(3) ", "$lim _{x `rarrow `0} {{3 ^{x} -2 ^{x}} over {x}} = lim _{x `rarrow `0} LEFT ( {3 ^{x} -1} over {x} - {2 ^{x} -1} over {x} RIGHT )",
                         "$= ln 3- ln 2= ln {3} over {2}"],
                        ["(4) ", "$x-3=t", "로 놓으면 ", "$x `rarrow `3", "일 때 ", "$t `rarrow `0", "이므로"],
                        ["$lim _{x `rarrow `3} {{log (x-2)} over {x-3}} = lim _{t `rarrow `0} {{log (1+t)} over {t}} = {1} over {ln 10}"]]),
    # 13번: (3)은 (6^x-2^x)/x(옛 (4) 풀이·다른 풀이), (4)는 새 물음. 옛 (3) 풀이(x/(5^x-1))는 물음이 없어 지움
    ('prepl', 13, r"^\(1\) ", [["(1) ", "$lim _{x `rarrow `0} {{log _{3} (1+3x)} over {x}}", "$= lim _{x `rarrow `0} {{log _{3} (1+3x)} over {3x} times 3}", "$= {1} over {ln 3} times 3= {3} over {ln 3}"]]),
    ('prepl', 13, r"^\(2\) ", [["(2) ", "$lim _{x `rarrow `0} {{2x} over {log _{2} (1+6x)}}", "$= lim _{x `rarrow `0} {{6x} over {log _{2} (1+6x)} times {1} over {3}}", "$=ln 2 times {1} over {3} = {ln 2} over {3}"]]),
    ('pdel', 13, r"^\(3\) "),
    ('prepl', 13, r"^\(4\) .*6\^x - 1\+1", [["(3) ", "$lim _{x `rarrow `0} {{6 ^{x} -2 ^{x}} over {x}}", "$= lim _{x `rarrow `0} {{6 ^{x} -1+1-2 ^{x}} over {x}}",
                                             "$= lim _{x `rarrow `0} {{6 ^{x} -1} over {x}} - lim _{x `rarrow `0} {{2 ^{x} -1} over {x}}", "$=ln 6- ln 2=ln 3"]]),
    ('prepl', 13, r"^\(4\) .*2\^x \(3\^x", [["(3) ", "$lim _{x `rarrow `0} {{6 ^{x} -2 ^{x}} over {x}}", "$= lim _{x `rarrow `0} {{2 ^{x} (3 ^{x} -1)} over {x}}",
                                             "$= lim _{x `rarrow `0} LEFT ( {3 ^{x} -1} over {x} times 2 ^{x} RIGHT )", "$=ln 3 times 1=ln 3"]]),
    ('padd', 13, r"2 \^\{x\} \(3 \^\{x\}", [["(4) ", "$x+1=t", "로 놓으면 ", "$x `rarrow `-1", "일 때 ", "$t `rarrow `0", "이므로"],
                                             ["$lim _{x `rarrow `-1} {{2 ^{x+1} -1} over {x ^{2} -1}} = lim _{t `rarrow `0} {{2 ^{t} -1} over {t(t-2)}}"],
                                             ["$= lim _{t `rarrow `0} LEFT ( {2 ^{t} -1} over {t} times {1} over {t-2} RIGHT )", "$=ln 2 times LEFT ( - {1} over {2} RIGHT ) =- {ln 2} over {2}"]]),
    ('eq', 13, "lim_{x`rarrow`0}{{log_3 (1+3x)}over{x}}`", "lim _{x `rarrow `0} {{log _{3} (1+3x)} over {x}}"),
    ('eq', 13, "lim_{x`rarrow`0}{{2x}over{log_2 (1+6x)}}`", "lim _{x `rarrow `0} {{2x} over {log _{2} (1+6x)}}"),
    ('eq', 13, "lim_{x`rarrow`0}{{6^x -2^x }overx}`", "lim _{x `rarrow `0} {{6 ^{x} -2 ^{x}} over {x}}"),
    ('eq', 13, "lim_{x`rarrow`-1}{{2^x+1 -1}over{x^2 -1}}", "lim _{x `rarrow `-1} {{2 ^{x+1} -1} over {x ^{2} -1}}"),
    ('pans', 13, [" 정답 (1) ", "${3} over {ln 3}", "   (2) ", "${ln 2} over {3}", "   (3) ", "$ln 3", "   (4) ", "$- {ln 2} over {2}"]),
    # 15번: 물음은 하나(e^3x-1)/(ax+b)=1/2 → 풀이 (1)(다른 물음 것) 지우고 (2)를 이 물음 풀이로
    ('pdel', 15, r"^\(1\) "),
    ('prepl', 15, r"^\(2\) ", [["$x `rarrow `0", "일 때 ", "$0", "이 아닌 극한값이 존재하고 (분자)", "$rarrow `0", "이므로 (분모)", "$rarrow `0", "이어야 한다."],
                               ["즉, ", "$lim _{x `rarrow `0} (ax+b)=0", "이므로 ", "$b=0"],
                               ["$b=0", "을 주어진 식의 좌변에 대입하면"],
                               ["$lim _{x `rarrow `0} {{e ^{3x} -1} over {ax}} = lim _{x `rarrow `0} {{e ^{3x} -1} over {3x} times {3} over {a}} =1 times {3} over {a} = {3} over {a}"],
                               ["따라서 ", "${3} over {a} = {1} over {2}", "이므로 ", "$a=6"]]),
    ('eq', 15, "lim_{x`rarrow`0}{{e^3x -1}over{ax+b}}= 1over2`", "lim _{x `rarrow `0} {{e ^{3x} -1} over {ax+b}} = {1} over {2}"),
    ('pans', 15, [" 정답 ", "$a=6,~b=0"]),
    # 20번(옛 57번이 STEP 1로 옮겨 옴): 오타·틀린 답 (4)
    ('eq', 20, "=( log _{2} 8+ log _{2} x{)'}", "=( log _{2} 8+ log _{2} x)'"),
    ('eq', 20, "{x+3} over {x ln `2}", "{x+3} over {ln `2}"),
    ('eq', 20, "{x+3} over {x ln 2}", "{x+3} over {ln 2}"),
    # STEP 2
    ('eq', 22, "}= {2 cdot LEFT ( {2} over {3} RIGHT ) ^{x} -1}", "}= lim _{x `rarrow `inf} {2 cdot LEFT ( {2} over {3} RIGHT ) ^{x} -1}"),
    ('eq', 25, "= rm log it rm _{3} ` LEFT (", "= log _{3} ` LEFT ("),
    ('tre', 0, r"[\s\u00a0]*……\s*[①②③]", ""),            # 채점 표시 '…… ①②③' 지움(23·27·41·46·50·52)
    ('xre', 33, r"<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script/></hp:equation>", ""),   # 빈 수식(자리만 차지) 지움
    ('t', 52, "가 모든 실수 ", "가 "), ('eq', 52, "x", "x=1"),   # 문제는 x=1에서 미분가능
    # STEP 3
    ('eq', 53, "lim _{x `rarrow `0} {2 ^{-x} +1} over {-x}", "lim _{x `rarrow `0} {2 ^{-x} -1} over {-x}"),
    ('eq', 53, "{e ^{t} -(t ^{2} -2t+1)} over {t}", "{e ^{t} -(t ^{2} +2t+1)} over {t}"),
    ('eq', 53, "lim _{t `rarrow `-} {e ^{t} -1}", "lim _{t `rarrow `0} {e ^{t} -1}"),
    ('eq', 53, "{(4 ^{x} -a) log _{2} (1+x)}", "{(4 ^{x} -1) log _{2} (1+x)}"),   # 문제 오타(답 2는 4^x-1)
    ('eq', 55, "= {1} over {left (1-{{1} over {x} right ) ^{x}}}", "= {1} over {left (1- {1} over {x} right ) ^{x}}"),
    ('eq', 56, "x ln LEFT {1+5f(x) RIGHT }", "lim _{x `rarrow `inf} x ln LEFT {1+5f(x) RIGHT }"),
    ('eq', 56, "xf(x) times ln {LEFT {1+5f(x) RIGHT }} over {5f(x)}", "xf(x) times {ln LEFT {1+5f(x) RIGHT }} over {5f(x)}"),
    ('eq', 60, "f(x)= 4 ln 2 +2", "f(x)=4 ln x+2"),
    ('eq', 62, "lim _{x `rarrow `it-inf} ae ^{bx} - inf", "lim _{x `rarrow `it-inf} ae ^{bx} = inf"),
    ('tre', 59, "입니다\\.", "이다."), ('tre', 59, "이어야 합니다\\.", "이어야 한다."),
    ('tre', 60, "이어야 합니다\\.", "이어야 한다."),
    ('tre', 61, "연속입니다\\.", "연속이다."),
    ('tre', 62, "아니어야 합니다\\.", "아니어야 한다."), ('tre', 62, "이어야 합니다\\.", "이어야 한다."), ('tre', 62, "않습니다\\.", "않는다."),
    ('tre', 62, "없습니다\\.", "없다."), ('tre', 62, "ㄱ, ㄴ, ㄷ입니다\\.", "ㄱ, ㄴ, ㄷ이다."),
    # 63번(새 문항): 붙은 글자, P는 제1사분면(p>1), 스캔 그림 다시 그림
    ('eqre', 63, r"\brm(?=[A-Z])", "rm "),
    ('eq', 63, "p>0", "p>1"),
    # 사용자 '뒤 문제 바꾸기': 20번 (5)(16번 (2)와 같은 y=x²eˣ) → y=x·5ˣ / 60번(50번과 거의 같음) → 미분계수 꼴 극한
    ('eq', 20, "y=x ^{2} e ^{x}", "y=x cdot 5 ^{x}"),
    ('eq', 20, "y prime = (x ^{2} +2x)e ^{x}", "y prime =5 ^{x} (1+x ln `5)"),
    ('prepl', 20, r"^\(5\) ", [["(5) ", "$y'", "$=(x)' cdot 5 ^{x} +x cdot (5 ^{x} )'", "$=5 ^{x} +x cdot 5 ^{x} ln 5", "$=5 ^{x} (1+x ln 5)"]]),
    ('stem', 60, ["함수 ", "$f(x)=x ln x", "에 대하여 ", "$lim _{h `rarrow `0} {f(e+3h)-f(e-h)} over {h}", "의 값을 구하시오."]),
    ('pans', 60, [" 정답 ", "$8"]),
    ('pall', 60, [["$lim _{h `rarrow `0} {f(e+3h)-f(e-h)} over {h}"],
                  ["$= lim _{h `rarrow `0} {f(e+3h)-f(e)} over {3h} times 3+ lim _{h `rarrow `0} {f(e-h)-f(e)} over {-h}"],
                  ["$=3f'(e)+f'(e)=4f'(e)"],
                  ["한편, ", "$f'(x)= ln x+x times {1} over {x} = ln x+1", "이므로 ", "$f'(e)=2"],
                  ["따라서 구하는 값은 ", "$4 times 2=8"]]),
    ('pic', 63, "image7", "그림/mi2p_U03_63.png", 14079),
],
4: [
    # 개념 01: 소제목(02와 겹친 '삼각함수의 덧셈정리' → '여러 가지 삼각함수'), 붙은 글자·짝 안 맞는 분수
    ('xre', 0, r"\A((?:(?!<hp:t>삼각함수의 덧셈정리</hp:t>).)*)<hp:t>삼각함수의 덧셈정리</hp:t>", r"\1<hp:t>여러 가지 삼각함수</hp:t>"),
    ('t', 0, "삼각함수의 사이의 관계", "여러 가지 삼각함수"),          # STEP 2 유형 01 소제목
    ('eq', 0, "rmO", "rm O", '*'),
    ('eq', 2, "rmOP", "rm OP"),
    ('eq', 0, "rmP(itx,~ y)", "rm P(x,~y)"),
    ('eq', 0, "csc`theta = r over y ``(y!=0)", "csc `theta = {r} over {y} ``(y != 0)"),
    ('eq', 0, "sec `theta = r over{ x }``(x!=0)", "sec `theta = {r} over {x} ``(x != 0)"),
    ('eq', 0, "cot`theta = x over{y} ``(y!=0)", "cot `theta = {x} over {y} ``(y != 0)"),
    ('eq', 0, "csc`theta = 1over{sin` theta", "csc `theta = {1} over {sin `theta}"),
    ('eq', 0, "sec `theta = 1 over{ cos`theta", "sec `theta = {1} over {cos `theta}"),
    ('eq', 0, "cot`theta = 1over{tan`theta", "cot `theta = {1} over {tan `theta}"),
    # 조건 줄 '(단, …)': 큰 괄호 수식(LEFT ( pile… RIGHT. / … right) / LEFT . … RIGHT ))을 1~3단원처럼 글자 괄호로
    ('xre', 0, r"<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>LEFT \( pile\{(?:it#it|`#`)\} RIGHT ?\.</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>", "<hp:t>(</hp:t>"),
    ('xre', 0, r"<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>pile\{ it# it\} right\)</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>", "<hp:t>)</hp:t>"),
    ('xre', 0, r"(<hp:script>(?:(?!</hp:script>)[^`])*? right\)</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>)", r"\1<hp:t>)</hp:t>"),
    ('xre', 0, r"(<hp:script>LEFT \. (?:(?!</hp:script>).)*?RIGHT \)</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>)", r"\1<hp:t>)</hp:t>"),
    ('eqre', 0, r"^([^`]*?)\s+right\)$", r"\1"),
    ('eqre', 0, r"^LEFT \. (.*?)\s*RIGHT \)$", r"\1"),
    # 1번 (4) 풀이 cos → cot
    ('eq', 1, "cos `theta = cot `300°", "cot `theta = cot `300°"),
    # 6번
    ('eq', 6, "{1} over {tan}  theta", "{1} over {tan` theta}"),
    ('eq', 6, "sec ^{2`}  theta", "sec ^{2} ` theta"),
    # 8번: 물음 (1)은 sin 7π/12, 물음 없는 (4)(sec 105°) 풀이·정답 지움
    ('eq', 8, "sin`7  OVER12 pi", "sin` {7} over {12} pi"),
    ('prepl', 8, r"^\(1\) ", [["(1) ", "$sin` {7} over {12} pi = sin` LEFT ( {pi} over {3} + {pi} over {4} RIGHT )", "$=sin` {pi} over {3} `cos` {pi} over {4} +cos` {pi} over {3} `sin` {pi} over {4}",
                               "$= {sqrt {3}} over {2} TIMES {sqrt {2}} over {2} + {1} over {2} TIMES {sqrt {2}} over {2}", "$= {sqrt {6} + sqrt {2}} over {4}"]]),
    ('pdel', 8, r"^\(4\) "), ('pdel', 8, r"^\s*이므로\s*$"), ('pdel', 8, r"^\$sec`105°"),
    ('pans', 8, [" 정답 (1) ", "${sqrt {6} + sqrt {2}} over {4}", "   (2) ", "${sqrt {2} + sqrt {6}} over {4}", "   (3) ", "$2+ sqrt {3}"]),
    # 11·12번: 미주에 네 문항 풀이가 함께 들어 있음 → 이 물음 것만
    ('pall', 11, [["$cos`55°`cos`10°+sin`55°`sin`10°", "$=cos LEFT ( 55°-10° RIGHT ) =cos`45°", "$= {sqrt {2}} over {2}"]]),
    ('pans', 11, [" 정답 ", "${sqrt {2}} over {2}"]),
    ('pall', 12, [["${tan`20°+tan`10°} over {1-tan`20°`tan`10°}", "$=tan LEFT ( 20°+10° RIGHT )", "$=tan`30°= {sqrt {3}} over {3}"]]),
    ('pans', 12, [" 정답 ", "${sqrt {3}} over {3}"]),
    ('eq', 13, "sin beta =", "sin` beta ="),
    ('pans', 17, [" 정답 (1) ", "$- {3} over {4}", "   (2) ", "${sqrt {7}} over {4}", "   (3) ", "$- {3 sqrt {7}} over {7}"]),
    ('eqre', 19, r"<a<", "< alpha <"),
    # 21~23번: 풀이 없음 → 덧붙임
    ('eqre', 21, "DEG", "°"),
    ('padd', 21, None, [["$sin`40°`sin`80°=sin` LEFT ( 60°-20° RIGHT ) `sin` LEFT ( 60°+20° RIGHT )"],
                        ["$= LEFT ( sin`60°`cos`20°-cos`60°`sin`20° RIGHT )", "$LEFT ( sin`60°`cos`20°+cos`60°`sin`20° RIGHT )"],
                        ["$= {3} over {4} cos ^{2} `20°- {1} over {4} sin ^{2} `20°= {3} over {4} -sin ^{2} `20°"],
                        ["이므로 ", "$sin`20°`sin`40°`sin`80°=sin`20° LEFT ( {3} over {4} -sin ^{2} `20° RIGHT )", "$= {1} over {4} LEFT ( 3`sin`20°-4`sin ^{3} `20° RIGHT )"],
                        ["이때 ", "$sin`3 theta =sin` LEFT ( 2 theta + theta RIGHT ) =sin`2 theta `cos` theta +cos`2 theta `sin` theta"],
                        ["$=2`sin` theta `cos ^{2} ` theta + LEFT ( 1-2`sin ^{2} ` theta RIGHT ) sin` theta =3`sin` theta -4`sin ^{3} ` theta"],
                        ["이므로 구하는 값은 ", "${1} over {4} sin`60°= {1} over {4} TIMES {sqrt {3}} over {2} = {sqrt {3}} over {8}"]]),
    ('stem', 22, ["$cos`40°`cos`80°`cos`160°", "의 값을 구하시오."]),
    ('padd', 22, None, [["$cos`160°=cos` LEFT ( 180°-20° RIGHT ) =-cos`20°", "이므로"],
                        ["$cos`40°`cos`80°`cos`160°=-cos`20°`cos`40°`cos`80°"],
                        ["이때 ", "$P=cos`20°`cos`40°`cos`80°", "라 하면 ", "$sin`2 theta =2`sin` theta `cos` theta", "이므로"],
                        ["$sin`20° TIMES P= {1} over {2} sin`40°`cos`40°`cos`80°", "$= {1} over {4} sin`80°`cos`80°= {1} over {8} sin`160°"],
                        ["$sin`160°=sin` LEFT ( 180°-20° RIGHT ) =sin`20°", "이므로 ", "$P= {1} over {8}"],
                        ["따라서 구하는 값은 ", "$- {1} over {8}"]]),
    ('padd', 23, None, [["$cos` LEFT ( theta + {pi} over {3} RIGHT ) = {1} over {2} cos` theta - {sqrt {3}} over {2} sin` theta", "이므로"],
                        ["$cos ^{2} LEFT ( theta + {pi} over {3} RIGHT ) = {1} over {4} cos ^{2} ` theta - {sqrt {3}} over {2} sin` theta `cos` theta + {3} over {4} sin ^{2} ` theta"],
                        ["$cos` theta `cos` LEFT ( theta + {pi} over {3} RIGHT ) = {1} over {2} cos ^{2} ` theta - {sqrt {3}} over {2} sin` theta `cos` theta"],
                        ["따라서 구하는 값은"],
                        ["$cos ^{2} ` theta + {1} over {4} cos ^{2} ` theta + {3} over {4} sin ^{2} ` theta - {1} over {2} cos ^{2} ` theta = {3} over {4} LEFT ( sin ^{2} ` theta +cos ^{2} ` theta RIGHT ) = {3} over {4}"]]),
    ('pans', 24, [" 정답 (1) ", "$sqrt {2} `sin` LEFT ( theta + {3} over {4}  pi  RIGHT )", "   (2) ", "$sqrt {2} `cos` LEFT ( theta - {7} over {4}  pi  RIGHT )"]),
    ('eq', 26, "sqrt {2} over {2}", "{sqrt {2}} over {2}"),
    # 31번: 치환 유형인데 미분계수로 풂 → x-π=t로 다시
    ('pall', 31, [["$x- pi =t", "로 놓으면 ", "$x `rarrow `pi", "일 때 ", "$t `rarrow `0", "이고, ", "$cos `x= cos `( pi +t)=- cos `t", "이므로"],
                  ["$lim _{x `rarrow `pi} {f(x)} over {x- pi} = lim _{t `rarrow `0} {1- cos `t} over {t}"],
                  ["$= lim _{t `rarrow `0} {(1- cos `t)(1+ cos `t)} over {t(1+ cos `t)} = lim _{t `rarrow `0} {sin ^{2} `t} over {t(1+ cos `t)}"],
                  ["$= lim _{t `rarrow `0} LEFT ( {sin `t} over {t} times {sin `t} over {1+ cos `t} RIGHT ) =1 times 0=0"]]),
    ('eq', 39, "over {sin ^{2} ` theta `cos` theta }", "over {sin ^{2} ` theta `cos ^{2} ` theta }"),
    ('eqre', 41, r"(?<!\{)sqrt \{5\} over \{3\}", "{sqrt {5}} over {3}"),
    ('xre', 41, r"(?:<hp:tab [^>]*/>|[ \u00a0])*……\s*[①②③]", ""),
    ('xre', 44, r"(?:<hp:tab [^>]*/>|[ \u00a0])*……\s*[①②③]", ""),
    ('xre', 48, r"<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>cdots [❶❷❸]</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>", ""),
    ('eq', 50, "therefore a=3", "therefore ~a=3"),
    ('eqre', 61, r"(?<!\{)overline \{rm AH\} over \{theta \^\{2\}\}", "{overline {rm AH}} over {theta ^{2}}"),
    ('eqre', 70, r"(?<!\{)sqrt \{3\} over \{3\}", "{sqrt {3}} over {3}"),
    ('eq', 71, "2 sin `theta = 2 sin `theta cos `{pi} over {3}", "2 sin `theta = sin `theta cos `{pi} over {3}"),
    ('eqre', 71, r"(?<!\{)sqrt \{3\} over \{2\}", "{sqrt {3}} over {2}"),
    ('eq', 71, "0 leq 0 < 2 pi", "0 leq theta < 2 pi"),
    # 72번: 붙은 글자, 스캔 그림 다시 그림
    ('eqre', 72, r"\brm(?=[A-Z0-9])", "rm "),
    ('eqre', 72, r"(\d)theta", r"\1 theta"),
    ('pic', 72, "image13", "그림/mi2p_U04_72.png", 14079),
    # 73번
    ('eq', 73, "{1} over {sqrt} {2}", "{1} over {sqrt {2}}", 2),
    ('eq', 73, "- sqrt {2} over {2} leq", "- {sqrt {2}} over {2} leq"),
    ('eq', 73, "\\=", "="),
    ('tre', 73, "가집니다\\.", "가진다."),
    # 74번
    ('eqre', 74, r"\brm(?=[A-Z0-9])", "rm "),
    ('pic', 74, "image15", "그림/mi2p_U04_74.png", 8819),
    # 76번: 미주에 다른 문항((1)) 풀이가 함께 있음 → 이 물음 풀이로
    ('pans', 76, [" 정답 ", "$7"]),
    ('pall', 76, [["$x `rarrow `pi", "일 때 (분모)", "$rarrow `0", "이므로 (분자)", "$rarrow `0", "이어야 한다."],
                  ["즉, ", "$lim _{x `rarrow `pi} ( sqrt {a+ cos `x} -b)= sqrt {a-1} -b=0", "이므로 ", "$b= sqrt {a-1}", "  ……㉠"],
                  ["㉠을 주어진 식에 대입하고, ", "$x- pi =t", "로 놓으면 ", "$x `rarrow `pi", "일 때 ", "$t `rarrow `0", "이므로"],
                  ["$lim _{x `rarrow `pi} {sqrt {a+ cos `x} - sqrt {a-1}} over {(x- pi ) ^{2}} = lim _{t `rarrow `0} {sqrt {a- cos `t} - sqrt {a-1}} over {t ^{2}}"],
                  ["$= lim _{t `rarrow `0} {1- cos `t} over {t ^{2} LEFT ( sqrt {a- cos `t} + sqrt {a-1} RIGHT )}"],
                  ["$= lim _{t `rarrow `0} LEFT { LEFT ( {sin `t} over {t} RIGHT ) ^{2} times {1} over {(1+ cos `t) LEFT ( sqrt {a- cos `t} + sqrt {a-1} RIGHT )} RIGHT }"],
                  ["$=1 times {1} over {2 times 2 sqrt {a-1}} = {1} over {4 sqrt {a-1}}"],
                  ["따라서 ", "${1} over {4 sqrt {a-1}} = {1} over {8}", "에서 ", "$sqrt {a-1} =2", "이므로 ", "$a=5"],
                  ["㉠에서 ", "$b=2", "이므로 ", "$a+b=5+2=7"]]),
    # 77번: 붙은 글자·대문자 RM/BAR, 스캔 그림 다시 그림
    ('eqre', 77, r"RMBARAH", "rm bar{AH}"),
    ('eqre', 77, r"BARAH", "rm bar{AH}"),
    ('eqre', 77, r"RMABC", "rm ABC"),
    ('eqre', 77, r"\brm(?=[A-Z])", "rm "),
    ('eq', 77, "{bar{rm AH it}}", "{bar{rm AH}}"),
    ('pic', 77, "image16", "그림/mi2p_U04_77.png", 10950),
    ('pans', 79, [" 정답 ", "${3} over {4}"]),
    ('tre', 80, "입니다\\.", "이다."),
    ('tre', 82, "입니다\\.", "이다."),
    ('eq', 82, "left ( - lim _{x `rarrow `0} {{sin ^{2} `x} over {x ^{2}} right )}", "left ( - lim _{x `rarrow `0} {sin ^{2} `x} over {x ^{2}} right )"),
],
41: [   # 4단원 사용자 판(80문항, 2026-12-18 '2문제 뺐어. 그리고 그림들이 오류가 잇는거 같아') — 옛 40·43번 뺌
    # 다시 그린 72·74번 문제 그림(70·72번)과 74번 해설 그림에 옛 그림의 위치 이동값(가로 -9333·-9842·-4071)이 남아 그림이 왼쪽으로 밀려 잘림 → 0
    ('xre', 0, r'(<hp:pic\b[^>]*>)<hp:offset x="\d+" y="\d+"/>((?:(?!</hp:pic>).)*?<hc:transMatrix e1="1" e2="0" e3=)"-?\d+"((?:(?!</hp:pic>).)*?binaryItemIDRef="image1[345]")',
     r'\1<hp:offset x="0" y="0"/>\2"0"\3'),
],
42: [   # 4단원 사용자 판(80문항, 2026-12-21 '70번 72번 그림 다시 그리기(그림에 오류있음)')
    # 사용자 판에 옛 그림 위치 이동값(가로 -9333·-9842·-4071)이 다시 들어와 그림이 밀림 → 0, 70·72번 문제 그림은 다시 그려 바꿈
    ('xre', 0, r'(<hp:pic\b[^>]*>)<hp:offset x="\d+" y="\d+"/>((?:(?!</hp:pic>).)*?<hc:transMatrix e1="1" e2="0" e3=)"-?\d+"((?:(?!</hp:pic>).)*?binaryItemIDRef="image1[345]")',
     r'\1<hp:offset x="0" y="0"/>\2"0"\3'),
    ('pic', 70, "image13", "그림/mi2p_U04_72.png", 14079),   # 70번: θ·2θ를 원본처럼 굽은 화살표로, 점 이름 자리 정리
    ('pic', 72, "image15", "그림/mi2p_U04_74.png", 8819),    # 72번: 반원과 P 맞춤(현 끝이 호 위로 튀어나오던 것)
],
51: [   # 5단원 여러 가지 미분법 사용자 판(68문항, 2026-12-21 '정답 해설 오타 오류 그림 그리기 등') — 물음이 정본, 새 풀이 문단은 미주 4의 풀이 문단 서식(LIKEP)
    # 1·2번: 사용자가 물음을 옮겨 정답·풀이가 다른 물음 것 → 물음대로
    ('pans', 1, [" 정답 (1) ", "$y`' = {11} over {( 4x+3 ) ^{2}}", "   (2) ", "$y`' = it - {3} over {( 3x+2 ) ^{2}}"]),
    ('pall', 1, [["(1) ", "$y`'={( x-2)'( 4x+3 )- (x-2)( 4x+3 )'} over {( 4x+3 ) ^{2}}"],
                 ["$={1 cdot (4x+3) -( x-2) cdot 4} over {( 4x +3 ) ^{2}} = {11} over {( 4x+3 ) ^{2}}"],
                 ["(2) ", "$y`' = it - {(3x+2)'} over {( 3x+2 ) ^{2}} = it - {3} over {( 3x+2 ) ^{2}}"]]),
    ('pans', 2, [" 정답 (1) ", "$y`'= {-x ^{2} +1} over {( x ^{2} +1 ) ^{2}}", "   (2) ", "$y`' = it - {1} over {x ^{2}}", "   (3) ", "$y`' = it - {3x ^{2} +1} over {( x ^{3} + x ) ^{2}}"]),
    ('pall', 2, [["(1) ", "$y`'= {x' (x ^{2} +1 )- x( x ^{2} +1)'} over {( x ^{2} +1 ) ^{2}}"],
                 ["$={1 cdot (x ^{2} +1 ) -x cdot 2x} over {( x ^{2} +1 ) ^{2}} = {-x ^{2} +1} over {( x ^{2} +1 ) ^{2}}"],
                 ["(2) ", "$y`' = it - {(x)'} over {x ^{2}} = it - {1} over {x ^{2}}"],
                 ["(3) ", "$y`' = it - {(x ^{3} + x )'} over {( x ^{3} + x ) ^{2}} = it - {3x ^{2} +1} over {( x ^{3} + x ) ^{2}}"]]),
    # 3번: 풀이 없음 → 넣음
    ('padd', 3, None, [["(1) ", "$y`' =2( sin `x)'+( tan `x)'=2 cos `x + sec ^{2} x"],
                       ["(2) ", "$y`' =( sec `x)'+( csc `x)'= sec `x tan `x - csc `x cot `x"]]),
    # 7번: 깨진 분수, 빼기 기호가 '–'(전각 대시)
    ('eq', 7, "{y` prime } over {y} = {3} over {x+2} + {4} over {x+3} – {2} over x+1{}", "{y` prime } over {y} = {3} over {x+2} + {4} over {x+3} - {2} over {x+1}"),
    # 7번 (1): 37번(x^{sin x}의 미분계수)과 겹침 → 사용자 '7번 (1) x^{cos x}'
    ('eq', 7, "y=x ^{sin `x} ", "y=x ^{cos `x}"),
    ('eq', 7, "ln`y=ln`x^{sin`x}=sin`x times ln`x", "ln `y= ln `x ^{cos `x} = cos `x TIMES ln `x"),
    ('eq', 7, "{y prime } over {y} =(sin`x) prime `ln`x+sin`x(ln`x) prime =cos`x TIMES ln`x+sin`x TIMES  {1} over {x}",
              "{y prime } over {y} =( cos `x) prime ` ln `x+ cos `x( ln `x) prime =- sin `x TIMES ln `x+ cos `x TIMES {1} over {x}"),
    ('eq', 7, "THEREFORE ~y prime =y LEFT ( cos`x TIMES ln`x+ {1} over {x} `sin`x RIGHT ) ", "THEREFORE ~y prime =y LEFT ( {1} over {x} ` cos `x- sin `x TIMES ln `x RIGHT )"),
    ('eq', 7, " =x ^{sin`x} LEFT (  cos`x TIMES ln`x+ {1} over {x} `sin`x RIGHT )", "=x ^{cos `x} LEFT ( {1} over {x} ` cos `x- sin `x TIMES ln `x RIGHT )"),
    # 8번: 물음에 없는 (2) y=(ln x)^x·(3) 풀이 지우고 옛 (4)를 (2)로, 'y>0 0이므로' 남은 0, lnx 붙은 글자
    ('pdel', 8, r"^\(2\) \$x>1,~y>0\$"),
    ('pdel', 8, r"^\(3\) 주어진 식의 양변의 절댓값"),
    ('t', 8, "(4) 주어진 식의", "(2) 주어진 식의"),
    ('t', 8, " 0이므로 주어진", "이므로 주어진"),
    ('eqre', 8, r"(?<![a-z])lnx(?![a-z])", "ln `x"),
    # 9번: (2) (3x−2)^e 풀이 없음, 옛 (2)는 물음 (3) 풀이, 옛 (3)은 10번 (3) 풀이 → 물음대로. 세제곱근 sqrt {3} of → root {3} of, tanx 붙은 글자
    ('pall', 9, [["(1) ", "$y` prime =(x ^{sqrt {2}} )` prime ln `x+x ^{sqrt {2}} (ln `x)` prime"],
                 ["$= sqrt {2} x ^{sqrt {2} -1} ln `x+x ^{sqrt {2}} TIMES {1} over {x} = x ^{sqrt {2} -1} ( sqrt {2} ` ln `x+1)"],
                 ["(2) ", "$y` prime =e(3x-2) ^{e-1} TIMES (3x-2)` prime =3e(3x-2) ^{e-1}"],
                 ["(3) ", "$y= root {3} of {1- tan `x} =(1- tan `x) ^{{1} over {3}}", "이므로"],
                 ["$y` prime = {1} over {3} (1- tan `x) ^{- {2} over {3}} TIMES (- sec ^{2} x) =- {sec ^{2} x} over {3 root {3} of {(1- tan `x) ^{2}}}"]]),
    ('eq', 9, "y= sqrt {3} of {1-tanx}", "y= root {3} of {1- tan `x}"),
    # 10번: (3) 정답·풀이 없음(9번 미주에 있었음), (1) 풀이 없음
    ('pans', 10, [" 정답 (1) ", "$y`'= sqrt {3} x ^{sqrt {3} -1}", "   (2) ", "$y`' = {e} over {x ^{e+1}}", "   (3) ", "$y`' =- {2} over {3(2x-1) root {3} of {2x-1}}"]),
    ('pall', 10, [["(1) ", "$y`' = sqrt {3} x ^{sqrt {3} -1}"],
                  ["(2) ", "$y`' = it- (-e) x ^{-e-1} = {e} over {x ^{e+1}}"],
                  ["(3) ", "$y= {1} over {root {3} of {2x-1}} =(2x-1) ^{- {1} over {3}}", "이므로"],
                  ["$y` prime =- {1} over {3} (2x-1) ^{- {4} over {3}} TIMES (2x-1)` prime =- {2} over {3(2x-1) root {3} of {2x-1}}"]]),
    ('eq', 11, "{dy} over {dx} = {{{dy} over {dt}} over {{dx} over {dt}} = 6t ^{2}}", "{dy} over {dx} = {{dy} over {dt}} over {{dx} over {dt}} = 6t ^{2}"),
    # 36번: f(2)의 분모 (2−3)^3, '양변이' → '양변의'
    ('eq', 36, "LEFT ( 2-3 RIGHT ) ^{2}", "LEFT ( 2-3 RIGHT ) ^{3}"),
    ('t', 36, "양변이 절댓값", "양변의 절댓값"),
    # 채점 표시 …… ①②③
    ('mark', 43), ('mark', 51), ('mark', 58),
    # 48번: 미주에 다른 문제((2) x²−2xy−y² 꼴의 이계도함수) 풀이가 함께 있음 → 물음 풀이만
    ('pans', 48, [" 정답 ", "${dy} over {dx} = it-{y cos `x+ cos `y} over {sin `x-x sin `y}", " (단, ", "$sin `x -x sin `y ne 0", ")"]),
    ('pdel', 48, r"^\(2\) 양변을"),
    ('pdel', 48, r"^\$therefore\$\s*\$\{d \^\{2\} y\} over \{dx \^\{2\}\}\$"),
    ('pdel', 48, r"^따라서 위의 식에"),
    ('pdel', 48, r"^\$\{d \^\{2\} y\} over \{dx \^\{2\}\}\$"),
    ('t', 48, "(1) 양변을 ", "양변을 "),
    # 56번: 마지막 줄 f''(x)/f'(x) → 물음대로 f''(x)/f(x)
    ('eq', 56, "{f`''(x)} over {f`'(x)}", "{f`''(x)} over {f(x)}"),
    ('eq', 58, "f` prime ' (x)", "f` '' (x)"),
    # 59번: 몫의 미분 식에서 분자 (ax+b)
    ('eq', 59, "-a(x+b) times 2x", "-(ax+b) times 2x"),
    ('eq', 60, "lim _{x `rarrow `1} {{f(x)-2} over {x-1} =5}", "lim _{x `rarrow `1} {f(x)-2} over {x-1} =5"),
    ('eq', 60, "->0", "rarrow 0", 2),
    ('t', 60, "이어야 합니다.", "이어야 한다."),
    # 62번: sqrt {f}(x) → sqrt {f(x)}
    ('eqre', 62, r"sqrt \{f\}\((x|1)\)", r"sqrt {f(\1)}"),
    # 63번: t³−2t−1=2 → t³+2t−1=2, '입니다'
    ('eq', 63, "t ^{3} -2t-1=2", "t ^{3} +2t-1=2"),
    ('tre', 63, r"입니다\.", "이다."),
    # 67번: 중괄호 없는 분수·지수(dy overdx, overx, d^2 y)
    ('eq', 67, "2x+ 2y +2x`dy overdx =0", "2x+2y+2x {dy} over {dx} =0"),
    ('eq', 67, "therefore~`dy overdx = -1 - y overx", "therefore ~{dy} over {dx} =-1- {y} over {x}"),
    ('eq', 67, "x ne0", "x ne 0"),
    ('eq', 67, "therefore~`{d^2 y}overdx^2", "therefore ~{d ^{2} y} over {dx ^{2}}"),
    ('eq', 67, "= d over dx LEFT ( dy overdx RIGHT ) = d overdx` LEFT ( -1 - y overx RIGHT )", "= {d} over {dx} LEFT ( {dy} over {dx} RIGHT ) = {d} over {dx} LEFT ( -1- {y} over {x} RIGHT )"),
    ('eq', 67, "= - {dy overdx times x-y}over x^2 = y overx^2 - 1overx times dy overdx", "=- {{dy} over {dx} times x-y} over {x ^{2}} = {y} over {x ^{2}} - {1} over {x} times {dy} over {dx}"),
    ('eq', 67, "= 2y overx^2 + 1overx``", "= {2y} over {x ^{2}} + {1} over {x}"),
    ('eq', 67, "{d^2 y}over dx^2``", "{d ^{2} y} over {dx ^{2}}"),
    ('eq', 67, "{d^2 y}overdx^2``", "{d ^{2} y} over {dx ^{2}}"),
    ('eq', 67, "2over1 +1 =3`", "{2} over {1} +1=3"),
    # 68번: 물음 ∠ACB 수식 깨짐, 조건 줄 pile 꼼수 → 글자 괄호, 풀이 CH 식·h′(θ) 부호(−), 스캔 그림(bmp) → 다시 그림
    ('eq', 68, "rm {angle ACB =2theta", "rm ANGLE ACB=2 theta"),
    ('xre', 68, r"<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>LEFT \( pile\{`#`\} </hp:script></hp:equation>", "<hp:t> (</hp:t>"),
    ('eqafter', 68, "0< theta < {pi } over {3}  RIGHT )", "<hp:t>)</hp:t>"),
    ('eq', 68, "0< theta < {pi } over {3}  RIGHT )", "0< theta < {pi} over {3}"),
    ('eq', 68, "rm bar{`CH}}it ={r( theta )} over {rm ` {tan theta }", "rm {bar{`CH}} it = {r( theta )} over {tan theta }"),
    ('eq', 68, "h`'( theta )={ sqrt3`sec^2 theta } over {(1+sqrt3 ` tan theta )^2}", "h`'( theta )=- { sqrt3`sec^2 theta } over {(1+sqrt3 ` tan theta )^2}"),
    ('eq', 68, "RIGHT ) = {sqrt {3} ` TIMES", "RIGHT ) =- {sqrt {3} ` TIMES"),
    ('pic', 68, "image6", "그림/mi2p_U05_68.png", 13363),
    # 66번: 58번과 같은 함수 f(x)=xe^{ax+b}(사용자 '66번 다른 문제로') → 바이블 06 67번 (1)(이계도함수, 답 −2)
    ('stem', 66, ["함수 ", "$y=e ^{x} cos `2x", "가 등식 ", "$y`'' +ay`' +5y=0", "을 만족시킬 때, 상수 ", "$a", "의 값을 구하시오."]),
    ('pans', 66, [" 정답 ", "$-2"]),
    ('pall', 66, [["$y=e ^{x} cos `2x", "에서"],
                  ["$y`' =e ^{x} cos `2x-2e ^{x} sin `2x=e ^{x} ( cos `2x-2 sin `2x)"],
                  ["$y`'' =e ^{x} ( cos `2x-2 sin `2x)+e ^{x} (-2 sin `2x-4 cos `2x)"],
                  ["$=e ^{x} (-3 cos `2x-4 sin `2x)"],
                  ["이므로"],
                  ["$y`'' +ay`' +5y=e ^{x} LEFT { (a+2) cos `2x-(2a+4) sin `2x RIGHT } =0"],
                  ["이 등식이 모든 실수 ", "$x", "에 대하여 성립하고 ", "$e ^{x} >0", "이므로"],
                  ["$a+2=0,~2a+4=0", "    ", "$therefore ~a=-2"]]),
    # 정답 줄 '풀이 참조' 남기지 않기(사용자 '정답이 풀이 참조 또는 해설 참조로 남아 있게 하지마') → 7·8·9번 정답 식
    ('pans', 7, [" 정답 (1) ", "$y`' =x ^{cos `x} LEFT ( {1} over {x} ` cos `x- sin `x TIMES ln `x RIGHT )",
                 "   (2) ", "$y`' = {(x+2) ^{2} (x+3) ^{3} (5x ^{2} +14x+5)} over {(x+1) ^{3}}"]),
    ('pans', 8, [" 정답 (1) ", "$y`' =x ^{x} ( ln `x+1)",
                 "   (2) ", "$y`' = {-x ^{2} -2x+11} over {2(x+1) ^{2} sqrt {(x-1)(x+1)(x+3)}}"]),
    ('pans', 9, [" 정답 (1) ", "$y`' =x ^{sqrt {2} -1} ( sqrt {2} ` ln `x+1)", "   (2) ", "$y`' =3e(3x-2) ^{e-1}",
                 "   (3) ", "$y`' =- {sec ^{2} x} over {3 root {3} of {(1- tan `x) ^{2}}}"]),
    # 파일 전체: 빼기 기호 '–' → '-'
    ('eqre', 0, "–", "-"),
],
22: [   # 2단원 저장소 판(2026-12-21) 다시: 정답 줄 '풀이 참조' 남기지 않기(사용자 '정답이 풀이 참조 또는 해설 참조로 남아 있게 하지마')
    ('pans', 9, [" 정답 (1) ", "$lim _{n `rarrow `inf} {a _{n}}", "이 발산(진동)하므로 발산", "   (2) ",
                 "$lim _{n `rarrow `inf} {a _{n}} = {1} over {3} != 0", "이므로 발산"]),
],
101: [   # CLIMATH(m) 공통수학1 기본서 1단원(001~041) 사용자 편집판(2026-12-20 '한글본 다시 올릴테니 오류확인 후 빠른정답 만들기')
    # 020번(새 문항) 정답 표시를 다른 문항과 같게('[정답]' → '󰂼', 글자 모양 18), 풀이 띄어쓰기
    ('xre', 20, r'<hp:run charPrIDRef="12">(<hp:ctrl><hp:autoNum num="20" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] </hp:t>', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 </hp:t>'),
    ('t', 20, "이고 나머 지는 ", "이고 나머지는 "),
    ('t', 20, "의 차 수와 ", "의 차수와 "),
    ('eq', 0, "x^2 + 1over{x^2", "x^2 + 1over{x^2}", '*'),          # 개념 곱셈공식의 변형(1): 닫는 괄호 빠짐
],
103: [   # 3단원(082~121): 한쪽만 있는 괄호
    ('eqre', 0, r"^(\s*)\{(a\^3 \+b\^3 \+c\^3 =)", r"\1\2"),            # 개념 상자
    ('eq', 14, "-3 right", "-3 RIGHT }"),                                  # 095번 풀이 LEFT { … 짝
],
107: [   # 7단원(246~291): 깨진 수식 괄호
    ('eqre', 23, r"(?s)^(cases\{x\+3y-z=2.*3x\+y\+2z=5\s*)$", r"\1}"),
    ('eq', 34, "c=0}", "c=0"),
    ('eqre', 46, r"^(cases\{x\+y=2a #.*5\+a\^2)$", r"\1}"),
],
108: [   # 8단원 개념(이차부등식과 이차함수 표): 한쪽만 있는 중괄호
    ('eqre', 0, r"^(\s*)\{(?=(?:D>0|ax\^2 \+bx\+c le 0)\s*$)", r"\1"),
    ('eqre', 0, r"^(\s*y=ax\^2 \+bx\+c``)\}(\s*)$", r"\1\2"),
],
110: [   # 10단원(365~402): 한쪽만 있는 중괄호
    ('eq', 0, "{m times n", "m times n"),
    ('eqre', 16, r"(\{n!\}over\{p!` q!`r!`cdots`s!)$", r"\1}"),
],
205: [   # 공통수학2 기본서 5단원 집합의 뜻과 표현(161~199): 186번 해설 붙은 기호
    ('eqre', 26, r"CDOTSit\b", "CDOTS it"),
],
206: [   # CLIMATH(m) 공통수학2 기본서 6단원 집합의 연산(200~236) 사용자 편집판(2026-12-20 '공수2도 오류찾기', '6단원 여집합 기호 문제에 있는 ∁로 통일')
    ('eqre', 0, r"\^\{C\}", "^{∁}"),                        # 해설·227번 정답의 A^C → A^∁(문제와 같게)
    ('eq', 4, "A cup B^{∁", "A cup B^{∁}"),                    # 203번 문제 닫는 괄호
    ('eq', 14, "(A cup B)^{∁", "(A cup B)^{∁}"),               # 213번 문제 닫는 괄호
],
208: [   # 공통수학2 기본서 8단원 절대부등식(275~311): 310번 해설 없음(사용자 '8단원 310번 해설을 새로 써서 넣기')
    ('padd', 36, None, [
        ["두 직선의 ", "$x", "절편은 각각 ", "$2", ", ", "$8", "이므로 ", "$rm A(2,~0)", ", ", "$rm B(8,~0)"],
        ["$3x-4y-6=0", ", ", "$3x-y-24=0", "을 연립하여 풀면 ", "$x=10", ", ", "$y=6", "이므로 ", "$rm C(10,~6)"],
        ["$bar{rm AB} =6", ", ", "$bar{rm AC} = sqrt {8^{2} +6^{2}} =10", "이고, 삼각형 ", "$rm ABC", "의 넓이는 ", "${1} over {2} times 6 times 6=18"],
        ["점 ", "$rm P", "가 변 ", "$rm BC", " 위에 있으므로 (삼각형 ", "$rm PAB", "의 넓이)", "$+", "(삼각형 ", "$rm PAC", "의 넓이)", "$=18", "에서"],
        ["${1} over {2} times 6 times bar{rm PM} + {1} over {2} times 10 times bar{rm PN} =18", ", 즉 ", "$3 bar{rm PM} +5 bar{rm PN} =18"],
        ["코시-슈바르츠 부등식에 의하여"],
        ["$LEFT ( {10} over {bar{rm PN}} + {6} over {bar{rm PM}} RIGHT ) LEFT ( 5 bar{rm PN} +3 bar{rm PM} RIGHT )"],
        ["$geq LEFT ( sqrt {50} + sqrt {18} RIGHT ) ^{2} =128"],
        ["(단, 등호는 ", "$bar{rm PM} = bar{rm PN} = {9} over {4}", "일 때 성립한다.)"],
        ["$bar{rm AC} =10", ", ", "$bar{rm AB} =6", "이므로 ", "$18 LEFT ( {bar{rm AC}} over {bar{rm PN}} + {bar{rm AB}} over {bar{rm PM}} RIGHT ) geq 128"],
        ["즉, ", "${bar{rm AC}} over {bar{rm PN}} + {bar{rm AB}} over {bar{rm PM}} geq {64} over {9}", "이므로 최솟값은 ", "${64} over {9}"],
        ["따라서 ", "$p=9", ", ", "$q=64", "이므로 ", "$p+q=73"],
    ]),
],
210: [   # 공통수학2 기본서 10단원 합성함수와 역함수(355~394)
    # 369번: 정답 줄이 다른 문제의 답(x=-3 또는 1 또는 5/2)이고 해설 첫 두 문장도 다른 문제 것 → 정답은 (g∘f)(x) 식, 두 문장 지움(그래프는 c2b_369_graph.py로 다시 넣음)
    ('pans', 15, [" [정답] ", "$LEFT ( g CIRC f RIGHT ) LEFT ( x RIGHT ) = {cases{4&~ LEFT ( x>9 RIGHT )#x-5&~ LEFT ( 2<x LEQ  9 RIGHT )#-2x+1&~ LEFT ( -1 LEQ  x LEQ  2 RIGHT )#3&~ LEFT ( x<it-1 RIGHT )}}"]),
    ('pdel', 15, r"는 치환하여 푸는 꼴이 아니다\.$"),
    ('pdel', 15, r"를 직접 구한 다음 범위를 나누어 푼다\.$"),
    # 정답 표시 '[정답]' → '󰂼'(다른 문항과 같은 글자 모양 18) — 사용자 '정답 표시 공통수학1에서 한 것처럼 󰂼로 통일'
    ('xre', 15, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 16, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 19, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 20, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 26, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 29, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 30, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 32, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 40, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
],
211: [   # 공통수학2 기본서 11단원 유리식과 유리함수(395~435): 정답 표시 '[정답]' → '󰂼'
    ('xre', 5, r'<hp:run charPrIDRef="71">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 6, r'<hp:run charPrIDRef="71">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 7, r'<hp:run charPrIDRef="71">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 10, r'<hp:run charPrIDRef="71">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 15, r'<hp:run charPrIDRef="71">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 41, r'<hp:run charPrIDRef="71">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
    ('xre', 40, r'<hp:run charPrIDRef="70">(<hp:ctrl><hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:ctrl>)<hp:t> \[정답\] ', r'<hp:run charPrIDRef="18">\1<hp:t> 󰂼 '),
],
104: [   # CLIMATH(m) 공통수학1 기본서 4단원 복소수와 이차방정식(122~160) 사용자 편집판(2026-12-18 '편집 변경했음. 재확인할것. 오답확인할것')
    # 사용자 편집에서 깨진 수식 짝·개념 오류
    ('eq', 0, "LEFT ( {1} over {2} ,~- {sqrt {3} over {2} RIGHT )", "LEFT ( {1} over {2} ,~- {sqrt {3}} over {2} RIGHT )"),
    ('eq', 0, "omega^9", "omega^{12}"), ('eq', 0, "omega^9  =1", "omega^{12} =1"),     # ω=(√3−i)/2: ω⁹=i, ω¹²=1
    ('eq', 0, "x= {-b +- root{b^2 -4ac}}over2a", "x= {-b +- root{b^2 -4ac}} over {2a}"),
    ('eq', 2, "a_n+4 = it-4a_n ,~b_n+4 = it-4b_n", "a_{n+4} = it-4a_n ,~b_{n+4} = it-4b_n"),
    # 127번 풀이: '…를 제외하면'(실수가 되는 경우를 세는데 말이 반대) → 실수가 되는 경우로
    ('tre', 6, "개를 제외하면", "개일 때 실수이므로"),
    ('tre', 6, "를 빼면", "을 빼면"),
    ('eq', 13, "={alphabeta-3(alpha+beta) +9} over {9", "={alpha beta-3(alpha+beta) +9} over {9}"),
    ('eqre', 0, r"alphabeta", "alpha beta"),
    ('eqre', 39, r"\brm(?=[A-Z]|bar)", "rm "),
    ('t', 16, "두 근을 합을", "두 근의 합을"),
    # 140번 풀이: x²의 계수가 2이므로 근의 공식 분모는 4, D의 판별식으로 완전제곱 조건
    ('eq', 19, "over {2}", "over {4}"),
    ('prepl', 19, r"^에서 \$81-9\(1-8k\)=0\$$", [["$D", "가 완전제곱식이려면 이차방정식 ", "$9y^2 -18y +1 -8k=0", "의 판별식을 ", "$D'", "이라 할 때 ", "${D'} over {4} =81-9(1-8k)=0"]]),
    ('eq', 24, "(1 + i )z +3i barz = bar5-6i", "(1 + i )z +3i barz = bar{5-6i}"),
    ('eq', 29, "{sqrt {x+7}} over {sqrt {x}} =it- {sqrt {{x+7} over {x}} ``", "{sqrt {x+7}} over {sqrt {x}} =it- {sqrt {{x+7} over {x}}} ``"),
    # 156번: 정답(−4)은 맞으나 풀이가 틀림(f(0)을 구하려고 x=−1/2을 넣음, k=−12·f(t)=−3t²+20t+5는 f(0)=5로 조건과 어긋남)
    ('prepl', 35, r"^이때, \$f LEFT \( 0 RIGHT \)=-1\$이 되려면", [["이때, ", "$-2x+1=0", "에서 ", "$x= {1} over {2}", "이므로 위 식에 ", "$x= {1} over {2}", "를 대입하면"],
                                                                 ["$f(0)+2=k LEFT ( {1} over {4} +1-1 RIGHT )", "이고 ", "$f(0)=-1", "이므로 ", "$k=4"]]),
    ('prepl', 35, r"^\$f LEFT \( -2x\+1 RIGHT \) =-12", [["$f LEFT ( -2x+1 RIGHT ) =4 LEFT ( x ^{2} +2x-1 RIGHT ) -4x=4x ^{2} +4x-4", "이다."]]),
    ('prepl', 35, r"^이때, \$-2x\+1=t\$라 하면", [["이때, ", "$-2x+1=t", "라 하면 ", "$x= {1-t} over {2}", "이므로"],
                                                  ["$f LEFT ( t RIGHT ) =4 LEFT ( {1-t} over {2} RIGHT ) ^{2} +4 LEFT ( {1-t} over {2} RIGHT ) -4=t ^{2} -4t-1"]]),
    ('prepl', 35, r"^\$= -3 LEFT \( t-1", [["따라서 근과 계수의 관계에 의하여 ", "$p+q=4,~pq=-1", "이므로 ", "${1} over {p} + {1} over {q} = {p+q} over {pq} =-4", "이다."]]),
],
    6: [      # 2026-12-31, 사용자가 다시 올린 6단원
    ('eq', 2, "f LEFT ( {pi} over {6} RIGHT ) = it -2 sin `LEFT ( 2 cdot {pi} over {6} RIGHT ) = it - sqrt {3}", "f' LEFT ( {pi} over {6} RIGHT ) = it -2 sin `LEFT ( 2 cdot {pi} over {6} RIGHT ) = it - sqrt {3}"),
    ('eq', 6, "left( 0, ~ 1 over 2right)", "left( 0, ~ {1} over {2} right)"),
    ('pans', 7, [" 정답 (1) ", "$y=x-1", "   (2) ", "$y= it - {1} over {e^{2}} x- {4} over {e^{2}}"]),
    ('pkeep', 7, [1, 3]), ('tre', 7, r"^\(3\) ", "(2) "), ('eq', 7, "therefore~ y= it - 1over e^x x - 4 over e^2", "therefore~ y= it - {1} over {e^{2}} x - {4} over {e^{2}}"),
] + [('over', n) for n in (6, 7, 9, 10, 11, 12, 13, 14, 30, 40)] + [
    ('eqre', 2, r"(?<!\{)sqrt \{3\} over", "{sqrt {3}} over"), ('eqre', 10, r"over\{", "over {"),
    ('pans', 15, [" 정답 (1) 구간 ", "$(-inf ,~0]", "에서 증가, 구간 ", "$[0,~inf )", "에서 감소\n(2) 구간 ", "$(-inf ,~0],~[2,~inf )", "에서 증가, 구간 ", "$[0,~1),~(1,~2]", "에서 감소"]),
    ('pans', 16, [" 정답 (1) 구간 ", "$(-inf ,~- ln `2]", "에서 감소, 구간 ", "$[- ln `2,~inf )", "에서 증가\n(2) 구간 ", "$(-inf ,~0),~LEFT ( 0,~{1} over {2} RIGHT ]", "에서 감소, 구간 ", "$LEFT [ {1} over {2} ,~inf RIGHT )", "에서 증가"]),
    ('pans', 17, [" 정답 (1) 구간 ", "$(0,~1]", "에서 증가, 구간 ", "$[1,~inf )", "에서 감소\n(2) 구간 ", "$(0,~e]", "에서 증가, 구간 ", "$[e,~inf )", "에서 감소"]),
    ('pans', 18, [" 정답 (1) 구간 ", "$LEFT ( 0,~{pi} over {3} RIGHT ]", "에서 감소, 구간 ", "$LEFT [ {pi} over {3} ,~pi RIGHT )", "에서 증가\n(2) 구간 ", "$LEFT ( 0,~{3} over {4} pi RIGHT ]", "에서 증가, 구간 ", "$LEFT [ {3} over {4} pi ,~pi RIGHT )", "에서 감소"]),
    ('eq', 18, "f prime (x) = 1- cos `x", "f prime (x) = 1-2 cos `x"),
    ('cellset', 18, 1, {(0, 3): "${3} over {4} pi", (1, 2): "$+", (1, 4): "$-", (2, 2): "$NEARROW", (2, 3): "극대", (2, 4): "$SEARROW"}),
    ('pans', 20, [" 정답 (1) 극댓값 : ", "$1", "   (2) 극솟값 : ", "$2-2 ln `2"]),
    ('pset', 20, 3, ["(2) ", "$f (x) = x- 2 ln `x", "에서 ", "$x > 0", "이고\n    ", "$f prime (x) = 1- {2} over {x}", "\n", "$f prime (x) = 0", "에서 ", "$x = 2", "\n따라서 함수 ", "$f (x)", "는 ", "$x = 2", "에서 극솟값 ", "$2-2 ln `2", "를 갖는다."]),
    ('eq', 21, "f(x)=x-2 sin `x~(0 < x < 2pi)", "f(x)=x-2 sin `x~(0 < x < 2 pi )"),
    ('pans', 21, [" 정답 (1) 극솟값 : ", "$- {1} over {4}", "   (2) 극댓값 : ", "${5} over {3} pi + sqrt {3}", ", 극솟값 : ", "${pi} over {3} - sqrt {3}", "   (3) 극솟값 : ", "$- {1} over {e}"]),
    ('pall', 21, [
        ["(1) ", "$f (x) = {1-x} over {x ^{2}}", "에서 ", "$x != 0", "이고\n", "$f'(x) = {-x ^{2} -(1-x) cdot 2x} over {x ^{4}} = {x-2} over {x ^{3}}", "\n",
         "$f''(x) = {x ^{3} -(x-2) cdot 3x ^{2}} over {x ^{6}} = {-2(x-3)} over {x ^{4}}", "\n", "$f'(x) = 0", "에서 ", "$x=2", "\n이때 ", "$f''(2) = {1} over {8} > 0", "이므로 함수 ", "$f (x)", "는 ", "$x = 2", "에서 극소이고 극솟값은 ", "$f(2) = it - {1} over {4}", "이다."],
        ["(2) ", "$f (x) = x-2 sin `x", "에서\n", "$f'(x) = 1-2 cos `x", "\n", "$f''(x) = 2 sin `x", "\n", "$f'(x) = 0", "에서 ", "$cos `x = {1} over {2}", "이고 ", "$0<x<2 pi", "이므로 ", "$x = {pi} over {3}", " 또는 ", "$x = {5} over {3} pi",
         "\n이때 ", "$f'' LEFT ( {pi} over {3} RIGHT ) = sqrt {3} > 0", ", ", "$f'' LEFT ( {5} over {3} pi RIGHT ) = it - sqrt {3} < 0", "이므로 함수 ", "$f (x)", "는 ", "$x = {pi} over {3}", "에서 극소이고 극솟값은 ", "$f LEFT ( {pi} over {3} RIGHT ) = {pi} over {3} - sqrt {3}", ", ",
         "$x = {5} over {3} pi", "에서 극대이고 극댓값은 ", "$f LEFT ( {5} over {3} pi RIGHT ) = {5} over {3} pi + sqrt {3}", "이다."],
        ["(3) ", "$f (x) = xe ^{x}", "에서\n", "$f'(x) = e ^{x} +xe ^{x} = (x+1)e ^{x}", "\n", "$f''(x) = e ^{x} +(x+1)e ^{x} = (x+2)e ^{x}", "\n", "$f'(x) = 0", "에서 ", "$x = it -1", "\n이때 ", "$f''(-1) = {1} over {e} > 0", "이므로 함수 ", "$f (x)", "는 ", "$x = it -1", "에서 극소이고 극솟값은 ", "$f(-1) = it - {1} over {e}", "이다."],
    ]),
    ('eq', 21, "f(x)=xe^x", "f(x)=xe ^{x}"),
    ('eq', 22, "f(x)= sqrt { 3}sin `x+cos `x~(0 < x < 2pi)", "f(x)= sqrt {3} sin `x+ cos `x~(0 < x < 2 pi )"),
    ('pans', 22, [" 정답 (1) 극댓값 : ", "${1} over {e ^{3}}", "   (2) 극솟값 : ", "$ln `3", "   (3) 극댓값 : ", "$2", ", 극솟값 : ", "$-2"]),
    ('pset', 22, 1, ["(1) ", "$f (x) = (x-2)e ^{-x}", "에서\n", "$f'(x) = e ^{-x} -(x-2)e ^{-x} = (3-x)e ^{-x}", "\n", "$f''(x) = it -e ^{-x} -(3-x)e ^{-x} = (x-4)e ^{-x}", "\n", "$f'(x) = 0", "에서 ", "$x = 3", "\n이때 ", "$f''(3) = it - {1} over {e ^{3}} < 0",
                      "이므로 함수 ", "$f (x)", "는 ", "$x = 3", "에서 극대이고 극댓값은 ", "$f(3) = {1} over {e ^{3}}", "이다."]),
    ('padd', 22, None, [["(3) ", "$f (x) = sqrt {3} sin `x+ cos `x", "에서\n", "$f'(x) = sqrt {3} cos `x- sin `x", "\n", "$f''(x) = it - sqrt {3} sin `x- cos `x", "\n", "$f'(x) = 0", "에서 ", "$sin `x= sqrt {3} cos `x", ", 즉 ", "$tan `x = sqrt {3}", "이고 ", "$0<x<2 pi", "이므로 ", "$x = {pi} over {3}", " 또는 ", "$x = {4} over {3} pi",
                        "\n이때 ", "$f'' LEFT ( {pi} over {3} RIGHT ) = it -2 < 0", ", ", "$f'' LEFT ( {4} over {3} pi RIGHT ) = 2 > 0", "이므로 함수 ", "$f (x)", "는 ", "$x = {pi} over {3}", "에서 극대이고 극댓값은 ", "$f LEFT ( {pi} over {3} RIGHT ) = 2", ", ", "$x = {4} over {3} pi", "에서 극소이고 극솟값은 ", "$f LEFT ( {4} over {3} pi RIGHT ) = it -2", "이다."]]),
    ('pans', 23, [" 정답 (1) 구간 ", "$(-inf ,~2)", "에서 위로 볼록, 구간 ", "$(2,~inf )", "에서 아래로 볼록\n(2) 구간 ", "$(-inf ,~-1),~(0,~inf )", "에서 아래로 볼록, 구간 ", "$(-1,~0)", "에서 위로 볼록"]),
    ('pans', 24, [" 정답 (1) 구간 ", "$(-inf ,~ln `2)", "에서 아래로 볼록, 구간 ", "$( ln `2,~inf )", "에서 위로 볼록\n(2) 구간 ", "$(0,~inf )", "에서 아래로 볼록"]),
    ('pset', 29, 3, ["$therefore ~ a= 2 ln 2"]), ('pset', 29, 9, ["    ", "$b= it-3+1+2 ln 2 = it-2 + 2 ln 2"]), ('pset', 29, 10, ["    ", "$therefore ~ a-b= 2 ln 2 -(-2+ 2 ln 2) =2"]),
    ('eq', 33, "y", "x"),
    ('t', 44, "갑소", "감소"), ('t', 45, "애서", "에서"),
    ('pans', 51, [" 정답 ", "$-15"]),
    ('cellset', 65, 0, {(2, 2): "UP∪", (2, 4): "UP∩"}),
    ('tre', 0, r"합니다", "한다"), ('tre', 0, r"됩니다", "된다"), ('tre', 0, r"같습니다", "같다"),
    ('xre', 0, r"(</hp:equation><hp:t>)또는", r"\1 또는"),
],
    7: [      # 2026-12-31, 사용자가 다시 올린 7단원. 1~4번 미주에는 네 풀이, 5~8번 미주에는 두 풀이가 통째로 들어 있어 물음에 맞는 것만 남김
    ('gcopy', 1, 1, list(range(1, 9))), ('gcopy', 2, 2, list(range(9, 14))), ('gcopy', 3, 3, list(range(18, 22))), ('gcopy', 4, 1, [1, 2, 4, 5, 7, 8]),
    ('gcopy', 5, 1, list(range(1, 9))), ('gcopy', 6, 5, list(range(1, 6))), ('gcopy', 7, 1, [1, 2, 4, 5, 6, 7, 8]), ('gcopy', 8, 5, list(range(9, 14))),
] + [('ppr', n, 1, 36 if n in (1, 4, 5, 7) else 41) for n in range(1, 9)] + [('pinline', n) for n in (2, 3, 6, 8)] + [
    ('xre', n, r"따</hp:t>(?:</hp:run><hp:run [^>]*>)?(?:<hp:t/>)?<hp:t>라서", "따라서") for n in (2, 6, 8)] + [
    ('tre', n, "오른쪽 그림", "다음 그림") for n in (2, 3, 6, 8)] + [
    ('xre', n, r"(<hp:t>)\(\d\) ?(</hp:t></hp:run><hp:run [^>]*><hp:t>)?(?=\(ⅰ\))", r"\1\2") for n in (2, 3, 6, 8)] + [
    ('xre', 5, r'<hp:run charPrIDRef="16"><hp:t>\(</hp:t></hp:run><hp:run charPrIDRef="61"><hp:t>1\) </hp:t></hp:run>', ""),
    # 1번 f(x)=3/(x²+3)
    ('pans', 1, [" 정답 극댓값 : ", "$1", ", 변곡점 : ", "$LEFT ( -1,~{3} over {4} RIGHT ) ,~LEFT ( 1,~{3} over {4} RIGHT )", ", 점근선 : ", "$x", "축"]),
    ('pset', 1, 1, ["(ⅰ) ", "$x ^{2} +3 ne 0", "이므로 주어진 함수의 정의역은 실수 전체의 집합이다."]),
    ('pset', 1, 2, ["(ⅱ) ", "$x=0", "일 때, ", "$f(0)=1", "이므로 그래프와 ", "$y", "축의 교점의 좌표는 ", "$(0,~1)", "이다."]),
    ('pset', 1, 3, ["(ⅲ) ", "$f(-x)= {3} over {x ^{2} +3} =f(x)", "이므로 그래프는 ", "$y", "축에 대하여 대칭이다."]),
    ('pset', 1, 4, ["(ⅳ) ", "$f'(x)= it - {6x} over {(x ^{2} +3) ^{2}}", "\n", "$f''(x)= {-6(x ^{2} +3) ^{2} +6x TIMES 2(x ^{2} +3) TIMES 2x} over {(x ^{2} +3) ^{4}} = {18(x+1)(x-1)} over {(x ^{2} +3) ^{3}}", "\n",
                    "$f'(x)=0", "에서 ", "$x=0", "\n", "$f''(x)=0", "에서 ", "$x= it -1", " 또는 ", "$x=1", "\n함수 ", "$f(x)", "의 증가와 감소, 오목과 볼록을 표로 나타내면 다음과 같다."]),
    ('tblcol', 1, 0, [(0, {}, 3600), (5, {}, 2400), (6, {0: "-1", 3: "{3} over {4}"}, 3000), (7, {}, 2400), (8, {0: "0", 3: "1"}, 3000), (9, {}, 2400), (10, {0: "1", 3: "{3} over {4}"}, 3000), (11, {}, 2400)]),
    ('pset', 1, 6, ["(ⅴ) ", "$lim _{x-> it -inf} {{3} over {x ^{2} +3}} =0,~ lim _{x-> inf} {{3} over {x ^{2} +3}} =0", "이므로 점근선은 ", "$x", "축이다."]),
    ('pset', 1, 7, ["따라서 함수 ", "$f(x)= {3} over {x ^{2} +3}", "의 그래프는 다음 그림과 같다."]),
    ('newpic', 1, 8, 'image3', 'image201', '그림/mi2u7_s01.png', 16000),
    ('pans', 2, [" 정답 극댓값 : ", "$-1", ", 극솟값 : ", "$7", ", 점근선 : ", "$x=1,~y=x+2"]),
    ('eq', 2, "x=1.~y=x+2", "x=1,~y=x+2"),
    ('pans', 3, [" 정답 극솟값 : ", "${3} over {4}"]),
    ('eqre', 3, r"2sqrt", "2 sqrt"),
    # 4번 f(x)=x+2sin x
    ('eqre', 4, r"0 le x le 2pi", "0 le x le 2 pi"),
    ('pans', 4, [" 정답 극댓값 : ", "${2} over {3} pi + sqrt {3}", ", 극솟값 : ", "${4} over {3} pi - sqrt {3}", ", 변곡점 : ", "$( pi ,~pi )"]),
    ('pset', 4, 1, ["(ⅰ) 정의역은 ", "$0 le x le 2 pi", "이다."]),
    ('pset', 4, 2, ["(ⅱ) ", "$f(0)=0,~f(2 pi )=2 pi", "이므로 그래프의 양 끝 점의 좌표는 ", "$(0,~0),~(2 pi ,~2 pi )", "이다."]),
    ('pset', 4, 3, ["(ⅲ) ", "$f'(x)=1+2 cos `x", "\n", "$f''(x)= it -2 sin `x", "\n", "$0<x<2 pi", "일 때 ", "$f'(x)=0", "에서 ", "$cos `x= it - {1} over {2}", "이므로 ", "$x= {2} over {3} pi", " 또는 ", "$x= {4} over {3} pi", "\n", "$f''(x)=0", "에서 ", "$sin `x=0", "이므로 ", "$x= pi",
                    "\n함수 ", "$f(x)", "의 증가와 감소, 오목과 볼록을 표로 나타내면 다음과 같다."]),
    ('tblcol', 4, 0, [(0, {}, 3600), (6, {0: "0", 1: None, 2: None, 3: "0", 'edge': 1}, 1900), (7, {}, 2200), (8, {0: "{2} over {3} pi", 3: "{2} over {3} pi + sqrt {3}"}, 4600), (9, {}, 2200), (10, {0: "pi", 3: "pi"}, 2800), (11, {}, 2200),
                      (4, {0: "{4} over {3} pi", 3: "{4} over {3} pi - sqrt {3}"}, 4600), (5, {}, 2200), (6, {0: "2 pi", 1: None, 2: None, 3: "2 pi", 'edge': 1}, 1900)]),
    ('pset', 4, 5, ["따라서 함수 ", "$f(x)=x+2 sin `x~(0 le x le 2 pi )", "의 그래프는 다음 그림과 같다."]),
    ('newpic', 4, 6, 'image3', 'image202', '그림/mi2u7_s04.png', 14500),
    ('pans', 5, [" 정답 극댓값 : ", "$1", ", 극솟값 : ", "$-1", ", 변곡점 : ", "$LEFT ( - sqrt {3} ,~- {sqrt {3}} over {2} RIGHT ) ,~(0,~0),~LEFT ( sqrt {3} ,~{sqrt {3}} over {2} RIGHT )", ", 점근선 : ", "$x", "축"]),
    ('pans', 6, [" 정답 극댓값 : ", "${1} over {e}", ", 변곡점 : ", "$LEFT ( 2,~{2} over {e ^{2}} RIGHT )", ", 점근선 : ", "$x", "축"]),
    ('eqre', 6, r"e\^-x", "e ^{-x}"), ('xre', 6, r"같다\.<hp:lineBreak/></hp:t>", "같다.</hp:t>"),
    # 7번 f(x)=(x²-3x+2)eˣ
    ('eq', 7, "f(x)=(x^2 -3x+2) e^x", "f(x)=(x ^{2} -3x+2)e ^{x}"),
    ('pans', 7, [" 정답 극댓값 : ", "$(2+ sqrt {5} )e ^{{1- sqrt {5}} over {2}}", ", 극솟값 : ", "$(2- sqrt {5} )e ^{{1+ sqrt {5}} over {2}}", ",\n변곡점 : ", "$LEFT ( -2,~{12} over {e ^{2}} RIGHT ) ,~(1,~0)", ", 점근선 : ", "$x", "축"]),
    ('pset', 7, 1, ["(ⅰ) 정의역은 실수 전체의 집합이다."]),
    ('pset', 7, 2, ["(ⅱ) ", "$f(0)=2", "이고, ", "$(x-1)(x-2)e ^{x} =0", "에서 ", "$x=1", " 또는 ", "$x=2", "이므로 그래프와 ", "$y", "축의 교점의 좌표는 ", "$(0,~2)", ", ", "$x", "축의 교점의 좌표는 ", "$(1,~0),~(2,~0)", "이다."]),
    ('pset', 7, 3, ["(ⅲ) ", "$f'(x)=(2x-3)e ^{x} +(x ^{2} -3x+2)e ^{x} =(x ^{2} -x-1)e ^{x}", "\n", "$f''(x)=(2x-1)e ^{x} +(x ^{2} -x-1)e ^{x} =(x+2)(x-1)e ^{x}", "\n", "$f'(x)=0", "에서 ", "$x ^{2} -x-1=0", "이므로 ", "$x= {1- sqrt {5}} over {2}", " 또는 ", "$x= {1+ sqrt {5}} over {2}",
                    "\n", "$f''(x)=0", "에서 ", "$x= it -2", " 또는 ", "$x=1", "\n", "$alpha = {1- sqrt {5}} over {2} ,~beta = {1+ sqrt {5}} over {2}", "라 하고 함수 ", "$f(x)", "의 증가와 감소, 오목과 볼록을 표로 나타내면 다음과 같다."]),
    ('tblcol', 7, 0, [(0, {}, 3600), (5, {}, 2300), (6, {0: "-2", 3: "{12} over {e ^{2}}"}, 3000), (7, {}, 2300), (8, {0: "alpha", 3: "f( alpha )"}, 3000), (9, {}, 2300), (10, {0: "1", 3: "0"}, 3000), (3, {}, 2300), (4, {0: "beta", 3: "f( beta )"}, 3000), (5, {}, 2300)]),
    ('pset', 7, 5, ["이때 ", "$f( alpha )=(2+ sqrt {5} )e ^{{1- sqrt {5}} over {2}}", ", ", "$f( beta )=(2- sqrt {5} )e ^{{1+ sqrt {5}} over {2}}", "이다.\n(ⅳ) ", "$lim _{x-> it -inf} {f(x)} =0,~ lim _{x-> inf} {f(x)} = inf", "이므로 점근선은 ", "$x", "축이다."]),
    ('pset', 7, 6, ["따라서 함수 ", "$f(x)=(x ^{2} -3x+2)e ^{x}", "의 그래프는 다음 그림과 같다."]),
    ('newpic', 7, 7, 'image3', 'image203', '그림/mi2u7_s07.png', 16000),
    ('pans', 8, [" 정답 극댓값 : ", "${1} over {e}", ", 변곡점 : ", "$LEFT ( e sqrt {e} ,~{3} over {2e sqrt {e}} RIGHT )", ", 점근선 : ", "$x", "축, ", "$y", "축"]),
    ('eqre', 8, r"\blnx", "ln `x"), ('t', 8, "일 대", "일 때"), ('eqre', 8, r"2ln", "2 ln"),
    ('xre', 8, r"<hp:t>축이다\.(?=<hp:lineBreak/>)", "<hp:t>축, </hp:t>{EQ:y}<hp:t>축이다."),
    ('eqre', 9, r"x sqrt \{x\}\+6", "x sqrt {x+6}"), ('eqre', 9, r"sqrt \{x\}\+6", "sqrt {x+6}"), ('eq', 9, "y=x sqrt {x+6}", "f(x)=x sqrt {x+6}"),
    ('eq', 9, "1,", "1"), ('eq', 9, "4 sqrt {2} ,", "4 sqrt {2}"), ('xre', 9, r"(<hp:script>(?:1|4 sqrt \{2\})</hp:script>(?:(?!<hp:equation).)*?</hp:equation>)<hp:t> (</hp:t>)", r"\1<hp:t>, \2"),
    ('pans', 10, [" 정답 (1) 최댓값 : ", "$9e ^{3}", ", 최솟값 : ", "$0", "   (2) 최댓값 : ", "${1} over {e ^{2}} +2", ", 최솟값 : ", "$1", "   (3) 최댓값 : ", "${pi} over {6} + sqrt {3}", ", 최솟값 : ", "${5} over {6} pi - sqrt {3}"]),
    ('pich', 11, 'image11', 9000),
    ('eq', 11, "lim _{x rarrow - inf} f(x)= inf ,", "lim _{x rarrow it -inf} f(x)= inf"), ('t', 11, "실수 전체의 구간", "실수 전체의 집합"),
    ('pset', 12, 3, ["$f'(x)=0", "에서 ", "$x=1"]), ('cellset', 12, 1, {(0, 2): "$0"}),
    ('pans', 13, [" 정답 (1) ", "$f(x)=x- cos `x+1", "은 ", "$x>0", "에서 증가하고 ", "$f(0)=0", "이다.\n(2) ", "$f(x)=e ^{x} -x-1", "의 최솟값은 ", "$0", "이다."]),
    ('eqre', 13, r"GE(?=\d)", "GE "), ('eq', 13, "f(x)>0,", "f(x)>0"), ('eq', 13, "f(x) GE 0,", "f(x) GE 0"), ('tre', 13, r"^ 즉 ", ", 즉 "),
    ('eqre', 16, r"4t \^\{2\} -8", "4t ^{3} -8"), ('tre', 16, r"(속도|가속도): ", r"\1 : "),
    ('eqre', 17, r"it-sin `x", "it-sin `t"),
    ('pset', 18, 1, ["${dx} over {dt} = 1+e ^{t} ,~{dy} over {dt} = 1- e ^{t}", "이므로 점 ", "$rm P", "의 시각 ", "$t", "에서의 속도는 ", "$(1+e ^{t} ,~1-e ^{t} )"]),
    ('pset', 18, 2, ["따라서 ", "$t=2", "에서의 점 ", "$rm P", "의 속도는 ", "$(1+e ^{2} ,~1-e ^{2} )", "이므로 속력은"]),
    ('eq', 18, "(e ^{2} , -e ^{2} )", "(e ^{2} ,~-e ^{2} )"),
    ('cellset', 19, 0, {(3, 1): "DN∩", (3, 3): "DN∪", (3, 5): "UP∪"}), ('cellset', 20, 0, {(3, 2): "UP∩", (3, 4): "UP∪"}), ('cellset', 21, 0, {(3, 1): "UP∩", (3, 3): "DN∩", (3, 5): "DN∪", (3, 7): "UP∪"}),
    ('tre', 0, r"([ㄱㄴㄷ])\.(?! )", r"\1. "),
    ('eq', 20, "f prime LEFT ( x RIGHT ) =1- cos `x, f prime prime LEFT ( x RIGHT ) = sin `x", "f prime LEFT ( x RIGHT ) =1- cos `x,~f prime prime LEFT ( x RIGHT ) = sin `x"), ('eq', 21, "x=2, y=x+2", "x=2,~y=x+2"),
    ('cellset', 22, 0, {(0, 4): "$4"}), ('eqre', 22, r"=0, lim", "=0,~ lim"), ('eqre', 30, r"=0, lim", "=0,~ lim"),
    ('mark', 24), ('mark', 26), ('mark', 34), ('tre', 24, r"[  ]{5,}$", ""), ('tre', 26, r"[  ]{5,}$", ""), ('tre', 34, r"[  ]{5,}$", ""),
    ('eq', 25, "+6 sin ^{2}", "-6 sin ^{2}"),
    ('pset', 25, 9, ["따라서 함수 ", "$g LEFT ( t RIGHT )", "는 ", "$t=1", "일 때 최댓값 ", "$2", ", ", "$t=0", "일 때 최솟값 ", "$-5", "를 가지므로 구하는 합은 ", "$2+ LEFT ( -5 RIGHT ) = it -3"]),
    ('pset', 29, 5, ["직사각형의 넓이를 ", "$S LEFT ( t RIGHT )", "라 하면 ", "$S LEFT ( t RIGHT ) =2te ^{-2t}"]),
    ('t', 30, "짂선", "직선"),
    ('pset', 31, 10, ["만나려면 ", "$0<k leq 10", "이므로 정수 ", "$k", "는"]),
    ('picins', 34, 7, 'image25', 'image204', '그림/mi2u7_s34.png', 15000),
    ('pset', 43, 8, ["$x>0", "에서 ", "$h(x)", "는 증가하고 ", "$h(0)=2-k", "이므로 ", "$h(x)>0", "이려면 ", "$2-k ge 0", ", 즉 ", "$k le 2", "이어야 한다. 따라서 ", "$k", "의 최댓값은 ", "$2", "이다."]),
    ('eqre', 46, r'"2"', "2"), ('pset', 46, 5, ["    ", "$= it -80 cos `(2 pi t)"]), ('eq', 46, "v(t),", "v(t)"), ('t', 46, "가속도를 ", ", 가속도를 "),
    ('cellset', 52, 0, {(1, 3): "$0", (1, 4): "$+"}),
    ('eqre', 53, r"\bita\b", "a"), ('tre', 53, r"^축 $", "축, "), ('t', 53, "증감와 감소", "증가와 감소"),
    ('cellset', 53, 0, {(0, 0): "$a", (1, 0): "$S' (a)", (2, 0): "$S(a)"}),
    ('pset', 54, 12, ["$0<k< {1} over {2e}"]),
    ('pset', 55, 6, ["즉, ", "$x>0", "에서 ", "$f prime (x)>f prime (0)=0", "이므로 함수 ", "$f(x)", "도 증가한다.\n", "$therefore ~f(x)>f(0)=1-k"]),
    ('t', 60, "대ㅏ형", "대하여"), ('pset', 60, 12, ["$-a-5 le it -6", "이고 ", "$a-5 ge 6", "에서 ", "$a ge 1", "이고 ", "$a ge 11"]),
    ('t', 61, "ㅇ에서", "에서"),
] + [('tre', 0, a, b) for a, b in ((r"포함해야 합니다", "포함해야 한다"), (r"증가합니다", "증가한다"), (r"않습니다", "않는다"), (r"같습니다", "같다"), (r"가집니다", "가진다"), (r"봅시다", "보자"), (r"대칭입니다", "대칭이다"), (r"입니다", "이다"))] + [
    ('eqre', 0, r"TIMES(?=[\dx])", "TIMES "), ('eqre', 0, r"rarrow - ?(inf|INF)\b", r"rarrow it -\1"),
    ('xre', 0, r"(점|함수|최솟값|실수|각각|시각|이때)</hp:t>(<hp:equation)", r"\1 </hp:t>\2"),
],
    9: [      # 2026-12-31, 사용자가 다시 올린 9단원(68문항)
    # 붙은 글자·글꼴 명령·모양용 글자
    ('eqre', 0, r"(?<![A-Za-z])(sin|cos|tan)(2?)theta", lambda m: m[1] + " `" + (m[2] + " " if m[2] else "") + "theta"),
    ('eqre', 0, r"(?<![A-Za-z])(sin|cos)x(dx)?(?![a-z])", lambda m: m[1] + " `x" + (" `dx" if m[2] else "")), ('eqre', 11, r"\blnx\b", "ln `x"),
    ('eqre', 0, r"\{rm (ln|sin|cos)\} ?`", r"\1 `"), ('eqre', 0, r"\{rm 1\}", "{1}"), ('eqre', 0, r"\{4 rm\}", "{4}"),
    ('eqre', 25, r"_ ?\{it\}", ""),
    # 6번: 물음이 두 개로 줄어 정답·풀이도 둘로
    ('pkeep', 6, list(range(5, 14))), ('pans', 6, [" 정답 (1) ", "$2 sqrt {3} - {2} over {3}", "  (2) ", "$1248"]),
    ('pset', 6, 1, ["(1) ", "$5-x=t", "로 놓으면 ", "${dt} over {dx} = it -1"]), ('pset', 6, 6, ["(2) ", "$x ^{2} +1=t", "로 놓으면 ", "${dt} over {dx} =2x"]),
    ('eq', 8, "int _{6} ^{4} {{1} over {t} dx}", "int _{6} ^{4} {{1} over {t} dt}"), ('pset', 8, 8, ["다른 풀이"]), ('pset', 8, 9, ["$(x ^{2} +x+4)'=2x+1", "이므로"]),
    # 11번 (1): 풀이가 다른 문제((x-1)e^{-x})의 것
    ('pans', 11, [" 정답 (1) ", "${1} over {4} (e ^{2} -1)", "  (2) ", "$pi -2", "  (3) ", "$1- {2} over {e}"]),
    ('pset', 11, 1, ["(1) ", "$f(x)=x ^{2} ,~g'(x)=e ^{2x}", "으로 놓으면\n", "$f'(x)=2x,~g(x)= {1} over {2} e ^{2x}", "이므로\n", "$int _{0} ^{1} {x ^{2} e ^{2x}} dx", "\n",
                     "$= LEFT [ {1} over {2} x ^{2} e ^{2x} RIGHT ] _{0} ^{1} - int _{0} ^{1} {xe ^{2x}} dx", "\n", "$= {1} over {2} e ^{2} - int _{0} ^{1} {xe ^{2x}} dx", " …… ㉠\n",
                     "$int _{0} ^{1} {xe ^{2x}} dx", "에서\n", "$u(x)=x,~v'(x)=e ^{2x}", "으로 놓으면\n", "$u'(x)=1,~v(x)= {1} over {2} e ^{2x}", "이므로\n", "$int _{0} ^{1} {xe ^{2x}} dx", "\n",
                     "$= LEFT [ {1} over {2} xe ^{2x} RIGHT ] _{0} ^{1} - {1} over {2} int _{0} ^{1} {e ^{2x}} dx", "\n", "$= {1} over {2} e ^{2} - {1} over {2} LEFT [ {1} over {2} e ^{2x} RIGHT ] _{0} ^{1}", "\n",
                     "$= {1} over {2} e ^{2} - {1} over {4} (e ^{2} -1)= {1} over {4} (e ^{2} +1)", "\n이것을 ㉠에 대입하면\n",
                     "$int _{0} ^{1} {x ^{2} e ^{2x}} dx", "\n", "$= {1} over {2} e ^{2} - {1} over {4} (e ^{2} +1)= {1} over {4} (e ^{2} -1)"]),
    ('t', 14, "에 대해 미분하면", "에 대하여 미분하면"),
    ('pans', 15, [" 정답 ", "$2"]), ('eq', 15, "0=e-e+k THEREFORE ~~k=0", "0=e-e+k~~ THEREFORE ~~k=0"), ('eq', 50, "0=3+a THEREFORE ~~a= it-3", "0=3+a~~ THEREFORE ~~a= it -3"),
    ('pset', 16, 1, ["(1) ", "$F'(t)= cos `t", "라 하면"]), ('pset', 17, 1, ["(1) ", "$F'(t)=e ^{t}", "이라 하면"]), ('pset', 17, 5, ["(2) ", "$F'(t)=t ^{2} sin `t", "라 하면"]),
    ('pans', 18, [" 정답 ", "$e ^{3} -2e ^{2} +2"]), ('eq', 18, "{3x ^{2} -4x + 1} over {x}", "{3x ^{3} -4x ^{2} +1} over {x}"),
    ('xre', 19, r"(?:<hp:tab [^>]*/>)+…[①②③]", ""), ('xre', 19, r"<hp:lineBreak/></hp:t></hp:run>", "</hp:t></hp:run>"), ('pset', 19, 4, ["                 ", "$= LEFT [ {2} over {3} x ^{{3} over {2}} -2x+2x ^{{1} over {2}} RIGHT ] _{2} ^{4}"]),
    ('eq', 20, "THEREFORE k= {4} over {3}", "THEREFORE ~~k= {4} over {3}"), ('eq', 21, "{e ^{2x-1}} over", "{e ^{2x} -1} over"), ('xre', 24, r"(?:<hp:tab [^>]*/>)+…[①②③]", ""), ('xre', 24, r"<hp:lineBreak/></hp:t></hp:run>", "</hp:t></hp:run>"),
    ('pset', 28, 1, ["$x", "는 기함수, ", "$cos `2x", "는 우함수이므로 ", "$x `cos `2x", "는 기함수이다.\n또 ", "$sin `x", "는 기함수이므로\n", "$int _{- {pi} over {2}} ^{{pi} over {2}} {( x `cos `2x+ sin `x) dx} =0"]),
    ('pset', 29, 1, ["$f(x)= sin `{x} over {2}", "로 놓으면 ", "$f(x)", "는 주기가 ", "$4 pi", "인 주기함수이므로"]),
    ('pset', 29, 2, ["$int _{a} ^{a+4 pi} {sin `{x} over {2} dx} = int _{0} ^{4 pi} {sin `{x} over {2} dx} = LEFT [ -2 cos `{x} over {2} RIGHT ] _{0} ^{4 pi} = it -2-(-2)=0"]),
    ('eq', 30, "= {1} over {4} - left (", "= it - {1} over {4} - left ("),
    # 31번: 물음은 1부터 2까지
    ('pans', 31, [" 정답 ", "$5"]), ('pset', 31, 2, ["또한 ", "$x=1", "일 때 ", "$t=1", ", ", "$x=2", "일 때 ", "$t=5", "이므로"]),
    ('pset', 31, 3, ["$int _{1} ^{2} {{2x+1} over {x ^{2} +x-1} dx} = int _{1} ^{5} {{1} over {t} dt} = LEFT [ ln `LEFT | t RIGHT | RIGHT ] _{1} ^{5} = ln `5"]),
    ('padd', 31, None, [["$THEREFORE ~~k=5"]]),
    ('eq', 32, "{sqrt {t}} {1} over {2} dt= int _{1} ^{2k-1} {t ^{{1} over {2}} dt}", "{sqrt {t} cdot {1} over {2} dt} = int _{1} ^{2k-1} {{1} over {2} t ^{{1} over {2}} dt}"),
    ('pset', 34, 8, ["다른 풀이"]), ('pset', 34, 9, ["$(e ^{x} +1)'=e ^{x}", "이므로"]),
    # 35번: 물음의 지수 속 n은 x의 잘못
    ('eq', 35, "{e ^{1- sqrt {n}}} over {sqrt {x}}", "{e ^{1- sqrt {x}}} over {sqrt {x}}"), ('mark', 35), ('xre', 35, r"<hp:t>[  ]{5,}</hp:t><hp:t></hp:t>(?=</hp:run><hp:linesegarray)", ""),
    ('pset', 35, 3, ["또한 ", "$x=1", "일 때 ", "$t=0", ", ", "$x=n", "일 때 ", "$t=1- sqrt {n}", "이므로"]),
    ('pset', 36, 2, ["또한 ", "$x=0", "일 때 ", "$t=1", ", ", "$x= {pi} over {3}", "일 때 ", "$t= {1} over {2}", "이므로"]), ('eqre', 36, r"\{\} ?\^\{\{pi\} over \{3\}\}", "{pi} over {3}"),
    ('pset', 37, 5, ["또한 ", "$x=0", "일 때 ", "$t=2", ", ", "$x= {pi} over {2}", "일 때 ", "$t=1", "이므로"]),
    ('pset', 38, 2, ["또한 ", "$x=0", "일 때 ", "$theta =0", ", ", "$x=1", "일 때 ", "$theta = {pi} over {6}", "이므로"]), ('mark', 38), ('xre', 38, r"<hp:t>[  ]{5,}</hp:t><hp:t></hp:t>(?=</hp:run><hp:linesegarray)", ""), ('eq', 38, "theta -1)d theta", "theta +1)d theta"),
    ('pset', 39, 2, ["또한 ", "$x=0", "일 때 ", "$theta =0", ", ", "$x= {sqrt {3}} over {2}", "일 때 ", "$theta = {pi} over {3}", "이므로"]),
    ('pset', 40, 2, ["또한 ", "$x= it -3", "일 때 ", "$theta = it - {pi} over {3}", ", ", "$x=3", "일 때 ", "$theta = {pi} over {3}", "이므로"]),
    ('eq', 40, "{3+x ^{2} dx} dx", "{3+x ^{2}} dx"), ('eq', 40, "pi right )= {2 sqrt {3}} over {9}", "pi right )= {2 sqrt {3}} over {9} pi"),
    ('eq', 41, "RIGHT ) RIGHT ] ^{pi}} _{0}", "RIGHT ) RIGHT ] _{0} ^{pi}}"),
    # 42번: 물음은 e^x sin x인데 풀이는 e^x cos x의 것
    ('pans', 42, [" 정답 ", "$1"]), ('pset', 42, 1, ["$f(x)= sin `x,~g'(x)=e ^{x}", "으로 놓으면"]), ('pset', 42, 2, ["$f'(x)= cos `x,~g(x)=e ^{x}"]),
    ('pset', 42, 3, ["$THEREFORE ~~ int _{0} ^{{pi} over {2}} {e ^{x} sin `x `dx} = LEFT [ e ^{x} sin `x RIGHT ] _{0} ^{{pi} over {2}} - int _{0} ^{{pi} over {2}} {e ^{x} cos `x `dx}"]),
    ('pset', 42, 4, ["                  ", "$=e ^{{pi} over {2}} - int _{0} ^{{pi} over {2}} {e ^{x} cos `x `dx}", "        ", "$CDOTS", "㉠"]),
    ('pset', 42, 5, ["$int _{0} ^{{pi} over {2}} {e ^{x} cos `x `dx}", "에서 ", "$u(x)= cos `x,~v'(x)=e ^{x}", "으로 놓으면"]), ('pset', 42, 6, ["$u'(x)= it - sin `x,~v(x)=e ^{x}"]),
    ('pset', 42, 7, ["$THEREFORE ~~ int _{0} ^{{pi} over {2}} {e ^{x} cos `x `dx} = LEFT [ e ^{x} cos `x RIGHT ] _{0} ^{{pi} over {2}} - int _{0} ^{{pi} over {2}} {( -e ^{x} sin `x) dx}"]),
    ('pset', 42, 8, ["                  ", "$= it -1+ int _{0} ^{{pi} over {2}} {e ^{x} sin `x `dx}", "        ", "$CDOTS", "㉡"]),
    ('pset', 42, 10, ["$int _{0} ^{{pi} over {2}} {e ^{x} sin `x `dx} =e ^{{pi} over {2}} - LEFT ( -1+ int _{0} ^{{pi} over {2}} {e ^{x} sin `x `dx} RIGHT )"]),
    ('pset', 42, 11, ["$2 int _{0} ^{{pi} over {2}} {e ^{x} sin `x `dx} =e ^{{pi} over {2}} +1"]),
    ('pset', 42, 12, ["$THEREFORE ~~ int _{0} ^{{pi} over {2}} {e ^{x} sin `x `dx} = {1} over {2} e ^{{pi} over {2}} + {1} over {2}"]),
    ('pset', 42, 13, ["따라서 ", "$a= {1} over {2} ,~b= {1} over {2}", "이므로 ", "$a+b=1"]),
    ('eq', 46, "THEREFORE ~~k= {1} over {e-2}", "THEREFORE ~~k= it - {1} over {e-2}"),
    ('mark', 47), ('xre', 47, r"<hp:t>[  ]{5,}</hp:t><hp:t></hp:t>(?=</hp:run><hp:linesegarray)", ""), ('t', 47, "를 만족시킬 때, 함수 ", "를 만족시킬 때, "), ('t', 47, "를 구하시오.", "의 값을 구하시오."), ('t', 48, "를 만족시킬 때, 함수 ", "를 만족시킬 때, "),
    ('pset', 48, 11, ["이므로 ", "${1} over {2} +2k=k~~ THEREFORE ~~k= it - {1} over {2}"]),
    ('pset', 49, 2, ["$f(x)=( sin `x+ cos `x)+x( cos `x- sin `x)"]),
    ('pset', 49, 3, ["$THEREFORE ~~f LEFT ( {pi} over {4} RIGHT ) = LEFT ( {sqrt {2}} over {2} + {sqrt {2}} over {2} RIGHT ) + {pi} over {4} LEFT ( {sqrt {2}} over {2} - {sqrt {2}} over {2} RIGHT ) = sqrt {2}"]),
    ('t', 49, "를 구하시오.", "의 값을 구하시오."), ('t', 50, "를 구하시오. (단, ", "의 값을 구하시오. (단, "), ('t', 49, "모든 실수", "모든 실수 "), ('t', 50, "모든 실수", "모든 실수 "), ('t', 51, "모든 실수", "모든 실수 "),
    ('t', 50, "를 대입하면", "을 대입하면"), ('t', 53, "또는 ", " 또는 "),
    ('pset', 54, 2, ["$f'(x)=( e ^{x} -2) ( e ^{x} +2)"]), ('pset', 54, 3, ["$f'(x)=0", "에서 ", "$x= ln `2"]), ('pset', 54, 9, ["$= {3} over {2} -4 ln `2"]), ('pset', 54, 4, ["함수 ", "$f(x)", "의 증가와 감소를 표로 나타내면 다음과 같다."]),
    ('pset', 54, 6, ["따라서 ", "$f(x)", "는 ", "$x= ln `2", "에서 극소이면서 최소이므로 구하는 최솟값은\n", "$f( ln `2)= int _{0} ^{ln `2} {( e ^{t} -2) ( e ^{t} +2)} dt"]),
    # 59번 (3): 근호 안은 x-1, (6): 적분 구간이 깨짐
    ('eqre', 59, r"\{sqrt \{x\} ?- ?1\}", "{sqrt {x-1}}"), ('eq', 59, "int _{06} {{pi} over {e4}}", "int _{0} ^{{pi} over {4}}"), ('eq2t', 59, "㉠"),
    ('pset', 59, 39, ["$= 1 - sqrt {2} +1=2- sqrt {2}"]),
    ('t', 61, "아고 하면", "라 하면"),
    ('pset', 63, 8, ["$= 4 times 3", "  (", "$BECAUSE ~f(0)+f(0)=0", "에서 ", "$f(0)=0", ")"]),
    ('cellset', 65, 0, {(1, 4): "$-"}), ('eq', 68, "f(t) =2xe", "f(t) dt=2xe"),
] + [('tre', 0, a, b) for a, b in ((r"([1-9가-힣]?)입니다", r"\1이다"), (r"같습니다", "같다"), (r"가집니다", "가진다"))],
    10: [      # 2026-12-31, 사용자가 다시 올린 10단원(76문항)
    # 채점 표시 ①②③·➊➋➌
    *[('xre', n, r"(?:<hp:tab [^>]*/>)+</hp:t><hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>\s*(?:cdots cdots|CDOTS CDOTS) ?~?\s*</hp:script>(?:(?!</hp:equation>).)*?</hp:equation><hp:t> ?[①②③④]", "") for n in (24, 28, 31, 38, 44, 48)],
    *[('xre', n, r"(?:<hp:tab [^>]*/>)*[  ]*⇢ [➊➋➌➍]", "") for n in (53, 60)], ('pkeep', 24, [1, 2, 3, 4, 5, 6, 7, 9]),
    ('xre', 60, r"<hp:lineBreak/></hp:t></hp:run>", "</hp:t></hp:run>"),
    # 유형 번호: '역함수와 넓이'가 04로 겹침 → 05, 뒤는 하나씩 밀림
    ('t', 44, "04", "05", '*'), ('t', 48, "05", "06", '*'), ('t', 54, "06", "07", '*'), ('t', 57, "07", "08", '*'),
    # 4번: 직각은 C이므로 길이가 같은 두 변은 AC, BC
    ('eq', 4, "overline {rm AB} = overline {rm BC} =1", "overline {rm AC} = overline {rm BC} =1"),
    ('xre', 5, r"<hp:t> ?오</hp:t>(<hp:pic\b.*?</hp:pic>)<hp:t>른쪽 그림과", r"\1<hp:t>오른쪽 그림과"), ('t', 5, "등분 하여", "등분하여"),
    ('eq', 7, "y= cos", "y= cos `x"), ('t', 7, "축의 교점인 ", "축의 교점의 "),
    ('eq', 8, "{2} over {3} x ^{{3} over {2}} RIGHT ] _{0} ^{4}", "{2} over {3} y ^{{3} over {2}} RIGHT ] _{0} ^{4}"), ('eq', 8, "int _{1} ^{3} { 1 `dy}", "int _{1} ^{e} { 1 `dy}"),
    # 9번: 물음은 셋인데 정답·풀이는 넷(앞의 y=1/x는 물음에 없음)
    ('pkeep', 9, [3, 4, 5, 6, 7, 8]), ('pinline', 9, 'stay'), ('pans', 9, [" 정답 (1) ", "$e-2", "   (2) ", "$ln `{27} over {4} -1", "   (3) ", "$2"]),
    ('pset', 9, 1, ["(1) ", "$y= ln `(x+1)-1", "에서 ", "$x=e ^{y+1} -1", "\n곡선 ", "$x=e ^{y+1} -1", "과 ", "$y", "축의 교점의 ", "$y", "좌표는\n", "$0=e ^{y+1} -1", "에서 ", "$y= it -1", "\n닫힌구간 ", "$LEFT [ -1,~0 RIGHT ]", "에서 ", "$x geq 0", "이므로 구하는 넓이를 ", "$S", "라 하면"]),
    ('pset', 9, 4, ["(2) ", "$y=e ^{x}", "에서 ", "$x= ln `y", "\n닫힌구간 ", "$LEFT [ 2,~3 RIGHT ]", "에서 ", "$x>0", "이므로 구하는 넓이를 ", "$S", "라 하면"]),
    ('eq', 9, "=3ln 3-2ln 2- LEFT", "=3 ln `3-2 ln `2- LEFT"),
    ('pset', 9, 7, ["(3) ", "$y= sqrt {x+1} -1", "에서\n", "$y+1= sqrt {x+1} ~(y geq it -1)", "\n", "$(y+1) ^{2} =x+1", "\n", "$THEREFORE ~x=y ^{2} +2y", "\n곡선 ", "$x=y ^{2} +2y", "와 ", "$y", "축의 교점의 ", "$y", "좌표는 ", "$0=y ^{2} +2y", "에서 ", "$y=0~( BECAUSE ~y geq it -1)",
                    "\n닫힌구간 ", "$LEFT [ -1,~0 RIGHT ]", "에서 ", "$x leq 0", ", 닫힌구간 ", "$LEFT [ 0,~1 RIGHT ]", "에서 ", "$x geq 0", "이므로 구하는 넓이를 ", "$S", "라 하면"]),
    # 10번: '풀이 참조'
    ('t', 10, "정의역이", "정의역이 "), ('eq', 10, "LEFT { x LEFT | 0 le x le {pi} over {2} RIGHT }", "LEFT { x~|~0 le x le {pi} over {2} RIGHT }"), ('eq', 10, "pi OVER4", "{pi} over {4}"),
    ('pans', 10, [" 정답 (1) ", "${pi} over {4}", "\n (2) 닫힌구간 ", "$LEFT [ 0,~ {pi} over {4} RIGHT ]", "에서 ", "$f(x) ge g(x)", ",\n      닫힌구간 ", "$LEFT [ {pi} over {4} ,~ {pi} over {2} RIGHT ]", "에서 ", "$f(x) le g(x)", "\n (3) ", "$2 sqrt {2} -2"]),
    ('eq', 12, "{3} over {2} x ^{{3} over {2}}", "{2} over {3} x ^{{3} over {2}}"),
    ('eq', 13, "0,~ {2} over {3} x ^{{3} over {2}} -4x = 0", "0,~ {2} over {3} k ^{{3} over {2}} -4k = 0"),
    ('eq', 18, "sqrt {8t} ^{2}", "sqrt {8t ^{2}}"), ('eq', 21, "RIGHT ) ^{2} `dx}}", "RIGHT ) ^{2}} `dx}"),
    ('eqre', 22, r"^\s*lim _\{n rarrow inf\} \{ sum ", "lim _{n rarrow inf} { {1} over {n} sum "),
    ('pich', 26, 'image27', 14079), ('pic', 34, 'image36', '그림/mi2p_L10_1202L.png', 19710), *[('xre', n, r'("%s"(?:(?!</hp:p>).)*?)<hp:linesegarray>(?:(?!</hp:linesegarray>).)*</hp:linesegarray>' % i, r"\1") for n, i in ((26, "image27"), (34, "image36"))],      # 문제 그림 1.4배(사용자 말씀; 34번은 글씨 크기는 두고 그래프만 크게 다시 그림)
    ('eq', 37, "{3} over {2} x ^{2}", "{e} over {2} x ^{2}"),
    ('eq', 39, "- ln `t= {1} over {t} (x-t) ,", "- ln `t= {1} over {t} (0-t) ,"), ('eq', 39, "{e} over {2} -2+2-1", "{e} over {2} -e+e-1"),
    ('t', 43, "도형이 넓이를", "도형의 넓이를"), ('xre', 45, r"교점의 좌표와 같다", r"교점의 </hp:t>{EQ:x}<hp:t>좌표와 같다"),
    # 47번: 물음은 하나인데 정답·풀이는 둘(앞의 √(5x-6)은 물음에 없음)
    ('pkeep', 47, [3]), ('pinline', 47, 'stay'), ('pich', 47, 'image50', 12000), ('pans', 47, [" 정답 ", "$e"]), ('ppr', 47, 1, 0),
    ('pset', 47, 1, ["$f(e)=1", "에서 ", "$g(1)=e", "이므로 곡선 ", "$y=f(x)", "와 ", "$x", "축 및 직선 ", "$x=e", "로 둘러싸인 도형의 넓이를 ", "$A", ", 곡선 ", "$y=g(x)", "와 ", "$y", "축 및 직선 ", "$y=e", "로 둘러싸인 도형의 넓이를 ", "$B", "라 하면 ", "$A=B", "이다.\n이때 ",
                     "$int _{0} ^{1} {g(x) `dx} =C", "라 하면\n", "$int _{1} ^{e} {f(x) `dx} + int _{0} ^{1} {g(x) `dx} =A+C=B+C=1 times e=e"]),
    ('t', 50, "물은 넣으면", "물을 넣으면"), ('t', 50, "담겨진", "담긴"), ('eq', 50, "int _{0} ^{4} {S(x)dx}", "int _{0} ^{x} {S(x)dx}"), ('pset', 50, 5, ["따라서 물의 깊이가 ", "$8", "일 때, 수면의 넓이는"]),
    ('t', 53, "지름으로하는", "지름으로 하는"), ('t', 57, "사이의 거리가 최대라하면", " 사이의 거리가 최대라 하면"),
    ('eq', 60, "pile {pi #2}", "{pi} over {2}"), ('pans', 61, [" 정답 ", "$2 LEFT ( e- {1} over {e} RIGHT )"]),
    ('eqre', 67, r"\(\{a\+2\) ?\^\{3\}\} over", "{(a+2) ^{3}} over"), ('t', 67, "위의그림과", "위의 그림과"), ('t', 67, "ㄷ형", "도형"), ('t', 68, "둘러싸인 도형을 ", "둘러싸인 도형의 넓이를 "),
    ('pset', 69, 3, ["곡선 ", "$y= a cos `x", " ", "$LEFT ( 0 le x le {pi} over {2} RIGHT )", "와 ", "$x", "축 및 ", "$y", "축으로"]),
    ('pset', 70, 7, ["$=4 times 4-", "(", "$A", "의 넓이)", "$=16-3=13"]), ('t', 71, "위의 한 점", " 위의 한 점"), ('t', 71, "정합니다", "정한다"),
    ('pkeep', 72, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]), ('eq', 73, "3t ^{2} - 3 t - 2 = 0", "2t ^{2} - 3 t - 2 = 0"), ('eq', 73, "3 0 times", "30 times"),
    ('eq', 74, "int _{06e-1}", "int _{0} ^{e-1}"), ('eq', 75, "= 6 4", "= 64"), ('eq', 76, "S _{c}", "S _{C}"), ('eq', 76, "INT _{0} ^{1}", "int _{0} ^{1}"), ('t', 76, "라고 합니다.", "라 하자."),
] + [('tre', 0, a, b) for a, b in ((r"([1-9가-힣]?)입니다", r"\1이다"), (r"같습니다", "같다"))],
}

def main(src, out, unit):
    zin = zipfile.ZipFile(src)
    x = zin.read("Contents/section0.xml").decode()
    changed = set()
    ids = [int(v) for v in re.findall(r'<hp:(?:equation|tbl|pic|container) id="(\d+)"' if unit in (6, 7, 9, 10) else r'<hp:equation id="(\d+)"', x)]
    nid = [max(ids) + 1]

    def new_eq(sc):
        eq_sizes({sc})
        xml = eq_xml(sc, nid[0])
        nid[0] += 1
        return xml

    x0, addbin = x, {}
    newbin = {}          # 옛 BinData 이름 → (새 이름, 바이트)
    hpf = zin.read("Contents/content.hpf").decode()
    for op in FIX[unit]:
        kind, n = op[0], op[1]
        R = regions(x)
        s, e = R[n] if n else (0, len(x))
        seg = x[s:e]
        if kind in ('eq', 'eqre'):
            old, new = op[2], op[3]
            cnt = op[4] if len(op) > 4 else 1
            hits = [0]
            # 'eq': 수식 글 전체(앞뒤 빈칸 빼고)가 옛 글과 같은 수식이 있으면 그것만, 없으면 부분 글 바꾸기
            whole = kind == 'eq' and any(html.unescape(m.group(2)).strip() == old.strip() for m in EQRE.finditer(seg))

            def rep(m):
                sc = html.unescape(m.group(2))
                if whole:
                    if sc.strip() != old.strip():
                        return m.group(0)
                    k, nsc = 1, new
                elif kind == 'eq':
                    k = sc.count(old)
                    nsc = sc.replace(old, new)
                else:
                    nsc, k = re.subn(old, new, sc)
                if not k:
                    return m.group(0)
                hits[0] += k
                changed.add(nsc.strip())
                a, b = m.start(2) - m.start(0), m.end(2) - m.start(0)      # 수식 글 자리만 바꿈(속성에 같은 글자가 있어도 안전)
                return m.group(0)[:a] + esc(nsc) + m.group(0)[b:]
            seg2 = EQRE.sub(rep, seg)
            ok = hits[0] >= 1 if (cnt == '*' or kind == 'eqre') else hits[0] == cnt
            assert ok, ("수식 못 찾음/개수 다름", unit, n, old, hits[0])
        elif kind == 't':
            old, new = op[2], op[3]
            cnt = op[4] if len(op) > 4 else 1
            k = len(re.findall(r"<hp:t>%s</hp:t>" % re.escape(esc(old)), seg))
            if k:
                seg2 = seg.replace("<hp:t>%s</hp:t>" % esc(old), "<hp:t>%s</hp:t>" % esc(new))
            else:   # 글 조각 안의 일부
                k = seg.count(esc(old))
                seg2 = seg.replace(esc(old), esc(new))
            assert (k >= 1 if cnt == '*' else k == 1), ("글 못 찾음/개수 다름", unit, n, old, k)
        elif kind == 'eq2t':
            hit = [0]

            def rep2(m):
                if html.unescape(m.group(2)).strip() == op[2]:
                    hit[0] += 1
                    return "<hp:t>%s</hp:t>" % esc(op[2])
                return m.group(0)
            seg2 = EQRE.sub(rep2, seg)
            assert hit[0] == 1, ("eq2t", unit, n, op[2], hit[0])
        elif kind == 'eqafter':
            ms = [m for m in EQRE.finditer(seg) if html.unescape(m.group(2)) == op[2]]
            assert len(ms) == 1, ("eqafter", unit, n, len(ms))
            frag = re.sub(r"\{EQ:(.*?)\}", lambda mm: new_eq(mm.group(1)), op[3])
            seg2 = seg[:ms[0].end()] + frag + seg[ms[0].end():]
        elif kind == 'tsplit':
            full, a, sc, b = op[2], op[3], op[4], op[5]
            t = "<hp:t>%s</hp:t>" % esc(full)
            assert seg.count(t) == 1, ("tsplit", unit, n, full, seg.count(t))
            seg2 = seg.replace(t, "<hp:t>%s</hp:t>%s<hp:t>%s</hp:t>" % (esc(a), new_eq(sc), esc(b)))
        elif kind == 'tre':
            k = [0]

            def rep3(m):
                s2, c = re.subn(op[2], op[3], m.group(1))
                k[0] += c
                return "<hp:t>%s</hp:t>" % s2
            seg2 = TRE.sub(rep3, seg)
            assert k[0] >= 1, ("tre", unit, n, op[2])
        elif kind == 'pic':
            from PIL import Image
            bid, png, W = op[2], os.path.join(HERE, op[3]), op[4]
            pw, ph = Image.open(png).size
            H = round(W * ph / pw)
            ow, oh = pw * 75, ph * 75
            ms = list(re.finditer(r'<hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="%s"(?:(?!</hp:pic>).)*?</hp:pic>' % bid, seg, re.S))
            assert len(ms) == 1, ("pic", unit, n, bid, len(ms))
            px = ms[0].group(0)
            px = px[px.rfind("<hp:pic"):]
            q = px
            q = re.sub(r'<hp:orgSz [^>]*/>', '<hp:orgSz width="%d" height="%d"/>' % (ow, oh), q)
            q = re.sub(r'<hp:curSz [^>]*/>', '<hp:curSz width="%d" height="%d"/>' % (W, H), q)
            q = re.sub(r'centerX="\d+" centerY="\d+"', 'centerX="%d" centerY="%d"' % (W // 2, H // 2), q)
            q = re.sub(r'<hc:scaMatrix [^>]*/>', '<hc:scaMatrix e1="%.6f" e2="0" e3="0" e4="0" e5="%.6f" e6="0"/>' % (W / ow, H / oh), q)
            q = re.sub(r'<hp:imgRect>.*?</hp:imgRect>', '<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="%d" y="0"/><hc:pt2 x="%d" y="%d"/><hc:pt3 x="0" y="%d"/></hp:imgRect>' % (ow, ow, oh, oh), q, flags=re.S)
            q = re.sub(r'<hp:imgClip [^>]*/>', '<hp:imgClip left="0" right="%d" top="0" bottom="%d"/>' % (ow, oh), q)
            q = re.sub(r'<hp:imgDim [^>]*/>', '<hp:imgDim dimwidth="%d" dimheight="%d"/>' % (ow, oh), q)
            q = re.sub(r'(<hp:sz width=")\d+(" widthRelTo="ABSOLUTE" height=")\d+', r"\g<1>%d\g<2>%d" % (W, H), q, count=1)
            q = q.replace('textFlow="LARGEST_ONLY"', 'textFlow="BOTH_SIDES"')
            q = re.sub(r'<hp:offset x="\d+" y="\d+"/>', '<hp:offset x="0" y="0"/>', q, count=1)      # 옛 그림의 위치 이동값(음수)이 남으면 한글에서 그림이 밀려 잘림
            q = re.sub(r'(<hc:transMatrix e1="1" e2="0" e3=)"-?\d+"( e4="0" e5="1" e6=)"-?\d+"', r'\1"0"\2"0"', q, count=1)
            seg2 = seg.replace(px, q)
            mi = re.search(r'<opf:item id="%s" href="(BinData/[^"]+)" media-type="[^"]+"' % bid, hpf)
            old = mi.group(1)
            new = re.sub(r"\.\w+$", ".png", old)
            hpf = hpf.replace(mi.group(0), '<opf:item id="%s" href="%s" media-type="image/png"' % (bid, new))
            newbin[old] = (new, open(png, "rb").read())
        elif kind == 'pich':     # 높이가 0이 된 그림: 그림 비율대로 폭·높이를 다시
            g = next(m.group(0) for m in re.finditer(r"<hp:pic\b.*?</hp:pic>", seg, re.S) if 'binaryItemIDRef="%s"' % op[2] in m.group(0))
            ow, oh = map(int, re.search(r'<hp:orgSz width="(\d+)" height="(\d+)"', g).groups())
            W, H = op[3], round(op[3] * oh / ow)
            q = re.sub(r'<hp:curSz [^>]*/>', '<hp:curSz width="%d" height="%d"/>' % (W, H), g)
            q = re.sub(r'centerX="\d+" centerY="\d+"', 'centerX="%d" centerY="%d"' % (W // 2, H // 2), q)
            q = re.sub(r'<hc:scaMatrix [^>]*/>', '<hc:scaMatrix e1="%.6f" e2="0" e3="0" e4="0" e5="%.6f" e6="0"/>' % (W / ow, H / oh), q)
            q = re.sub(r'(<hp:sz width=")\d+(" widthRelTo="ABSOLUTE" height=")\d+', r"\g<1>%d\g<2>%d" % (W, H), q, count=1)
            seg2 = seg.replace(g, q)
        elif kind == 'stem':     # 미주가 든 문단의 물음 글(미주 뒤 run)을 새 조각으로
            k = seg.index("</hp:endNote></hp:ctrl></hp:run>") + len("</hp:endNote></hp:ctrl></hp:run>")
            m = re.compile(r'<hp:run charPrIDRef="(\d+)">.*?</hp:run>', re.S).match(seg, k)
            q = seg.index("</hp:p>", k)
            body = "".join(new_eq(c[1:]) if c.startswith("$") else "<hp:t>%s</hp:t>" % esc(c) for c in op[2])
            seg2 = seg[:k] + '<hp:run charPrIDRef="%s">%s</hp:run>' % (m.group(1), body) + seg[q:]
        elif kind in ('pans', 'prepl', 'padd', 'pdel', 'pall'):
            men = re.search(r"<hp:endNote\b.*?</hp:endNote>", seg, re.S)
            en = men.group(0)

            def segs(parts):
                return "".join(new_eq(c[1:]) if c.startswith("$") else "<hp:t>%s</hp:t>" % esc(c).replace("\n", "<hp:lineBreak/>").replace("\t", '<hp:tab width="4000" leader="0" type="1"/>') for c in parts)

            def paras(L, like=None):
                if unit in LIKEP:               # 미주 안에 풀이 문단이 없을 때: 다른 미주의 풀이 문단 서식을 씀
                    like = PARA.findall(re.findall(r"<hp:endNote\b.*?</hp:endNote>", x, re.S)[LIKEP[unit][0] - 1])[LIKEP[unit][1]]
                if (unit in CLONE or unit in LIKEP) and like:      # 그 자리 문단의 문단·글자 모양을 그대로(교재마다 풀이 서식 번호가 다름)
                    ptag = re.match(r"<hp:p [^>]*>", like).group(0)
                    cpr = re.search(r'<hp:run charPrIDRef="(\d+)"', like).group(1)
                else:
                    ptag, cpr = '<hp:p id="2147483648" paraPrIDRef="34" styleIDRef="22" pageBreak="0" columnBreak="0" merged="0">', "58"
                return "".join('%s<hp:run charPrIDRef="%s">%s<hp:t/></hp:run></hp:p>' % (ptag, cpr, segs(c)) for c in L)
            if kind == 'pall':     # 정답 줄 뒤 풀이 문단을 모두 새 문단으로
                ms = list(PARA.finditer(en))
                en2 = en[:ms[1].start()] + paras(op[2], ms[1].group(0)) + en[ms[-1].end():]
            elif kind == 'pans':
                p0 = PARA.search(en).group(0)
                i = p0.index("</hp:ctrl>") + len("</hp:ctrl>")
                en2 = en.replace(p0, p0[:i] + segs(op[2]) + "<hp:t/></hp:run></hp:p>", 1)
            else:
                rx = op[2]
                if rx is None:
                    k = en.rindex("</hp:subList>")
                    en2 = en[:k] + paras(op[3], list(PARA.finditer(en))[-1].group(0)) + en[k:]
                else:
                    hit = [m for m in PARA.finditer(en) if re.search(rx, ptext(m.group(0)))]
                    assert len(hit) == 1, (kind, unit, n, rx, len(hit))
                    m = hit[0]
                    new = {'prepl': paras(op[3], m.group(0)) if kind == 'prepl' else "",
                           'pdel': "", 'padd': m.group(0) + (paras(op[3], m.group(0)) if kind == 'padd' else "")}[kind]
                    en2 = en[:m.start()] + new + en[m.end():]
            seg2 = seg.replace(en, en2, 1)
        elif kind == 'over':
            def rep4(m):
                sc = html.unescape(m.group(2)); nsc = fix_over(sc)
                if nsc == sc:
                    return m.group(0)
                changed.add(nsc.strip())
                a, b = m.start(2) - m.start(0), m.end(2) - m.start(0)
                return m.group(0)[:a] + esc(nsc) + m.group(0)[b:]
            seg2 = EQRE.sub(rep4, seg)
            assert seg2 != seg, ("over", unit, n)
        elif kind in ('gcopy', 'pkeep', 'pset', 'ppr', 'pinline', 'newpic', 'picins', 'tblcol', 'tcell', 'cellset'):
            en = re.search(r"<hp:endNote\b.*?</hp:endNote>", seg, re.S).group(0)
            P = [en[a:b] for a, b in tops(en)]
            head, tail = en[:tops(en)[0][0]], en[tops(en)[-1][1]:]

            def txt2(parts):
                return "".join(new_eq(c[1:]) if c.startswith("$") else "<hp:t>%s</hp:t>" % esc(c).replace("\n", "<hp:lineBreak/>").replace("\t", '<hp:tab width="4000" leader="0" type="1"/>') for c in parts)

            def picpara(pic):        # 가운데 맞춤 그림 문단(이 책의 그림 문단 서식)
                return '<hp:p id="2147483648" paraPrIDRef="12" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="%s">%s<hp:t/></hp:run></hp:p>' % ("59" if unit == 7 else "58", pic)
            def fresh(m):            # 베낀 수식·표·그림에 새 번호
                nid[0] += 1
                return m.group(1) + str(nid[0] - 1) + '"'
            if kind == 'gcopy':
                src = re.findall(r"<hp:endNote\b.*?</hp:endNote>", x0, re.S)[op[2] - 1]
                Q = [src[a:b] for a, b in tops(src)]
                P = P[:1] + [re.sub(r'(<hp:(?:equation|tbl|pic|container) id=")\d+"', fresh, Q[i]) for i in op[3]]
            elif kind == 'pkeep':
                P = P[:1] + [P[i] for i in op[2]]
            elif kind == 'pset':
                ptag = re.match(r"<hp:p [^>]*>", P[op[2]]).group(0)
                cpr = re.search(r'<hp:run charPrIDRef="(\d+)"', P[op[2]]).group(1)
                P[op[2]] = '%s<hp:run charPrIDRef="%s">%s<hp:t/></hp:run></hp:p>' % (ptag, cpr, txt2(op[3]))
            elif kind == 'ppr':
                P[op[2]] = re.sub(r'paraPrIDRef="\d+"', 'paraPrIDRef="%d"' % op[3], P[op[2]], count=1)
            elif kind == 'pinline':
                Q = []
                for q in P:
                    pm = [m for m in re.finditer(r"<hp:pic\b.*?</hp:pic>", q, re.S) if 'treatAsChar="0"' in m.group(0)]
                    if not pm:
                        Q.append(q); continue
                    assert len(pm) == 1
                    g = pm[0].group(0)
                    q = q.replace(g, "")
                    g = g.replace('textWrap="SQUARE"', 'textWrap="TOP_AND_BOTTOM"').replace('textFlow="LARGEST_ONLY"', 'textFlow="BOTH_SIDES"')
                    g = re.sub(r'<hp:pos [^>]*/>', '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>', g, count=1)
                    g = re.sub(r'<hp:offset x="\d+" y="\d+"/>', '<hp:offset x="0" y="0"/>', g, count=1)
                    g = re.sub(r'(<hc:transMatrix e1="1" e2="0" e3=)"-?\d+"( e4="0" e5="1" e6=)"-?\d+"', r'\1"0"\2"0"', g, count=1)
                    q = re.sub(r"<hp:linesegarray>(?:(?!</hp:linesegarray>).)*</hp:linesegarray>(?=</hp:p>$)", "", q, flags=re.S)
                    Q += [q, picpara(g)]
                P = Q if len(op) > 2 else [q for q in Q if '<hp:pic' not in q] + [q for q in Q if '<hp:pic' in q]      # 그림 문단은 맨 끝으로('stay'면 제자리)
            elif kind in ('newpic', 'picins'):
                from PIL import Image
                i, base, nb, png, W = op[2], op[3], op[4], os.path.join(HERE, op[5]), op[6]
                pw, ph = Image.open(png).size
                H, ow, oh = round(W * ph / pw), pw * 75, ph * 75
                g = next(m.group(0) for m in re.finditer(r"<hp:pic\b.*?</hp:pic>", x0, re.S) if 'binaryItemIDRef="%s"' % base in m.group(0))
                nid[0] += 1
                for a, b in ((r'<hp:pic id="\d+"', '<hp:pic id="%d"' % (nid[0] - 1)), (r'binaryItemIDRef="\w+"', 'binaryItemIDRef="%s"' % nb),
                             (r'<hp:orgSz [^>]*/>', '<hp:orgSz width="%d" height="%d"/>' % (ow, oh)), (r'<hp:curSz [^>]*/>', '<hp:curSz width="%d" height="%d"/>' % (W, H)),
                             (r'centerX="\d+" centerY="\d+"', 'centerX="%d" centerY="%d"' % (W // 2, H // 2)),
                             (r'<hc:scaMatrix [^>]*/>', '<hc:scaMatrix e1="%.6f" e2="0" e3="0" e4="0" e5="%.6f" e6="0"/>' % (W / ow, H / oh)),
                             (r'<hp:imgRect>.*?</hp:imgRect>', '<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="%d" y="0"/><hc:pt2 x="%d" y="%d"/><hc:pt3 x="0" y="%d"/></hp:imgRect>' % (ow, ow, oh, oh)),
                             (r'<hp:imgClip [^>]*/>', '<hp:imgClip left="0" right="%d" top="0" bottom="%d"/>' % (ow, oh)),
                             (r'<hp:imgDim [^>]*/>', '<hp:imgDim dimwidth="%d" dimheight="%d"/>' % (ow, oh)),
                             (r'<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="\d+"', '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d"' % (W, H)),
                             (r'<hp:offset x="\d+" y="\d+"/>', '<hp:offset x="0" y="0"/>')):
                    g, k = re.subn(a, b, g, count=1, flags=re.S)
                    assert k == 1, ("newpic", a)
                if 'id="%s"' % nb not in hpf:
                    hpf = hpf.replace("</opf:manifest>", '<opf:item id="%s" href="BinData/%s.png" media-type="image/png" isEmbeded="1"/></opf:manifest>' % (nb, nb))
                    addbin["BinData/%s.png" % nb] = open(png, "rb").read()
                if kind == 'newpic' and i < len(P):
                    P[i] = picpara(g)
                else:
                    P.insert(i + (kind == 'picins'), picpara(g))
            else:
                en1 = "".join(P)
                T = list(re.finditer(r"<hp:tbl\b.*?</hp:tbl>", en1, re.S))[op[2]]
                t = T.group(0)
                if kind == 'cellset':
                    rows = re.findall(r"<hp:tr>.*?</hp:tr>", t, re.S)
                    for (r_, c_), v in op[3].items():
                        cells = re.findall(r"<hp:tc .*?</hp:tc>", rows[r_], re.S)
                        c = cells[c_]
                        ptag, cpr = re.search(r"<hp:p [^>]*>", c).group(0), re.search(r'<hp:run charPrIDRef="(\d+)"', c).group(1)
                        if v in ARROW:
                            nid[0] += 1
                            body = re.sub(r'(<hp:container id=")\d+"', r'\g<1>%d"' % (nid[0] - 1), ARROW[v])
                        else:
                            body = txt2([v])
                        a, b = c.index("<hp:p "), c.rindex("</hp:p>") + len("</hp:p>")
                        cells[c_] = c[:a] + '%s<hp:run charPrIDRef="%s">%s<hp:t/></hp:run></hp:p>' % (ptag, cpr, body) + c[b:]
                        rows[r_] = "<hp:tr>" + "".join(cells) + "</hp:tr>"
                    t2 = t[:t.index("<hp:tr>")] + "".join(rows) + "</hp:tbl>"
                elif kind == 'tcell':
                    used = set()

                    def rc(m):
                        sc = html.unescape(m.group(2)).strip()
                        if sc not in op[3]:
                            return m.group(0)
                        used.add(sc); nsc = op[3][sc]; changed.add(nsc)
                        a, b = m.start(2) - m.start(0), m.end(2) - m.start(0)
                        return m.group(0)[:a] + esc(nsc) + m.group(0)[b:]
                    t2 = EQRE.sub(rc, t)

                    def rt(m):
                        if m.group(1) not in op[3]:
                            return m.group(0)
                        used.add(m.group(1))
                        return "<hp:t>%s</hp:t>" % op[3][m.group(1)]
                    t2 = TRE.sub(rt, t2)
                    assert used == set(op[3]), ("tcell", n, set(op[3]) - used)
                else:
                    rows = re.findall(r"<hp:tr>(.*?)</hp:tr>", t, re.S)
                    out_rows, C = [], op[3]
                    for ri, row in enumerate(rows):
                        cells, o = re.findall(r"<hp:tc .*?</hp:tc>", row, re.S), []
                        for ci, (sc, rp, w) in enumerate(C):
                            c = cells[sc]
                            c = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", c, flags=re.S)
                            if ri in rp:
                                if rp[ri] is None:            # 빈칸
                                    c = EQRE.sub("", c)
                                else:
                                    ms = list(EQRE.finditer(c))
                                    c = c[:ms[0].start()] + new_eq(rp[ri]) + c[ms[0].end():]
                            if rp.get('edge') and ri == len(rows) - 1:       # 끝값 칸: '변곡점' 글 문단을 뺌
                                c = re.sub(r"<hp:p [^>]*>(?:(?!</hp:p>).)*변곡점(?:(?!</hp:p>).)*</hp:p>", "", c, flags=re.S)
                            if ci == len(C) - 1:              # 오른쪽 끝 테두리
                                bf = re.search(r'borderFillIDRef="\d+"', cells[-1]).group(0)
                                c = re.sub(r'borderFillIDRef="\d+"', bf, c, count=1)
                            c = re.sub(r'(<hp:(?:equation|container) id=")\d+"', fresh, c)      # 같은 칸을 두 번 쓸 때
                            c = re.sub(r'colAddr="\d+"', 'colAddr="%d"' % ci, c)
                            c = re.sub(r'<hp:cellSz width="\d+"', '<hp:cellSz width="%d"' % w, c)
                            o.append(c)
                        out_rows.append("<hp:tr>" + "".join(o) + "</hp:tr>")
                    t2 = t[:t.index("<hp:tr>")] + "".join(out_rows) + "</hp:tbl>"
                    t2 = re.sub(r'colCnt="\d+"', 'colCnt="%d"' % len(C), t2, count=1)
                    t2 = re.sub(r'<hp:sz width="\d+"', '<hp:sz width="%d"' % sum(c[2] for c in C), t2, count=1)
                P = [en1[:T.start()] + t2 + en1[T.end():]]
            seg2 = seg.replace(en, head + "".join(P) + tail, 1)
        elif kind == 'xre':      # 바꿀글의 {EQ:글}은 새 수식
            rpl = op[3]
            seg2, k = re.subn(op[2], lambda m: re.sub(r"\{EQ:(.*?)\}", lambda q: new_eq(q.group(1)), m.expand(rpl)), seg, flags=re.S)
            assert k >= 1, ("xre", unit, n, op[2])
        elif kind == 'mark':
            pat = (r"(?:<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>\s*(?:cdots|CDOTS)(?:\s+(?:cdots|CDOTS))?\s*</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>)?"
                   r"(?:<hp:t>[\s ]*</hp:t>)?<hp:t>[\s ]*([①②③④])")
            seg2, k = re.subn(pat, "<hp:t>", seg, flags=re.S)
            assert k >= 1, ("mark", unit, n)
        x = x[:s] + seg2 + x[e:]

    # 바뀐 수식 크기 다시
    gen.eq_sizes(changed)

    def resize(m):
        eqx, sc = m.group(0), html.unescape(m.group(2)).strip()
        if sc not in changed:
            return eqx
        W, H, BL = gen.EQ[sc]
        eqx = re.sub(r'(<hp:sz width=")\d+(" widthRelTo="ABSOLUTE" height=")\d+', r"\g<1>%d\g<2>%d" % (W, H), eqx, count=1)
        eqx = re.sub(r'baseLine="\d+"', 'baseLine="%d"' % BL, eqx, count=1)
        return eqx
    x = EQRE.sub(resize, x)
    zout = zipfile.ZipFile(out, "w")
    for info in zin.infolist():
        if info.filename in newbin:
            nm, data = newbin[info.filename]
            info = zipfile.ZipInfo(nm, info.date_time)
        elif info.filename == "Contents/section0.xml":
            data = x.encode()
        elif info.filename == "Contents/content.hpf":
            data = hpf.encode()
        else:
            data = zin.read(info.filename)
        zout.writestr(info, data, compress_type=(zipfile.ZIP_STORED if info.filename == "mimetype" else zipfile.ZIP_DEFLATED))
    for nm, data in addbin.items():
        zout.writestr(nm, data, compress_type=zipfile.ZIP_DEFLATED)
    zout.close()
    print("고침", unit, "수식 크기 다시", len(changed))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
