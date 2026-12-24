# -*- coding: utf-8 -*-
"""TF 대수 실전: exp.py가 뽑은 글(원본) → 약속대로 다듬은 문항 글(build_tf.py 입력).
python3 도구/tf/prep.py <원본 글.txt> <fixNN.py> <출력.txt>
공통 규칙(수식·낱말·정답 표시·단답형)은 여기, 문항마다 고칠 것은 fixNN.py의 FIX/ANS/ASK/CONCEPT/PLAN에 있다.
"""
import re, sys, importlib.util

SRC, FX, OUT = sys.argv[1:4]
sp = importlib.util.spec_from_file_location("fx", FX); fx = importlib.util.module_from_spec(sp); sp.loader.exec_module(fx)
CIRC = "①②③④⑤"
WARN = []


# ------------------------------------------------------------ 수식 하나
def eq(s):
    s = s.replace("‼", "").replace("⁇", "").strip()
    if not re.search(r"left\s*\[", s, re.I): s = re.sub(r"\bright\s*\]", "right }", s)
    s = re.sub(r"\bleft\s*\[\s*", "LEFT [ ", s); s = re.sub(r"\s*\bright\s*\]", " RIGHT ]", s)
    s = re.sub(r"\bleft\s*\{", "LEFT {", s); s = re.sub(r"\bright\s*\}", "RIGHT }", s)
    s = re.sub(r"\bleft\s*\(", "LEFT (", s); s = re.sub(r"\bright\s*\)", "RIGHT )", s)
    s = re.sub(r"^LEFT \{(.*[^}\s])\s*\bright$", r"LEFT {\1 RIGHT }", s)
    s = re.sub(r"LEFT \{\s*`*\s*", "LEFT { ", s); s = re.sub(r"\s*`*\s*RIGHT \}", " RIGHT }", s)
    s = re.sub(r"(?<![A-Za-z] )(?<!left)(?<!right)\|`?([^|]+?)\s*`?\|", r"left| \1 right|", s)
    s = re.sub(r"\bleft \|`?", "left| ", s); s = re.sub(r"\s*`?\bright \|", " right|", s)
    if re.search(r"sum|SUM|BULLET|CDOT\b|[LG]EQ|VERT|vert", s):          # 2단원부터: 시그마·점·부등호 표기
        s = re.sub(r"\s*BULLET\s*|\bCDOT\b", " times ", s); s = re.sub(r"\s*`*\s*([LG])EQ\s*`*\s*", lambda m: " le " if m.group(1) == "L" else " ge ", s)
        s = re.sub(r"\b(?:sum|SUM)\b\s*from\s*\{(?:\{(\w)\}|(\w))=(\w+)\}\s*to\s*(\{[^{}]*\}|[\w+-]+)", lambda m: "sum _{%s=%s} ^{%s}" % (m.group(1) or m.group(2), m.group(3), m.group(4).strip("{}")), s)
        s = re.sub(r"\bsum ?_\{([^{}]*)\} ?\^\{([^{}]*)\}\s*`*", r"sum _{\1} ^{\2} ", s)
        s = re.sub(r"\bvert\b (.*?) \bvert\b", r"left| \1 right|", s)
    s = re.sub(r"\b([a-z]+_\{[^{}]*\}) `\^\{", r"{\1}^{", s)
    s = re.sub(r"\b(TIMES|cdot)\b", "times", s); s = re.sub(r"\bCDOTS\b|\bldots\b", "cdots", s)
    s = re.sub(r"\bOVER\b", "over", s)
    s = re.sub(r"([+-])\s*cdots\s*([+-])", r"\1 it CDOTS it \2", s); s = re.sub(r"([+-])\s*cdots$", r"\1 it CDOTS", s)
    s = re.sub(r"(=|<|>)\s*`?\s*-\s*(?=[0-9A-Za-z{(])", r"\1 it-", s); s = s.replace("+-", "PLUSMINUS ") if "sqrt" in s or re.search(r"= ?\+-", s) else s
    s = re.sub(r"\{(\d+) over (\d+)\}", r"{{\1} over {\2}}", s)
    s = re.sub(r"\blog `?(?=[0-9])", "log ` ", s)
    s = re.sub(r"(\d)\.\s+(\d)", r"\1.\2", s)
    s = re.sub(r"\s*,\s*~*\s*", ",~", s)
    s = re.sub(r"`(le|ge)(?!ft) ?`?", r" \1 ", s); s = re.sub(r"`(?=\d)", "", s) if re.search(r"\b(le|ge)\b", s) and "log" not in s else s
    s = re.sub(r"\b(le|ge)(?=\d)", r"\1 ", s)
    s = re.sub(r"\s*`+\s*(?=[=+\-)<>]|$)", "", s)
    s = re.sub(r"\blog_\{", "log _{", s); s = re.sub(r"\brm angle\b", "angle rm", s)
    s = re.sub(r"\s+", " ", s).strip(" ~`")
    return s


# ------------------------------------------------------------ 한 줄(글+수식)
def split_eq(m):
    """수식 하나 → 수식 밖으로 꺼낼 쉼표·∴·∵·㉠·풀이 부호를 나눈 글"""
    s = m.group(1).strip()
    if re.fullmatch(r"(cdots\s*~?\s*)+([㉠-㉭])", s):
        return " …… " + s[-1]
    if re.fullmatch(r"cdots cdots", s):
        return "§"
    tail = ""
    while re.search(r"[,~`]$", s):
        if s[-1] == ",":
            tail = ", "
        s = s[:-1].rstrip()
    pre = ""
    t = re.match(r"(‼?)(therefore|because|THEREFORE|BECAUSE)\s*~?\s*`?", s)
    if t:
        pre = "∴ " if t.group(2).lower() == "therefore" else "∵ "; s = s[t.end():].strip(" ~")
    b = re.search(r"\(\s*∵\s*`?\s*(.*?)\)\s*$", s)
    if b:
        tail = " (∵ $%s$)" % eq(b.group(1)) + tail; s = s[:b.start()].strip()
    parts = [p for p in re.split(r"\s*#\s*", s)] if "#" in s and "cases" not in s else [s]
    body = "⏎".join("$%s$" % eq(p) for p in parts if p)
    return pre + body + tail


WORDS = [("이 때,", "이때"), ("이때,", "이때"), ("이 순서로", "이 순서대로"), ("만족하는", "만족시키는"), ("만족할 때", "만족시킬 때"),
         ("만족하므로", "만족시키므로"), ("구하여라", "구하시오"), ("나누어 떨어", "나누어떨어"), ("나뉘어진", "나누어진"), ("첫째 항", "첫째항"),
         ("오른쪽 그림과 같이", "그림과 같이"), ("다음 그림과 같이", "그림과 같이"), *([("오른쪽 그림", "그림"), ("이 때 ", "이때 ")] if getattr(fx, "V", 2) >= 3 else []), ("근과 계수와의 관계", "근과 계수의 관계"),
         ("피타고라스의 정리", "피타고라스 정리"), ("빈 칸", "빈칸"), ("써 넣", "써넣"), ("제 $", "제$"), ("제 (", "제("), ("일 때의 ", "일 때 "),
         ("(ⅰ)", "(i)"), ("(ⅱ)", "(ii)"), ("(ⅲ)", "(iii)")]


def line(s):
    s = re.sub(r"\$([^$]*)\$", split_eq, s)
    s = re.sub(r"\s*§\s*([㉠-㉭])", r" …… \1", s).replace("§", "$cdots$")
    s = re.sub(r"\s+…… ", " …… ", s)
    s = re.sub(r"\$\s*\$", "$ $", s)
    for a, b in WORDS:
        s = s.replace(a, b)
    s = re.sub(r"([ㄱ-ㅎ]),(?=[ㄱ-ㅎ])", r"\1, ", s)
    s = re.sub(r"∴\s*(?=\S)", "∴ ", s); s = re.sub(r"\(\s*∵\s*", "(∵ ", s)
    s = re.sub(r"(\S)\s*∴", r"\1 ∴", s)
    s = re.sub(r"(?<=[^\s(])\(∵", " (∵", s)
    s = re.sub(r"\)(\(∵)", r") \1", s)
    s = re.sub(r"\s{2,}", " ", s)
    s = re.sub(r"\s+([,.])", r"\1", s)
    s = re.sub(r"(⏎\s*)+", "⏎", s)
    return s.strip()


def josa(w, a, b):      # 받침 있으면 a, 없으면 b
    c = w[-1]
    if "가" <= c <= "힣":
        return a if (ord(c) - 0xAC00) % 28 else b
    return b


def ask(s):
    """객관식 물음 → 단답형 물음"""
    m = re.search(r"([가-힣]+)(은|는)\?", s)
    if getattr(fx, "V", 2) >= 3 and "보기" in s:
        t = re.sub(r"(?:다음 |아래 )?[\[<]보기[\]>](에서|의|중에서|중) (.*?)(?:것만을|것을|것만) ?(?:있는 대로|모두)? ?(?:골라 놓은|고른|짝지은|나열한) 것은\?", lambda k: "[보기]에서 " + k.group(2) + "것만을 있는 대로 고르시오.", s)
        t = re.sub(r"(.*?) 중 (.*?)것만을 [\[<]보기[\]>]에서 있는 대로 고른 것은\?", r"\1 중 \2것만을 [보기]에서 있는 대로 고르시오.", t)
        t = re.sub(r"((?:항상 )?[가-힣]+ 것만을) [\[<]보기[\]>]에서 있는 대로 고른 것은\?", r"[보기]에서 \1 있는 대로 고르시오.", t)
        if t != s:
            return t
    if getattr(fx, "V", 2) >= 3:
        for a, b in (("하면?", "하시오."), ("나타내면?", "나타내시오."), ("간단히 하면?", "간단히 하시오."), ("되는가?", "되는지 구하시오."), ("인가?", "인지 구하시오."), ("한가?", "한지 구하시오.")):
            if a in s:
                return s.replace(a, b)
        k = re.search(r"([가-힣]+)(은|는)\s*(\(단.*\))?$", s.strip())
        if not m and k and k.start() > len(s) * .5:
            return s[:k.start()] + k.group(1) + josa(k.group(1), "을", "를") + " 구하시오." + (" " + k.group(3) if k.group(3) else "")
    if not m:
        return None
    w = m.group(1)
    return s[:m.start()] + w + josa(w, "을", "를") + " 구하시오." + s[m.end():]


# ------------------------------------------------------------ 3단원부터: 원본 글 전체를 먼저 다듬음(fx.V >= 3)
FN = "log|sin|cos|tan|ln"


def top_commas(e):
    """수식의 맨 바깥 쉼표에서 나눔(괄호·중괄호 안의 쉼표는 그대로)"""
    d, out, cur, i = 0, [], "", 0
    while i < len(e):
        m = re.compile(r"(?i)(left|right)\s*[(){}\[\]|]").match(e, i)
        if m:
            d += 1 if m.group(1).lower() == "left" else -1; cur += m.group(0); i = m.end(); continue
        c = e[i]; d += (c in "([{") - (c in ")]}")
        if c == "," and d == 0:
            out.append(cur); cur = ""
        else:
            cur += c
        i += 1
    return out + [cur]


def bal(t):
    d = 0
    for c in t:
        d += (c == "{") - (c == "}")
        if d < 0:
            return False
    return d == 0


def pre_eq(e):
    f = "‼" if e.startswith("‼") else ""; e = e.lstrip("‼⁇")
    e = e.replace("․", "·").replace("×", " times ").replace("TRIANGLE", "triangle"); e = re.sub(r"\bRoot(\d)\b", r"sqrt {\1}", e); e = re.sub(r"\bcdots\s+cdots\b(?=.*\S)(?<=\S)", "cdots", e) if re.search(r"\w.*cdots\s+cdots.*\w", e) else e; e = re.sub(r"\b(log)[\s`]+(?=_)", r"\1 ", e)
    if re.fullmatch(r"\s*[·⋅…`~ ]{6,}\s*", e) or re.fullmatch(r"\s*(cdots|CDOTS)[`~ ]*(cdots|CDOTS)\s*", e):
        return "§"
    e = re.sub(r"(·`*\s*){3,}|…+|⋯+", " cdots ", e); e = re.sub(r"\s*`*\s*[·⋅]\s*`*\s*", " cdot ", e)
    e = re.sub(r"^\s*∴[`~ ]*", "therefore ", e); e = re.sub(r"\bDIVIDE\b", " div ", e); e = e.replace("＞", " > ").replace("＜", " < ").replace("＝", "=")
    e = re.sub(r"(?i)\b(sqrt|root)\s*\{?(\d+|[a-z])\}?\s*of\s*(\{|[0-9A-Za-z]+(?:\s*\^\{[^{}]*\})?)", lambda m: "root {%s} of %s" % (m.group(2), m.group(3) if m.group(3) == "{" else ("" if re.match("(?i)sqrt|root", m.group(3)) else "{") + m.group(3) + ("" if re.match("(?i)sqrt|root", m.group(3)) else "}")), e)
    e = re.sub(r"\^\{(\d+|[a-z])\}\s*root\s*(?=\{)", r"root {\1} of ", e); e = re.sub(r"\\+(?=[=\d])", "", e)
    e = re.sub(r"\{\s*root \{(\w+)\} of\}\s*(\{[^{}]*\})", r"{root {\1} of \2}", re.sub(r"root\s*\{(\w+)\}\s*of(?=\})", r"root {\1} of", e))
    e = re.sub(r"(?<![\w^_{}] )(\w+\^\{[^{}]*\}) \{([+-](?:[^{}]|\{[^{}]*\})*\}) over", r"{\1 \2 over", e); e = re.sub(r"over \{(\([^()]*\))\}(\^\{\w+\})", r"over {\1\2}", e)
    e = re.sub(r"\bbold\s*", "", e).replace("\u3000", " "); e = re.sub(r"\bDOTSVERT\b|\bVDOTS\b", "vdots", e)
    e = re.sub(r"\bCIRC\b|[∘◦]", " circ ", e); e = re.sub(r"\s*\bbullet\s*", " times ", e); e = e.replace("∶", ":")
    e = re.sub(r"(?:\brm\s+)?\b(?:bar|overline|BAR)\s*\{?\s*(?:rm\s*)?\{?\s*(?:rm\s*)?([A-Z]'?[A-Z]'?)\s*\}?", lambda m: "overline {rm %s}" % m.group(1) + ("}" if m.group(0).count("}") > m.group(0).count("{") else ""), e)
    e = re.sub(r"(LEFT \{\s*`*[a-z])\s*`*\s*\|\s*`*", r"\1 left| ", e); e = re.sub(r"(?<!rm )(?<![A-Za-z_])\b([A-Z]'?)\(([^()]*,[^()]*)\)", lambda m: "rm %s%s(%s)" % (m.group(1), " it " if re.search("[a-z]", m.group(2)) else "", m.group(2)), e)
    e = re.sub(r"\$?\brm\s*`?\s*rm\b", "rm", e); e = re.sub(r"\brm\s*`?\s*([A-Z])\(\s*it\s*`?\s*", r"rm \1 it (", e); e = re.sub(r"\brm \{(?=.*overline)(.*)\}$", r"\1", e)
    e = re.sub(r"\b(angle|triangle)\s*([A-Z]{1,3})\b", r"\1 {rm \2}", e)
    k = re.fullmatch(r"(?i)\s*therefore\b[`~ ]*\{(.*)\}[`~ ]*", e)
    if k and bal(k.group(1)):
        e = "therefore " + k.group(1)
    e = re.sub(r"(?<![A-Za-z])([A-Za-z])`+\(", r"\1(", e)
    e = re.sub(r"\bprime\b", "prime", e)
    e = re.sub(r"\b(%s)\b(?![`~ ]*[_^])[`~ ]*(?=\S)" % FN, r"\1 ` ", e)
    e = re.sub(r"\b(log)\s*(_\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|_\w)[`~ ]*(?=[^\s`~])", r"\1 \2 ` ", e)
    e = re.sub(r"\b(sin|cos|tan)\s*(\^\{[^{}]*\}|\^\w)[`~ ]*(?=[^\s`~])", r"\1 \2 ` ", e)
    ps = [q.strip(" ~`") for q in top_commas(e)]
    if len(ps) > 1 and all(ps[:-1]) and "cases" not in e and "#" not in e:
        return "$, $".join(f + q for q in ps) if ps[-1] else "$, $".join(f + q for q in ps[:-1]) + ","
    return f + e


def pre_all(t):
    t = re.sub(r"\$([^$\n]*)\$", lambda m: ("$cdots cdots$" if pre_eq(m.group(1)) == "§" else "$" + pre_eq(m.group(1)) + "$").replace("$$", ""), t)
    t = re.sub(r"(?i)\$therefore[`~ ]*\$", "∴ ", t); t = re.sub(r"(?i)\$because[`~ ]*\$", "∵ ", t)
    t = re.sub(r"\$cdots cdots\$\s*(\$\s*)?([㉠-㉭①-⑤])(\$)?", r"$cdots cdots$ \2", t); t = re.sub(r"…{2,}\s*([㉠-㉭①-⑤])", r"$cdots cdots$ \1", t)
    t = re.sub(r",(?=[$가-힣])", ", ", t); t = re.sub(r"\$\(", "$(", t)
    t = re.sub(r"(?<=[가-힣])\$", " $", t) if 0 else t
    t = re.sub(r"\$([^$\n]*[^$\s`~‼][`~ ]*)\b(?:therefore|THEREFORE)\b([^$\n]+)\$", lambda m: "$" + m.group(1).strip("`~ ") + "$ ∴ $" + m.group(2).strip("`~ ") + "$", t)
    t = re.sub(r"\$?\.{4,}\s*([㉠-㉭①-⑤➀])", lambda m: "$cdots cdots$ " + m.group(1).replace("➀", "㉠"), t); t = t.replace("ⅳ", "iv")
    t = t.replace("$·$", "$cdot$").replace("$․$", "$cdot$"); t = t.replace("㈎", "(가)").replace("㈏", "(나)").replace("㈐", "(다)").replace("㈑", "(라)")
    return t


# ------------------------------------------------------------ 읽기
def blocks(lines):
    """줄 목록 → [('p', 글) | ('fig', 이름, w, h) | ('bogi'|'cond', [줄]) | ('grid', [줄])]"""
    out, i = [], 0
    while i < len(lines):
        l = lines[i].strip()
        if l.startswith("[["):
            d, j = 1, i + 1
            while d:
                t = lines[j].strip()
                d += t.startswith("[[") - (t == "]]"); j += 1
            body = [x.strip() for x in lines[i + 1:j - 1]]
            bogi = any(x.startswith("{{pic %s " % getattr(fx, "BOGIPIC", "image2")) for x in body)
            k = [n for n, x in enumerate(body) if x.startswith("[[rect")]
            if k:                                   # 안쪽 사각형 글만(바깥 되풀이 버림)
                a = k[-1]; b = next(n for n in range(a, len(body)) if body[n] == "]]")
                body = body[a + 1:b]
                out.append(("bogi" if bogi else "cond", body))
            elif body:
                out.append(("grid", body))
            i = j; continue
        if l.startswith("{{pic"):
            _, n, w, h = l.strip("{}").split()
            out.append(("fig", n, int(w), int(h)))
        elif l:
            out.append(("p", l))
        i += 1
    return out


raw = open(SRC, encoding="utf-8").read()
raw = raw[raw.index("\n#1\n"):]
if getattr(fx, "V", 2) >= 3:
    raw = pre_all(raw)
items = {}
for m in re.finditer(r"\n#(\d+)\n(.*?)(?=\n#\d+\n|\Z)", raw, re.S):
    n, body = int(m.group(1)), m.group(2)
    a, b = body.index("▶"), body.index("◀")
    items[n] = [body[:a], body[a + 1:b], body[b + 1:]]
getattr(fx, 'move', lambda it: None)(items)

out = []
for n in sorted(items):
    stem, sol, after = items[n]
    if n in getattr(fx, "STEM", {}):                  # 문제 글을 통째로 새로 씀(선택지는 원본 것을 읽음)
        stem = fx.STEM[n]; after = "\n".join(l for l in after.split("\n") if l.strip()[:1] in tuple(CIRC))
    if n in getattr(fx, "SOL", {}):                   # 풀이를 통째로 새로 씀(정답 줄은 원본 것)
        sol = sol.strip("\n").split("\n")[0] + "\n" + fx.SOL[n].strip("\n") + "\n"
    for old, new in getattr(fx, 'FIX', {}).get(n, []):                 # 원본 글에서 바로 고침(개수를 맞춰 봄)
        c = sum(t.count(old) for t in (stem, sol, after))
        if not c:
            WARN.append("%d: 못 찾음 %r" % (n, old))
        stem, sol, after = (t.replace(old, new) for t in (stem, sol, after))
    ST = blocks(stem.split("\n") + after.split("\n"))
    # 선택지
    choices = {}
    st = []
    for b in ST:
        if b[0] == "p" and b[1][0] in CIRC:
            for k, t in re.findall(r"([①-⑤])\s*(.*?)(?=\s*[①-⑤]|$)", b[1]):
                choices[k] = t.strip()
        elif b[0] == "p" and re.match(r"\[정답\]", b[1]):
            continue
        else:
            st.append(b)
    # 정답
    SO = blocks(sol.split("\n"))
    a = SO.pop(0)[1]; a = re.sub(r"^\[정답(/모범답안)?\]\s*", "", a)
    SO = [b for b in SO if not (b[0] == "p" and re.fullmatch(r"\[?해설\]?", b[1]))]
    mc = a in CIRC and len(a) == 1
    if n in fx.ANS:
        ans = fx.ANS[n]
    elif mc:
        ans = line(choices[a]) if a in choices else WARN.append("%d: 선택지 없음 %s" % (n, a)) or a
    else:
        ans = line(a)
    # 문제 글: 이어지는 줄 합치기(식만 있는 줄·(단, …)은 따로)
    ps = []
    for b in st:
        if b[0] != "p":
            ps.append(b); continue
        t = b[1]
        only = re.fullmatch(r"[,\s]*(\$[^$]+\$[,.\s:]*)+(의)?", t) is not None
        if ps and ps[-1][0] == "p" and not only and not ps[-1][2] and not t.startswith("(단") and not ps[-1][1].endswith((".", "다.", "?")):
            g = "" if re.match(r"(에|의|을|를|이|가|은|는)\s", t) and ps[-1][1].endswith("$") else " "
            ps[-1] = ("p", ps[-1][1] + g + t, False)
        else:
            ps.append(("p", t, only))
    q = []
    for b in ps:
        if b[0] == "p":
            t = b[1]
            m = re.search(r"\s*(\(단[,\s].*\))\s*$", t)
            tail = None
            if m and not t.startswith("(단"):
                tail = m.group(1); t = t[:m.start()]
            q.append(["p", line(t), b[2]])
            if tail:
                q.append(["dan", line(tail), False])
            if t.startswith("(단"):
                q[-1][0] = "dan"
        else:
            q.append(list(b))
    if mc:
        done = 0
        for b in q:
            if b[0] == "p":
                r = fx.ASK[n](b[1]) if n in fx.ASK else ask(b[1])
                if r and r != b[1]:
                    b[1] = r; done += 1
        if done != 1 and n not in getattr(fx, "STEMF", {}) and n not in fx.ASK:
            WARN.append("%d: 물음 바꾼 곳 %d" % (n, done))
    elif n in fx.ASK:
        for b in q:
            if b[0] == "p":
                b[1] = fx.ASK[n](b[1]) or b[1]
    out.append("#%d" % n)

    def emit(bs, ind):
        for b in bs:
            if b[0] == "p":
                out.append(ind + ("=" if len(b) > 2 and b[2] else "") + (b[1] if len(b) > 2 else line(b[1])))
            elif b[0] == "dan":
                out.append("&" + b[1])
            elif b[0] == "fig":
                out.append(ind + "{fig %s %d %d}" % tuple(b[1:]))
            elif b[0] in ("bogi", "cond"):
                L = []
                for t in b[1]:
                    t = line(t)
                    if L and n not in getattr(fx, "KEEP", ()) and not re.match(r"\(?[가-하ㄱ-ㅎ]\)|[ㄱ-ㅎ]\.|\[|점|•|\(제|\$vdots", t):
                        L[-1] += " " + t
                    else:
                        L.append(t)
                out.append("[[%s" % b[0]); out.extend(L); out.append("]]")
            else:
                out.append("[[grid %d" % getattr(fx, "GRID", {}).get(n, 3)); out.extend(line(t) for t in b[1]); out.append("]]")
    emit(q, "")
    out.append("▶ " + ans)
    emit(SO, "")
txt = "\n".join(out)
txt = re.sub(r"⏎", "\n", txt)


def post_eq(e):
    e = re.sub(r"\bSMALLINTER\b", "cap", e); e = re.sub(r"\bSMALLUNION\b|\bCUP\b", "cup", e); e = re.sub(r"\bSUBSET\b", "subset", e)
    e = re.sub(r"\b(sqrt|root) \{(\w+)\} ?of ?(?=\{)", r"root {\2} of ", e)
    e = re.sub(r"over \{LEFT\} \( (.*?) RIGHT \)( ?LEFT \( .*? RIGHT \)|\^\{\d\})", r"over {LEFT ( \1 RIGHT )\2}", e)
    e = re.sub(r"\brm log ` it\b\s*", "log ` ", e)
    for _ in range(3):                                 # 낮은 식의 LEFT ( … RIGHT ) → ( … )
        e = re.sub(r"LEFT \(\s*((?:(?!LEFT|RIGHT|\bover\b|\broot\b|\bsqrt\b|\bsum\b|BOX|\bbox\b).)*?)\s*RIGHT \)", r"(\1)", e)
    e = re.sub(r"(?<![A-Za-z])([fghpPQS]) \(", r"\1(", e); e = re.sub(r"(?<=\)) (?=\()", "", e)
    e = re.sub(r"\b(root|sqrt)\s+(?!\{)([^\s`~)}]+)", r"sqrt {\2}", e)
    e = re.sub(r"\broot\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})(?!\s*of)", r"sqrt \1", e)
    e = re.sub(r"\bover (?!\{)([^\s`~)}]+)", r"over {\1}", e)
    e = re.sub(r"\b(?:box|BOX) ?\{[~ ]*\(?([가나다라마])\)?[~ ]*\}", r"BOX{~(\1)~}", e); e = e.replace("box {", "BOX{")
    e = re.sub(r"(\d)\s*`*\s*rm (cm|km|kg|mm|m|g|L)\b(?!`)", r"\1 ` rm \2", e)
    e = re.sub(r"\[`?\s*(\w)\s*`?\]", r"[\1]", e); e = re.sub(r"\s*`\s*RIGHT", " RIGHT", e); e = re.sub(r"(LEFT [\[({])\s*`\s*", r"\1 ", e)
    m = re.fullmatch(r"\{(.*)\}", e)
    if m:
        d = 0
        for c in m.group(1):
            d += (c == "{") - (c == "}")
            if d < 0:
                break
        else:
            e = m.group(1).strip()
    e = re.sub(r"\s+", " ", e); return e.strip(" `")


if getattr(fx, "V", 2) >= 3:
    txt = re.sub(r"\$([㉠-㉭])\s*[－-]\s*([㉠-㉭])\$", r"\1$-$\2", txt)
    txt = re.sub(r"\$([^$\n]*)\$", lambda m: "$" + post_eq(m.group(1)) + "$", txt)
    txt = re.sub(r"((?:점|직선|선분|변|호|현|사각형|정사각형|삼각형|각)(?:은|는|이|가)? ?)((?:\$(?:rm )?[A-Z]{1,4}'?\$(?:, |와 |과 )?)+)", lambda m: m.group(1) + re.sub(r"\$([A-Z])", r"$rm \1", m.group(2)), txt)
    txt = re.sub(r"(?<![A-Za-z])\$([A-Z]'?)\((-?[\d.]+,~-?[\d.]+)\)", r"$rm \1(\2)", txt)
    txt = re.sub(r"(?<=[㉠-㉭])\s*([-+])\s*(?=[㉠-㉭])", r"$\1$", txt); txt = txt.replace("정수부분", "정수 부분").replace("소수부분", "소수 부분")
    txt = re.sub(r"(?m)^▶ (-?[\d.]+)$", r"▶ $\1$", txt); txt = re.sub(r"\btriangle ([A-Z]{3})\b", r"triangle rm \1", txt)
    txt = re.sub(r"\$\(([ivx]+)\)\$", r"(\1)", txt)
    txt = re.sub(r"\$([^$\n]*?)\s*`*\(\s*(?:because|BECAUSE)\s*([^$\n]*)\)\$", r"$\1$ (∵ $\2$)", txt).replace("$$ (∵", "(∵")
    txt = re.sub(r"\s*\$cdots\$\s*([㉠-㉭])", r" …… \1", txt); txt = re.sub(r"개 ?이다|(?<=\$)개다", "개이다", txt)
    txt = re.sub(r"(?<=\$)이상", " 이상", txt); txt = re.sub(r"(?<=\$)이하", " 이하", txt); txt = txt.replace("，", ", "); txt = re.sub(r"(?<=\S)\((참|거짓)\)", r" (\1)", txt)
    txt = re.sub(r"(\$cdots\$\)) (?=(으로|로|을|를|인|일|이|의|에)\b)", r"\1", txt); txt = re.sub(r"(?<=\$)\((?=\$n=)", " (", txt)
    txt = re.sub(r"(?<=\$)대신", " 대신", txt); txt = txt.replace("떄", "때").replace("{참고}", "[참고]").replace("Ⅰ.", "Ⅰ.")
    txt = re.sub(r"([가-힣])\$(?=LEFT \{|p\()", r"\1 $", txt)
    txt = re.sub(r"(?m)^∴ (?=.*∴)", "∴ ", txt)
    txt = re.sub(r"(?m)^([^#▶&\n].*오\.)\n&(\(단, [^\n]*\))$", lambda m: m.group(1) + " " + m.group(2) if len(re.sub(r"[ {}$_^~`]|!=0", "", m.group(2))) <= 16 else m.group(0), txt)      # 짧은 단서는 문장에 이어 씀
    txt = re.sub(r"[\s`]*\bcdots(?:\s+cdots)?\s*`*\s*([㉠-㉭])\$", r"$ …… \1", txt); txt = re.sub(r"\$\s*\$ …… ", "…… ", txt); txt = re.sub(r"(?<=\S)…… (?=[㉠-㉭])", " …… ", txt)
    txt = re.sub(r"\$[^$\n]*\$", lambda m: ", ".join(re.findall("[㉠-㉭]", m.group(0))) if re.fullmatch(r"\$[㉠-㉭](?:,~[㉠-㉭])*\$", m.group(0)) else m.group(0), txt)
    txt = re.sub(r"([㉠-㉭]),(?=[㉠-㉭])", r"\1, ", txt)
    if getattr(fx, "V", 0) >= 4:                       # 7단원부터: 수식·띄어쓰기 마저 다듬기
        def eq4(m):
            e = m.group(1)
            e = re.sub(r"[\s`]*(?:>=|≥|GEQ)[\s`]*", " ge ", e); e = re.sub(r"[\s`]*(?:<=|≤|LEQ)[\s`]*", " le ", e)
            e = re.sub(r"(?<=[\w)}'])`+(?=[\w(^])", " ", e); e = re.sub(r"\s+(?=\^\{)", "", e); e = re.sub(r"\^\{([a-z])\}\s*\^\{(\d)\}", r"^{\1^{\2}}", e)
            return "$" + e.strip() + "$"
        txt = "\n".join(l if l.startswith("{") else re.sub(r"\$([^$\n]*)\$", eq4, l) for l in txt.split("\n"))
        txt = re.sub(r"\s*\$?\(\s*\$?([a-zA-Z]) ?> ?0\)?\$\)?(?=(?:로|으로|라|이라) )", r"$ ($\1>0$)", txt).replace("$$ (", "$ (")
        txt = re.sub(r"(?<=\$)(또는|이고|일 때|에서) ?(?=\$)", lambda m: (" 또는 " if m.group(1) == "또는" else m.group(1) + " "), txt)
        txt = re.sub(r"(?<=\$)(?=위의|위에|만원|이라고 하면)", " ", txt).replace("$ 이라고 하면", "$이라 하면").replace("이식을", "이 식을").replace("진수 의", "진수의"); txt = re.sub(r"[,，]\s*∴", " ∴", txt)
        txt = re.sub(r"(?m)^(∴ )?(즉|이때|또|한편|그런데|따라서)[,，] ?", lambda m: (m.group(1) or "") + m.group(2) + (", " if m.group(2) in ("즉", "한편") else " "), txt); txt = re.sub(r"(?m)^즉 ", "즉, ", txt)
        txt = "\n".join(l if l.startswith("{") else re.sub(r"(\$[^$\n]*\$)|(?<![\w.])(\d+)(?=(?:개|이다|인 |보다|이므로|이상|이하|만 |[.]$))", lambda m: m.group(1) or "$%s$" % m.group(2), l) for l in txt.split("\n"))
        txt = re.sub(r"(라|이라)고 하면", r"\1 하면", txt); txt = txt.replace("{다른 풀이}", "[다른 풀이]")
        txt = re.sub(r"\s*\bDEG\b[ `]*", " ° ", txt); txt = re.sub(r"° (?=[}$)+<,-])", "°", txt)      # 각도는 90 °
    def item(m):                                       # 다듬은 글에서 문항마다 고침: fx.T {번호: [(전, 후)]}, fx.NEW {번호: 글 전체}, fx.STEMF, fx.SOLF
        n = int(m.group(1)); b = m.group(2)
        if n in getattr(fx, "NEW", {}):
            return "#%d\n%s\n" % (n, fx.NEW[n].strip("\n"))
        a, c = re.split(r"(?m)^▶ ", b, maxsplit=1)
        if n in getattr(fx, "STEMF", {}):
            a = fx.STEMF[n].strip("\n") + "\n"
        if n in getattr(fx, "SOLF", {}):
            c = c.split("\n")[0] + "\n" + fx.SOLF[n].strip("\n") + "\n"
        b = a + "▶ " + c
        for old, new in getattr(fx, "T", {}).get(n, []):
            if old not in b:
                WARN.append("%d: 다듬은 글에서 못 찾음 %r" % (n, old))
            b = b.replace(old, new)
        return "#%d\n%s" % (n, b)
    txt = re.sub(r"(?ms)^#(\d+)\n(.*?)(?=^#\d+\n|\Z)", item, txt.rstrip("\n") + "\n").rstrip("\n")
    for n in sorted(set(getattr(fx, "NEW", {})) - set(items)):      # 다른 단원에서 옮겨 온 문항
        txt += "\n#%d\n%s" % (n, fx.NEW[n].strip("\n"))
for old, new in getattr(fx, "POST", []):
    if old not in txt:
        WARN.append("끝 고침 못 찾음 %r" % old)
    txt = txt.replace(old, new)
if getattr(fx, "ORDER", None):                        # 문항 차례 바꾸기: 새 차례대로 적은 옛 번호
    P = {int(m.group(1)): m.group(2) for m in re.finditer(r"(?ms)^#(\d+)\n(.*?)(?=^#\d+\n|\Z)", txt.rstrip("\n") + "\n")}
    assert sorted(P) == sorted(list(fx.ORDER) + list(getattr(fx, "DROP", ()))), set(P) ^ set(fx.ORDER)   # DROP: 뺀 문항(원본 번호)
    txt = "".join("#%d\n%s" % (k + 1, P[o]) for k, o in enumerate(fx.ORDER)).rstrip("\n")
open(OUT, "w", encoding="utf-8").write(txt)
print("\n".join(WARN) or "경고 없음")
