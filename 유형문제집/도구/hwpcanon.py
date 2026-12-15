# -*- coding: utf-8 -*-
"""한글 수식 스크립트의 '띄어쓰기로 범위를 정하는' 옛 꼴을 괄호를 밝힌 꼴로 바꾼다 (2026-12-15, 미적분Ⅱ 라이트쎈·바이블 문항용).

한글 수식에서 첨자(_ ^)와 over의 범위는 띄어쓰기(또는 ` ~ { })까지의 한 덩어리다.
  a_n+1 → a _{n+1},  sum_n=1^inf → sum _{n=1} ^{inf},  n+3 overn+2 → {n+3} over {n+2},
  lim_x->0 → lim _{x->0},  1overn → {1} over {n},  rmOP_1 → rm OP _{1}
덩어리 안의 명령어(over, times, cdots, root, rm …)는 떼어 낸다.
덩어리는 짝 없는 닫는 괄호 ) ] 와 쉼표에서 끊는다(첨자 뒤에 바로 붙는 일은 원본에 거의 없음).
"""
import re

KW_ANY = ["over", "times", "TIMES", "cdots", "CDOTS", "cdot", "CDOT", "root", "sqrt", "alpha", "beta", "gamma", "theta",
          "omega", "delta", "DELTA", "prime", "rarrow", "LEFT", "RIGHT", "left", "right", "ldots", "inf", "INF",
          "lim", "sum", "int", "sin", "cos", "tan", "sec", "csc", "cot", "log", "ln", "pi", "PI", "leq", "geq", "le", "ge",
          "DEG", "rm", "it", "bar", "dot", "vec", "hat", "pile", "cases", "matrix", "box", "under", "LIM", "Lim", "smallsum",
          "lambda", "mu", "sigma", "phi", "epsilon", "angle", "triangle", "TRIANGLE", "therefore", "because", "neq", "ne",
          "plusminus", "PLUSMINUS", "rdarrow", "LRARROW", "RARROW", "larrow", "lrarrow", "bot", "SMALLSUM", "dint", "oint",
          "max", "min", "exp", "SIN", "COS", "TAN", "LOG", "LN", "Pi", "CIRC", "circ", "dyad", "arc", "overline", "underline",
          "BIGG", "big", "scriptstyle", "bold", "it", "infty", "emptyset", "EMPTYSET", "pmatrix", "bmatrix", "dmatrix", "eqalign",
          "color", "odot", "cap", "cup", "subset", "in", "notin", "sim", "approx", "equiv", "BECAUSE", "vdots", "div", "DIV"]
KW_ANY = sorted(set(KW_ANY), key=len, reverse=True)
# 덩어리 가운데에서도 떼는 긴 명령어(짧은 것은 덩어리 첫머리에서만 뗀다)
KW_MID = {"over", "times", "TIMES", "cdots", "CDOTS", "root", "sqrt", "alpha", "beta", "gamma", "theta", "omega", "prime",
          "rarrow", "LEFT", "RIGHT", "left", "right", "cdot", "inf", "INF", "delta", "lambda", "sigma",
          "CDOT", "TRIANGLE", "triangle", "because", "therefore", "THEREFORE", "BECAUSE", "vdots", "angle", "div", "DIV",
          "ln", "sin", "cos", "tan", "sec", "csc", "cot", "log", "pi", "lim"}   # 'kln2' 'xlnx' 'sinpix' (한글 수식은 붙여도 알아봄)
NOT_SPLIT_WHOLE = set()
SCRIPTY = {"_", "^"}
DELIM = {" ", "`", "~", "#", "&"}


def split_letters(run, at_start):
    """글자 덩어리 → [('kw', w) | ('id', s)]"""
    out, i, cur = [], 0, ""
    while i < len(run):
        hit = None
        for k in KW_ANY:
            if run.startswith(k, i):
                if i == 0 or k in KW_MID or (cur == "" and at_start):
                    hit = k
                    break
        # 'in' 'it' 'ne' 'le' 'ge' 'pi' 같은 짧은 것은 덩어리 전체가 그것이거나 첫머리일 때만
        if hit and len(hit) <= 2 and i > 0 and not (hit in ("ln", "pi") and run[i - 1].islower() and run[i - 1] not in "ae"):
            hit = None
        if hit and len(hit) <= 2 and i == 0 and hit not in ("rm", "it", "pi", "le", "ge", "ln") and run != hit:
            hit = None
        if hit == "it" and run != "it" and not re.match(r"it[A-Z]|it$", run):
            hit = None
        if hit == "in" and run != "in":
            hit = None
        if hit:
            if cur:
                out.append(("id", cur)); cur = ""
            out.append(("kw", hit))
            i += len(hit)
        else:
            cur += run[i]
            i += 1
    if cur:
        out.append(("id", cur))
    return out


def tokenize(s):
    toks, i = [], 0
    while i < len(s):
        c = s[i]
        if c.isspace():
            j = i
            while j < len(s) and s[j].isspace():
                j += 1
            toks.append(("sp", " "))
            i = j
        elif c in "`~#&":
            toks.append(("sp", c)); i += 1
        elif c in "{}^_":
            toks.append((c, c)); i += 1
        elif c.isalpha() and c.isascii():
            j = i
            while j < len(s) and s[j].isalpha() and s[j].isascii():
                j += 1
            prev = s[i - 1] if i else " "
            toks += split_letters(s[i:j], True)
            i = j
        else:
            toks.append(("ch", c)); i += 1
    return toks


def parse(toks, i=0):
    """→ (항목 목록, 다음 위치). 항목: 토큰 또는 ('grp', [항목…])"""
    items = []
    while i < len(toks):
        t = toks[i]
        if t[0] == "{":
            sub, i = parse(toks, i + 1)
            items.append(("grp", sub))
        elif t[0] == "}":
            return items, i + 1
        else:
            items.append(t)
            i += 1
    return items, i


STOP_KW_FWD = {"over", "left", "right", "LEFT", "RIGHT", "sum", "int", "lim", "times", "TIMES", "cdots", "CDOTS", "cdot", "pile", "cases"}
OPEN, CLOSE = "([", ")]"
PREFIX = {"rm", "it", "bar", "dot", "vec", "hat", "root", "sqrt", "overline", "under"}


def take_fwd(items, i, for_over=False):
    """i부터 한 덩어리 → (덩어리 항목들, 다음 위치). 앞 공백은 건너뜀."""
    while i < len(items) and items[i][0] == "sp" and items[i][1] == " ":
        i += 1
    if i < len(items) and items[i][0] == "grp":
        return [items[i]], i + 1
    out, depth = [], 0
    while i < len(items):
        t = items[i]
        if t[0] == "sp":
            break
        if t[0] == "grp":
            if out and out[-1][0] == "kw" and out[-1][1] in PREFIX:
                out.append(("grp", conv(t[1])))
                i += 1
                continue
            break
        if t[0] in SCRIPTY and (not out or not for_over):
            break
        if t[0] == "kw" and t[1] in STOP_KW_FWD and out:
            break
        if t[0] == "ch":
            if t[1] in OPEN:
                depth += 1
            elif t[1] in CLOSE:
                if depth == 0:
                    break
                depth -= 1
            elif t[1] == "," and depth == 0:
                break
            elif for_over and t[1] in "=<>" and depth == 0:
                break
        if t[0] in SCRIPTY:
            # 덩어리 안의 첨자(x_n+1 처럼) — 첨자와 그 덩어리를 통째로
            arg, j = take_fwd(items, i + 1)
            out += [t, ("grp", conv(arg))]
            i = j
            continue
        out.append(t)
        i += 1
    if for_over and out:
        # 'a_n over 3 ^n' — 띄어 쓴 첨자도 바로 앞 항에 붙는다
        while True:
            j = i
            while j < len(items) and items[j][0] == "sp" and items[j][1] == " ":
                j += 1
            if j < len(items) and items[j][0] in SCRIPTY:
                arg, i = take_fwd(items, j + 1)
                out += [items[j], ("grp", conv(arg))]
            else:
                break
    return out, i


def take_back(out):
    """out 끝에서 over의 왼쪽 덩어리를 떼어 냄 → (남은 것, 덩어리). 앞이 'L over R'이면 통째로."""
    rest, left = _take_back(out)
    while len(rest) >= 2 and rest[-1] == ("kw", "over") and left and left[0][0] == "grp":
        rest2, left2 = _take_back(rest[:-1])
        left = [("grp", left2 if not (len(left2) == 1 and left2[0][0] == "grp") else left2[0][1])] if False else left2 + [("kw", "over")] + left
        rest = rest2
    return rest, left


def _take_back(out):
    k = len(out)
    while k > 0 and out[k - 1][0] == "sp" and out[k - 1][1] == " ":
        k -= 1
    if k > 0 and out[k - 1][0] == "grp":
        # x^{2} 처럼 첨자 뒤 그룹이면 그 앞까지 함께
        j = k - 1
        if j >= 1 and out[j - 1][0] in SCRIPTY:
            j -= 1
            while j > 0 and out[j - 1][0] not in ("sp",) and not (out[j - 1][0] == "ch" and out[j - 1][1] in "=<>(["):
                j -= 1
                if out[j][0] == "grp" and j >= 1 and out[j - 1][0] not in SCRIPTY:
                    j += 0
            return out[:j], out[j:k]
        return out[:j], out[j:k]
    j, depth = k, 0
    while j > 0:
        t = out[j - 1]
        if t[0] == "sp":
            break
        if t[0] == "kw" and t[1] in ("over", "left", "right", "LEFT", "RIGHT", "sum", "lim", "int", "times", "TIMES", "cdot", "cdots"):
            break
        if t[0] == "ch":
            if t[1] in CLOSE:
                depth += 1
            elif t[1] in OPEN:
                if depth == 0:
                    break
                depth -= 1
            elif t[1] in "=<>," and depth == 0:
                break
        if t[0] == "grp" and j >= 2 and out[j - 2][0] in SCRIPTY:
            j -= 2
            continue
        j -= 1
    return out[:j], out[j:k]


def conv(items):
    out, i = [], 0
    while i < len(items):
        t = items[i]
        if t[0] == "grp":
            out.append(("grp", conv(t[1])))
            i += 1
        elif t[0] in SCRIPTY:
            arg, i = take_fwd(items, i + 1)
            arg = conv(arg)
            if len(arg) == 1 and arg[0][0] == "grp":
                out += [t, arg[0]]
            else:
                out += [t, ("grp", arg)]
        elif t[0] == "kw" and t[1] == "over":
            out, left = take_back(out)
            right, i = take_fwd(items, i + 1, for_over=True)
            right = conv(right)
            L = left[0] if len(left) == 1 and left[0][0] == "grp" else ("grp", left)
            R = right[0] if len(right) == 1 and right[0][0] == "grp" else ("grp", right)
            out += [L, ("kw", "over"), R]
        else:
            out.append(t)
            i += 1
    return out


def emit(items):
    s = ""
    prev = None
    for t in items:
        if t[0] == "grp":
            piece = "{" + emit(t[1]).strip() + "}"
        elif t[0] == "sp":
            piece = t[1]
        else:
            piece = t[1]
        if t[0] in ("kw",) or (t[0] == "grp" and prev and prev[0] == "kw"):
            if s and not s.endswith((" ", "`", "~", "{")):
                s += " "
            s += piece
            if t[0] == "kw":
                s += " "
        elif t[0] in SCRIPTY:
            s = s.rstrip(" ") + " " + piece
        elif t[0] == "grp" and prev and prev[0] in SCRIPTY:
            s += piece + " "
        elif t[0] == "id" and prev and prev[0] == "kw":
            s += piece
        else:
            s += piece
        prev = t
    return re.sub(r" {2,}", " ", s)


def drop_unmatched(s):
    """짝 없는 { } 는 뺀다(바이블의 'sum_n=1^inf{a_n' 꼴: 여는 괄호만 있음)"""
    st, bad = [], set()
    for i, c in enumerate(s):
        if c == "{":
            st.append(i)
        elif c == "}":
            if st:
                st.pop()
            else:
                bad.add(i)
    # 닫히지 않은 { : 뒤에 left·right가 없으면 끝에서 닫는다(1 over { a_n a_n+1 → 분모 전체), 있으면 뺀다
    close = 0
    for i in st:
        if re.search(r"\b(right|RIGHT)\b", s[i:]):
            bad.add(i)
        else:
            close += 1
    return "".join(" " if i in bad else c for i, c in enumerate(s)) + "}" * close


def canon(s):
    s = re.sub(r"\b(left|LEFT)\s*\{", "\\1 \x01", s)
    s = re.sub(r"\b(right|RIGHT)\s*\}", "\\1 \x02", s)
    s = re.sub(r"\\\{", "\x01", s)
    items, _ = parse(tokenize(drop_unmatched(s)))
    out = emit(conv(items)).strip()
    return out.replace("\x01", "{").replace("\x02", "}")


if __name__ == "__main__":
    import sys
    tests = sys.argv[1:] or ["sum_n=1^inf{(alpha_n -beta_n )", "lim_n->inf{{6a_n +5times4^-n}over{a_n +3^-n}",
                             "S_n =a_n + n+3 overn+2", "a_n-1 = n+3 overn+2 - n+2 overn+1", "= log`2(n+1)overn+2",
                             "lim_n->inf{1over2 left(1+ 1over2 - 1overn+1 - 1overn+2 right)", "sum _{ n=1} ^{inf } { 1} over {3cdot5 }",
                             "y= e^x+2", "bar{rmOP_1} = 2 over 3 bar{rmOP_1}", "-n^3 +2n+3", "1overroot{n^2 +3n} le 1over{root{n^2 +3k}}",
                             "0.dota", "S_n = { n^2 +1} over {1+2+3+``cdots``+n }", "x_n = {2^n +1}over2^n+1", "lim _{ n->inf} { LEFT ( S_n -3 RIGHT ) }",
                             "left(1over5 right)^n", "(t,~e^t+1 )", "f(x)=xe^ax+b", "int_e^e+2h x ln` x", "sin`2x", "LEFT ( {1} over {2} RIGHT ) ^{n-1}"]
    for t in tests:
        print("%-60s → %s" % (t, canon(t)))
