# -*- coding: utf-8 -*-
"""CLIMATH(c) 미적분Ⅱ 단원 틀(mi2_frame.py 출력)에 고른 문항을 1단원 서식으로 채운다 (2026-12-15).

python3 도구/mi2_fill.py <단원 틀.hwpx> <1단원.hwpx> <고르기 명세.py> <문항목록 폴더> <출력.hwpx>

고르기 명세(도구/mi2/sNN.py):
  STEP1 = [[문항, ...] (개념 01), [..] (개념 02), ...]
  STEP2 = [[문항, ...] (유형 01), ...]
  STEP3 = [문항, ...]
  문항 = "L02:177"                (문항목록 L02.json의 미주 번호 177)
       | ("L02:144", "L02:145")   (묶음: (1), (2) … 작은 문제로 한 문항)
       | {"id": "L02:177", "rep": [(옛 글, 새 글), ...], "ans": "새 정답 글", "keep_choices": False, ...}
         srep: 풀이 글 고치기, join: 문제 문단 합치기, ans_to_sol: 원본 정답 줄을 풀이 첫 줄로
문항목록(JSON)은 mi2_src.py가 만든다. 그림은 문항목록의 원본 hwpx에서 꺼낸다.
서식(1단원과 같음):
  문제 첫 문단 22(글자 44, 미주 표시 46) · 잇는 문단 1 · '(단, …)' 76(오른쪽) · 그림 12(가운데) · 보기·조건 상자는 1단원 상자 복제.
  미주: 첫 줄 문단 0·글자 61 ' 정답 ' + 정답, 풀이 문단 36(스타일 22)·글자 59.
  쪽: 개념 상자 왼쪽 단(나머지 빈 줄) → 문항은 다음 단부터, 한 단에 2~3문항(빈 줄로 고르게), 유형마다 새 단(columnBreak).
"""
import sys, os, re, json, zipfile, importlib.util, random, html as H
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "수식규칙", "hwp-equation-rules"))
import fix_mi2_eqrules as FX           # noqa: E402
import eqcheck as EC                    # noqa: E402
import hwpcanon as HC                   # noqa: E402

FRAME, TPL1, SPEC, CATDIR, OUT = sys.argv[1:6]
spec = importlib.util.spec_from_file_location("spec", SPEC)
SP = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SP)

zf = zipfile.ZipFile(FRAME)
FILES = {i.filename: zf.read(i.filename) for i in zf.infolist()}
INFOS = zf.infolist()
X = FILES["Contents/section0.xml"].decode()
T1 = zipfile.ZipFile(TPL1).read("Contents/section0.xml").decode()
nolines = lambda s: re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", s, flags=re.S)
LOG = []


def tops_of(x):
    tops, depth = [], 0
    for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", x):
        if m.group(0).startswith("<hp:p "):
            if depth == 0:
                start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                tops.append((start, m.end()))
    return tops


# ---------------------------------------------------------------- id
_nid = [max(int(v) for v in re.findall(r'\b(?:id|instid|instId)="(\d+)"', X + T1)) + 20000]


def nid():
    _nid[0] += 1
    return _nid[0]


def renum(s):
    s = re.sub(r'(<hp:(?:tbl|pic|rect|container|equation|ellipse|line|polygon|curve|arc) id=")\d+', lambda m: m.group(1) + str(nid()), s)
    return re.sub(r'instid="\d+"', lambda m: 'instid="%d"' % nid(), s)


# ---------------------------------------------------------------- 1단원 견본
T1P = [nolines(T1[a:b]) for a, b in tops_of(T1)]
ENS1 = list(re.finditer(r"<hp:endNote\b.*?</hp:endNote>", T1, re.S))
m2 = ENS1[1]                                        # 2번 문제: 보기형(라벨 사각형 + 보기 표)
LABEL = re.compile(r'<hp:rect id="\d+".*?</hp:rect>', re.S).search(T1, m2.end()).group(0)
assert "보</hp:t>" in LABEL
BOGI_P = next(p for p in T1P if "<hp:tbl " in p and "ㄱ. " in p and 'binaryItemIDRef="image4"' in p and p.count("<hp:tbl ") == 1)
COND_P = next(p for p in T1P if 'paraPrIDRef="16" styleIDRef="2"' in p[:120] and "(가) " in p)
PIC_T = re.search(r'<hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="image8".*?</hp:pic>', T1, re.S).group(0)


# ---------------------------------------------------------------- 수식
from eqlive import measure  # noqa: E402

CACHE = os.path.join(HERE, "eqcache.json")
EQ = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
BAD_MEASURE = set()


def eq_sizes(scripts):
    todo = sorted(s for s in scripts if s not in EQ)
    if not todo:
        return
    for k in range(0, len(todo), 400):
        part = todo[k:k + 400]
        res, latex = measure(part)
        for sc, r, lx in zip(part, res, latex):
            if r[3]:
                LOG.append("수식 크기 어림: %s" % sc)
                r = [0.55 * len(sc) * 8, 18, 14, None]
                BAD_MEASURE.add(sc)
            w, h, asc = r[0], r[1], r[2]
            W = int(68.8 * w + 61)
            if h > 20.5:
                Hh = int(max(1125, 57.14 * h + 303))
            elif "sqrt" in sc or "root" in sc:
                Hh = 1538
            elif "_" in sc:
                Hh = 1350
            elif "^" in sc:
                Hh = 1313
            else:
                Hh = 1125
            BL = int(max(50, min(90, 111.7 * (asc / h) - 2.6))) if h else 85
            EQ[sc] = (W, Hh, BL)
        json.dump({k: v for k, v in EQ.items() if k not in BAD_MEASURE}, open(CACHE, "w"), ensure_ascii=False)


def eq_xml(sc):
    W, Hh, BL = EQ[sc]
    return ('<hp:equation id="%d" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" '
            'lock="0" dropcapstyle="None" version="Equation Version 60" baseLine="%d" textColor="#000000" baseUnit="1100" '
            'lineMode="CHAR" font="HancomEQN"><hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
            '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
            'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
            '<hp:outMargin left="56" right="56" top="0" bottom="0"/><hp:shapeComment>수식입니다.</hp:shapeComment>'
            '<hp:script>%s</hp:script></hp:equation>') % (nid(), BL, W, Hh, escape(sc))


def _lim_sub(m):
    inner = m.group(1)
    inner = re.sub(r"\s*`*\s*(?:->|rarrow)\s*`*\s*", " `rarrow `", inner)
    inner = re.sub(r"\bINF\b", "inf", inner).strip()
    return "lim _{%s}" % inner


def fix_eq(sc):
    s = H.unescape(sc).replace("\t", " ").replace("\n", " ").replace("ﾟ", " °").strip()
    s = re.sub(r"\b(?:COLOR|color)\s*\{\s*[\d,\s]+\}\s*", "", s)
    s = re.sub(r"\^\s*`\s*\^\s*`", " ", s)          # 수능특강 원본 수식 속 빈 첨자 '^`^`'(구간별 함수 cases)
    s = s.replace("\u200c", "").replace("\u200b", "")  # 폭 없는 글자
    s = re.sub(r"((?:LEFT|left)\s*\{(?:(?!left|right|LEFT|RIGHT)[^{}|])*?)\s*`*\s*(?<![a-z])\|\s*`*\s*", r"\1 left| ", s, count=1)  # 조건제시법 막대 → left|
    s = re.sub(r"\bSUCC", " > ", s)                  # 고쟁이 원본의 부등호(SUCC/PREC, 뒤에 글자가 붙기도 함)
    s = re.sub(r"\bPREC", " < ", s)
    s = re.sub(r"\bRM(?=[A-Z])", "rm ", s)
    s = re.sub(r"(?<![A-Za-z])([fghFGHVS])`+\s*(?=LEFT\s*\()", r"\1 ", s)   # 'f` LEFT ( x RIGHT )' 함수 이름 뒤 빈칸 기호 빼기
    s = re.sub(r"(?:\brm\s*)?\\([A-Z]+)(?![A-Za-z])", r"rm \1", s)   # 고쟁이 원본의 점 이름 '\AB' → rm AB
    # 라이트쎈 원본의 사용자 글자(PUA): U+E050 = 프라임('), U+E04D = 절댓값 막대(|)
    s = re.sub(r"(?<=[A-Za-z])\ue050", "`'", s).replace("\ue050", "'")
    s = re.sub(r"\ue04d([^\ue04d]*)\ue04d", r" left| \1 right| ", s).replace("\ue04d", "|")
    s = re.sub(r"(?<![A-Za-z])(?:rm\s*)?bar\s*([A-Z]{2,3})(?![A-Za-z])", r"overline {rm \1}", s)   # 선분 bar AB → overline {rm AB}
    s = re.sub(r"(?<!\{)(overline \{rm [A-Z]{2,3}\})\s*over\s*(overline \{rm [A-Z]{2,3}\})", r"{\1} over {\2}", s)  # 선분 비: 분자·분모를 묶음
    s = re.sub(r"\b(GEQ|LEQ|GE|LE)(?=[a-z0-9(])", r"\1 ", s)
    if s.count("{") > s.count("}"):                  # 원본에서 끝 '}'가 빠진 식: 끝에 닫아 줌
        s += " }" * (s.count("{") - s.count("}"))
    s = HC.canon(s)
    s = FX.fix(s)
    s = re.sub(r"\blim\s*_\s*\{((?:[^{}]|\{[^{}]*\})*)\}", _lim_sub, s)
    s = re.sub(r"\b(int|oint)\s*_\s*\{\s*\}\s*\^\s*\{\s*\}", r"\1", s)   # 부정적분의 빈 끝
    s = re.sub(r"\bINF\b", "inf", s)
    s = re.sub(r"(?<=[A-Za-z0-9}])\s*[`~]*\s*(?:->|\brarrow\b)\s*[`~]*\s*(?=[-+0-9A-Za-z{])", " `rarrow `", s)
    s = re.sub(r"\bBULLET\b", "CDOT", s)
    # (m) 고쟁이·수능특강·기출의 미래 식: 관계 기호 뒤 음수 it-, 맨 막대 절댓값, 대문자 SIM
    s = re.sub(r"(=|<|>|\bleq|\bgeq)[\s`~]*-\s*(?=[0-9A-Za-z{(])", r"\1 it-", s)
    if "left|" not in s and "LEFT|" not in s and "LEFT |" not in s and "left |" not in s:
        s = re.sub(r"\|\s*([^|{}#&]{1,20}?)\s*\|", r"left| \1 right|", s)
    s = re.sub(r"\bSIM\b", "sim", s)
    # 기출의 미래: vert a _{n} vert → left| a _{n} right|
    s = re.sub(r"(?<![A-Za-z])vert\s*((?:[^{}|]|\{[^{}]*\})+?)\s*vert(?![A-Za-z])", r"left| \1 right|", s)
    s = re.sub(r"\^\s*\{([^{}]*)\}\s*\^\s*\{([^{}]*)\}", r"^{\1 ^{\2}}", s)   # e^x^2 → e^{x^{2}}
    s = s.replace("＞", ">").replace("＜", "<")
    s = re.sub(r"\^\s*\{\s*C\s*\}", "^{{C}}", s)    # 적분상수 e^C (미적분Ⅱ에는 여집합이 없음)
    s = re.sub(r"\s*\bDEG\b", " \u00b0", s)
    s = re.sub(r"\^\s*\{\s*circ\s*\}", " \u00b0", s)
    # 삼각함수 뒤 띄움(`)
    s = re.sub(r"\b(sin|cos|tan|sec|csc|cot)\s*(?!`)(?=[A-Za-z0-9({])", lambda m: m.group(1) + " `", s)
    s = re.sub(r"\{\s*\}\s*(?=\{)", "", s)            # lim _{…} {} {…} 의 빈 묶음
    s = re.sub(r"(lim _\{[^{}]*\})\s*\{\s*\}", r"\1", s)   # lim _{…} {} sqrt …
    s = re.sub(r"\broot\s*\{(?![^{}]*\}\s*of\b)", "sqrt {", s)   # 'root {3} of {x}'(거듭제곱근)는 그대로
    s = re.sub(r"\broot\s+([0-9A-Za-z]+)\b(?!\s*of)", r"sqrt {\1}", s)
    s = re.sub(r"\bsqrt\s+([0-9A-Za-z]+)\b", r"sqrt {\1}", s)
    if "#" not in s:                                   # 좌표·목록 쉼표 뒤 '~' ((2,0) → (2,~0))
        s = re.sub(r",\s*(?=[0-9A-Za-z(\-])", ",~", s)
    s = re.sub(r" {2,}", " ", s)
    return s.strip()


def head_segs(h):
    """머리글 '…$수식$…' → 조각"""
    out = []
    for i, part in enumerate(h.split("$")):
        if part:
            out.append(["e" if i % 2 else "t", part])
    return out


def eq_issues(sc):
    try:
        return EC.check_script(sc)
    except Exception as e:  # noqa
        return ["검사 실패 %s" % e]


# ---------------------------------------------------------------- 글 다듬기
WORD = [("구하여라", "구하시오"), ("조사하여라", "조사하시오"), ("나타내어라", "나타내시오"), ("보여라", "보이시오"),
        ("구하라", "구하시오"), ("오른쪽 그림과 같이", "그림과 같이"), ("오른쪽 그림은", "그림은"), ("오른쪽 그림에서", "그림에서"),
        ("오른쪽 그림", "그림"), ("다음 그림과 같이", "그림과 같이"), ("아래 그림과 같이", "그림과 같이")]


def fix_text(t):
    t = t.replace("ﾟ", "°")
    t = t.replace("\U000f0040", "∽").replace("\U000f005a", "∥")   # 원본 사용자 글자: 닮음, 평행
    for a, b in WORD:
        t = t.replace(a, b)
    for a, b in (("골라라", "고르시오"), ("답하여라", "답하시오"), ("하여라", "하시오"), ("써라", "쓰시오"), ("보여라", "보이시오"), ("구하라", "구하시오")):
        t = t.replace(a, b)
    t = re.sub(r"(구하시오|고르시오|조사하시오|답하시오)(?=\s*$)", r"\1.", t) if not re.search(r"(구하시오|고르시오|조사하시오|답하시오)\.\s*$", t) else t
    t = re.sub(r"\(\s+단,", "(단,", t)
    t = re.sub(r"\(단,(?=\S|$)", "(단, ", t)
    t = re.sub(r"(?<=\S) {2,}(?=\S)", " ", t)
    return t


# ---------------------------------------------------------------- 조각 → XML
TAB = '<hp:tab width="4000" leader="0" type="1"/>'
BINS = {}          # (원본, bin) → 새 bin 이름
NEWBIN = {}        # 새 bin → (데이터, 확장자)
_bin_no = [1000]


def add_bin(cat, b):
    key = (cat["src"], b)
    if key not in BINS:
        src = cat["src"] if os.path.exists(cat["src"]) else os.path.join(os.path.dirname(os.path.abspath(CATDIR)), cat["src"])
        z = zipfile.ZipFile(src)
        path = cat["pics"].get(b)
        if not path:  # 목록에 빠졌지만 원본 BinData에 있는 그림
            path = next((n for n in z.namelist() if n.startswith("BinData/%s." % b)), None)
        if not path:
            LOG.append("그림 없음 %s %s" % key)
            return None
        _bin_no[0] += 1
        name = "image%d" % _bin_no[0]
        ext = path.rsplit(".", 1)[1].lower()
        NEWBIN[name] = (z.read(path), ext)
        BINS[key] = name
    return BINS[key]


FIGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "그림")
_FIGW = os.path.join(FIGDIR, "mi2p_widths.json")
FIGW = json.load(open(_FIGW)) if os.path.exists(_FIGW) else {}
REDRAWN = []


def redrawn_bin(cat, b, pid=""):
    """그림 약속대로 다시 그린 문제 그림(도구/그림/mi2p_<목록>_<번호>.png)이 있으면 그것을 씀. 해설 그림은 원본 그대로."""
    if "redraw" not in cat:
        cat["redraw"] = {}
        nos = [i["no"] for i in cat["items"]]
        positional = len(set(nos)) < len(nos)          # 수능특강: 강마다 번호가 다시 시작 → 목록 순서(1부터)
        for k, it in enumerate(cat["items"]):
            fn = "mi2p_%s_%s.png" % (cat.get("key", ""), k + 1 if positional else it["no"])
            if fn not in FIGW:
                continue
            ps = [g for q in it["stem"] for g in q["segs"] if g[0] == "pic"]
            big = max([g[2] for g in ps if len(g) > 2] or [0])
            for g in ps:   # 글 속 작은 모양 그림(◺ 모양, '빈출'·'평가원기출' 표지 등)은 원본 그대로 — 가장 큰 그림의 반 넘는 것만
                if len(g) < 4 or g[2] > max(4000, big / 2):
                    cat["redraw"][g[1]] = fn
    fn = cat["redraw"].get(b)
    if not fn:
        return None
    from PIL import Image
    data = open(os.path.join(FIGDIR, fn), "rb").read()
    key = ("redraw", fn)
    if key not in BINS:
        _bin_no[0] += 1
        BINS[key] = "image%d" % _bin_no[0]
        NEWBIN[BINS[key]] = (data, "png")
        REDRAWN.append(fn)
        if not pid.replace("gj-", "").endswith(fn[:-4].split("_")[-1]):
            LOG.append("다시 그린 그림이 다른 문항에 들어감? %s ← %s(%s)" % (pid, fn, b))
    pw, ph = Image.open(os.path.join(FIGDIR, fn)).size
    w = int(FIGW[fn])
    return BINS[key], w, int(w * ph / pw)


def pic_xml(name, w, h):
    from PIL import Image
    import io
    data, ext = NEWBIN[name]
    try:
        pw, ph = Image.open(io.BytesIO(data)).size
    except Exception:
        pw, ph = w // 75, h // 75
    ow, oh = pw * 75, ph * 75
    s = PIC_T
    s = re.sub(r'binaryItemIDRef="image8"', 'binaryItemIDRef="%s"' % name, s)
    s = re.sub(r'<hp:orgSz width="\d+" height="\d+"/>', '<hp:orgSz width="%d" height="%d"/>' % (ow, oh), s)
    s = re.sub(r'<hp:curSz width="\d+" height="\d+"/>', '<hp:curSz width="%d" height="%d"/>' % (w, h), s)
    s = re.sub(r'centerX="\d+" centerY="\d+"', 'centerX="%d" centerY="%d"' % (w // 2, h // 2), s)
    s = re.sub(r'<hc:scaMatrix e1="[\d.]+" e2="0" e3="0" e4="0" e5="[\d.]+" e6="0"/>',
               '<hc:scaMatrix e1="%.6f" e2="0" e3="0" e4="0" e5="%.6f" e6="0"/>' % (w / ow, h / oh), s)
    s = re.sub(r'<hp:imgRect>.*?</hp:imgRect>', '<hp:imgRect><hc:pt0 x="0" y="0"/><hc:pt1 x="%d" y="0"/><hc:pt2 x="%d" y="%d"/><hc:pt3 x="0" y="%d"/></hp:imgRect>' % (ow, ow, oh, oh), s, flags=re.S)
    s = re.sub(r'<hp:imgClip [^>]*/>', '<hp:imgClip left="0" right="%d" top="0" bottom="%d"/>' % (ow, oh), s)
    s = re.sub(r'<hp:imgDim [^>]*/>', '<hp:imgDim dimwidth="%d" dimheight="%d"/>' % (ow, oh), s)
    s = re.sub(r'<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="\d+"', '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d"' % (w, h), s)
    s = re.sub(r"<hp:shapeComment>.*?</hp:shapeComment>", "<hp:shapeComment>그림입니다.</hp:shapeComment>", s, flags=re.S)
    return renum(s)


PUA_ARROW = {"\U000f0026": "NEARROW", "\U000f0025": "NEARROW", "\U000f0023": "SEARROW", "\U000f0028": "SEARROW"}


def runs(segs, cat, need):
    """인라인 조각(글·수식·탭·줄바꿈) → run 안 XML. 그림·표·상자는 따로(밖으로) 뺀다 → (xml, 따로 뺀 것들)"""
    out, extra = [], []
    segs2 = []
    for g in segs:   # 고쟁이 원본 표의 굽은 화살표(사용자 글자, 볼록까지 나타냄) → 수식 NEARROW/SEARROW (볼록은 표의 f'' 줄이 나타냄)
        if g[0] == "t" and any(c in g[1] for c in PUA_ARROW):
            for piece in re.split("([%s])" % "".join(PUA_ARROW), g[1]):
                if piece in PUA_ARROW:
                    segs2.append(["e", PUA_ARROW[piece]])
                elif piece:
                    segs2.append(["t", piece])
        else:
            segs2.append(g)
    for g in segs2:
        k = g[0]
        if k == "t":
            t = fix_text(g[1])
            if t:
                out.append("<hp:t>%s</hp:t>" % escape(t))
        elif k == "e":
            sc = fix_eq(g[1])
            if not sc:
                continue
            bare = re.sub(r"\{[^{}]*\}", "", sc)
            if re.search(r"[가-힣]", bare) and not re.search(r"\b(cases|pile|matrix)\b|#", sc):
                for piece in re.split(r"([가-힣][가-힣~` ]*)", sc):
                    if not piece.strip():
                        continue
                    if re.match(r"[가-힣]", piece):
                        out.append("<hp:t>%s</hp:t>" % escape(re.sub(r"[~`]+", " ", piece)))
                    else:
                        need.add(piece.strip())
                        out.append(("EQ", piece.strip()))
                continue
            need.add(sc)
            out.append(("EQ", sc))
        elif k == "tab":
            out.append("<hp:t>%s</hp:t>" % TAB)
        elif k == "br":
            out.append("<hp:t><hp:lineBreak/></hp:t>")
        elif k in ("pic", "tbl", "box", "label"):
            extra.append(g) if k != "label" else out.append(("LABEL",))
    return out, extra


def render_inline(parts):
    s = []
    for p in parts:
        if isinstance(p, tuple):
            s.append(eq_xml(p[1]) if p[0] == "EQ" else renum(LABEL))
        else:
            s.append(p)
    return "".join(s) or "<hp:t/>"


def P(pp, st, cp, inner, colbreak=0):
    return ('<hp:p id="2147483648" paraPrIDRef="%s" styleIDRef="%s" pageBreak="0" columnBreak="%d" merged="0">'
            '<hp:run charPrIDRef="%s">%s</hp:run></hp:p>') % (pp, st, colbreak, cp, inner)


# ---------------------------------------------------------------- 높이 어림
COLW = 29620


def _cw(ch):
    if ch == " ":
        return 475
    if "가" <= ch <= "힣" or "ㄱ" <= ch <= "ㆎ" or ch in "①②③④⑤⑴⑵⑶⑷⑸ⅰⅱⅲ➡⇨":
        return 950
    if ch in ".,()[]:;'\"":
        return 330
    return 520


def line_heights(parts, width=COLW, minh=1000):
    """parts(render 전) → 줄 높이 목록"""
    words, cw, ch = [], 0, minh
    for p in parts:
        if isinstance(p, tuple):
            if p[0] == "EQ":
                W, Hh, _ = EQ[p[1]]
                cw += W + 112
                ch = max(ch, Hh)
            else:
                cw += 3000
            continue
        if "<hp:lineBreak/>" in p:
            words.append((cw, ch)); words.append(("BR", 0)); cw, ch = 0, minh
            continue
        if TAB in p:
            words.append((cw, ch)); words.append((4000, minh)); cw, ch = 0, minh
            continue
        t = H.unescape(re.sub(r"<[^>]+>", "", p))
        for c in t:
            if c == " ":
                if cw:
                    words.append((cw, ch))
                cw, ch = 0, minh
            else:
                cw += _cw(c)
    if cw:
        words.append((cw, ch))
    hs, x, h = [], 0, minh
    for w, wh in words:
        if w == "BR":
            hs.append(h); x, h = 0, minh
            continue
        add = w if x == 0 else 475 + w
        if x and x + add > width:
            hs.append(h)
            x, h = w, wh
        else:
            x += add
            h = max(h, wh)
    hs.append(h)
    return hs


def para_h(parts, width=COLW, first=False):
    hs = line_heights(parts, width, 1400 if first else 1000)
    return sum(h + 600 for h in hs)


# ---------------------------------------------------------------- 상자(보기·조건)
def box_para(tpl, item_parts, label=False):
    """1단원 보기 표(라벨) 또는 조건 표를 복제해 안쪽 상자에 문단들을 넣는다. item_parts: [parts]"""
    t = tpl
    rect_i = t.find("<hp:rect ", t.find('borderFillIDRef="19"'))
    dt = re.search(r'(<hp:drawText[^>]*><hp:subList[^>]*>)(.*?)(</hp:subList>)', t[rect_i:], re.S)
    a = rect_i + dt.start(2)
    b = rect_i + dt.end(2)
    first = re.match(r'<hp:p [^>]*>', dt.group(2)).group(0)
    run = re.search(r'<hp:run charPrIDRef="\d+">', dt.group(2)).group(0)
    paras, hs = [], []
    for parts in item_parts:
        paras.append(first + run + render_inline(parts) + "</hp:run></hp:p>")
        hs += line_heights(parts, 29211 - 850 - 3480)
    box_h = sum(max(h, 1125) for h in hs) + 600 * (len(hs) - 1) + 567 + 300
    old_box = int(re.search(r'<hp:curSz width="(\d+)" height="(\d+)"/>', t[rect_i:]).group(2))
    old_tbl = int(re.search(r'<hp:tbl .*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="(\d+)"', t, re.S).group(1))
    t = t[:a] + "".join(paras) + t[b:]
    seg = t[rect_i:]
    seg = re.sub(r'(<hp:curSz width="\d+" height=")%d"' % old_box, lambda m: m.group(1) + '%d"' % box_h, seg, count=1)
    seg = re.sub(r'(<hp:rotationInfo angle="0" centerX="\d+" centerY=")\d+', lambda m: m.group(1) + str(box_h // 2), seg, count=1)
    seg = re.sub(r'(<hc:scaMatrix e1="[\d.]+" e2="0" e3="0" e4="0" e5=")[\d.]+', lambda m: m.group(1) + "%.6f" % (box_h / 8504), seg, count=1)
    seg = re.sub(r'(<hp:sz width="10000" widthRelTo="COLUMN" height=")\d+', lambda m: m.group(1) + str(box_h), seg, count=1)
    t = t[:rect_i] + seg
    t = re.sub(r'(<hp:tbl .*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height=")%d"' % old_tbl,
               lambda m: m.group(1) + '%d"' % (old_tbl - old_box + box_h), t, count=1, flags=re.S)
    t = re.sub(r'<hp:p id="2147483648" paraPrIDRef="\d+" styleIDRef="\d+"', '<hp:p id="2147483648" paraPrIDRef="1" styleIDRef="0"', t, count=1)
    return renum(t), old_tbl - old_box + box_h + 600


# ---------------------------------------------------------------- 표(풀이의 증감표 등) → 간단한 칸 표
def table_xml(rows, cat, need, cp="59", width=None):
    nr = len(rows)
    nc = max(len(r) for r in rows) if rows else 1
    width = width or min(27000, 3600 * nc)
    cw = width // nc
    trs, total_h = [], 0
    for ri, r in enumerate(rows):
        tcs, rh = [], 0
        for ci in range(nc):
            cell = r[ci] if ci < len(r) else []
            ps, ch = [], 0
            for q in cell:
                parts, _ = runs(q["segs"], cat, need)
                ps.append(parts)
            eq_sizes(need)
            inner = "".join(P(12, 0, cp, render_inline(pp)) for pp in ps) or P(12, 0, cp, "<hp:t/>")
            ch = sum(max(line_heights(pp, cw - 400)) + 300 for pp in ps) if ps else 1000
            rh = max(rh, ch + 282)
            tcs.append('<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="4">'
                       '<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" linkListIDRef="0" '
                       'linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">%s</hp:subList>'
                       '<hp:cellAddr colAddr="%d" rowAddr="%d"/><hp:cellSpan colSpan="1" rowSpan="1"/>'
                       '<hp:cellSz width="%d" height="RH"/><hp:cellMargin left="141" right="141" top="141" bottom="141"/></hp:tc>'
                       % (inner, ci, ri, cw))
        rh = max(rh, 1600)
        trs.append("<hp:tr>%s</hp:tr>" % "".join(tcs).replace('height="RH"', 'height="%d"' % rh))
        total_h += rh
    return ('<hp:tbl id="%d" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" '
            'dropcapstyle="None" pageBreak="CELL" repeatHeader="1" rowCnt="%d" colCnt="%d" cellSpacing="0" borderFillIDRef="2" noAdjust="0">'
            '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
            '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
            'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
            '<hp:outMargin left="0" right="0" top="0" bottom="0"/><hp:inMargin left="141" right="141" top="141" bottom="141"/>%s</hp:tbl>'
            % (nid(), nr, nc, cw * nc, total_h, "".join(trs))), total_h


# ---------------------------------------------------------------- 문항 모으기
CATS = {}


def cat_of(key):
    if key not in CATS:
        CATS[key] = json.load(open(os.path.join(CATDIR, key + ".json")))
        its = CATS[key]["items"]
        if len({it["no"] for it in its}) == len(its):
            CATS[key]["by"] = {it["no"]: it for it in its}
        else:                                     # 번호가 강마다 새로 시작(수능특강) → 목록 순서(1부터)
            CATS[key]["by"] = {k + 1: it for k, it in enumerate(its)}
            for k, it in enumerate(its):
                it["_ref"] = k + 1
        CATS[key]["key"] = key
    return CATS[key]


def split_ans(segs):
    """미주 첫 문단에 정답과 풀이가 줄바꿈으로 함께 있는 꼴 → (정답, 풀이 문단들)"""
    lines, cur = [], []
    for g in segs:
        if g[0] == "br":
            lines.append(cur); cur = []
        else:
            cur.append(g)
    lines.append(cur)
    lines = [l for l in lines if any((g[0] == "t" and g[1].strip()) or g[0] != "t" for g in l)]
    if not lines:
        return [], []
    ans = [list(g) for g in lines[0]]
    for g in ans:  # 원본 '답.' 표지는 뺌(' 정답 '이 앞에 붙음)
        if g[0] == "t":
            if re.match(r"^\s*답\s*\.\s*", g[1]):
                g[1] = re.sub(r"^\s*답\s*\.\s*", "", g[1])
            if g[1].strip():
                break
    k = 1
    while k < len(lines) and re.match(r"^\s*\(\d+\)", plain(lines[k])) and len(plain(lines[k])) < 80 and re.match(r"^\s*\(\d+\)", plain(ans)) \
            and re.match(r"^\s*(\(\d+\))", plain(lines[k])).group(1) not in plain(ans):
        ans = ans + [["t", "  "]] + lines[k]
        k += 1
    return ans, [{"segs": l} for l in lines[k:]]


PILE_OPEN = re.compile(r"^\s*(LEFT|left)\s*\(\s*pile\s*\{[^{}]*#[^{}]*\}\s*((RIGHT|right)\s*\.)?\s*$")
PILE_OPEN2 = re.compile(r"^\s*(LEFT|left)\s*\(\s*pile\s*\{[^{}]*\}\s*((RIGHT|right)\s*\.)?\s*$")
PILE_CLOSE = re.compile(r"^\s*((LEFT|left)\s*\.)?\s*pile\s*\{[^{}]*#[^{}]*\}\s*(RIGHT|right)\s*\)\s*$")


def unpile(segs):
    """'(단, …)'의 큰 괄호를 pile로 만든 수식 → 글자 괄호"""
    out, opened = [], False
    for g in segs:
        u = H.unescape(g[1]) if g[0] == "e" else ""
        if g[0] == "e" and (PILE_OPEN.match(u) or PILE_OPEN2.match(u)):
            out.append(["t", "("]); opened = True
        elif g[0] == "e" and PILE_CLOSE.match(u):
            out.append(["t", ")"]); opened = False
        elif g[0] == "e" and opened and re.search(r"(RIGHT|right)\s*\)\s*$", u) and not re.search(r"(LEFT|left)\s*\(", u):
            body = re.sub(r"^\s*(LEFT|left)\s*\.\s*", "", u)
            body = re.sub(r"\s*(RIGHT|right)\s*\)\s*$", "", body)
            if body.strip():
                out.append(["e", body.strip()])
            out.append(["t", ")"]); opened = False
        else:
            out.append(g)
    return out


def _split_choices(lines):
    segs = []
    for l in lines:
        segs += l + [["tab"]]
    out, curc = [], None
    for g in segs:
        if g[0] == "t" and re.search("[①②③④⑤➀➁➂➃➄]", g[1]):
            for x in re.split("([①②③④⑤➀➁➂➃➄])", g[1]):
                if x and x in "①②③④⑤➀➁➂➃➄":
                    curc = []
                    out.append(curc)
                elif x and curc is not None and x.strip():
                    curc.append(["t", x.strip()])
        elif curc is not None and g[0] not in ("tab", "br"):
            curc.append(g)
    return out if len(out) == 5 else None


def inline_choices(it):
    """선지가 문제 문단 안에 줄바꿈(br)으로 붙어 있는 꼴(고쟁이) → choices로 떼어 냄"""
    if it.get("choices") or not it.get("stem"):
        return
    stem, chl, started = [], [], False
    for q in it["stem"]:
        lines, cur = [], []
        for g in q["segs"]:
            if g[0] == "br":
                lines.append(cur); cur = []
            else:
                cur.append(g)
        lines.append(cur)
        keep = []
        for l in lines:
            if started or re.match(r"^\s*[①➀]", plain(l)):
                started = True
                chl.append(l)
            else:
                keep.append(l)
        if keep:
            segs = []
            for i, l in enumerate(keep):
                segs += ([["br"]] if i else []) + l
            while segs and (segs[-1][0] == "br" or (segs[-1][0] == "t" and not segs[-1][1].strip())):
                segs.pop()
            while segs and (segs[0][0] == "br" or (segs[0][0] == "t" and not segs[0][1].strip())):  # 앞의 빈 줄
                segs.pop(0)
            if segs:
                stem.append(dict(q, segs=segs))
    ch = _split_choices(chl) if chl else None
    if ch:
        it["stem"] = stem
        it["choices"] = ch


GM_NUM = re.compile(r"(?:[(\[]\s*)?-?(?:\d+(?:\.\d+)?|∞)(?:\s*,\s*(?:-?\d+(?:\.\d+)?|∞|…|⋯))*(?:\s*[)\]])?")


def gm_math(segs):
    out = []
    for g in segs:
        if g[0] != "t" or not re.search(r"\d|∞", g[1]):
            out.append(g); continue
        t, k = g[1], 0
        for m in GM_NUM.finditer(t):
            tok = m.group(0)
            if not re.search(r"\d|∞", tok):
                continue
            a, b = m.start(), m.end()
            if a > 0 and re.match(r"[A-Za-z]", t[a - 1]) and not tok.startswith("("):
                continue
            # 짝이 안 맞는 괄호는 글자로 둠
            if tok.count("(") != tok.count(")") or tok.count("[") != tok.count("]"):
                tok2 = tok.strip("()[] ")
                a = a + tok.index(tok2); b = a + len(tok2); tok = tok2
            if a > k:
                out.append(["t", t[k:a]])
            sc = re.sub(r"\s*,\s*", ",~", tok.strip()).replace("∞", "inf").replace("…", "CDOTS").replace("⋯", "CDOTS")
            out.append(["e", sc])
            k = b
        if k < len(t):
            out.append(["t", t[k:]])
    return out


def loose(a, s, b):
    """글 a를 s에서 찾아 b로 한 번 바꿈. 그대로 없으면 빈칸·`·pile{#}을 무시하고 찾음. 없으면 None"""
    if a in s:
        return s.replace(a, b, 1)
    toks = [c for c in a if c not in " `"]
    if len(toks) < 4:
        return None
    m = re.search(r"(?:[\s`]|pile\s*\{\s*#\s*\})*".join(map(re.escape, toks)), s)
    return s[:m.start()] + b + s[m.end():] if m else None


def join_ln(out):
    """'…, ln ' + '$2$' → '$ln 2$'"""
    for a, b in zip(out, out[1:]):
        if a[0] == "t" and b[0] == "e" and re.search(r"(^|[^A-Za-z])ln\s*$", a[1]) and re.match(r"\s*\d+\s*$", b[1]):
            a[1] = re.sub(r"ln\s*$", "", a[1]); b[1] = "ln `" + b[1].strip()


def cases_amp(sc):
    """cases{식 (범위)#식 (범위)}에 '&'가 없으면 범위 앞에 넣음"""
    m = re.search(r"cases\s*\{", sc)
    if not m or "&" in sc:
        return sc
    i, d = m.end(), 1
    j = i
    while j < len(sc) and d:
        d += {"{": 1, "}": -1}.get(sc[j], 0); j += 1
    if d:                                     # 닫는 중괄호가 빠진 원본
        sc += "}" * d; j = len(sc)
    rows = sc[i:j - 1].split("#")
    new = [re.sub(r"[\s`~]*(\([^()]*(?:LEQ|GEQ|leq|geq|le|ge|<|>)[^()]*\))[\s`~]*$", r"&\1", r) for r in rows]
    return sc[:i] + "#".join(new) + sc[j - 1:] if all("&" in r for r in new) else sc


def split_dollar(ps):
    """rep·srep로 들어간 '$'에서 글자와 수식을 나눔"""
    for q in ps:
        if "segs" in q:
            out = []
            for g in q["segs"]:
                if g[0] in ("t", "e") and "$" in g[1]:
                    k = 0 if g[0] == "t" else 1
                    out += [["e" if (i + k) % 2 else "t", x] for i, x in enumerate(g[1].split("$")) if x]
                else:
                    if g[0] == "box":
                        split_dollar(g[1])
                    elif g[0] == "tbl":
                        for r in g[1]:
                            for c in r:
                                split_dollar(c)
                    out.append(g)
            q["segs"] = out


HEAD_E = re.compile(r"^\s*LEFT\s*\(\s*(\d)\s*RIGHT\s*\)[\s`]*(?=\S)")


def pre_fix(it, key):
    """9단원부터(s 파일에 PIC_TEXT·SUBHEAD가 있을 때): 원본 표지 그림(TIP·다른 풀이·빈출)을 글자로, '$LEFT ( 1 RIGHT ) …$' 머리를 글자 '(1)'로"""
    pt = {k.split(":")[1]: v for k, v in getattr(SP, "PIC_TEXT", {}).items() if k.split(":")[0] == key}
    sub = getattr(SP, "SUBHEAD", False)
    if not pt and not sub:
        return it

    def seg(g):
        if g and g[0] == "pic" and g[1] in pt:
            return [["t", pt[g[1]]]] if pt[g[1]] else []
        if sub and g and g[0] == "e":
            m = HEAD_E.match(g[1])
            if m:
                return [["t", "(%s) " % m.group(1)], ["e", g[1][m.end():]]]
        return [walk(g)]

    def walk(x):
        if isinstance(x, dict):
            return {k: (segs(v) if k == "segs" else walk(v)) for k, v in x.items()}
        if isinstance(x, (list, tuple)):
            return [walk(y) for y in x]
        return x

    def segs(v):
        out = [h for g in v for h in seg(g)]
        if sub:
            for g in out:
                if g[0] == "t":
                    g[1] = g[1].replace("미분 가능", "미분가능")
                elif g[0] == "e":
                    g[1] = re.sub(r"(?<=[0-9A-Za-z)}])(RIGHT|right)(?![a-z])", r" \1", g[1])   # '+1RIGHT }' 붙은 명령
                    g[1] = re.sub(r"(?<=[0-9])(LEQ|GEQ)(?![a-zA-Z])", r" \1", g[1])
                    if "cases" in g[1]:
                        g[1] = cases_amp(g[1])
        join_ln(out)
        return [g for g in out if not (g[0] == "t" and g[1] == "")]
    it = dict(it)
    for k in ("stem", "sol"):
        it[k] = [dict(q, segs=segs(q["segs"])) if "segs" in q else q for q in it[k]]
    an = []
    for g in it["ans"]:
        if sub and g[0] == "e" and re.search(r"LEFT\s*\(\s*\d\s*RIGHT\s*\)", g[1]) and HEAD_E.match(g[1]):
            for piece in re.split(r"[~`\s]*(?=LEFT\s*\(\s*\d\s*RIGHT\s*\))", g[1]):
                m = HEAD_E.match(piece)
                if m:
                    an += [["t", ("    " if an else "") + "(%s) " % m.group(1)], ["e", piece[m.end():].strip("~` ")]]
        else:
            an.append(g)
    it["ans"] = an
    return it


def get(ref):
    c, n = ref.split(":")
    cat = cat_of(c)
    it = pre_fix(dict(cat["by"][int(n)]), c)
    if cat.get("kind") == "sn":            # 대표 기출: '[3점][25대수능_미적분#25]' → 번호 옆 출처, 끝의 다음 강 제목 문단 빼기
        st = [q for q in it["stem"] if plain(q["segs"]).strip() or any(g and g[0] in ("pic", "tbl", "box") for g in q["segs"])]   # 그림만 있는 문단은 남김
        if st and re.fullmatch(r"\d+\s+[가-힣 ]+", plain(st[-1]["segs"]).strip()):
            st = st[:-1]
        if st:
            m = re.fullmatch(r"\s*\[(\d)점\]\[(\d\d)(대수능|\d\d평가원|\d\d교육청)_[^#\]]*#(\d+)\]\s*", plain(st[0]["segs"]))
            if m:
                pt, yy, kind, no = m.groups()
                y = 2000 + int(yy)
                what = "수능" if kind == "대수능" else "%d월 %s" % (int(kind[:2]), "모의평가" if "평가원" in kind else "학력평가")
                it["src_tag"] = "%d학년도 %s %s번 [%s점]" % (y, what, no, pt)
                st = st[1:]
        it["stem"] = st
    inline_choices(it)
    if cat.get("kind") == "gj":                       # 고쟁이: '⑴'·'$(1)$' 작은 물음 머리 → 글자 '(1)', 물음 글에서는 앞에서 줄을 바꿈
        def subhead(segs, brk):
            out = []
            for g in segs:
                if g[0] == "e" and re.fullmatch(r"\s*(?:LEFT\s*)?\(\s*\d\s*(?:RIGHT\s*)?\)\s*", g[1]):
                    g = ["t", "(%s)" % re.search(r"\d", g[1]).group(0)]
                    if brk and out and any(x[0] != "t" or x[1].strip() for x in out) and out[-1][0] != "br":
                        out.append(["br"])
                    out.append(g)
                    continue
                if g[0] == "t" and re.search("[⑴-⑼]", g[1]):
                    for k, piece in enumerate(re.split(r"(?=[⑴-⑼])", g[1])):
                        if not piece:
                            continue
                        if re.match("[⑴-⑼]", piece):
                            piece = "(%d) " % (ord(piece[0]) - 0x2473) + piece[1:].lstrip()
                            if brk and out and any(x[0] != "t" or x[1].strip() for x in out) and out[-1][0] != "br":
                                out.append(["br"])
                        out.append(["t", piece])
                    continue
                out.append(g)
            return out
        it["stem"] = [dict(q, segs=subhead(q["segs"], True)) for q in it["stem"]]
        it["sol"] = [dict(q, segs=subhead(q["segs"], False)) for q in it["sol"]]
        it["ans"] = subhead(it["ans"], False)
    if cat.get("kind") == "gm":                       # 기출의 미래: 글 속 숫자·좌표를 수식으로
        it["stem"] = [dict(q, segs=gm_math(q["segs"])) for q in it["stem"]]
        it["sol"] = [dict(q, segs=gm_math(q["segs"])) for q in it["sol"]]
        if getattr(SP, "SUBHEAD", False):
            for q in it["stem"] + it["sol"]:
                join_ln(q["segs"])
        a0 = "".join(g[1] for g in it["ans"] if g[0] == "t").strip()
        if not it.get("choices") and all(g[0] == "t" for g in it["ans"]) and re.fullmatch(r"-?\d+(\.\d+)?", a0):
            it["ans"] = [["e", a0]]
    if cat.get("kind") == "gm" and it.get("choices"):   # 기출의 미래: 선지가 글자('3'), 정답이 선지 번호('4')
        ch = []
        for c in it["choices"]:
            t = "".join(g[1] for g in c if g[0] == "t").strip()
            ch.append([["e", t]] if all(g[0] == "t" for g in c) and t and not re.search("[가-힣]", t) else c)
        it["choices"] = ch
        a0 = "".join(g[1] for g in it["ans"] if g[0] == "t").strip()
        if re.fullmatch(r"[1-5]", a0):
            it["ans"] = [["t", CIRC[int(a0) - 1]]]
    a, extra = split_ans(it["ans"])
    for g in a:
        if g[0] == "t":
            g[1] = g[1].translate(str.maketrans("➀➁➂➃➄", "①②③④⑤"))
            if cat.get("kind") == "sn":            # 수능특강 정답 ' ② / 수열의 극한' → ' ②'
                g[1] = re.sub(r"\s*/\s*[^/$]*$", "", g[1])
    it["ans"] = a
    it["sol"] = extra + list(it["sol"])
    it["stem"] = [{"segs": unpile(q["segs"])} for q in it["stem"]]
    if it.get("more_en"):
        me = []
        for no, paras in it["more_en"]:
            if paras:
                a, extra = split_ans(paras[0]["segs"])
                paras = [{"segs": a}] + extra + paras[1:]
            me.append((no, paras))
        it["more_en"] = me
    g = it.get("group")
    if g:
        m = re.match(r"\s*\[\s*(\d{3,4})\s*[-~]\s*(\d{3,4})\s*\]", plain(g["segs"]))
        ok = False
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            ok = a <= it["no"] <= b or (b < 100 and a <= it["no"] % 100 <= b)
        if not ok:
            it["group"] = None
    return cat, it


CIRC = "①②③④⑤"
JAMO = "ㄱㄴㄷㄹㅁ"


def plain(segs):
    return "".join(g[1] if g[0] == "t" else ("$%s$" % g[1] if g[0] == "e" else "") for g in segs)


def is_bogi_tbl(g):
    if g[0] not in ("tbl", "box"):
        return False
    txt = json.dumps(g, ensure_ascii=False)
    return ("보 기" in txt or "보기" in txt) and "ㄱ." in txt


def bogi_items(g):
    """보기 표/상자 → [조각열] (ㄱ. … 문단마다)"""
    paras = []

    def walk(x):
        if x[0] == "tbl":
            for r in x[1]:
                for c in r:
                    for q in c:
                        yield q
        elif x[0] == "box":
            for q in x[1]:
                yield q
    stack = list(walk(g))
    items, seen, skip = [], set(), False
    while stack:
        q = stack.pop(0)
        inner = [s for s in q["segs"] if s[0] in ("tbl", "box")]
        if inner:
            for s in inner:
                stack = list(walk(s)) + stack
        segs = [s for s in q["segs"] if s[0] not in ("tbl", "box", "pic")]
        txt = plain(segs).strip()
        if not txt or re.match(r"^[\[<]?\s*보\s*기\s*[\]>]?$", txt):
            continue
        segs = [["t", " "] if s[0] in ("tab", "br") else s for s in segs]
        m = re.match(r"^([ㄱㄴㄷㄹㅁ])\s*\.", txt)
        if m:
            if m.group(1) in seen:
                skip = True
                continue
            seen.add(m.group(1))
            skip = False
            items.append(segs)
        elif items and not skip:
            items[-1] = items[-1] + [["t", " "]] + segs
    # 한 문단에 둘 이상 ('ㄱ. …   ㄴ. …') → 나누기
    split = []
    for segs in items:
        cur = []
        for sg in segs:
            if sg[0] == "t" and cur and re.search(r"(^|\s)[ㄴㄷㄹㅁ]\s*\.\s", sg[1]):
                parts = re.split(r"(?:^|\s+)(?=[ㄴㄷㄹㅁ]\s*\.\s)", sg[1])
                if parts[0].strip():
                    cur.append(["t", parts[0]])
                for ptxt in parts[1:]:
                    split.append(cur)
                    cur = [["t", ptxt]]
            else:
                cur.append(sg)
        split.append(cur)
    items = split
    # 'ㄱ. ' 표지 다듬기
    out = []
    for segs in items:
        segs = [list(s) for s in segs]
        for s in segs:
            if s[0] == "t":
                s[1] = re.sub(r"^\s*([ㄱㄴㄷㄹㅁ])\s*\.\s*", r"\1. ", s[1])
                break
        out.append(segs)
    return out


def numeric_choice(c):
    t = plain(c).strip()
    if re.match(r"^[ㄱㄴㄷㄹㅁ ,]+$", t):
        return True
    m = re.match(r"^\$([^$]*)\$\s*(개|cm|m|초|원|억 원|kg|번|회|일|분)?$", t)
    if not m:
        return False
    sc = re.sub(r"\b(over|sqrt|root|pi|rm|it|cm|kg|m|LEFT|RIGHT|left|right|cdot|times|of)\b", "", m.group(1))
    return not re.search(r"[A-Za-z]{1}", re.sub(r"(?<![A-Za-z])[a-z](?=\s*[<>]|\s*\b(leq|geq)\b)|(?<=[<>])\s*[a-z]\b", "", sc)) or bool(re.search(r"[<>]|leq|geq", m.group(1)))


JOSA = {"은": "을", "는": "를"}


FORCE_BOGI = set()   # 식 선지가 수처럼 보여도 보기 ㄱ~ㅁ으로 바꿀 문항


def mc_to_short(stem_segs, choices, ans_c, it):
    """객관식 → 단답형/보기형. stem_segs: 마지막 문단 조각열(바꿈). 돌려줌: (새 조각열, 정답 조각열, 보기 항목 or None)"""
    k = CIRC.index(ans_c) if ans_c in CIRC else None
    ans = choices[k] if k is not None else [["t", ans_c]]
    segs = [list(s) for s in stem_segs]
    # 마지막 글 조각
    li = max(i for i, s in enumerate(segs) if s[0] == "t" and re.search(r"\?", s[1]))
    t = segs[li][1].rstrip()
    q = t.rindex("?")
    tail_txt = t[q + 1:]
    tail_segs = segs[li + 1:]
    t = t[:q + 1]
    segs = segs[:li + 1]
    res = _mc_core(segs, li, t, choices, k, ans, it)
    if res[0] is not None:
        res[0].extend(([["t", tail_txt]] if tail_txt.strip() else []) + tail_segs)
        return res
    LOG.append("객관식 바꾸지 못함 %s: %s" % (it["id"], t[-30:]))
    return segs + ([["t", tail_txt]] if tail_txt.strip() else []) + tail_segs, ans, None, "그대로"


def _mc_core(segs, li, t, choices, k, ans, it):
    # (a) 보기에서 고른 것은?
    m = re.search(r"(것만을|것을)\s*(?:<\s*보\s*기\s*>|\[\s*보\s*기\s*\]|보\s*기)\s*에서\s*있는\s*대로\s*고른\s*것은\s*\?$", t)
    if m:
        head = t[:m.start()]
        cut = max(head.rfind(", "), head.rfind("대하여 "), head.rfind("때 "), head.rfind("에서 "))
        cut = cut + (2 if head[cut:cut + 2] in (", ", "때 ") else (4 if head[cut:cut + 4] == "대하여 " else 3)) if cut >= 0 else 0
        segs[li][1] = head[:cut]
        new = [["label"], ["t", "에서 " + head[cut:] + "것만을 있는 대로 고르시오."]]
        segs = segs[:li + 1] + new + segs[li + 1:]
        return segs, ans, None, "보기형"
    # (a2) '부정적분 …을 바르게 구한 것은?' (식 선지) → '…을 구하시오.' (답은 고른 식)
    m = re.search(r"(을|를)\s*바르게\s*구한\s*것은\s*\?$", t)
    if m:
        segs[li][1] = t[:m.start()] + m.group(1) + " 구하시오."
        return segs, ans, None, "단답형"
    # (b) 다음 (X) 중 … 것은? (식 선지) → 보기 ㄱ~ㅁ
    m = re.search(r"다음\s*(\S*?)\s*중\s*(.*?)\s*것은\s*\?$", t) or re.search(r"()(.*?)\s*것은\s*\?$", t)
    if m and (it["id"] in FORCE_BOGI or not all(numeric_choice(c) for c in choices)):
        pre = t[:m.start()]
        x, mid = m.group(1), m.group(2).strip()
        mm = re.match(r"(.*?(?:에|의)\s*대한\s*설명으로)\s*(.*)$", mid)
        if not x and mm:   # '…에 대한 설명으로 옳은 것은?' → '…에 대한 설명으로 [보기]에서 옳은 …'
            pre, mid = pre + mm.group(1), mm.group(2)
        if pre and not pre.endswith(" "):
            pre += " "
        segs[li][1] = pre
        if x:
            tail = "의 %s 중 %s 것만을 있는 대로 고르시오." % (x, mid)
        else:
            tail = "에서 %s 것만을 있는 대로 고르시오." % mid
        new = [["label"], ["t", re.sub(r" {2,}", " ", tail)]]
        segs = segs[:li + 1] + new + segs[li + 1:]
        items = [[["t", "%s. " % JAMO[i]]] + c for i, c in enumerate(choices)]
        return segs, [["t", JAMO[k]]] if k is not None else ans, items, "식선지→보기"
    m = re.search(r"(을|를)?\s*(구하면|간단히 하면|나타내면)\s*\?$", t)
    if m:
        verb = {"구하면": "구하시오.", "간단히 하면": "간단히 하시오.", "나타내면": "나타내시오."}[m.group(2)]
        segs[li][1] = t[:m.start()] + (m.group(1) or "") + " " + verb
        return segs, ans, None, "단답형"
    # (c) 값 묻기: …은? / …는? → …을/를 구하시오.
    m = re.search(r"(은|는)\s*\?$", t)
    if m:
        segs[li][1] = t[:m.start()] + JOSA[m.group(1)] + " 구하시오."
        return segs, ans, None, "단답형"
    m = re.search(r"(이|가)\s*\?$", t)
    if m:
        segs[li][1] = t[:m.start()] + "을 구하시오."
        LOG.append("확인 필요(이/가?) %s" % it["id"])
        return segs, ans, None, "단답형?"
    m = re.search(r"\s*몇\s*개인가\s*\?$", t)
    if m:
        segs[li][1] = t[:m.start()] + " 몇 개인지 구하시오."
        return segs, ans, None, "단답형"
    return None, ans, None, "그대로"


def clean_sol(paras, mc):
    out = []
    for q in paras:
        segs = [list(s) for s in q["segs"]]
        if mc:
            for i, s in enumerate(segs):
                if s[0] == "t":
                    if i == len(segs) - 1:   # 문단 끝의 정답 번호만 (문단 앞 '② $식$…' 같은 선지 머리는 둠)
                        s[1] = re.sub(r"\s*[①②③④⑤]\s*$", "", s[1])
                    s[1] = re.sub(r"\s*답\s*[①②③④⑤]\s*", " ", s[1])
        out.append({"segs": segs})
    return out


def trim_paras(paras):
    """앞뒤 빈 문단 빼기"""
    def empty(q):
        return not any((s[0] == "t" and s[1].strip()) or s[0] in ("e", "pic", "tbl", "box") for s in q["segs"])
    ps = list(paras)
    while ps and empty(ps[0]):
        ps.pop(0)
    while ps and empty(ps[-1]):
        ps.pop()
    ps = [q for q in ps if not empty(q)]
    for q in ps:   # 원본의 줄 맞춤 빈칸(문단 앞 들여쓰기, '      (거짓)' 같은 긴 빈칸) 줄이기
        for g in q["segs"]:
            if g[0] == "t":
                g[1] = re.sub(r" {3,}", " ", g[1])
        i = next((k for k, g in enumerate(q["segs"]) if g[0] != "t" or g[1].strip()), None)
        if i is not None and q["segs"][i][0] == "t":
            q["segs"][i][1] = q["segs"][i][1].lstrip(" \u3000")
            q["segs"] = [g for k, g in enumerate(q["segs"]) if k >= i or g[0] != "t"]
    return ps


def table_subs(it):
    """표 칸마다 작은 문제가 하나씩 있고 미주가 칸마다 달린 꼴 → [(조각열, 정답, 풀이)]"""
    if not it.get("more_en"):
        return None
    st = [q for q in trim_paras(it["stem"])]
    if len(st) != 1:
        return None
    segs = [g for g in st[0]["segs"] if not (g[0] == "t" and not g[1].strip())]
    if len(segs) != 1 or segs[0][0] != "tbl":
        return None
    cells = []
    for r in segs[0][1]:
        for c in r:
            sg = []
            for q in c:
                sg += [g for g in q["segs"] if g[0] != "tab"]
            sg = [g for g in sg if not (g[0] == "t" and not g[1].strip())]
            if sg:
                cells.append(sg)
    ens = [(it["ans"], it["sol"])]
    for no, paras in it["more_en"]:
        a = paras[0]["segs"] if paras else []
        a = [list(g) for g in a]
        for g in a:
            if g[0] == "t":
                g[1] = re.sub(r"^\s*답\s*\.?\s*", "", g[1])
                break
        a = [g for g in a if not (g[0] == "t" and not g[1].strip())]
        ens.append((a, paras[1:]))
    if len(cells) != len(ens):
        LOG.append("표 문항 칸·미주 수 다름 %s: %d/%d" % (it["id"], len(cells), len(ens)))
        return None
    return [(c, a, so) for c, (a, so) in zip(cells, ens)]


def deep_text(x):
    if isinstance(x, str):
        return x
    if isinstance(x, list):
        if x and x[0] in ("t", "e") and len(x) == 2 and isinstance(x[1], str):
            return x[1]
        return " ".join(deep_text(y) for y in x)
    if isinstance(x, dict):
        return deep_text(x.get("segs", []))
    return ""


TAG_RE = re.compile(r"^(대표문제|서술형|B\s*\$?[-+0]?\$?|B0|B\+|B-|수능기출|평가원기출|교육청\s*기출|도전|\s)*$")


def is_tag_para(q):
    """원본의 난이도·대표문제 표지만 담은 표 문단"""
    sg = [g for g in q["segs"] if not (g[0] == "t" and not g[1].strip())]
    if not sg or not all(g[0] in ("tbl", "box") for g in sg):
        return False
    txt = deep_text(sg).replace("rect", "").replace("container", "")
    return bool(TAG_RE.match(txt.strip())) and txt.strip() != ""


def build_problem(ref):
    """ref → dict(stem=[문단 조각열...], bogi=[항목] or None, cond=None, pics=[...], ans=조각열, sol=[문단], cat)"""
    opts = {}
    if isinstance(ref, dict):
        opts = ref
        ref = ref["bundle"] if "bundle" in ref else ref["id"]
    if isinstance(ref, (tuple, list)):                         # 묶음 → (1), (2), …
        subs = [build_problem(dict(r, in_bundle=True) if isinstance(r, dict) else {"id": r, "in_bundle": True}) for r in ref]
        cat0, it0 = get(ref[0] if isinstance(ref[0], str) else ref[0]["id"])
        head = [list(s) for s in it0["group"]["segs"]] if it0.get("group") else [["t", ""]]
        if opts.get("head"):
            head = head_segs(opts["head"])
        for s in head:
            if s[0] == "t":
                s[1] = re.sub(r"^\s*\[\s*\d{3,4}\s*[-~]\s*\d{3,4}\s*\]\s*", "", s[1])
                break
        stem = [{"segs": head}] if plain(head).strip() else []
        ans, sol = [], []
        for k, sb in enumerate(subs):
            lab = "(%d) " % (k + 1)
            first = sb["stem"][0]["segs"]
            stem.append({"segs": [["t", lab]] + first, "sub": True})
            stem += [{"segs": q["segs"], "sub": True} for q in sb["stem"][1:]]
            ans += ([["t", "   "]] if k else []) + [["t", lab]] + sb["ans"]
            if sb["sol"]:
                sol.append({"segs": [["t", lab]] + sb["sol"][0]["segs"]})
                sol += sb["sol"][1:]
        return dict(stem=stem, bogi=None, ans=ans, sol=sol, cat=cat0, id="+".join(s["id"] for s in subs), kind="묶음",
                    pics=sum((s["pics"] for s in subs), []), boxes=sum((s["boxes"] for s in subs), []))
    cat, it = get(ref)
    tsubs = table_subs(it)
    if tsubs:
        pick = opts.get("subs") or list(range(len(tsubs)))
        head = [list(sg) for sg in (it["group"]["segs"] if it.get("group") else [["t", ""]])]
        for sg in head:
            if sg[0] == "t":
                sg[1] = re.sub(r"^\s*\[\s*\d{3,4}\s*[-~]\s*\d{3,4}\s*\]\s*", "", sg[1]).lstrip()
                break
        stem, ans, sol = [{"segs": head}], [], []
        for k, j in enumerate(pick):
            sg, a, so = tsubs[j]
            lab = "(%d) " % (k + 1)
            stem.append({"segs": [["t", lab]] + sg, "sub": True})
            ans += ([["t", "   "]] if k else []) + [["t", lab]] + a
            so = clean_sol(trim_paras(so), False)
            if so:
                sol.append({"segs": [["t", lab]] + so[0]["segs"]})
                sol += so[1:]
        return dict(stem=stem, bogi=None, ans=ans, sol=sol, cat=cat, id=it["id"] + "표", kind="표묶음", pics=[], boxes=[])
    stem = [{"segs": [list(s) for s in q["segs"]]} for q in trim_paras(it["stem"])]
    stem = [q for q in stem if not is_tag_para(q)]
    # 묶음 머리 없이 쓰는 A단계 낱문항: 머리글을 앞에 붙임
    if it.get("group") and not opts.get("no_group_head"):
        head = [list(s) for s in it["group"]["segs"]]
        for s in head:
            if s[0] == "t":
                s[1] = re.sub(r"^\s*\[\s*\d{3,4}\s*[-~]\s*\d{3,4}\s*\]\s*", "", s[1])
                break
        if not opts.get("in_bundle") and not opts.get("head"):
            stem = [{"segs": head}] + stem
    if opts.get("head") and not opts.get("in_bundle"):
        stem = [{"segs": head_segs(opts["head"])}] + stem
    if opts.get("join"):                   # 문단을 나눠 쓴 물음('극한값⏎식⏎을 구하시오.') → 한 문단
        segs = []
        for q in stem:
            nxt = [list(g) for g in q["segs"]]
            while nxt and nxt[0][0] == "tab":
                nxt.pop(0)
            while segs and segs[-1][0] == "tab":
                segs.pop()
            if segs and nxt:
                if segs[-1][0] == "t":
                    segs[-1][1] = segs[-1][1].rstrip()
                if nxt[0][0] == "t":
                    nxt[0][1] = nxt[0][1].lstrip()
                if not (nxt[0][0] == "t" and re.match(r"(을|를|이|가|의|에|와|과|은|는)(\s|$|[,.])", nxt[0][1])):
                    segs.append(["t", " "])
            segs += nxt
        stem = [{"segs": segs}]
    # 표·그림·보기 꺼내기
    bogi, pics, boxes = None, [], []
    had_pic = any(g[0] == "pic" for q in stem for g in q["segs"])
    if opts.get("box_mid"):   # 조건 상자가 문단 가운데 있음('…만족시킨다.[상자] …의 값은?') → 상자 뒤 글을 따로 문단으로(상자 다음에 놓임)
        st2 = []
        for q in stem:
            ks = [i for i, s in enumerate(q["segs"]) if s[0] in ("tbl", "box") and not is_bogi_tbl(s)]
            if ks and any(s[0] in ("t", "e") and s[1].strip() for s in q["segs"][ks[-1] + 1:]):
                k = ks[-1]
                st2.append({"segs": q["segs"][:k + 1]})
                rest = q["segs"][k + 1:]
                while rest and rest[0][0] == "br":
                    rest = rest[1:]
                st2.append({"segs": rest, "after_box": True})
            else:
                st2.append(dict(q, after_box=True) if any(x.get("after_box") or any(s[0] in ("tbl", "box") and not is_bogi_tbl(s) for s in x["segs"]) for x in st2) else q)
        stem = st2   # 상자만 있는 문단 뒤의 글 문단도 상자 다음에 놓임
    for q in stem:
        keep = []
        for s in q["segs"]:
            if s[0] in ("tbl", "box") and is_bogi_tbl(s):
                bogi = bogi_items(s)
            elif s[0] == "pic":
                pics.append(s)
            elif s[0] in ("tbl", "box"):
                boxes.append(s)
            else:
                keep.append(s)
        q["segs"] = keep
    for q in stem:
        sg0 = q["segs"]
        for i, g in enumerate(sg0):           # 그림 옆에 맞춘 줄바꿈('넓이⏎가') → 이어 쓰기
            if g[0] == "br" and i + 1 < len(sg0):
                nx = sg0[i + 1]
                if nx[0] == "t" and re.match(r"^(가|이|를|을|의|에|와|과|로|으로|는|은|도|라|이다|일|인|에서)(\s|$|[,.])", nx[1]):
                    sg0[i] = ["t", ""]
                elif had_pic:
                    sg0[i] = ["t", " "]
        merged = []
        for sg in q["segs"]:
            if sg[0] == "t" and merged and merged[-1][0] == "t":
                merged[-1] = ["t", merged[-1][1] + sg[1]]
            else:
                merged.append(list(sg))
        m2 = []
        for sg in merged:                    # 붙은 수식 '$0$$<x$$<pi$' → 하나로
            if sg[0] == "e" and m2 and m2[-1][0] == "e":
                m2[-1] = ["e", m2[-1][1].rstrip() + " " + sg[1].lstrip()]
            elif sg[0] == "t" and m2 and m2[-1][0] == "t":
                m2[-1] = ["t", m2[-1][1] + sg[1]]
            else:
                m2.append(sg)
        merged = m2
        for sg in merged:
            if sg[0] == "t":
                sg[1] = re.sub(r"(?<=\S) {2,}", " ", sg[1])
        for i in range(1, len(merged)):      # 줄바꿈 뒤 들여쓰기 빈칸 없애기
            if merged[i][0] == "t" and merged[i - 1][0] == "br":
                merged[i][1] = merged[i][1].lstrip()
        merged = [sg for sg in merged if not (sg[0] == "t" and sg[1] == "")]
        merged = [["t", "(%s)" % re.fullmatch(r"\s*LEFT\s*\(\s*(\d)\s*RIGHT\s*\)\s*", sg[1]).group(1)]
                  if sg[0] == "e" and re.fullmatch(r"\s*LEFT\s*\(\s*(\d)\s*RIGHT\s*\)\s*", sg[1]) else sg for sg in merged]
        q["segs"] = merged
    stem = [q for q in stem if any((s[0] == "t" and s[1].strip()) or s[0] == "e" for s in q["segs"])]
    stem = [q for q in stem if plain(q["segs"]).strip() not in ("정답 및 해설", "정답 및 풀이")]
    for q in stem:     # 문단 안에 섞여 든 다음 묶음 머리 '[$0570$$SIM$$0571$] 다음 …' 잘라 내기
        sg = q["segs"]
        for i in range(len(sg) - 1):
            if sg[i][0] == "t" and sg[i][1].rstrip().endswith("[") and sg[i + 1][0] == "e" and re.match(r"^\s*\d{3,4}\s*$", sg[i + 1][1]):
                sg[i] = ["t", sg[i][1].rstrip()[:-1]]
                q["segs"] = sg[:i + 1]
                break
    stem = [q for q in stem if not re.match(r"^\s*\[\s*\$?\s*\d{3,4}", plain(q["segs"]))]
    stem = [q for q in stem if any((s[0] == "t" and s[1].strip()) or s[0] == "e" for s in q["segs"])]
    for q in stem:
        if q["segs"] and q["segs"][0][0] == "t":
            q["segs"][0][1] = q["segs"][0][1].lstrip()
    # 보기 낱말 → 라벨
    if bogi:
        for q in stem:
            for i, s in enumerate(q["segs"]):
                if s[0] == "t" and re.search(r"[<\[]?\s*보\s*기\s*[>\]]?\s*에서", s[1]):
                    a, b = re.split(r"[<\[]?\s*보\s*기\s*[>\]]?(?=\s*에서)", s[1], maxsplit=1)
                    q["segs"][i:i + 1] = [["t", a.rstrip() + " "], ["label"], ["t", b.lstrip()]]
                    break
    if opts.get("to_bogi"):
        FORCE_BOGI.add(it["id"])
    if opts.get("stem"):  # 물음 글 통째로 바꾸기(문단은 줄바꿈 '\n', 수식은 $…$)
        stem = [{"segs": head_segs(p)} for p in opts["stem"].split("\n")]
    if opts.get("add"):  # 물음 끝에 글 붙이기(식만 있는 물음 → '…의 값은?')
        stem[-1]["segs"].append(["t", opts["add"]])
    ans = [list(s) for s in it["ans"]]
    kind = "주관식"
    mc = bool(it["choices"])
    if mc and opts.get("stem") and "ans" in opts and not bogi:   # 물음 글을 통째로 새로 쓴 객관식: 선지 바꾸기 없이 단답형으로
        mc, kind = False, "단답형"
    if mc and not opts.get("keep_choices"):
        ac = plain(ans).strip()
        if bogi:     # 보기형 객관식: 마지막 문단 바꾸기
            last = stem[-1]["segs"]
            li = max(i for i, s in enumerate(last) if s[0] == "t" and s[1].strip())
            t = last[li][1].rstrip()
            t2 = re.sub(r"\s*있는\s*대로\s*고른\s*것은\s*\?$", " 있는 대로 고르시오.", t)
            if t2 == t:
                LOG.append("보기형 물음 못 바꿈 %s: %s" % (it["id"], t[-30:]))
            last[li][1] = t2
            # '것만을 [보기]에서 있는 대로' → '[보기]에서 … 것만을 있는 대로' 는 아래 rep로 손봄
            k = CIRC.index(ac[0]) if ac and ac[0] in CIRC else None
            ans = [["t", plain(it["choices"][k]).strip()]] if k is not None else ans
            kind = "보기형"
        else:
            qi = max([i for i, q in enumerate(stem) if "?" in plain(q["segs"])] or [len(stem) - 1])
            if "?" not in plain(stem[qi]["segs"]):
                ti = [i for i, g in enumerate(stem[qi]["segs"]) if g[0] == "t"]
                if ti:
                    g = stem[qi]["segs"][ti[-1]]
                    g[1] = g[1].rstrip() + "?"
                else:
                    stem[qi]["segs"] = stem[qi]["segs"] + [["t", "?"]]
                LOG.append("물음표 없는 객관식 %s" % it["id"])
            segs, ans, items, kind = mc_to_short(stem[qi]["segs"], it["choices"], ac[0] if ac else "", it)
            stem[qi]["segs"] = segs
            if items:
                bogi = items
    if not mc:     # 객관식 아닌 '…의 값은?' → '…의 값을 구하시오.'
        for q in stem:
            for g in q["segs"]:
                if g[0] == "t" and re.search(r"값은\s*\?", g[1]):
                    g[1] = re.sub(r"값은\s*\?", "값을 구하시오.", g[1])
    sol = clean_sol(trim_paras(it["sol"]), mc)
    if it.get("more_en") and not mc:
        # 문단 안에 (1)(2)… 작은 물음마다 미주가 따로 달린 꼴
        ans = [["t", "(1) "]] + ans
        sol = ([{"segs": [["t", "(1) "]] + sol[0]["segs"]}] + sol[1:]) if sol else sol
        for k, (no, paras) in enumerate(it["more_en"]):
            a = [list(g) for g in (paras[0]["segs"] if paras else [])]
            for g in a:
                if g[0] == "t":
                    g[1] = re.sub(r"^\s*답\s*\.?\s*", "", g[1])
                    break
            lab = "(%d) " % (k + 2)
            ans += [["t", "   " + lab]] + [g for g in a if not (g[0] == "t" and not g[1].strip())]
            so = clean_sol(trim_paras(paras[1:]), False)
            if so:
                sol.append({"segs": [["t", lab]] + so[0]["segs"]})
                sol += so[1:]
    # (단, …) 따로
    pr = dict(stem=stem, bogi=bogi, ans=ans, sol=sol, cat=cat, id=it["id"], kind=kind, pics=pics, boxes=boxes)
    for a, b in opts.get("pre_srep", []):  # 나누기 전에 풀이 글 고치기(깨진 '(k)' 머리 등)
        for q in pr["sol"]:
            for g in q["segs"]:
                if g[0] in ("t", "e") and a in g[1]:
                    g[1] = g[1].replace(a, b)
    if opts.get("part"):  # (1)(2)… 작은 물음이 서로 이어지지 않는 문항을 나눔: 풀이에서 '(k)' 부분만(물음 글은 'stem', 답은 'ans'로 줌)
        k = opts["part"]
        st = [(i, int(m.group(1)) if m.group(1) else ord(m.group(2)) - 0x2473) for i, q in enumerate(pr["sol"])
              for m in [re.match(r"\s*\$?\s*(?:\(\s*\$?(\d)\$?\s*\)|([⑴-⑼]))", plain(q["segs"]))] if m]
        i0 = next((i for i, n in st if n == k), None)
        if opts.get("part_range"):                        # 풀이의 '(k)' 머리가 깨진 원본: 문단 범위를 직접 줌
            i0 = opts["part_range"][0]
            if opts["part_range"][1] is not None:
                st = [(opts["part_range"][1], 0)]
        if i0 is None:
            LOG.append("나눌 풀이 없음 %s (%d)" % (it["id"], k))
        else:
            i1 = next((i for i, n in st if i > i0), len(pr["sol"]))
            part = [{"segs": [list(g) for g in q["segs"]]} for q in pr["sol"][i0:i1]]
            sg = part[0]["segs"]
            j = next((i for i, g in enumerate(sg) if not (g[0] == "t" and not g[1].strip())), None)
            if j is not None and j + 2 < len(sg) and sg[j][0] == "t" and sg[j][1].strip() == "(" and sg[j + 1][0] == "e" \
                    and re.fullmatch(r"\s*\d\s*", sg[j + 1][1]) and sg[j + 2][0] == "t" and sg[j + 2][1].startswith(")"):
                sg[j + 2][1] = sg[j + 2][1][1:].lstrip()          # '($1$)' 꼴 머리
                del sg[j:j + 2]
            else:
                for g in sg:
                    if g[0] == "t" and g[1].strip():
                        g[1] = re.sub(r"^\s*(?:\(\d\)|[⑴-⑼])\s*", "", g[1])
                        break
                    if g[0] == "e" and g[1].strip():              # '$(1) y=…$'처럼 수식 머리
                        g[1] = re.sub(r"^\s*\(\s*\d+\s*\)\s*", "", g[1])
                        break
            pr["sol"] = part
            pr["id"] = "%s(%d)" % (it["id"], k)
    def deep(segs):              # 표·상자 안 글까지
        for s in segs:
            yield s
            if s[0] == "tbl":
                for r in s[1]:
                    for c in r:
                        for q in c:
                            yield from deep(q["segs"])
            elif s[0] == "box":
                for q in s[1]:
                    yield from deep(q["segs"])
    for a, b in opts.get("rep", []):
        done = False
        for q in pr["stem"] + ([{"segs": x} for x in (pr["bogi"] or [])]) + [{"segs": [g]} for g in pr["boxes"]]:
            for s in deep(q["segs"]):
                if s[0] == "t" and a in s[1]:
                    s[1] = s[1].replace(a, b, 1); done = True; break
                if s[0] == "e" and a in s[1]:
                    s[1] = s[1].replace(a, b, 1); done = True; break
            if done:
                break
        if not done:
            for q in pr["stem"] + ([{"segs": x} for x in (pr["bogi"] or [])]) + [{"segs": [g]} for g in pr["boxes"]]:
                for s in deep(q["segs"]):
                    if s[0] == "e" and loose(a, s[1], b) is not None:
                        s[1] = loose(a, s[1], b); done = True; break
                if done:
                    break
        if not done:
            LOG.append("바꿀 글 없음 %s: %s" % (it["id"], a))
    split_dollar(pr["stem"] + [{"segs": [g]} for g in pr["boxes"]])
    if opts.get("sol_from"):  # 이 글이 든 문단 앞 풀이 문단(머리말·전략 등) 빼기
        ks = [i for i, q in enumerate(pr["sol"]) if opts["sol_from"].replace(" ", "") in "".join(g[1] for g in q["segs"] if g[0] in ("t", "e")).replace(" ", "")]
        if ks:
            pr["sol"] = pr["sol"][ks[0]:]
        else:
            LOG.append("sol_from 못 찾음 %s" % it["id"])
    for h in opts.get("sol_drop_has", []):  # 이 글이 든 풀이 문단 빼기(기출의 미래 '[STEP k] …' 머리줄 — 교재의 STEP과 헷갈림)
        pr["sol"] = [q for q in pr["sol"] if h.replace(" ", "") not in "".join(g[1] for g in q["segs"] if g[0] in ("t", "e")).replace(" ", "")]
    for k in sorted(opts.get("sol_drop", []), reverse=True):  # 풀이에서 빼낼 문단(번호, 0부터)
        if k < len(pr["sol"]):
            del pr["sol"][k]
    if opts.get("pic_map"):  # 원본 그림 파일이 한 문항씩 밀린 경우: 그림 이름 바꿔 끼우기
        for q in pr["sol"]:
            for g in q["segs"]:
                if g[0] == "pic" and g[1] in opts["pic_map"]:
                    m = opts["pic_map"][g[1]]  # 이름, 또는 (이름, 너비, 높이)
                    if isinstance(m, str):
                        g[1] = m
                    else:
                        g[1], g[2], g[3] = m
    for k, h in sorted(opts.get("sol_ins", []), key=lambda x: -x[0]):  # 풀이 문단 끼워 넣기('…$수식$…')
        pr["sol"].insert(k, {"segs": head_segs(h)})
    if opts.get("sol_new"):  # 풀이 전체를 이 글 문단들로 새로 씀('…$수식$…')
        pr["sol"] = [{"segs": head_segs(h)} for h in opts["sol_new"]]
    for k, h in opts.get("sol_set", []):  # 풀이 문단 하나를 통째로 새로 씀('…$수식$…')
        if k < len(pr["sol"]):
            pr["sol"][k] = {"segs": head_segs(h)}
    if opts.get("sol_nopic"):  # 풀이 글 속 작은 표지 그림 빼기
        for q in pr["sol"]:
            q["segs"] = [g for g in q["segs"] if g[0] != "pic"]
    for h in opts.get("sol_split", []):  # 풀이 문단이 이 글에서 이어 붙은 곳을 나눔
        for i, q in enumerate(pr["sol"]):
            k = next((k for k, g in enumerate(q["segs"]) if k and g[0] == "t" and g[1].strip() == h.strip()), None)
            if k:
                pr["sol"][i:i + 1] = [{"segs": q["segs"][:k]}, {"segs": q["segs"][k:]}]
                break
        else:
            LOG.append("sol_split 못 찾음 %s: %s" % (it["id"], h))
    if "sol_box" in opts:  # 표에 든 풀이 보충(TIP)을 이 글 문단들로 바꿈(없애려면 [])
        k = next((i for i, q in enumerate(pr["sol"]) if any(g[0] == "tbl" for g in q["segs"])), None)
        if k is None:
            LOG.append("sol_box 못 찾음 %s" % it["id"])
        else:
            pr["sol"][k:k + 1] = [{"segs": head_segs(h)} for h in opts["sol_box"]]
    for a, b in opts.get("srep", []):  # 풀이 글 고치기: 통째로 같은 조각을 먼저, 없으면 일부(표·상자 안까지)
        segs = [g for q in pr["sol"] for g in deep(q["segs"])] + [g for g in pr["ans"]]
        hit = [g for g in segs if g[0] in ("t", "e") and g[1].strip() == a.strip()] or \
              [g for g in segs if g[0] in ("t", "e") and a in g[1]]
        if hit:
            hit[0][1] = hit[0][1].replace(a, b, 1)
        else:
            g = next((g for g in segs if g[0] == "e" and loose(a, g[1], b) is not None), None)
            if g is not None:
                g[1] = loose(a, g[1], b)
            else:
                LOG.append("바꿀 풀이 글 없음 %s: %s" % (it["id"], a))
    split_dollar(pr["sol"])
    # 기출의 미래 해설의 풀이 팁(사용자 요청 '아예 삭제'): '{정답 공식 …}'·'{풀이 전략}' 부분과 '{문제 풀이}' 머리, '[STEP k] …' 머리줄을 뺌
    _tx = ["".join(g[1] for g in q["segs"] if g[0] in ("t", "e")).replace(" ", "") for q in pr["sol"]]
    if any(t.startswith(("{정답공식", "{풀이전략}")) for t in _tx):
        k = next((i for i, t in enumerate(_tx) if t.startswith("{문제풀이}")), None)
        if k is None:
            k = next((i - 1 for i, t in enumerate(_tx) if t.startswith("[STEP")), None)
        if k is not None:
            pr["sol"], _tx = pr["sol"][k + 1:], _tx[k + 1:]
    if any(t.startswith("[STEP") for t in _tx):
        pr["sol"] = [q for q, t in zip(pr["sol"], _tx) if not t.startswith("[STEP")]
    for q in pr["sol"]:  # 기출의 미래 해설 머리말 '{정답 공식 …}', '{풀이 전략}', '{다른 풀이}' 등: 감싼 중괄호만 뺌
        for g in q["segs"]:
            if g[0] == "t":
                m = re.fullmatch(r"(\s*)\{([^{}$]+)\}(\s*)", g[1])
                if m:
                    g[1] = m.group(1) + m.group(2).strip() + m.group(3)
    if opts.get("ans_to_sol"):  # 원본 정답 줄이 풀이 첫 줄인 꼴 → 풀이 앞으로
        pr["sol"] = [{"segs": [g for g in pr["ans"] if g[0] != "pic"]}] + list(pr["sol"])
    if "ans" in opts:
        pr["ans"] = opts["ans"] if isinstance(opts["ans"], list) else [["t", opts["ans"]]]
    if opts.get("drop_box"):  # 물음에 딸려 온 상자(다음 유형의 설명 표 등) 빼기
        pr["boxes"] = []
    if opts.get("drop_pics"):
        pr["pics"] = []
    if opts.get("drop_small_pics"):  # 글 속 작은 모양 그림(글 사이에 못 넣음) 빼기
        lim = opts["drop_small_pics"] if opts["drop_small_pics"] is not True else 4000  # 수를 주면 그 너비 아래를 뺌
        pr["pics"] = [g for g in pr["pics"] if not (len(g) > 2 and g[2] < lim)]
    # 출처 표지(번호 옆): 기출의 미래는 연도 출처가 없어 '[기출의 미래 문항코드]'로 두고 사용자가 손으로 고침
    if opts.get("tag"):
        pr["tag"] = opts["tag"]
    elif it.get("src_tag"):
        pr["tag"] = it["src_tag"]
    elif cat.get("key") == "GM":
        _src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mi2m", "gm_src.json")   # 찾은 출처(코드 → 출처)
        _src = json.load(open(_src)) if os.path.exists(_src) else {}
        pr["tag"] = _src.get(it.get("code", "")) or "[기출의 미래 %s]" % it.get("code", "")
    return pr


# ---------------------------------------------------------------- 문항 → XML 문단들
EN_NO = [0]


def endnote_xml(pr, need):
    EN_NO[0] += 1
    n = EN_NO[0]
    a_parts, _ = runs(pr["ans"], pr["cat"], need)
    sol_ps = []
    for q in pr["sol"]:
        parts, extra = runs(q["segs"], pr["cat"], need)
        if any((isinstance(p, tuple)) or re.sub(r"<[^>]+>", "", p).strip() for p in parts):
            sol_ps.append(("p", parts))
        for g in extra:
            sol_ps.append(("x", g))
    eq_sizes(need)
    body = []
    for kind, v in sol_ps:
        if kind == "p":
            body.append(P(36, 22, 59, render_inline(v)))
        else:
            g = v
            if g[0] == "pic":
                new = "mi2s_%s_%s.png" % (pr["cat"].get("key", ""), str(pr["id"]).replace("gj-", ""))
                if new in FIGW and g[2] > 6000:   # 원본 해설에 다른 문제의 그림이 들어 있던 것: 새로 그린 해설 그림
                    from PIL import Image
                    _bin_no[0] += 1
                    name = "image%d" % _bin_no[0]
                    NEWBIN[name] = (open(os.path.join(FIGDIR, new), "rb").read(), "png")
                    pw, ph = Image.open(os.path.join(FIGDIR, new)).size
                    g = ["pic", name, int(FIGW[new]), int(FIGW[new] * ph / pw)]
                else:
                    name = add_bin(pr["cat"], g[1])
                if name:
                    w, h = g[2], g[3]
                    sc = min(1.0, 12000 / max(w, 1))
                    body.append(P(12, 0, 59, pic_xml(name, int(w * sc), int(h * sc)) + "<hp:t/>"))
            elif g[0] == "tbl":
                if "채점" in json.dumps(g, ensure_ascii=False):
                    continue
                tx, _ = table_xml(g[1], pr["cat"], need)
                body.append(P(12, 0, 59, tx + "<hp:t/>"))
            elif g[0] == "box":
                for q in g[1]:
                    parts, extra = runs(q["segs"], pr["cat"], need)
                    eq_sizes(need)
                    body.append(P(36, 22, 59, render_inline(parts)))
    ans_txt = render_inline(a_parts)
    first = ('<hp:p id="2147483648" paraPrIDRef="0" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
             '<hp:run charPrIDRef="61"><hp:ctrl><hp:autoNum num="%d" numType="ENDNOTE"><hp:autoNumFormat type="DIGIT" userChar="" '
             'prefixChar="" suffixChar="." supscript="0"/></hp:autoNum></hp:ctrl><hp:t> 정답 </hp:t>%s</hp:run></hp:p>') % (n, ans_txt)
    return ('<hp:run charPrIDRef="46"><hp:ctrl><hp:endNote number="%d" suffixChar="46" instId="%d"><hp:subList id="" '
            'textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="TOP" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" '
            'textHeight="0" hasTextRef="0" hasNumRef="0">%s%s</hp:subList></hp:endNote></hp:ctrl></hp:run>') % (n, nid(), first, "".join(body))


def problem_xml(pr):
    """→ (문단 xml 목록, 높이 어림)"""
    need = set()
    stem_parts = []
    after_box_from = None
    for q in pr["stem"]:
        parts, extra = runs(q["segs"], pr["cat"], need)
        stem_parts.append((parts, q.get("sub", False)))
        if q.get("after_box"):
            after_box_from = len(stem_parts) - 1 if after_box_from is None else after_box_from
        for g in extra:
            if g[0] == "pic":
                pr["pics"].append(g)
            elif g[0] in ("tbl", "box"):
                pr["boxes"].append(g)
    bogi_parts = []
    for item in pr["bogi"] or []:
        parts, _ = runs(item, pr["cat"], need)
        bogi_parts.append(parts)
    box_parts = []
    for g in pr["boxes"]:
        qs = []
        if g[0] == "box":
            qs = g[1]
        else:
            for r in g[1]:
                for c in r:
                    qs += c
        ps = []
        for q in qs:
            parts, _ = runs([s for s in q["segs"] if s[0] not in ("tbl", "box")], pr["cat"], need)
            if any(isinstance(p, tuple) or re.sub(r"<[^>]+>", "", p).strip() for p in parts):
                ps.append(parts)
        if ps:
            box_parts.append(ps)
    eq_sizes(need)
    en = endnote_xml(pr, need)
    # (단, …) 꼬리 떼기
    tail = None
    if stem_parts:
        parts = stem_parts[-1][0]
        for i in range(len(parts) - 1, -1, -1):
            p = parts[i]
            if isinstance(p, str) and "(단," in p:
                t = H.unescape(re.sub(r"<[^>]+>", "", p))
                j = t.index("(단,")
                before, after = t[:j].rstrip(), t[j:]
                tail = ["<hp:t>%s</hp:t>" % escape(after)] + parts[i + 1:]
                stem_parts[-1] = (parts[:i] + (["<hp:t>%s</hp:t>" % escape(before)] if before else []), stem_parts[-1][1])
                break
    out, hsum = [], 0
    for k, (parts, sub) in enumerate(stem_parts):
        if k == 0:
            tg = ("<hp:t>%s </hp:t>" % escape(pr["tag"])) if pr.get("tag") else ""
            xml = '<hp:p id="2147483648" paraPrIDRef="22" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">%s<hp:run charPrIDRef="44">%s%s</hp:run></hp:p>' % (en, tg, render_inline(parts))
            hsum += para_h(([tg] if tg else []) + parts, COLW, True) + (1200 if len(stem_parts) == 1 and not tail else 0)
        else:
            xml = P(1, 0, 44, render_inline(parts))
            hsum += para_h(parts)
        out.append(xml)
    nb = None
    if after_box_from:   # 상자 뒤에 올 문단(box_mid): 상자를 그 앞에 끼움
        nb = len(out) - (len(stem_parts) - after_box_from)
    box_xml = []
    for ps in box_parts:
        x, h = box_para(COND_P, ps)
        box_xml.append(x.replace('paraPrIDRef="1" styleIDRef="0"', 'paraPrIDRef="16" styleIDRef="2"', 1))
        hsum += h
    if nb is not None:
        out[nb:nb] = box_xml
    if tail:
        out.append(P(76, 0, 44, render_inline(tail)))
        hsum += 1600 + 1200
    if nb is None:
        out += box_xml
    if bogi_parts:
        x, h = box_para(BOGI_P, bogi_parts)
        out.append(x)
        hsum += h
    for g in pr["pics"]:
        rd = redrawn_bin(pr["cat"], g[1], pr["id"])
        if rd:
            name, w, h = rd
        else:
            name = add_bin(pr["cat"], g[1])
            if not name:
                continue
            w, h = g[2], g[3]
        sc = min(1.0, 14000 / max(w, 1), 12000 / max(h, 1))
        w, h = int(w * sc), int(h * sc)
        out.append(P(12, 0, 44, pic_xml(name, w, h) + "<hp:t/>"))
        hsum += h + 600
    return out, hsum


# ---------------------------------------------------------------- 쪽 배치
COLH = 85000
BL = P(1, 0, 44, "")                      # 빈 줄(문항 사이)
BLH = 1600


def pack(problems, colbreak_first):
    """문항들을 단에 2~3개씩: 빈 줄로 고르게, 단의 첫 문항은 columnBreak"""
    cols, cur, hs = [], [], 0
    for xml, h in problems:
        k = len(cur)
        cap = 3 if all(hh <= 15000 for _, hh in cur + [(xml, h)]) else 2
        if cur and (k >= cap or hs + h > COLH * (0.92 if k < 2 else 0.75)):
            cols.append(cur); cur, hs = [], 0
        cur.append((xml, h)); hs += h
    if cur:
        cols.append(cur)
    # 마지막 두 단 고르게(3+1 → 2+2)
    if len(cols) >= 2 and len(cols[-1]) == 1 and len(cols[-2]) == 3:
        cols[-1].insert(0, cols[-2].pop())
    out = []
    for ci, col in enumerate(cols):
        n = len(col)
        free = int((COLH - 3000 - sum(h for _, h in col)) * 0.8)
        per = max(3, int(free / n / BLH))
        for k, (xml, h) in enumerate(col):
            xs = list(xml)
            if (ci > 0 or colbreak_first) and k == 0:
                xs[0] = xs[0].replace('columnBreak="0"', 'columnBreak="1"', 1)
            out += xs
            last_in_col = (k == n - 1)
            nb = per if not last_in_col else max(3, min(per, int((free - per * BLH * (n - 1)) / BLH)))
            out += [BL] * nb
    return out


# ---------------------------------------------------------------- 틀에서 자리 찾기
T = tops_of(X)
TP = [X[a:b] for a, b in T]
txt = lambda p: re.sub(r"<[^>]+>", "", re.sub(r"<hp:equation\b.*?</hp:equation>", "$", p, flags=re.S))
is_con = lambda p: 'paraPrIDRef="25" styleIDRef="6"' in p[:200]
is_typ = lambda p: 'paraPrIDRef="26"' in p[:200] and "유형" in txt(p) and "<hp:container" in p
is_blank = lambda p: txt(p).strip() == "" and "<hp:" in p and not any(t in p for t in ("<hp:rect", "<hp:container", "<hp:pic", "<hp:tbl", "<hp:equation"))
i_step3 = next(i for i, p in enumerate(TP) if "단원 마무리 하기" in txt(p))
i_end = next(i for i, p in enumerate(TP) if 'paraPrIDRef="23" styleIDRef="6"' in p[:200])

cons = [i for i, p in enumerate(TP) if is_con(p)]
typs = [i for i, p in enumerate(TP) if is_typ(p)]
assert len(cons) == len(SP.STEP1), (len(cons), len(SP.STEP1))
assert len(typs) == len(SP.STEP2), (len(typs), len(SP.STEP2))
BLANK24 = next(p for p in TP if is_blank(p))


def fplain(segs):
    o = []
    for g in segs:
        if g[0] == "t":
            o.append(fix_text(g[1]))
        elif g[0] == "e":
            o.append("$%s$" % fix_eq(g[1]))
        elif g[0] == "label":
            o.append("[보기]")
        elif g[0] in ("tab", "br"):
            o.append(" ")
    return "".join(o)


def problems_of(refs, where):
    out = []
    for r in refs:
        pr = build_problem(r)
        out.append(problem_xml(pr))
        REPORT.append((pr["id"], pr["kind"]))
        REVIEW.append("%d. [%s] %s %s%s\n   %s" % (EN_NO[0], where, pr["id"], pr["kind"], " 그림%d" % len(pr["pics"]) if pr["pics"] else "",
                                                 "\n   ".join(fplain(q["segs"]) for q in pr["stem"])))
        for b in pr["bogi"] or []:
            REVIEW.append("     · " + fplain(b))
        REVIEW.append("   → 정답 " + fplain(pr["ans"]))
    return out


REVIEW = []


def con_height(p):
    return int(re.search(r'<hp:curSz width="29620" height="(\d+)"/>', p).group(1)) + 600


REPORT = []
new = []
i = 0
while i < len(TP):
    p = TP[i]
    if i in cons:
        k = cons.index(i)
        new.append(p)
        j = i + 1
        while j < len(TP) and is_blank(TP[j]):
            j += 1
        top = 3987 if k == 0 else 0
        nb = max(0, int((COLH - 2500 - top - con_height(p)) / 1600))
        new += [BLANK24] * nb
        new += pack(problems_of(SP.STEP1[k], "개념%d" % (k + 1)), True)
        i = j
        continue
    if i in typs:
        k = typs.index(i)
        q = p if k == 0 else p.replace('columnBreak="0"', 'columnBreak="1"', 1)
        new.append(q)
        j = i + 1
        while j < len(TP) and is_blank(TP[j]):
            j += 1
        probs = problems_of(SP.STEP2[k], "유형%d" % (k + 1))
        packed = pack(probs, False)
        new += packed
        i = j
        continue
    if i == i_step3:
        new.append(p)
        j = i + 1
        while j < len(TP) and is_blank(TP[j]):
            j += 1
        new += pack(problems_of(SP.STEP3, "STEP3"), False)
        i = j
        continue
    new.append(p)
    i += 1

sec = X[:T[0][0]] + "".join(new) + X[T[-1][1]:]
FILES["Contents/section0.xml"] = sec.encode()

# 그림 넣기
hpf = FILES["Contents/content.hpf"].decode()
MT = {"bmp": "image/bmp", "png": "image/png", "jpg": "image/jpg", "jpeg": "image/jpg", "gif": "image/gif", "wmf": "image/x-wmf", "emf": "image/x-emf"}
for name, (data, ext) in NEWBIN.items():
    FILES["BinData/%s.%s" % (name, ext)] = data
    hpf = hpf.replace("</opf:manifest>", '<opf:item id="%s" href="BinData/%s.%s" media-type="%s" isEmbeded="1"/></opf:manifest>' % (name, name, ext, MT.get(ext, "image/" + ext)))
# 1단원 견본에서 가져온 그림(보기 표지 등)
z1 = zipfile.ZipFile(TPL1)
hpf1 = z1.read("Contents/content.hpf").decode()
for ref in sorted(set(re.findall(r'binaryItemIDRef="([^"]+)"', sec))):
    if ('id="%s"' % ref) in hpf:
        continue
    m = re.search(r'<opf:item id="%s" href="([^"]+)"[^>]*/>' % re.escape(ref), hpf1)
    assert m, ref
    FILES[m.group(1)] = z1.read(m.group(1))
    hpf = hpf.replace("</opf:manifest>", m.group(0) + "</opf:manifest>")
FILES["Contents/content.hpf"] = hpf.encode()

open(OUT[:-5] + "_문항.txt", "w").write("\n".join(REVIEW) + "\n")
zo = zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED)
names = [it.filename for it in INFOS]
for it in INFOS:
    zo.writestr(it, FILES[it.filename], compress_type=zipfile.ZIP_STORED if it.filename == "mimetype" else zipfile.ZIP_DEFLATED)
for n in FILES:
    if n not in names:
        zo.writestr(n, FILES[n])
zo.close()

# 수식 검사
bad = {}
for sc in set(H.unescape(s) for s in re.findall(r"<hp:script>(.*?)</hp:script>", sec, re.S)):
    iss = eq_issues(sc)
    if iss:
        bad[sc] = iss
print("%s: 미주 %d, 수식 %d, 그림 %d, 수식 약속 어긋남 %d" % (OUT, EN_NO[0], sec.count("<hp:equation "), len(NEWBIN), len(bad)))
print("  다시 그린 문제 그림 %d: %s" % (len(REDRAWN), " ".join(REDRAWN)))
from collections import Counter
print("문항 종류:", dict(Counter(k for _, k in REPORT)))
for l in LOG:
    print(" -", l)
for sc, iss in list(bad.items())[:40]:
    print(" ! %s  ← %s" % (sc[:80], iss))
