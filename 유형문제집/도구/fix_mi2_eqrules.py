# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 단원 hwpx를 수식 약속(수식규칙/hwp-equation-rules/SKILL.md)대로 고치기 (2026-12-14).
python 도구/fix_mi2_eqrules.py 입력.hwpx 출력.hwpx
"""
import sys, re, html, zipfile, collections
CNT = collections.Counter()

def bal(s):
    """괄호 기호(LEFT { 등)를 뺀 { } 짝: 남는 '}'는 지우고, 모자란 '}'는 끝에 더함(한글은 끝까지 묶음으로 봄 → 보이는 모양 같음)"""
    out, d, i = [], 0, 0
    toks = re.split(r"(\b(?:LEFT|RIGHT|left|right)\s*[{}|(\)\[\].])", s)
    for k, t in enumerate(toks):
        if k % 2:
            out.append(t); continue
        buf = []
        for ch in t:
            if ch == "{": d += 1
            elif ch == "}":
                if d == 0:
                    CNT["남는 } 지움"] += 1; continue
                d -= 1
            buf.append(ch)
        out.append("".join(buf))
    if d > 0:
        CNT["모자란 } 더함"] += 1
    return "".join(out).rstrip() + "}" * d if d > 0 else "".join(out)

PFX = ("therefore", "THEREFORE", "times", "TIMES", "sqrt", "cdots", "CDOTS", "lim", "log", "it", "rm")
KEEP = {"therefore", "THEREFORE", "times", "TIMES", "sqrt", "cdots", "CDOTS", "lim", "log", "inf", "INF", "over", "rarrow", "LEFT", "RIGHT",
        "left", "right", "alpha", "beta", "leq", "geq", "sum", "overline", "root", "cases", "VDOTS", "from", "cdot", "Sqrt", "OAB"}
def split_glued(m):
    w = m.group(0)
    if w in KEEP:
        return w
    for p in sorted(PFX, key=len, reverse=True):
        if w.startswith(p) and len(w) > len(p):
            CNT["붙여 쓴 명령 나눔"] += 1
            rest = w[len(p):]
            return p + " " + (split_glued(re.match(r".*", rest)) if len(rest) >= 3 else rest)
    return w

HAND = {  # 손으로 고친 식(원본 → 고친 것)
    "=100lim_{n rarrow inf}{left{{root{n^{2}+3n+1}-(n+1)right": "=100 lim _{n `rarrow `inf} LEFT { sqrt {n^{2}+3n+1}-(n+1) RIGHT }",
    "=100lim_{n rarrow inf}{{left{{root{n^{2}+3n+1}-(n+1)right}}left{root{n^{2}+3n+1}+(n+1)right}}over{root{n^{2}+3n+1}+(n+1)":
        "=100 lim _{n `rarrow `inf} {LEFT { sqrt {n^{2}+3n+1}-(n+1) RIGHT } LEFT { sqrt {n^{2}+3n+1}+(n+1) RIGHT }} over {sqrt {n^{2}+3n+1}+(n+1)}",
    "=100lim_{n rarrow inf}{{n}over{{root{n^{2}+3n+1}+(n+1)}}": "=100 lim _{n `rarrow `inf} {n} over {sqrt {n^{2}+3n+1}+(n+1)}",
    "=100lim_{n rarrow inf}{{1}over{root{1+{3}over{n}+{1}over{n^{2}}}+1+{1}over{n":
        "=100 lim _{n `rarrow `inf} {1} over {sqrt {1+{3} over {n}+{1} over {n^{2}}}+1+{1} over {n}}",
}
def fix(s0):
    if s0 in HAND:
        CNT["손으로 고침"] += 1
        return HAND[s0]
    s = s0
    s = re.sub(r"\broot\s*\{(?![^{}]*\}\s*of\b)", "sqrt {", s)   # 'root {3} of {x}'(거듭제곱근)는 그대로
    # 극한 아래 화살표: lim _{n `rarrow `inf}
    s = re.sub(r"lim\s*(?:_|from)\s*\{\s*n\s*`*\s*(?:->|rarrow)\s*`*\s*(?:INF|inf|n)?\s*\}", "lim _{n `rarrow `inf}", s)
    s = re.sub(r"\bn\s*`+\s*->\s*`+\s*INF\b", "n `rarrow `inf", s)              # 'n` -> ` INF'
    s = re.sub(r"(a\s*_\{n\})\s*`+\s*->\s*`+\s*alpha", r"\1 `rarrow `alpha", s)
    # 선분: bar{AB_{n}} → overline {rm AB_{it n}}
    def seg(m):
        t = m.group(1)
        if "rm" not in t:
            t = "rm " + re.sub(r"_\{\s*([a-z])\s*\}", r"_{it \1}", t)
        CNT["선분 overline"] += 1
        return "overline {" + t + "}"
    s = re.sub(r"\b(?:bar|BAR)\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", seg, s)
    if "cases" not in s and re.search(r"overline|\bn:48", s):                 # 비: 쌍점 앞뒤 `
        s = re.sub(r"\s*`?:`?\s*", "`:`", s)
    s = re.sub(r"\bRight\b", "right", s); s = re.sub(r"\bSqrt\b", "sqrt", s)
    # bold 빼기
    s = re.sub(r"\bbold\s*", "", s)
    # 조건제시법·수열 괄호
    s = re.sub(r"\bleft\s*\{", "LEFT {", s)
    s = re.sub(r"\b[Rr]ight\s*\}", "RIGHT }", s)
    # '<-' → '< it-'
    s = re.sub(r"<\s*-(?!>)", "< it-", s)
    s = re.sub(r'"\{"\s*(.*?)\s*"\}"', r"LEFT { \1 RIGHT }", s)         # '"{"a_n"}"'
    s = re.sub(r"\bGEQ\b", "geq", s); s = re.sub(r"\bLEQ\b", "leq", s)
    # 부등호 <= >= → leq geq
    s = re.sub(r"<=", " leq ", s); s = re.sub(r">=", " geq ", s)
    # 관계 기호 뒤 음수 it-
    s = re.sub(r"(=|<|>|\bleq\b|\bgeq\b)\s*-\s*(?=[0-9A-Za-z({])", r"\1 it-", s)
    # 합의 줄임표
    s = re.sub(r"\+\s*(CDOTS|cdots)\s*\+", r"+ it \1 it +", s)
    s = re.sub(r"\+\s*it\s+it\s+", "+ it ", s)
    # 분수 over 앞뒤 빈칸
    s = re.sub(r"\s*(?<![A-Za-z])over(?!line|brace|lap)\s*", " over ", s)
    s = re.sub(r"(?<![}\w^_])([A-Za-z]_\{[^{}]*\}) over ", r"{\1} over ", s)   # 'S_{n} over' → '{S_{n}} over'
    # 붙여 쓴 명령
    s = re.sub(r"(?<![A-Za-z\\])([0-9]+|[A-Za-z])(alpha|beta|gamma|theta|times|TIMES|sqrt|leq|geq|lim)(?![a-z])", r"\1 \2", s)
    s = re.sub(r"[A-Za-z]{3,}", split_glued, s)
    # 절댓값 |…| → left| … right|
    bare = [m.start() for m in re.finditer(r"(?<![A-Za-z])\|", s) if not re.search(r"\b(left|right|LEFT|RIGHT)\s*$", s[:m.start()])]
    if bare and len(bare) % 2 == 0:
        for k, p in reversed(list(enumerate(bare))):
            s = s[:p] + ("left| " if k % 2 == 0 else " right|") + s[p + 1:]
        CNT["절댓값"] += 1
    s = re.sub(r"([0-9])(right|RIGHT)\b", r"\1 \2", s)
    s = re.sub(r"\b(times|TIMES)(?=[0-9A-Za-z])", r"\1 ", s)
    s = bal(s)
    return s

if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    z = zipfile.ZipFile(src)
    x = z.read("Contents/section0.xml").decode("utf-8")
    def rep(m):
        a = html.unescape(m.group(2)); b = fix(a)
        if a != b: CNT["고친 수식"] += 1
        return m.group(1) + html.escape(b, quote=False) + m.group(3)
    x = re.sub(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", rep, x, flags=re.S)

    # 미주 첫 줄(정답 줄): ' 정답 ', 굴림 11pt 보통(charPr 61), 문단 모양 0 — 대부분의 미주와 같게
    def en(m):
        s = m.group(0)
        i = s.find("<hp:p ", s.find("<hp:subList")); j = s.find("</hp:p>", i)
        a = s[i:j]
        b = re.sub(r'charPrIDRef="(64|24)"', 'charPrIDRef="61"', a)
        b = re.sub(r'^(<hp:p [^>]*paraPrIDRef=")(65|75)"', r'\g<1>0"', b)
        b = re.sub(r"<hp:t>\s*답\.\s*", "<hp:t> 정답 ", b, count=1)
        b = re.sub(r"<hp:t> 정답\s+", "<hp:t> 정답 ", b, count=1)
        if a != b: CNT["정답 줄"] += 1
        return s[:i] + b + s[j:]
    x = re.sub(r"<hp:endNote\b.*?</hp:endNote>", en, x, flags=re.S)
    CNT["구하여라"] = x.count("구하여라"); x = x.replace("구하여라", "구하시오")
    # 수식 바로 뒤 '또는' 등 앞 빈칸
    x, n = re.subn(r"(</hp:equation>(?:</hp:run><hp:run\b[^>]*>)?<hp:t>)(이하|이상|미만|초과|또는|그리고)", r"\1 \2", x)
    CNT["수식 뒤 빈칸"] = n

    zo = zipfile.ZipFile(dst, "w")
    for it in z.infolist():
        d = x.encode("utf-8") if it.filename == "Contents/section0.xml" else z.read(it.filename)
        zo.writestr(it, d, compress_type=it.compress_type)
    zo.close()
    print(dict(CNT))
