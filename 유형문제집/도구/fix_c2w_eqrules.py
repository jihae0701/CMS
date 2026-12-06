# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 워크북: 수식 약속(수식규칙/hwp-equation-rules/SKILL.md) 입히기 + 미주 정답 앞 '󰂼'([답] 문자표)
(2026-12-06 사용자 '우리 수식 쓰는 규칙에 안 맞는 거 고치고, 미주 정답 앞에 [답](문자표) 넣어줘 (C) 공수1처럼'
 '내가 본 건 여집합 기호, 수식 안에 한글 안 쓰기 등이야')

python3 fix_c2w_eqrules.py <입력.hwpx> <출력.hwpx>     (KATEX_DIR·CHROME 필요 — 바뀐 수식 폭을 KaTeX로 잼)

수식 하나씩:
  · 여집합 A^{c}·A^c·A^{C}·A^{rm C} → A^{∁}(4·5·6단원)
  · 조건제시법: 세로줄 `|`·LEFT | … RIGHT . → left|, 조건 속 한글은 수식 밖 글자로(eqstyle.split), "{"·"}"·left{·right} → LEFT {·RIGHT },
    나뉜 조각의 닫는 수식(left. it right}·"}"·`right}`) → it right
  · 수식 속 한글: 'x^2+y^2=1에서…'·'(단, k≠−1)'은 글자로 나눔, 'bold{ㄴ, ㄷ, ㄹ}'은 글자로,
    box{(가)}·BOX{대우} 같은 빈칸 상자 → 사각형(글상자) 안 글자(공통수학2 기본서·유형서 완성본처럼). cases 안 한글은 그대로(약속)
  · 대문자 집합 기호 SUBSET·NSUBSET·SIM·SMALLINTER·CUP·EMPTYSET → 소문자, 명제 화살표 앞뒤 빈칸(6·7단원)
  · rm 뒤 빈칸('rmA' → 'rm A'), 수·문자에 붙은 명령 띄움('16pi', '3sqrt', 'pir', 'cupB', 'oversqrt', '}over{')
  · 관계 기호 바로 뒤 음수 → it-('x<-1'이 x←1로 보이던 것 포함), 합의 줄임표, 쉼표 뒤 ~, 중괄호 짝
문단: 수식 바로 뒤 '이하·이상·미만·초과·또는·그리고' 앞 빈칸(eqstyle)
미주: 번호 뒤 첫 글자 자리에 ' 󰂼 '(본책 CLIMATH(c) 공통수학1과 같은 꼴), 93번 '정답' 글자는 지움
"""
import sys, os, re, html, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = os.path.join(os.path.dirname(HERE), "수식규칙", "hwp-equation-rules")
sys.path.insert(0, RULES)
import eqstyle                                  # noqa: E402
from eqmeasure import measure                   # noqa: E402

SRC, DST = sys.argv[1], sys.argv[2]
MARK = "󰂼"
HANG = re.compile(r"[가-힣ㄱ-ㅎ]")
LOWER = {"SUBSET": "subset", "NSUBSET": "nsubset", "SIM": "sim", "SMALLINTER": "cap", "CUP": "cup", "EMPTYSET": "emptyset"}
GLUE = r"(overline|bar|alpha|beta|gamma|delta|theta|omega|pi|pmatrix|sqrt|root|times|TIMES|over|leq|geq|LEQ|GEQ|cdot|CDOT|circ|CIRC|rarrow)"
STAT = {}


def bump(k, n=1):
    STAT[k] = STAT.get(k, 0) + n


def brace_depth(s):
    s = re.sub(r'"[^"]*"', " ", s)
    s = re.sub(r"\b(LEFT|RIGHT|left|right)\s*[{}|(\)\[\].]", " ", s)
    return s.count("{") - s.count("}")


def fix_lr(s):
    """조각에서 짝 없는 LEFT/RIGHT 괄호 → 보통 괄호(나눠서 짝이 끊긴 것)"""
    toks = list(re.finditer(r"\b(LEFT|RIGHT)\s*([({\[|.]|[)}\]])", s))
    stack, bad = [], set()
    for t in toks:
        if t.group(1) == "LEFT":
            stack.append(t)
        elif stack:
            stack.pop()
        else:
            bad.add(t)
    bad |= set(stack)
    for t in sorted(bad, key=lambda q: -q.start()):
        ch = t.group(2)
        rep = {"{": " lbrace ", "}": " rbrace ", ".": " "}.get(ch, ch)
        s = s[:t.start()] + rep + s[t.end():]
    return s


# 짝이 깨진 중괄호를 자동으로 맞추면 틀리는 것 — 사람이 고친 꼴
FIXED = {
    " |(2k+1)+(k-2)cdot(-2) -4|} oversqrt{(2k+1)^2 +(k-2) ^2}`": "{LEFT | (2k+1)+(k-2) cdot (-2) -4 RIGHT |} over {sqrt {(2k+1)^{2} +(k-2)^{2}}}`",
    "{geq} 2 root{(x-3)cdot 4 over x-3}}+3": "{geq} 2 sqrt {(x-3) cdot {4} over {x-3}} +3",
}


def simple(sc, sec):
    if sc in FIXED:
        bump("깨진 중괄호 손으로")
        return FIXED[sc]
    s = sc
    # 나뉜 조건제시법의 닫는 조각
    if re.fullmatch(r'[\s`~]*(?:"\}"|(?:left\s*\.\s*)?(?:it\s*)?right\s*\}?)[\s`~]*', s):
        bump("닫는 조각 it right")
        return "it right"
    m = re.fullmatch(r'[\s`~]*left\s*\.\s*(?:it\s*)?right\s*\}\s*\)(.*)', s)       # n( {x|…}) 의 닫는 조각
    if m:
        bump("닫는 조각 it right")
        return "it right )" + m.group(1)
    if sec in (3, 4, 5):                                           # 4·5·6단원 여집합
        s2 = re.sub(r"\^\s*\{\s*(?:rm\s*)?`?\s*[cC]\s*\}", "^{∁}", s)
        s2 = re.sub(r"\^\s*\{\s*[cC]\s*$", "^{∁}", s2)
        s2 = re.sub(r"\^\s*[cC](?![A-Za-z])", "^{∁}", s2)
        if s2 != s:
            bump("여집합 ∁")
        s = s2
    s = s.replace("", "|")
    s = s.replace('"{"', " LEFT { ").replace('"}"', " RIGHT } ")
    s = re.sub(r"(?<![A-Za-z])left\s*\{", "LEFT { ", s)
    s = re.sub(r"(?<![A-Za-z])right\s*\}", " RIGHT }", s)
    # LEFT { x LEFT | 조건 RIGHT . RIGHT } → LEFT { x left| 조건 RIGHT }
    s = re.sub(r"(LEFT\s*\{[^{}|]*?)\s*LEFT\s*\|\s*(.*?)\s*RIGHT\s*\.\s*(RIGHT\s*\})", r"\1 left| \2 \3", s)
    # LEFT { 원소 `|` 조건 → left|
    s = re.sub(r"(LEFT\s*\{(?:(?!LEFT|RIGHT|left|right|\|).)*?)[\s`~]*\|[\s`~]*", r"\1 left| ", s, count=1)
    # 끝의 짝 없는 'right'(닫는 중괄호를 빠뜨린 것) → RIGHT }
    if re.search(r"LEFT\s*\{", s) and len(re.findall(r"LEFT\s*\{", s)) > len(re.findall(r"RIGHT\s*\}", s)):
        s2 = re.sub(r"\s*(?<![A-Za-z])right[\s`~]*$", " RIGHT }", s)
        if s2 != s:
            bump("닫는 중괄호 보탬")
            s = s2
    # 나뉜 조각의 여는 수식 끝 'RIGHT .' 지움, n LEFT ( LEFT { x left| x → n( LEFT { …(닫는 괄호는 뒤 조각에)
    if re.search(r"LEFT\s*\{", s) and not re.search(r"RIGHT\s*\}", s):
        s = re.sub(r"\s*RIGHT\s*\.\s*$", "", s)
        s = re.sub(r"\bn\s*LEFT\s*\(\s*(?=LEFT\s*\{)", "n( ", s)
    s = eqstyle.simple(s)
    s = re.sub(r"\b(%s)\b" % "|".join(LOWER), lambda m: LOWER[m.group(1)], s)
    if sec in (5, 6):                                              # 6·7단원 명제 화살표
        s = re.sub(r"[\s`~]*\b(rarrow|RARROW)\b[\s`~]*", lambda m: "`` %s ``" % m.group(1), s)
    s = re.sub(r"(?<![A-Za-z])over(?=sqrt|root|LEFT|left)", "over ", s)
    s = re.sub(r"(?<![A-Za-z])(rm|RM)(?=[A-Za-z])", "rm ", s)
    s = re.sub(r"(?<![A-Za-z])bar(?=[A-Z])", "bar ", s)
    s = re.sub(r"(?<![A-Za-z\\])([0-9]+|[A-Za-z])" + GLUE + r"(?![A-Za-z])", r"\1 \2", s)
    s = re.sub(r"(?<![A-Za-z])pi(?=r\b)", "pi ", s)
    s = re.sub(r"(?<![A-Za-z])(cap|cup|subset|nsubset|notin)(?=[A-Za-z(])", r"\1 ", s)
    s = re.sub(r"\}\s*over(?![A-Za-z])", "} over", s)
    s = re.sub(r"(?<![A-Za-z])over(?=[0-9])", "over ", s)                 # 7over5 → 7 over 5
    s = re.sub(r"(?<![A-Za-z])(times|TIMES|cdot|CDOT)(?=[A-Za-z])(?!(?:es|ES|ot|OT))", r"\1 ", s)   # 3timesb
    s = re.sub(r"(?<![A-Za-z\\])([0-9]+|[A-Za-z])(times|TIMES|cdot|CDOT)(?= )", r"\1 \2", s)
    s = re.sub(r"(?<![A-Za-z])(triangle|therefore|THEREFORE)(?=[A-Za-z])", r"\1 ", s)   # rmtriangleOAP, THEREFOREk         # rmtriangleOAP
    s = re.sub(r"(?<![A-Za-z])it(?=[a-z](?![A-Za-z]))", "it ", s)         # ita → it a
    s = re.sub(r"\bover\s*\{", "over {", s)
    s = re.sub(r"(=|<|>|\bleq\b|\bgeq\b|\bLEQ\b|\bGEQ\b|\ble\b|\bge\b)[\s`~]*-(?=\s*[0-9A-Za-z({\\])", r"\1 it-", s)
    s = s.replace("2,~,3", "2,~3")
    if s.strip() in ("x,y", "a,b"):
        s = s.replace(",", ",~")
    d = brace_depth(s)
    if d > 0 and not (re.search(r"LEFT\s*\{", s) and not re.search(r"RIGHT\s*\}", s)):
        s = s.rstrip() + "}" * d
        bump("닫는 중괄호 보탬")
    elif d < 0:
        t = s.rstrip(" `~")
        k = 0
        while k < -d and t.endswith("}"):
            t, k = t[:-1].rstrip(), k + 1
        if k:
            s = t + s[len(s.rstrip(" `~")):]
            bump("남는 중괄호 뺌")
    return s


# 수식 속 한글 — 사람이 정한 나눔
MANUAL = {
    "x  ^{2} +y  ^{2} =1에서`x  ^{2} +y  ^{2} -1=0`": [("eq", "x^{2} +y^{2} =1"), ("t", "에서 "), ("eq", "x^{2} +y^{2} -1=0")],
    "(단,`k !=it-1)``` CDOTS  CDOTS `㉠`": [("t", "(단, "), ("eq", "k != it-1"), ("t", ")  "), ("eq", "CDOTS CDOTS"), ("t", " ㉠")],
    "(단,``k !=` -1)````` CDOTS  CDOTS `㉠`": [("t", "(단, "), ("eq", "k != it-1"), ("t", ")  "), ("eq", "CDOTS CDOTS"), ("t", " ㉠")],
    "bold{ㄴ,`` ㄷ,`` ㄹ": [("t", "ㄴ, ㄷ, ㄹ")],
}
BOXRE = re.compile(r"(\{\s*)?\b(?:box|BOX)\s*\{")


def box_split(s):
    """box{…한글…} → 사각형 조각. 수식은 앞뒤 조각으로"""
    out, pos = [], 0
    for m in list(BOXRE.finditer(s)):
        if m.start() < pos:
            continue
        i, d = m.end(), 1
        while i < len(s) and d:
            d += (s[i] == "{") - (s[i] == "}")
            i += 1
        inner = s[m.end():i - 1] if d == 0 else s[m.end():]
        end = i
        if m.group(1) and d == 0:                     # {BOX{…}} 겉 중괄호
            j = end
            while j < len(s) and s[j] in " `~":
                j += 1
            if j < len(s) and s[j] == "}":
                end = j + 1
        label = re.sub(r"\bLEFT\s*\(\s*(.*?)\s*RIGHT\s*\)", r"(\1)", inner)
        label = re.sub(r"[`~\s]+", " ", label).strip()
        if not HANG.search(label):
            continue
        out.append(("eq", s[pos:m.start()]))
        out.append(("box", label))
        pos = end
    if not out:
        return None
    out.append(("eq", s[pos:]))
    res = []
    for k, v in out:
        if k == "eq":
            v = fix_lr(v).strip(" `~")
            if not v:
                continue
            if brace_depth(v) > 0:
                v += "}" * brace_depth(v)
        res.append((k, v))
    return res


def plan_script(sc, sec):
    if sc in MANUAL:
        bump("수식 속 한글 → 글자")
        return MANUAL[sc]
    s = simple(sc, sec)
    if HANG.search(s):
        if re.search(r"\b(?:box|BOX)\s*\{", s):
            p = box_split(s)
            if p:
                bump("빈칸 상자 → 사각형", sum(1 for k, _ in p if k == "box"))
                return p
        p = eqstyle.split(s)
        if p:
            # 닫는 조각이 'RIGHT } ,'처럼 쉼표를 달고 있으면 → 'it right' + 글자 ', '
            m = re.fullmatch(r"\s*RIGHT\s*\}\s*([,.])\s*", p[-1][1]) if p[-1][0] == "eq" else None
            if m:
                p = p[:-1]
                if p and p[-1][0] == "t":
                    p[-1] = ("t", p[-1][1].rstrip())
                p += [("eq", "it right"), ("t", m.group(1) + " ")]
            bump("조건 속 한글 → 글자")
            return p
    return s


# ---------------------------------------------------------------- hwpx
z = zipfile.ZipFile(SRC)
NAMES = z.namelist()
files = {n: z.read(n) for n in NAMES}
EQPAT = re.compile(r"<hp:equation\b[^>]*>.*?</hp:equation>", re.S)
SCPAT = re.compile(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", re.S)

plans = {}
for s in range(11):
    x = files["Contents/section%d.xml" % s].decode("utf-8")
    pl = []
    for m in EQPAT.finditer(x):
        sm = SCPAT.search(m.group(0))
        if not sm:
            continue
        sc = html.unescape(sm.group(2))
        new = plan_script(sc, s)
        if new != sc:
            pl.append((m.start(), m.end(), sm, sc, new))
    plans[s] = (x, pl)
if os.environ.get("PAIRS"):                       # 검토용: 단원 | 옛 수식 ==> 새 수식
    with open(os.environ["PAIRS"], "w", encoding="utf-8") as f:
        for s, (x, pl) in plans.items():
            for *_, sc, new in pl:
                f.write("%d | %s   ==>   %s\n" % (s, sc, new))

# 크기: 고친 수식은 옛 폭 × (새 KaTeX 폭 / 옛 KaTeX 폭), 나눈 조각은 eqstyle.sizes(KaTeX 절대값)
olds = set()
for s, (x, pl) in plans.items():
    for _, _, _, sc, new in pl:
        if isinstance(new, str):
            olds.add(sc)
            olds.add(new)
olds = sorted(olds)
res, _ = measure(olds)
MW = {sc: (r[0] if not r[3] and r[0] > 0 else 0.6 * len(sc) * 10) for sc, r in zip(olds, res)}
pieces = sorted({v for s, (x, pl) in plans.items() for *_, new in pl if isinstance(new, list) for k, v in new if k == "eq"})
EQ = eqstyle.sizes(pieces) if pieces else {}

head = files["Contents/header.xml"].decode("utf-8")
PP_CENTER = "2"
assert re.search(r'<hh:paraPr id="2"[^>]*>.*?horizontal="CENTER"', head, re.S)
NID = [1800000000]


def nid():
    NID[0] += 1
    return NID[0]


def rect(label, cp):
    w = sum(1000 if HANG.search(c) else 500 for c in label) + 1118     # 서식샘플 (가) 상자 3118×1133
    hgt = 1133
    i1, i2 = nid(), nid()
    return ('<hp:rect id="%d" zOrder="0" numberingType="PICTURE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" '
            'href="" groupLevel="0" instid="%d" ratio="0"><hp:offset x="0" y="0"/><hp:orgSz width="%d" height="%d"/><hp:curSz width="%d" height="%d"/>'
            '<hp:flip horizontal="0" vertical="0"/><hp:rotationInfo angle="0" centerX="%d" centerY="%d" rotateimage="1"/>'
            '<hp:renderingInfo><hc:transMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/><hc:scaMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/>'
            '<hc:rotMatrix e1="1" e2="0" e3="0" e4="0" e5="1" e6="0"/></hp:renderingInfo>'
            '<hp:lineShape color="#000000" width="33" style="SOLID" endCap="FLAT" headStyle="NORMAL" tailStyle="NORMAL" headfill="1" tailfill="1" '
            'headSz="MEDIUM_MEDIUM" tailSz="MEDIUM_MEDIUM" outlineStyle="NORMAL" alpha="0"/>'
            '<hc:fillBrush><hc:winBrush faceColor="#FFFFFF" hatchColor="#000000" alpha="0"/></hc:fillBrush>'
            '<hp:shadow type="NONE" color="#B2B2B2" offsetX="0" offsetY="0" alpha="0"/>'
            '<hp:drawText lastWidth="%d" name="" editable="0"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" '
            'linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'
            '<hp:p id="2147483648" paraPrIDRef="%s" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="%s"><hp:t>%s</hp:t></hp:run></hp:p>'
            '</hp:subList><hp:textMargin left="0" right="0" top="0" bottom="0"/></hp:drawText>'
            '<hc:pt0 x="0" y="0"/><hc:pt1 x="%d" y="0"/><hc:pt2 x="%d" y="%d"/><hc:pt3 x="0" y="%d"/>'
            '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
            '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="0" allowOverlap="1" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" '
            'vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="0" right="0" top="0" bottom="0"/>'
            '<hp:shapeComment>사각형입니다.</hp:shapeComment></hp:rect>'
            % (i1, i2, w, hgt, w, hgt, w // 2, hgt // 2, w, PP_CENTER, cp, html.escape(label, quote=False), w, w, hgt, hgt, w, hgt))


for s, (x, pl) in plans.items():
    out, last = [], 0
    for a, b, sm, sc, new in pl:
        out.append(x[last:a])
        el = x[a:b]
        if isinstance(new, str):
            k = MW[new] / MW[sc] if MW[sc] else 1
            el = re.sub(r'(<hp:sz\b[^>]*\bwidth=")(\d+)(")', lambda q: q.group(1) + str(max(300, int(int(q.group(2)) * k))) + q.group(3), el, count=1)
            s2 = SCPAT.search(el)
            el = el[:s2.start(2)] + eqstyle.esc(new) + el[s2.end(2):]
            out.append(el)
            bump("고친 수식")
        else:
            cp = re.findall(r'<hp:run charPrIDRef="(\d+)"', x[:a])[-1]
            parts = []
            for kk, v in new:
                if kk == "t":
                    parts.append("<hp:t>%s</hp:t>" % eqstyle.esc(v))
                elif kk == "box":
                    parts.append(rect(v, cp))
                else:
                    W, H, BL = EQ[v]
                    e = re.sub(r'(<hp:equation\b[^>]*\bid=")\d+(")', lambda q: q.group(1) + str(nid()) + q.group(2), el, count=1)
                    e = re.sub(r'(<hp:equation\b[^>]*\bbaseLine=")\d+(")', lambda q: q.group(1) + str(BL) + q.group(2), e, count=1)
                    e = re.sub(r'(<hp:sz\b[^>]*\bwidth=")\d+(")', lambda q: q.group(1) + str(W) + q.group(2), e, count=1)
                    e = re.sub(r'(<hp:sz\b[^>]*\bheight=")\d+(")', lambda q: q.group(1) + str(H) + q.group(2), e, count=1)
                    s2 = SCPAT.search(e)
                    e = e[:s2.start()] + "<hp:script>" + eqstyle.esc(v) + "</hp:script>" + e[s2.end():]
                    parts.append(e)
            out.append("".join(parts))
            bump("나눈 수식")
        last = b
    out.append(x[last:])
    x = "".join(out)
    x, k = eqstyle.SPACE.subn(lambda m: m.group(1) + " " + m.group(2), x)
    bump("수식 뒤 빈칸", k)

    # 미주 정답 앞 '󰂼'
    def mark(m):
        rest = m.group(2)
        mm = re.match(r"<hp:t>[ 　]*(?:정답[ 　]*)?", rest)
        if mm and not rest.startswith("<hp:t/>"):
            return m.group(1) + "<hp:t> %s " % MARK + rest[mm.end():]
        if rest.startswith("</hp:run>"):                 # 번호 뒤 바로 다음 묶음(run)으로 → 표시를 번호 묶음에 넣고 다음 묶음 앞 빈칸 지움
            nxt = re.sub(r"^(</hp:run><hp:run\b[^>]*>)<hp:t>[ 　]*</hp:t>", r"\1", rest)
            nxt = re.sub(r"^(</hp:run><hp:run\b[^>]*>)<hp:t>[ 　]+", r"\1<hp:t>", nxt)
            return m.group(1) + "<hp:t> %s </hp:t>" % MARK + nxt
        return m.group(1) + "<hp:t> %s </hp:t>" % MARK + rest
    x, k = re.subn(r'(<hp:autoNum num="\d+" numType="ENDNOTE">.*?</hp:autoNum></hp:ctrl>)(<hp:t>[^<]*|<hp:t/>|</hp:run>|<hp:equation)', mark, x, flags=re.S)
    bump("정답 표시 󰂼", k)
    # 표시 뒤에 남은 빈 글자 묶음·앞 빈칸 정리(표시가 빈칸을 품고 있으므로)
    #   (번호 묶음 뒤 다른 글자 모양 묶음으로 넘어가도: '</hp:run><hp:run …><hp:t>  </hp:t>' 등)
    BL = r"(?:<hp:t/>|<hp:t>[ 　]*</hp:t>)"
    RB = r"</hp:run><hp:run\b[^>]*>"
    def tidy(m):
        seg = re.sub(BL, "", m.group(2))
        return m.group(1) + seg
    x = re.sub(r"(<hp:t> %s </hp:t>)((?:%s|%s)+)" % (MARK, BL, RB), tidy, x)
    x = re.sub(r"(<hp:t> %s </hp:t>(?:%s)*)<hp:t>[ 　]+" % (MARK, RB), r"\1<hp:t>", x)
    x = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", x, flags=re.S)
    files["Contents/section%d.xml" % s] = x.encode("utf-8")

with zipfile.ZipFile(DST, "w") as w:
    for n in NAMES:
        info = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(info, files[n])
for k, v in STAT.items():
    print(k, v)
print("->", DST)
