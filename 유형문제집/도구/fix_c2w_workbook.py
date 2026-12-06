# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 워크북 고치기 (2026-12-06 사용자 '같은 문제가 두 번 실렸습니다 뒷번호 문제를 숫자변형해 / 나머지 네 말대로')

python3 fix_c2w_workbook.py <원본.hwpx> <출력.hwpx>
  (환경 변수 KATEX_DIR, CHROME — 바뀐 수식의 폭을 KaTeX로 재어 원래 폭에 비례해 고침)

1. 같은 문제 두 번 → 뒷번호 숫자 변형: 21(=5)·59(=58)·71(=65)·88(=74)·118(=103) — 문제·정답·풀이 모두
2. 홀수 쪽 바탕쪽 'CLIMATH ⓒ … 공통수학 1' → '공통수학 2'(11곳)
3. 138번 풀이 마지막 수식 LEFT { … RIGHT ] → RIGHT }, 184번 정답 수식 boldge → bold ge, 214·215번 '함수이다.,' → '함수이다,'
4. 5번 풀이 '(0.~4)' → '(0,~4)'
5. 91번 정답 '(1) x (2) o …' → ×·○
6. 222번 정답 자리의 풀이 문장 → 정답 한 줄 + 풀이 문단으로 나눔
7. 33~37·50·78~83번: 정답 뒤 줄바꿈하고 이어지던 풀이를 다음 문단으로 나눔
"""
import sys, os, re, html, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SRC, DST = sys.argv[1], sys.argv[2]

z = zipfile.ZipFile(SRC)
NAMES = z.namelist()
files = {n: z.read(n) for n in NAMES}
sec = {i: files["Contents/section%d.xml" % i].decode("utf-8") for i in range(11)}

E = html.escape


def find(n):
    """미주 n이 있는 구역, 미주 범위(a,b), 문제 범위(b, 다음 미주 시작)"""
    for s, x in sec.items():
        ens = [(m.start(), m.end()) for m in re.finditer(r"<hp:endNote .*?</hp:endNote>", x, re.S)]
        for i, (a, b) in enumerate(ens):
            if re.search(r'<hp:autoNum num="%d"' % n, x[a:b]):
                return s, (a, b), (b, ens[i + 1][0] if i + 1 < len(ens) else len(x))
    raise SystemExit("미주 %d 없음" % n)


# (번호, 'P' 문제 / 'E' 미주, 종류 'eq'·'t', 옛것, 새것, 개수)
EDITS = []
def P(n, kind, old, new, cnt=1): EDITS.append((n, "P", kind, old, new, cnt))
def N(n, kind, old, new, cnt=1): EDITS.append((n, "E", kind, old, new, cnt))

# ── 21번(=5번): A(3,2)·BC 중점(0,4) → A(4,1)·중점(1,5), 무게중심 (2, 11/3), x+y = 17/3
P(21, "eq", "(3,~2)", "(4,~1)")
P(21, "eq", "(0,~4)", "(1,~5)")
N(21, "eq", "13 over 3", "17 over 3")
N(21, "eq", "(0.~4)", "(1,~5)")
N(21, "eq", "a+c over 2 =0 ,~ b+d over 2 = 4", "a+c over 2 =1 ,~ b+d over 2 = 5")
N(21, "eq", "a+c =0,~b+d =8", "a+c =2,~b+d =10")
N(21, "eq", "3+a+c over 3 =x ,~ 2+b+d over 3 = y", "4+a+c over 3 =x ,~ 1+b+d over 3 = y")
N(21, "eq", "x=1,~ y= 10 over 3", "x=2,~ y= 11 over 3")
N(21, "eq", "x+y = 13 over 3", "x+y = 17 over 3")
N(5, "eq", "(0.~4)", "(0,~4)")
# ── 59번(=58번): 지나는 점 (0,1) → (-1,1): 8+4k=0, k=-2, x²+(y+3)²=17, 넓이 17π
P(59, "eq", "(0,~1)", "(-1,~1)")
N(59, "eq", "(0,~1)", "(-1,~1)")
N(59, "eq", "{13} over {2}  pi ", "17 pi ", 2)
N(59, "eq", "3+k=0", "8+4k=0")
N(59, "eq", "k=-3", "k=-2", 2)
N(59, "t", "을 ㉠에 대입하여 정리하면", "를 ㉠에 대입하여 정리하면")
N(59, "eq", "x  ^{2} +y  ^{2} -x+3y-4=0", "x  ^{2} +y  ^{2} +6y-8=0")
N(59, "eq", "left(x- {1} over {2} right)  ^{2} + left(y+ {3} over {2} right)  ^{2} = {13} over {2}",
  "x  ^{2} + left(y+3 right)  ^{2} =17")
# ── 71번(=65번): (x,y)→(x-2,y+3)으로 2x+y-5=0에 옮겨지는 직선 → 2(x-2)+(y+3)-5=0, 2x+y-6=0
P(71, "eq", "LEFT ( x,`y RIGHT ) `` rarrow `` LEFT ( x+6,`y-2 RIGHT )", "LEFT ( x,`y RIGHT ) `` rarrow `` LEFT ( x-2,`y+3 RIGHT )")
P(71, "eq", "3x-2y-4=0", "2x+y-5=0")
N(71, "eq", "bold{3x-2y+18=0}", "bold{2x+y-6=0}")
N(71, "eq", "-6", "2")
N(71, "eq", "2", "-3")          # 위 줄과 엇갈림 — 아래에서 자리표시로 한꺼번에 바꿈
N(71, "eq", "3 LEFT ( x+6 RIGHT ) -2 LEFT ( y-2 RIGHT ) -4=0", "2 LEFT ( x-2 RIGHT ) + LEFT ( y+3 RIGHT ) -5=0")
N(71, "eq", "THEREFORE 3x-2y+18=0", "THEREFORE 2x+y-6=0")
# ── 88번(=74번): (x-a)²+(y+1)²=9를 x축 3, y축 2 평행이동 후 y=x 대칭 → 중심 (1, 3+a), |3+a|=3, a=-6 또는 0
OLDC, NEWC = "LEFT ( x-a RIGHT )  ^{2} + LEFT ( y-1 RIGHT )  ^{2} =4`", "LEFT ( x-a RIGHT )  ^{2} + LEFT ( y+1 RIGHT )  ^{2} =9`"
P(88, "eq", OLDC, NEWC)
P(88, "eq", "2`", "3`")
P(88, "eq", "-3`", "2`")
N(88, "eq", OLDC, NEWC)
N(88, "eq", "-4`", "-6`")
N(88, "eq", "2`", "3`")
N(88, "eq", "-3`", "2`")
N(88, "eq", "LEFT ( x-2-a RIGHT )  ^{2} + LEFT ( y+3-1 RIGHT )  ^{2} =4`", "LEFT ( x-3-a RIGHT )  ^{2} + LEFT ( y-2+1 RIGHT )  ^{2} =9`")
N(88, "eq", "THEREFORE `` LEFT ( x-2-a RIGHT )  ^{2} + LEFT ( y+2 RIGHT )  ^{2} =4`", "THEREFORE `` LEFT ( x-3-a RIGHT )  ^{2} + LEFT ( y-1 RIGHT )  ^{2} =9`")
N(88, "eq", "LEFT ( y-2-a RIGHT )  ^{2} + LEFT ( x+2 RIGHT )  ^{2} =4`", "LEFT ( y-3-a RIGHT )  ^{2} + LEFT ( x-1 RIGHT )  ^{2} =9`")
N(88, "eq", "(-2`,~2+a)`", "(1`,~3+a)`")
N(88, "eq", "LEFT | 2+a RIGHT | =2,~a+2=±2`", "LEFT | 3+a RIGHT | =3,~a+3=±3`")
N(88, "eq", "therefore``a=it- 4`", "therefore``a=it- 6`")
# ── 118번(=103번): 14의 양의 약수·2 → 12의 양의 약수·3: 2^{6-1}-1 = 31
P(118, "eq", "14", "12")
P(118, "eq", "2", "3")
P(118, "t", "를 반드시 원소로", "을 반드시 원소로")
N(118, "eq", "bold7", "bold31")
N(118, "eq", "A`=`left{1,````2,````7,````14 right}", "A`=`left{1,````2,````3,````4,````6,````12 right}")
N(118, "eq", "2", "3")
N(118, "t", "를 반드시 원소로", "을 반드시 원소로")
N(118, "eq", "2^{4-1} -1 =2^3 -1=7", "2^{6-1} -1 =2^5 -1=31")
# ── 그 밖
N(138, "eq", "THEREFORE ~B= LEFT { 3,````4,````6,````8 RIGHT ]", "THEREFORE ~B= LEFT { 3,````4,````6,````8 RIGHT }")
N(184, "eq", "boldge ", "bold ge ")
N(214, "t", "함수이다., ", "함수이다, ")
N(215, "t", "함수이다., ", "함수이다, ")
N(91, "t", "(1) x  (2) o  (3) x  (4) o", "(1) ×  (2) ○  (3) ×  (4) ○")

# 같은 미주 안에서 새것이 뒤 편집의 옛것과 같아지는 경우(71번 '-6'→'2' 다음 '2'→'-3', 88번 '2`'→'3`' 다음 '-3`'→'2`') →
# 한 범위의 편집을 모두 자리표시로 먼저 바꾼 뒤 한꺼번에 새것으로
EQRE = r"(<hp:equation\b(?:(?!</hp:equation>).)*?<hp:sz width=\")(\d+)(\"(?:(?!</hp:equation>).)*?<hp:script[^>]*>)%s(</hp:script></hp:equation>)"

olds_news = sorted({o for _, _, k, o, nw, _ in EDITS if k == "eq"} | {nw for _, _, k, o, nw, _ in EDITS if k == "eq"})
from eqmeasure import measure
res, _ = measure(olds_news)
MW = {}
for sc, r in zip(olds_news, res):
    MW[sc] = r[0] if not r[3] and r[0] > 0 else 0.6 * len(sc) * 10
    if r[3]:
        print("수식 측정 근사:", sc, r[3][:80])

groups = {}
for e in EDITS:
    groups.setdefault((e[0], e[1]), []).append(e)
for (n, where), eds in groups.items():
    s, (a, b), (pb, pe) = find(n)
    x = sec[s]
    lo, hi = (a, b) if where == "E" else (pb, pe)
    seg = x[lo:hi]
    ph = []
    for i, (_, _, kind, old, new, cnt) in enumerate(eds):
        tag = "\x00%d\x00" % i
        if kind == "eq":
            pat = re.compile(EQRE % re.escape(E(old, quote=False)), re.S)
            got = len(pat.findall(seg))
            assert got == cnt, (n, where, old, got)
            k = MW[new] / MW[old] if MW[old] else 1
            seg = pat.sub(lambda m: m.group(1) + str(max(300, int(int(m.group(2)) * k))) + m.group(3) + tag + m.group(4), seg)
        else:
            got = seg.count(E(old, quote=False))
            assert got == cnt, (n, where, old, got)
            seg = seg.replace(E(old, quote=False), tag)
        ph.append((tag, E(new, quote=False)))
    for tag, new in ph:
        seg = seg.replace(tag, new)
    seg = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", seg, flags=re.S)   # 바뀐 줄 배치는 한글이 다시 잡음
    sec[s] = x[:lo] + seg + x[hi:]

# 시작 문단 머리(미주 안 문단 모양은 그대로, 새 문단은 풀이 문단 꼴 paraPr 5·charPr 12)
NEWP = '</hp:t></hp:run></hp:p><hp:p id="2147483648" paraPrIDRef="5" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="12"><hp:t>'


def first_para(n, fn):
    s, (a, b), _ = find(n)
    x = sec[s]
    seg = x[a:b]
    m = re.search(r"<hp:p\b[^>]*>.*?</hp:p>", seg, re.S)
    p = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", m.group(0), flags=re.S)
    seg = seg[:m.start()] + fn(p) + seg[m.end():]
    sec[s] = x[:a] + seg + x[b:]


# 7. 정답 뒤 줄바꿈 → 문단 나눔(새 문단 앞 빈칸 뗌)
for n in (33, 34, 35, 36, 37, 50, 78, 79, 80, 81, 82, 83):
    def split(p):
        i = p.index("<hp:lineBreak/>")
        rest = re.sub(r"^ +", "", p[i + len("<hp:lineBreak/>"):])
        return p[:i] + NEWP + rest
    first_para(n, split)

# 6. 222번
A222 = "일대일함수 : ㄱ, ㄴ, ㄹ  일대일대응 : ㄴ, ㄹ  항등함수 : ㄴ  상수함수 : ㄷ"
def fix222(p):
    i = p.index("<hp:t>  치역의 각 원소 </hp:t>")
    return p[:i] + "<hp:t>  " + A222 + NEWP + "치역의 각 원소 </hp:t>" + p[i + len("<hp:t>  치역의 각 원소 </hp:t>"):]
first_para(222, fix222)

for s, x in sec.items():
    files["Contents/section%d.xml" % s] = x.encode("utf-8")

# 2. 바탕쪽 '공통수학 1' → 2
cnt = 0
for n in NAMES:
    if re.match(r"Contents/masterpage\d+\.xml$", n):
        mx = files[n].decode("utf-8")
        mx2, k = re.subn(r"(<hp:t>공통수학</hp:t>(?:(?!<hp:t>).)*<hp:t> </hp:t>(?:(?!<hp:t>).)*<hp:t>)1(</hp:t>)", r"\g<1>2\2", mx, flags=re.S)
        cnt += k
        files[n] = mx2.encode("utf-8")
assert cnt == 11, cnt
if "Preview/PrvText.txt" in files:
    files["Preview/PrvText.txt"] = files["Preview/PrvText.txt"].decode("utf-8", "ignore").replace("공통수학 1", "공통수학 2").encode("utf-8")

with zipfile.ZipFile(DST, "w") as w:
    for n in NAMES:
        info = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(info, files[n])
print("편집", len(EDITS), "바탕쪽", cnt, "->", DST)
