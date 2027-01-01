# -*- coding: utf-8 -*-
"""워크북 문항 글의 짧은 수식 표기 → 한글 수식 스크립트.  글 속 $…$ 안에서만 바꾼다.
  @n{…} lim(n→∞)   @[x→0+]{…} lim   Σn 급수(n=1~∞)   Σ{k=1}{n} 합   ∫{a}{b} 정적분   ∫ 부정적분
  \\f{a}{b} 분수   √{a}   (( )) 큰 괄호 LEFT ( RIGHT )   ⟦ ⟧ 큰 중괄호   abs(x) 절댓값   ov(AB) 선분   ∠(ABC)   pt(A) 점 이름  pt(A,n) A_n
"""
import re
GREEK = False                                   # 참이면 sin theta → sin `theta (CLIMATH(c) 워크북)

SY = [("∴", " therefore "), ("×", " TIMES "), ("≤", " leq "), ("≥", " geq "), ("≠", " != "), ("∞", " inf "), ("→", " `rarrow` "), ("θ", " theta "), ("π", " pi "),
      ("α", " alpha "), ("β", " beta "), ("γ", " gamma "), ("…", " it cdots it "), ("√", " sqrt "), ("±", " +- "), ("∘", " circ "), ("⟦", " LEFT { "), ("⟧", " RIGHT } "),
      ("⦅", " LEFT ( "), ("⦆", " RIGHT ) ")]


def _big(s):
    """'((' 가 바로 이어진 '))' 로 닫힐 때만 큰 괄호로. f((x)) 처럼 (( 안쪽 괄호가 먼저 닫히면 그대로"""
    st = []; m = {}
    for i, c in enumerate(s):
        if c == "(": st.append(i)
        elif c == ")" and st: m[st.pop()] = i
    out = list(s)
    for i in sorted(m):
        if i + 1 in m and m[i + 1] == m[i] - 1 and out[i] == "(":
            out[i] = "⦅"; out[i + 1] = ""; out[m[i + 1]] = "⦆"; out[m[i]] = ""
    return "".join(out)


def _grp(s, i):
    d = 0
    for j in range(i, len(s)):
        d += s[j] == "{"
        d -= s[j] == "}"
        if d == 0:
            return j + 1
    raise ValueError("괄호 짝: " + s)


def _frac(s):
    while "\\f{" in s:
        i = s.rindex("\\f{")
        a = _grp(s, i + 2)
        assert s[a] == "{", s
        b = _grp(s, a)
        s = s[:i] + " " + s[i + 2:a] + " over " + s[a:b] + " " + s[b:]
    return s


def nm(x):
    """점 이름 줄: OP_1P_2 → rm OP_{it 1} rm P_{it 2}"""
    return "rm " + re.sub(r"_(\w)", lambda m: "_{%s}" % (m.group(1) if m.group(1).isdigit() else "it " + m.group(1)), re.sub(r"_(\w)(?=[A-Z])", r"_\1 rm ", x))


def eq(s):
    s = _frac(_big(s))
    s = re.sub(r"@n(?![a-z])", " lim _{n→∞} ", s)
    s = re.sub(r"@\[([^\]]*)\]", lambda m: " lim _{" + m.group(1) + "} ", s)
    s = re.sub(r"Σn(?![a-z=])", " sum _{n=1} ^{∞} ", s)
    s = re.sub(r"Σ\{([^{}]*)\}\{([^{}]*)\}", r" sum _{\1} ^{\2} ", s)
    s = re.sub(r"∫\{", " int _{", s)
    s = re.sub(r"(int _\{[^{}]*(?:\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}[^{}]*)*\})\{", r"\1 ^{", s)
    s = s.replace("∫", " int ")
    for _ in range(3):
        s = re.sub(r"abs\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\)", r" left| \1 right| ", s)
    s = re.sub(r"ov\((\w+'?)\)", lambda m: " {overline {%s}} " % nm(m.group(1)), s)
    s = re.sub(r"∠\((\w+)\)", lambda m: " angle {%s} " % nm(m.group(1)), s)
    s = re.sub(r"pt\((\w)\)", r" rm \1 it ", s)
    s = re.sub(r"pt\((\w),([^)]*)\)", lambda m: " rm %s _{%s} it " % (m.group(1), m.group(2) if m.group(2).isdigit() else "it " + m.group(2)), s)
    for a, b in SY:
        s = s.replace(a, b)
    s = re.sub(r"\^(\w)", r"^{\1}", s)
    s = re.sub(r"_(\w)", r"_{\1}", s)
    s = re.sub(r"(?<=[^\s{])([\^_])\{", r" \1{", s)
    s = re.sub(r"([A-Za-z)}])''", r"\1 prime prime ", s)
    s = re.sub(r"([A-Za-z)}])'", r"\1 prime ", s)
    s = re.sub(r"(?<=[\w)}])(?=(?:ln|sin|cos|tan|sec|csc|cot|log)\b)", " ", s)          # xln x → x ln x
    s = re.sub(r"\b(sin|cos|tan|sec|csc|cot|ln|log)( _\{[^{}]*\}| \^\{[^{}]*\})? (?=(?:[a-zA-Z]|\d))(?!(?:over|TIMES|LEFT|left|RIGHT|sqrt)\b)", lambda m: m.group(1) + (m.group(2) or "") + " `", s)
    if GREEK: s = re.sub(r"\b(sin|cos|tan|sec|csc|cot|ln|log)( _\{[^{}]*\}| \^\{[^{}]*\})? +(?=(?:alpha|beta|theta|pi)\b)", lambda m: m.group(1) + (m.group(2) or "") + " `", s)
    s = re.sub(r"(=|<|>|leq|geq)\s*-(?=\s*[\w({])", r"\1 it -", s)
    s = re.sub(r"\s*,\s*(?=\S)", ",~", s)
    s = re.sub(r"_\{it ([^{}]*)\}\s*(?=[A-Z](?![A-Z]{2}))", r"_{it \1} rm ", s)       # A_nB_n: 둘째 글자도 로만체
    if " int" in s:
        s = re.sub(r"(?<!over \{)(?<![a-z`{])\s*\bd([xtuys])\b", r" `d\1", s)
    s = re.sub(r"  +", " ", s).strip()
    s = re.sub(r"`rarrow` ", "`rarrow `", s)
    s = re.sub(r"inf \}", "inf}", s)
    s = re.sub(r"\{ ", "{", s)
    s = re.sub(r" it $", "", s)
    s = re.sub(r"(?<=[^ ]) it (?=[,)}])", "", s)
    assert s.count("{") - s.count("LEFT {") == s.count("}") - s.count("RIGHT }"), s
    assert s.count("LEFT") == s.count("RIGHT"), s
    return s


def tx(line):
    p = line.split("$")
    assert len(p) % 2, "수식 짝: " + line
    return "$".join(eq(x) if i % 2 else x for i, x in enumerate(p))
