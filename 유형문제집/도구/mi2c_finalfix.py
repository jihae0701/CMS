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


gen = types.SimpleNamespace(eq_sizes=eq_sizes, EQ=EQ)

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
TRE = re.compile(r"<hp:t>([^<]*)</hp:t>")
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

U1 = "1. 수열의 극한"
FIX = {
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
3: [   # 저장소 판(2026-12-15 빌드)을 다시 점검(사용자 '3단원도 다시 확인후 올려줘', 2026-12-18)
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
}

def main(src, out, unit):
    zin = zipfile.ZipFile(src)
    x = zin.read("Contents/section0.xml").decode()
    changed = set()
    ids = [int(v) for v in re.findall(r'<hp:equation id="(\d+)"', x)]
    nid = [max(ids) + 1]

    def new_eq(sc):
        eq_sizes({sc})
        xml = eq_xml(sc, nid[0])
        nid[0] += 1
        return xml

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
            seg2 = seg.replace(px, q)
            mi = re.search(r'<opf:item id="%s" href="(BinData/[^"]+)" media-type="[^"]+"' % bid, hpf)
            old = mi.group(1)
            new = re.sub(r"\.\w+$", ".png", old)
            hpf = hpf.replace(mi.group(0), '<opf:item id="%s" href="%s" media-type="image/png"' % (bid, new))
            newbin[old] = (new, open(png, "rb").read())
        elif kind == 'mark':
            pat = (r"(?:<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>\s*(?:cdots|CDOTS)(?:\s+(?:cdots|CDOTS))?\s*</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>)?"
                   r"(?:<hp:t>[\s ]*</hp:t>)?<hp:t>[\s ]*([①②③])")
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
    zout.close()
    print("고침", unit, "수식 크기 다시", len(changed))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
