# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 1~4·6단원 완성본 점검 뒤 고침 (2026-12-11).
python fix_m_review.py            (CLIMATH_m/대수 의 1·2·3·4·6단원을 제자리에서 고침)
- 사용자: '대수(M)완성본들이니 수정할 사항 확인하기' → 확인 목록 → '응 다 고쳐줘'.
- 고칠 곳마다 바뀌는 개수를 맞춰 보고(다르면 멈춤).
- 바꾼 수식은 폭이 거의 같은 고침(괄호 짝, bold 벗김, ldots→cdots, DEG→°, '<-'→'< it-', |…|→left| right|)이라
  한글이 정한 크기를 그대로 둔다. 새로 쪼갠 수식(6단원 60번 '단,', 63번 '약')만 크기를 넣는다.
"""
import re, sys, os, zipfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "CLIMATH_m", "대수")
SC = re.compile(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", re.S)
EQ = re.compile(r"<hp:equation\b[^>]*>.*?</hp:equation>", re.S)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- 모든 수식에 거는 고침
_CD = r"\s*`*\s*(?:(?:it|IT)\s*)?(?i:cdots)(?:\s*(?:it|IT))?\s*`*\s*"
CDOTS_PLUS = re.compile(r"([+-])" + _CD + r"(?:([+-])|$)")


def cdots_plus(s):
    """합의 줄임표 → '+ it CDOTS it +'(부호는 그대로, 식 끝이면 '+ it CDOTS')"""
    return CDOTS_PLUS.sub(lambda m: m.group(1) + " it CDOTS" + (" it " + m.group(2) if m.group(2) else ""), s)


def generic(sc):
    s = sc
    s = re.sub(r"<\s*-(?!>)", "< it-", s)                 # '<-'는 ←로 보임
    s = re.sub(r"\s*\bDEG\b", " °", s)                     # 각도
    s = re.sub(r"\bldots\b", "cdots", s)                   # 줄임표
    s = cdots_plus(s)   # 합의 줄임표: +cdots+, + cdots +, +` CDOTS `+, + it cdotsit + 등 → + it CDOTS it +
    s = re.sub(r"\bbold\s*", "", s)                        # bold 벗김(뒤 {}는 보이지 않는 묶음)
    s = re.sub(r"\bleft\s*\{", "LEFT {", s)                # 보이는 중괄호
    s = re.sub(r"\bright\s*\}", "RIGHT }", s)
    s = re.sub(r"`\|`", "` left| `", s)                    # 조건제시법 세로줄
    return s


# ---------------------------------------------------------------- 수식 하나씩 (원래 script, 고친 script, 개수)
EXACT = {
    "1. 지수.hwpx": [
        ("bold{a^x +a^{-x}}", "{a^x +a^{-x}}", 1),
        ("=2^{ sqrt { 2}-1}times2^{ sqrt { 3 }- sqrt { 2}}times2^{ sqrt { 4}- sqrt { 3}}times`cdots`}times2^{ sqrt { 49}- sqrt { 48}}",
         "=2^{ sqrt { 2}-1}times2^{ sqrt { 3 }- sqrt { 2}}times2^{ sqrt { 4}- sqrt { 3}}times`cdots`times2^{ sqrt { 49}- sqrt { 48}}", 1),
        ("=2^{ LEFT ( sqrt { 2}-1 RIGHT )+ LEFT ( sqrt { 3}- sqrt { 2} RIGHT )+ LEFT ( sqrt { 4}- sqrt { 3} RIGHT )+`cdots`+ LEFT ( sqrt { 49}- sqrt { 48} RIGHT )",
         "=2^{ LEFT ( sqrt { 2}-1 RIGHT )+ LEFT ( sqrt { 3}- sqrt { 2} RIGHT )+ LEFT ( sqrt { 4}- sqrt { 3} RIGHT )+`cdots`+ LEFT ( sqrt { 49}- sqrt { 48} RIGHT )}", 1),
        ("a_n = 2^ { 1over { sqrt { n+1}+ sqrt { n}}", "a_n = 2^ { 1 over { sqrt { n+1}+ sqrt { n}}}", 1),
        ("{{ overline {rm BC}} ^2}} over {overline {rm AB}} = {2^{{11} over {3}}} over {3 times 2^{{1} over {3}}} = {2^{{10} over {3}}} over {3}",
         "{{ overline {rm BC}} ^2} over {overline {rm AB}} = {2^{{11} over {3}}} over {3 times 2^{{1} over {3}}} = {2^{{10} over {3}}} over {3}", 1),
        ("A= cases{ x left | {6} over {x}", "A= LEFT { x left| {6} over {x}", 1),
        ("left |x right| != 1 pile{it#it} right}", "left| x right| != 1 pile{it#it} RIGHT }", 1),
        ("B=left{ left|yz right| left | y in A,~z in A rbrace", "B= LEFT { left| yz right| left| y in A,~z in A RIGHT }", 1),
        ("|A-B|+|B-C|+|C-A|", "left| A-B right| + left| B-C right| + left| C-A right|", 1),
        ("|n|<=100", "left| n right| <=100", 1),
        ("|S|=|-51|=51", "left| S right| = left| -51 right| =51", 1),
        ("|x| != 1", "left| x right| != 1", 1),
        ("|yz|", "left| yz right|", 1),
    ],
    "2. 로그.hwpx": [
        ("2log _{2} a+log _{2} {a} over {3} -4log _{2} root {4} of {a}}=3",
         "2log _{2} a+log _{2} {a} over {3} -4log _{2} root {4} of {a}=3", 1),
    ],
    "3. 지수함수.hwpx": [],
    "4. 로그함수.hwpx": [
        ("f left ( y over x right ) = { f(y)} over {f(x)", "f left ( y over x right ) = { f(y)} over {f(x)}", 1),
        ("B} =  log _b` c", "{B} =  log _b` c", 1),
        ("C} =  log  _c ` a", "{C} =  log  _c ` a", 1),
        ("bold{ log_a `{x }", "log_a `{x }", 1),
        ("f(x)= 3^{logx} x ^{log3} -2 times3^{log100x", "f(x)= 3^{logx} x ^{log3} -2 times3^{log100x}", 1),
        ("g(x)=x^{log_2 x -4", "g(x)=x^{log_2 x -4}", 1),
        ("f(x)=1 +|`2x-1`|", "f(x)=1 + left| 2x-1 right|", 1),
    ],
    "6. 삼각함수의 그래프.hwpx": [
        ("rmM=|``-4``|-1=3,", "rmM= left| -4 right| -1=3,", 1),
        ("|``-1``|+3=4", "left| -1 right| +3=4", 1),
        ("-|``-1``|+3=2", "- left| -1 right| +3=2", 1),
    ],
}

# ---------------------------------------------------------------- 글자 고침 (XML 그대로, 개수)
TEXT = {
    "1. 지수.hwpx": [],
    "2. 로그.hwpx": [("<hp:t> 1정답] ", "<hp:t> [정답] ", 1), ("<hp:t> 정답 ", "<hp:t> [정답] ", 4)],
    "3. 지수함수.hwpx": [],
    "4. 로그함수.hwpx": [("<hp:t> 정답 ", "<hp:t> [정답] ", 9), ("<hp:t> 구하시오</hp:t>", "<hp:t> 구하시오.</hp:t>", 1)],
    "6. 삼각함수의 그래프.hwpx": [("<hp:t> 정답 ", "<hp:t> [정답] ", 2), ("<hp:t>단. </hp:t>", "<hp:t>단, </hp:t>", 1)],
}


def eq_with(e, script, W=None, H=None, BL=None, newid=None):
    e = SC.sub(lambda m: m.group(1) + esc(script) + m.group(3), e, count=1)
    if W is not None:
        e = re.sub(r'(<hp:sz width=")\d+(" widthRelTo="ABSOLUTE" height=")\d+', lambda q: "%s%d%s%d" % (q.group(1), W, q.group(2), H), e, count=1)
        e = re.sub(r'baseLine="\d+"', 'baseLine="%d"' % BL, e, count=1)
    if newid is not None:
        e = re.sub(r'<hp:equation id="\d+"', '<hp:equation id="%d"' % newid, e, count=1)
    return e


def split_eqs(s):
    """6단원: 수식 속 한글을 글자로 뺌. 12번과 같은 꼴 'LEFT ( pile{it#it}' + '단, ' + 수식."""
    ids = [int(i) for i in re.findall(r'<hp:equation id="(\d+)"', s)]
    nid = max(ids) + 1
    # 60번
    m = [e for e in EQ.findall(s) if html.unescape(SC.search(e).group(2)) == "LEFT ( 단,~0 le x le {pi} over {2} RIGHT )"]
    assert len(m) == 1, len(m)
    e = m[0]
    a = eq_with(e, "LEFT (  pile{it#it}", 375, 2365, 67)
    b = eq_with(e, "0 le x le {pi} over {2} RIGHT )", 6050, 2580, 65, nid)
    s = s.replace(e, a + "<hp:t>단, </hp:t>" + b, 1)
    # 63번 해설
    m = [e for e in EQ.findall(s) if html.unescape(SC.search(e).group(2)) == "(약~0.72)"]
    assert len(m) == 1, len(m)
    e = m[0]
    s = s.replace(e, "<hp:t>(약 </hp:t>" + eq_with(e, "0.72", 1767, 1125, 85, nid + 1) + "<hp:t>)</hp:t>", 1)
    return s


def run(name):
    path = os.path.join(ROOT, name)
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    files = {i.filename: z.read(i.filename) for i in infos}
    z.close()
    s = files["Contents/section0.xml"].decode("utf-8")
    cnt = {old: 0 for old, new, n in EXACT[name]}
    table = {old: new for old, new, n in EXACT[name]}
    changed = [0]

    def f(m):
        sc = html.unescape(m.group(2))
        new = sc
        if sc.strip() in table:
            cnt[sc.strip()] += 1
            new = table[sc.strip()]
        new = generic(new)
        if new != sc:
            changed[0] += 1
            return m.group(1) + esc(new) + m.group(3)
        return m.group(0)
    s = SC.sub(f, s)
    for old, new, n in EXACT[name]:
        if cnt[old] != n:
            raise SystemExit("%s: %r 바뀐 개수 %d (예상 %d)" % (name, old[:50], cnt[old], n))
    for old, new, n in TEXT[name]:
        k = s.count(old)
        if k != n:
            raise SystemExit("%s: %r 개수 %d (예상 %d)" % (name, old, k, n))
        s = s.replace(old, new)
    if name.startswith("6."):
        s = split_eqs(s)
    files["Contents/section0.xml"] = s.encode("utf-8")
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w") as w:
        for i in infos:
            w.writestr(i, files[i.filename])
    os.replace(tmp, path)
    print("%s: 수식 %d개 고침" % (name, changed[0]))


if __name__ == "__main__":
    for n in EXACT:
        run(n)
