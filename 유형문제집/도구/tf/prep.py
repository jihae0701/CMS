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
    s = re.sub(r"`(le|ge) ?`?", r" \1 ", s); s = re.sub(r"`(?=\d)", "", s) if re.search(r"\b(le|ge)\b", s) and "log" not in s else s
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
         ("오른쪽 그림과 같이", "그림과 같이"), ("다음 그림과 같이", "그림과 같이"), ("근과 계수와의 관계", "근과 계수의 관계"),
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
    if not m:
        return None
    w = m.group(1)
    return s[:m.start()] + w + josa(w, "을", "를") + " 구하시오." + s[m.end():]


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
items = {}
for m in re.finditer(r"\n#(\d+)\n(.*?)(?=\n#\d+\n|\Z)", raw, re.S):
    n, body = int(m.group(1)), m.group(2)
    a, b = body.index("▶"), body.index("◀")
    items[n] = [body[:a], body[a + 1:b], body[b + 1:]]
fx.move(items)

out = []
for n in sorted(items):
    stem, sol, after = items[n]
    if n in getattr(fx, "STEM", {}):                  # 문제 글을 통째로 새로 씀(선택지는 원본 것을 읽음)
        stem = fx.STEM[n]; after = "\n".join(l for l in after.split("\n") if l.strip()[:1] in tuple(CIRC))
    if n in getattr(fx, "SOL", {}):                   # 풀이를 통째로 새로 씀(정답 줄은 원본 것)
        sol = sol.strip("\n").split("\n")[0] + "\n" + fx.SOL[n].strip("\n") + "\n"
    for old, new in fx.FIX.get(n, []):                 # 원본 글에서 바로 고침(개수를 맞춰 봄)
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
        ans = line(choices[a])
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
        if done != 1:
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
                    if L and not re.match(r"\(?[가-하ㄱ-ㅎ]\)|[ㄱ-ㅎ]\.|\[|점|•|\(제|\$vdots", t):
                        L[-1] += " " + t
                    else:
                        L.append(t)
                out.append("[[%s" % b[0]); out.extend(L); out.append("]]")
            else:
                out.append("[[grid %d" % fx.GRID.get(n, 3)); out.extend(line(t) for t in b[1]); out.append("]]")
    emit(q, "")
    out.append("▶ " + ans)
    emit(SO, "")
txt = "\n".join(out)
txt = re.sub(r"⏎", "\n", txt)
for old, new in getattr(fx, "POST", []):
    if old not in txt:
        WARN.append("끝 고침 못 찾음 %r" % old)
    txt = txt.replace(old, new)
open(OUT, "w", encoding="utf-8").write(txt)
print("\n".join(WARN) or "경고 없음")
