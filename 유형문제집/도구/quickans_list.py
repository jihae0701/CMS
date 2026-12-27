# -*- coding: utf-8 -*-
"""빠른 정답 — 목록 형태(CLIMATH(c) 공통수학1) (2026-11-19).
python quickans_list.py [c1c|c1w|m1w|c2c|ma|maw|tf] <출력.hwpx> [시작 쪽 번호]   (책을 빼면 c1c)
- tf(2026-12-27): 방학특강 대수실전 10단원. TFDIR=<완료본 폴더> python quickans_list.py tf <출력>
- c2c(2026-12-06 사용자 '공수2(c)빠른정답 파일 올려줘'): CLIMATH(c) 공통수학2 11단원(CLIMATH_c/공통수학2/N. 단원명.hwpx), c1c와 같은 틀·형태.
- c1w(2026-11-19 워크북): 사용자 'CLIMATH(c) 워크북도 만들어 줘. 연보라 페이지 필요 없음. 목차와 빠른 정답만 있으면 됨' + 워크북 한 파일
  (CLIMATH_c/공통수학1_워크북/CLIMATH(c)_공통수학1_워크북.hwpx: 구역 14개 = 단원, 미주 번호 1~364가 단원을 넘어 이어짐, 정답 표시 '정답'/'[정답]').
  틀은 워크북 파일(쪽 번호가 인쇄되는 바탕쪽)의 첫 구역만 남김. 단원 띠는 본책 1단원 파일의 초록 띠를 복사(띠 안 글자 모양은 글꼴째 옮김).
  문항 번호는 미주 번호 그대로, 정답 표시는 본책과 같이 '󰂼'로. 시작 쪽 번호를 주면 첫 문단에 쪽 번호 새로 시작.
- 사용자: '빠른 정답 파일을 봤는데, CLIMATH(c)는 따름 문제가 많아서 이 형태(표)로는 안 예뻐. 내가 올려 준 형태로 했으면 좋겠고.
  미주의 첫 줄만 가져오다 보니 빠른 정답에 따름 문제 정답이 누락된 게 있는 것처럼 보여' + 보기 PDF(다른 책 빠른 정답 20쪽).
- 보기 형태: 2단, 단원마다 새 쪽에서 초록 둥근 띠 'N. 단원명'(흰 글자), 문항마다 한 문단 'N. 󰂼 정답'(굴림 10pt, 내어쓰기로 둘째 줄부터 정답 자리에 맞춤),
  따름 문제 (1)(2)…는 미주의 정답 줄을 그대로(줄바꿈·탭 그대로).
- 틀: 1단원 파일(쪽 크기·여백·2단·바탕쪽·꼬리말). 바탕쪽 단원 이름 자리에는 '빠른 정답'. 단원 띠는 단원 파일 끝에 있는 초록 둥근 띠(29484×2549, #008000)를 복사해
  글자만 'N. 단원명'으로(원래 문단 번호 매기기로 '1.'이 붙던 것을 글자로 씀).
- 정답 범위(미주): 정답 표시('󰂼', 6단원 19번은 그림 정답.png) 뒤부터
  · 첫 문단: 첫 줄 + 줄바꿈 뒤 줄이 따름 번호((k)·⑴·①, 번호는 앞보다 큼)·빈칸/탭·'='·'또는'으로 시작하면 정답이 이어짐(4단원 33번 '= …', 9단원 연립방정식 둘째 줄 등).
    그 밖의 글로 시작하는 줄(풀이: 2단원 22번, 13단원 35번)에서 멈춤.
  · 다음 문단: 바로 다음 따름 번호로 시작하면 정답이 이어짐(4단원 2번 (4)). 번호가 다시 (1)부터면 풀이.
  · 앞 줄이 '또는'으로 끝나면 다음 줄·문단은 무엇으로 시작하든 정답(9단원 4번: 연립방정식 해가 다음 문단으로 넘어감).
"""
import sys, os, re, zipfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DIR = os.path.join(ROOT, "CLIMATH_c", "공통수학1")
ARGS = sys.argv[1:]
BOOK = ARGS.pop(0) if ARGS and ARGS[0] in ("c1c", "c1w", "m1w", "c2c", "c2w", "ma", "maw", "tf") else "c1c"
OUT = ARGS[0]
START = int(ARGS[1]) if len(ARGS) > 1 else None
WB = os.path.join(ROOT, "CLIMATH_c", "공통수학1_워크북", "CLIMATH(c)_공통수학1_워크북.hwpx")
UNITS = ["다항식의 연산", "항등식", "나머지정리", "인수분해", "복소수", "이차함수와 이차방정식의 관계", "이차함수의 최대·최소",
         "고차방정식", "연립방정식", "연립부등식과 이차부등식", "연립이차부등식", "순열", "조합", "행렬"]
if BOOK in ("c2c", "c2w"):
    DIR = os.path.join(ROOT, "CLIMATH_c", "공통수학2")
    # 2026-12-06 c2w: CLIMATH(c) 공통수학2 워크북(사용자가 올린 '워크북공통수학2.hwpx'): 11단원·미주 1~330 이어짐, 정답 표시 없이 미주 첫 문단이 정답
    WB = os.path.join(ROOT, "CLIMATH_c", "공통수학2_워크북", "CLIMATH(c)_공통수학2_워크북.hwpx")
    UNITS = ["점과 직선", "원의 방정식", "도형의 이동", "집합", "집합의 연산", "명제", "명제의 증명", "여러 가지 함수",
             "합성함수와 역함수", "유리함수", "무리함수"]
if BOOK in ("ma", "maw"):   # 2026-12-13 CLIMATH(m) 대수(사용자 '빠른정답 파일 만들기'): 본책 10단원(단원마다 번호, 표시 '[정답]'), 워크북 10구역(미주 1~243 이어짐, 표시 '정답')
    DIR = os.path.join(ROOT, "CLIMATH_m", "대수")
    WB = os.path.join(DIR, "워크북", "CLIMATH(m)_대수_워크북.hwpx")
    UNITS = ["지수", "로그", "지수함수", "로그함수", "삼각함수", "삼각함수의 그래프", "삼각함수의 활용", "등차수열과 등비수열", "수열의 합", "수학적 귀납법"]
TF = BOOK == "tf"
if TF:   # 2026-12-27 방학특강 대수실전(사용자 '대수실전 빠른 정답 만들기'): 확정 완료본 폴더(환경 변수 TFDIR, 1.hwpx … 10.hwpx — 저장소에는 없음), 단원마다 번호 1부터
    DIR = os.environ["TFDIR"]
    UNITS = ["등차수열과 등비수열", "수열의 합", "수학적 귀납법", "지수", "로그", "지수함수와 로그함수", "지수·로그 방정식과 부등식",
             "삼각함수", "삼각함수의 그래프", "삼각형과 삼각함수"]
MAINB = ("c1c", "c2c", "ma", "tf")                                # 본책 단원 파일(단원마다 미주 번호 1부터)
WBB = ("c1w", "m1w", "c2w", "maw")                          # 워크북(한 파일 여러 구역, 미주 번호 이어짐)
C_UNIT1 = UNITS[0]                                         # 본책 1단원 파일 이름(단원 띠·본책 틀)
if BOOK == "m1w":   # 2026-11-20 CLIMATH(m) 공통수학1 워크북(사용자 '빠른 정답 만들어 줘'): 12단원, 미주 번호 1~158 이어짐, 정답 표시 '정답'
    WB = os.path.join(ROOT, "CLIMATH_m", "공통수학1_워크북", "CLIMATH(m)_공통수학1_워크북.hwpx")
    UNITS = ["다항식의 연산과 항등식", "나머지정리", "인수분해", "복소수와 이차방정식", "이차함수와 이차방정식의 관계", "이차함수의 최대, 최소",
             "여러 가지 방정식", "이차부등식", "연립부등식", "경우의 수와 순열", "조합", "행렬"]
MARK = "󰂼"
MARKS = re.compile(r"󰂼|\[정답\]|정답|답\.")           # 본책 '󰂼', 워크북 '정답'·'[정답]'·'답.'(184번)
MARK_PICS = ["image27"]                                    # 워크북의 '정답' 상자 그림

# ---------------------------------------------------------------- 미주 → 정답 토큰
TOK = re.compile(r"<hp:ctrl(?:\s[^>]*)?>.*?</hp:ctrl>|<hp:t(?:\s[^>]*)?/>|<hp:t(?:\s[^>]*)?>(.*?)</hp:t>|(<hp:equation\b.*?</hp:equation>)|(<hp:pic\b.*?</hp:pic>)"
                 r"|<hp:(rect|tbl|container|ellipse|line|polygon|arc|curve|ole)\b.*?</hp:\4>", re.S)
INNER = re.compile(r"<hp:lineBreak/>|(<hp:tab\b[^>]*/>|<hp:tab\b[^>]*>.*?</hp:tab>)|(<hp:[A-Za-z]+\b[^>]*/>)|([^<]+)", re.S)
LABEL = re.compile(r"^[ \t　]*(?:\((\d+)\)|([⑴-⒇])|([①-⑳]))")


def tokens(p):
    """문단 → [(종류, xml)]: t(이미 이스케이프된 글), br, tab, x(그 밖의 글 속 요소), eq, other"""
    p = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", p, flags=re.S)
    p = re.sub(r"<hp:pic\b(?:(?!</hp:pic>).)*?정답\.png(?:(?!</hp:pic>).)*</hp:pic>", "<hp:t>%s</hp:t>" % MARK, p, flags=re.S)
    # 워크북 7단원 186번: 정답 표시가 '정답' 상자 그림(BinData image27.png) → 표시 글자로
    p = re.sub(r'<hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="(?:%s)"(?:(?!</hp:pic>).)*</hp:pic>' % "|".join(MARK_PICS), "<hp:t>%s</hp:t>" % MARK, p, flags=re.S)
    # 글자처럼 취급하지 않는(떠 있는) 그림은 풀이 그림 → 뺌(워크북 171번 그래프, 309번 그림)
    p = re.sub(r'<hp:pic\b(?:(?!</hp:pic>).)*?<hp:pos treatAsChar="0"(?:(?!</hp:pic>).)*</hp:pic>', "", p, flags=re.S)
    out = []
    for m in TOK.finditer(p):
        if m.group(2):
            out.append(("eq", m.group(2)))
        elif m.group(3) or m.group(4):
            out.append(("other", m.group(0)))
        elif m.group(1) is not None:
            for q in INNER.finditer(m.group(1)):
                if q.group(0) == "<hp:lineBreak/>":
                    out.append(("br", ""))
                elif q.group(1):
                    out.append(("tab", q.group(1)))
                elif q.group(2):
                    out.append(("x", q.group(2)))
                else:
                    out.append(("t", q.group(3)))
    return out


def lines(toks):
    ls, cur = [], []
    for t in toks:
        if t[0] == "br":
            ls.append(cur)
            cur = []
        else:
            cur.append(t)
    ls.append(cur)
    return ls


def plain(line):
    return "".join(html.unescape(v) if k == "t" else ("\t" if k == "tab" else ("E" if k == "eq" else "")) for k, v in line)


def label(txt):
    m = LABEL.match(txt)
    if not m:
        return None
    if m.group(1):
        return int(m.group(1))
    if m.group(2):
        return ord(m.group(2)) - 0x2473
    return ord(m.group(3)) - 0x245F


def strip_line(line):
    """줄 앞뒤의 빈칸·탭 정리(앞은 빈칸만 남기지 않음 — 둘째 줄부터는 내어쓰기 자리에서 시작)"""
    line = list(line)
    while line and (line[-1][0] == "tab" or (line[-1][0] == "t" and not line[-1][1].strip()) or line[-1][0] == "x"):
        line.pop()
    if line and line[-1][0] == "t":
        line[-1] = ("t", line[-1][1].rstrip())
    return line


# 2026-11-19 사용자 '정답의 모든 숫자는 수식으로 써 줘' — 정답 속 글자 숫자('󰂼 7', '160만 원', '(1) 336')를 수식 개체로. (1)·⑴ 같은 따름 번호는 그대로.
# 새 수식 크기(10pt): 숫자만 든 수식을 재어 보면 한 자리 477, 음수 부호 +890, 높이 1023, baseLine 85(워크북 숫자 수식 900여 개 중앙값).
EQ_TPL = ('<hp:equation id="0" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" '
          'version="Equation Version 60" baseLine="85" textColor="#000000" baseUnit="1000" lineMode="CHAR" font="HancomEQN">'
          '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="1023" heightRelTo="ABSOLUTE" protect="0"/>'
          '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" '
          'vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="56" right="56" top="0" bottom="0"/>'
          '<hp:shapeComment>수식입니다.</hp:shapeComment><hp:script>%s</hp:script></hp:equation>')
NUM = re.compile(r"(?<![0-9A-Za-z.(])([-−]?)(\d+(?:\.\d+)?)(?![0-9A-Za-z)])|(?<=\()(\d+)(?=\))")   # 한글이 붙어도('160만') 숫자는 수식
NUM_CNT = [0]


def num2eq(line):
    out = []
    for k, v in line:
        if k != "t" or not re.search(r"\d", html.unescape(v)):
            out.append((k, v))
            continue
        t, pos = html.unescape(v), 0
        for m in NUM.finditer(t):
            if m.group(3) is not None:                      # (1) 따름 번호
                continue
            if m.start() > pos:
                out.append(("t", html.escape(t[pos:m.start()], quote=False)))
            sc = ("-" if m.group(1) else "") + m.group(2)
            w = 477 * sum(c.isdigit() for c in sc) + (890 if m.group(1) else 0) + (240 if "." in sc else 0)
            out.append(("eq", EQ_TPL % (w, sc)))
            NUM_CNT[0] += 1
            pos = m.end()
        if pos < len(t):
            out.append(("t", html.escape(t[pos:], quote=False)))
    return out


def answer(en, where):
    ps = re.findall(r"<hp:p\b[^>]*>.*?</hp:p>", en, re.S)
    # 미주 안 문단은 겹치지 않음(글상자 등 안 문단은 없다고 봄) — 첫 문단에서 표시 찾기
    t0 = tokens(ps[0])
    k = next((i for i, (kk, v) in enumerate(t0) if kk == "t" and MARKS.search(html.unescape(v))), None)
    if k is None and BOOK == "c2w":                         # 공통수학2 워크북: 표시 없이 미주 첫 문단(번호 뒤 빈칸 다음)이 정답 → 앞 빈칸 떼고 표시를 붙임
        while t0 and t0[0][0] in ("t", "x") and not html.unescape(t0[0][1]).strip():
            t0.pop(0)
        if t0 and t0[0][0] == "t":
            t0[0] = ("t", t0[0][1].lstrip(" 　"))
        t0 = [("t", "")] + t0
        k, v, mm = 0, "", re.match(r"", "")
    elif k is None:                                         # 표시 없이 첫 문단이 '해설참조' 같은 글(워크북 5단원 131번) → 그 글을 정답 자리에
        k = next((i for i, (kk, v) in enumerate(t0) if kk == "t" and html.unescape(v).strip()), None)
        if k is None:
            raise SystemExit("정답 표시 없음: %s" % where)
        if BOOK != "c2w":                                  # c2w는 원래 표시 없이 첫 문단이 정답
            print("정답 표시 없음 → 첫 문단 글 그대로:", where, html.unescape(t0[k][1]).strip()[:20])
        t0 = t0[:k] + [("t", " " + t0[k][1].lstrip())] + t0[k + 1:]
        if html.unescape(t0[k][1]).strip() == "해설참조" and len(ps) > 1:
            # 2026-11-19 사용자 '해설참조도 정답 만들어 줄 수 있어?' — 워크북 131번: 풀이 첫 문단이 정답 줄('x=2, y=1 또는 x=−2, y=−1') → 그것을 정답으로
            ps = ps[1:]
            t0 = [("t", " ")] + tokens(ps[0])
            k = 0
            print("   → 풀이 첫 문단을 정답으로")
        v, mm = t0[k][1], re.match(r"", "")
    else:
        v = t0[k][1]
        mm = MARKS.search(v)
    rest = v[mm.end():]
    t0 = [("t", MARK + " " + rest.lstrip())] + t0[k + 1:]
    out_lines, last, stop, cont = [], 0, False, False
    for pi, p in enumerate(ps):
        ls = lines(t0 if pi == 0 else tokens(p))
        if pi > 0:
            lb = label(plain(ls[0]))
            if not ((last and lb == last + 1) or cont):
                break
        for li, ln in enumerate(ls):
            txt = plain(ln)
            if (pi, li) != (0, 0) and not cont:
                lb = label(txt)
                if lb is not None:
                    if lb <= last:
                        stop = True
                        break
                elif not re.match(r"^([ \t　]|=|또는)" if BOOK != "c2w" else r"^[ \t　]*(\(|=|또는)", txt) and txt.strip():
                    # c2w: 정답 줄 뒤 줄바꿈하고 바로 풀이가 이어지는 미주(33~37·50·78~83번 — 둘째 줄이 빈칸으로 시작)는 첫 줄만.
                    #      '(라) …'(197·198번)·앞 줄이 ','로 끝남(212·214·215번 '공역 : …')은 이어짐
                    stop = True
                    break
            for m in re.finditer(r"\((\d+)\)|([⑴-⒇])|([①-⑳])", txt):
                n = int(m.group(1)) if m.group(1) else (ord(m.group(2)) - 0x2473 if m.group(2) else ord(m.group(3)) - 0x245F)
                if n == last + 1:
                    last = n
            cont = txt.rstrip().endswith(("또는", ",") if BOOK == "c2w" else "또는")         # '… 또는'으로 끝나면 다음 줄·문단에 정답이 이어짐(9단원 4번)
            s = strip_line(ln)
            if (pi, li) != (0, 0):
                while s and s[0][0] in ("tab", "x") or (s and s[0][0] == "t" and not html.unescape(s[0][1]).strip()):
                    s.pop(0)
                if s and s[0][0] == "t":
                    s[0] = ("t", s[0][1].lstrip(" 　"))
            if s:
                out_lines.append(s)
        if stop:
            break
    if len(out_lines) == 1 and plain(out_lines[0]).replace(MARK, "").strip().replace(" ", "") in ("풀이참조", "해설참조"):
        # 2026-12-06 공통수학2(c) 5단원 4번: 정답 자리가 '풀이참조' → 풀이에서 (1)부터 이어지는 번호 문단들을 정답으로(워크북 131번 '해설참조'와 같은 뜻)
        got, want = [], 1
        for p in ps[1:]:
            ls = lines(tokens(p))
            if label(plain(ls[0])) == want:
                for ln in ls:
                    s_ = strip_line(ln)
                    if s_:
                        got.append(s_)
                want += 1
            elif got:
                break
        if got:
            got[0] = [("t", MARK + " ")] + got[0]
            out_lines = got
            print("풀이참조 → 풀이의 (1)~(%d)을 정답으로: %s" % (want - 1, where))
    if BOOK == "c2w" and len(out_lines) == 1 and plain(out_lines[0]).replace(MARK, "").replace(" ", "").strip() in ("풀이참조", "해설참조"):
        # 2026-12-06 사용자 '그래프를 그리는 문항(273~276·303~306번)은 풀이참조 말고 그림을 넣어줘' →
        # 풀이의 그래프 그림(떠 있는 그림)을 글자처럼 취급해 정답 첫 줄에, 문제가 묻는 정의역·치역·점근선 줄을 그 아래에
        pics = [m.group(0) for p in ps[1:] for m in re.finditer(r"<hp:pic\b.*?</hp:pic>", p, re.S)]
        if pics:
            pic = re.sub(r'textWrap="\w+"', 'textWrap="TOP_AND_BOTTOM"', pics[0], count=1)
            pic = re.sub(r"<hp:pos [^>]*/>", '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" '
                         'vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>', pic, count=1)
            got, prev = [[("t", MARK + " "), ("other", pic)]], ""
            for p in ps[1:]:
                for ln in lines(tokens(p)):
                    s_ = strip_line(ln)
                    while s_ and (s_[0][0] in ("tab", "x") or (s_[0][0] == "t" and not html.unescape(s_[0][1]).strip())
                                  or (s_[0][0] == "eq" and re.search(r"<hp:script[^>]*>\s*THEREFORE\s*~?\s*</hp:script>", s_[0][1], re.I))):
                        s_.pop(0)
                    s_ = [(k_, re.sub(r"\s*,\s*(</hp:script>)", r"\1", v_) if k_ == "eq" else v_) for k_, v_ in s_]   # 273·274번 '…} ,' 끝 쉼표
                    if s_ and s_[0][0] == "t" and re.match(r"\s*(정의역|치\s*역)", s_[0][1]):
                        s_[0] = ("t", re.sub(r"^\s*(정의역|치\s*역)\s*(?:은|:)?\s*", lambda m: m.group(1).replace(" ", "") + " : ", s_[0][1]))
                        got.append(s_)
                    elif prev.rstrip().endswith("점근선의 방정식은") and s_:
                        got.append([("t", "점근선 : ")] + s_)
                    prev = plain(ln)
            out_lines = got
            print("풀이참조 → 풀이 그래프 그림 + 정의역·치역·점근선 %d줄: %s" % (len(got) - 1, where))
    out_lines = [num2eq(ln) for ln in out_lines]
    others = [x for ln in out_lines for x in ln if x[0] == "other"]
    if others:
        print("정답 안에 그림·표 등:", where, len(others))
    return out_lines


# 정답 자리에 풀이까지 한 문장으로 쓴 미주 → 정답만 줄여 씀(글자 그대로, 수식 없음)
OVERRIDE = {}       # c2w 222번은 워크북을 고쳐서(fix_c2w_workbook.py) 이제 필요 없음

data = []
for u, name in enumerate(UNITS, 1):
    if BOOK in MAINB:
        x = zipfile.ZipFile(os.path.join(DIR, "%d.hwpx" % u if TF else "%d. %s.hwpx" % (u, name))).read("Contents/section0.xml").decode("utf-8")
    else:
        x = zipfile.ZipFile(WB).read("Contents/section%d.xml" % (u - 1)).decode("utf-8")
    ens = re.findall(r"<hp:endNote .*?</hp:endNote>", x, re.S)
    if BOOK in MAINB:
        nums = list(range(1, len(ens) + 1))
    else:                                                   # 워크북: 미주 번호(단원을 넘어 이어짐)
        nums = [int(re.search(r'<hp:autoNum num="(\d+)" numType="ENDNOTE"', en).group(1)) for en in ens]
    data.append((u, name, [(n, [[("t", html.escape(MARK + " " + OVERRIDE[n], quote=False))]] if n in OVERRIDE else answer(en, "%d단원 %d번" % (u, n)))
                           for n, en in zip(nums, ens)]))
allnums = [n for _, _, a in data for n, _ in a]
assert allnums == (list(range(1, len(allnums) + 1)) if BOOK in WBB else allnums), "미주 번호가 이어지지 않음"

# ---------------------------------------------------------------- 틀
MAIN1 = os.path.join(DIR, "1. %s.hwpx" % C_UNIT1)
TPL = MAIN1 if BOOK in MAINB else WB
if TF:                                                    # 틀은 대수실전 1단원, 단원 띠만 CLIMATH(m) 대수 본책 1단원에서(색은 대수실전 STEP 띠의 보라)
    TPL = os.path.join(DIR, "1.hwpx")
    MAIN1 = os.path.join(ROOT, "CLIMATH_m", "대수", "1. 지수.hwpx")
z = zipfile.ZipFile(TPL)
files = {n: z.read(n) for n in z.namelist()}
NAMES = list(z.namelist())
if BOOK in WBB:                                           # 첫 구역(1단원)과 그 바탕쪽(0·1)만 남김
    drop = [n for n in NAMES if (re.match(r"Contents/section(\d+)\.xml$", n) and n != "Contents/section0.xml")
            or (re.match(r"Contents/masterpage(\d+)\.xml$", n) and int(re.search(r"\d+", n).group(0)) > 1)]
    for n in drop:
        del files[n]
    NAMES = [n for n in NAMES if n not in drop]
    hpf = files["Contents/content.hpf"].decode("utf-8")
    for n in drop:
        iid = os.path.basename(n)[:-4]
        hpf = re.sub(r'<opf:item id="%s" [^>]*/>' % iid, "", hpf)
        hpf = re.sub(r'<opf:itemref idref="%s" [^>]*/>' % iid, "", hpf)
    files["Contents/content.hpf"] = hpf.encode("utf-8")
head = files["Contents/header.xml"].decode("utf-8")
if BOOK in WBB:
    head = re.sub(r'secCnt="\d+"', 'secCnt="1"', head, count=1)
sec = files["Contents/section0.xml"].decode("utf-8")
msec = zipfile.ZipFile(MAIN1).read("Contents/section0.xml").decode("utf-8")       # 단원 띠는 본책 1단원 파일에서
mhead = zipfile.ZipFile(MAIN1).read("Contents/header.xml").decode("utf-8")


def add_item(head, tag, plural, src_id, fn):
    m = re.search(r'<hh:%s id="%s".*?</hh:%s>' % (tag, src_id, tag), head, re.S)
    cnt = int(re.search(r'<hh:%s itemCnt="(\d+)"' % plural, head).group(1))
    nid_ = max(int(x) for x in re.findall(r'<hh:%s id="(\d+)"' % tag, head)) + 1
    new = fn(re.sub(r'id="%s"' % src_id, 'id="%d"' % nid_, m.group(0), count=1))
    end = head.index("</hh:%s>" % plural)
    head = head[:end] + new + head[end:]
    head = re.sub(r'<hh:%s itemCnt="\d+"' % plural, '<hh:%s itemCnt="%d"' % (plural, cnt + 1), head, count=1)
    return head, nid_


def margins(x, intent, nxt, spacing):
    """HwpUnitChar 쪽(case)과 옛 쪽(default, 값 2배) 모두"""
    def f(seg, k):
        seg = re.sub(r'(<hc:intent value=")-?\d+', lambda m: m.group(1) + str(intent * k), seg)
        seg = re.sub(r'(<hc:left value=")-?\d+', lambda m: m.group(1) + "0", seg)
        seg = re.sub(r'(<hc:prev value=")-?\d+', lambda m: m.group(1) + "0", seg)
        seg = re.sub(r'(<hc:next value=")-?\d+', lambda m: m.group(1) + str(nxt * k), seg)
        seg = re.sub(r'(<hh:lineSpacing type=")[A-Z_]+(" value=")\d+', lambda m: m.group(1) + "PERCENT" + m.group(2) + str(spacing), seg)
        return seg
    x = re.sub(r"<hp:case\b.*?</hp:case>", lambda m: f(m.group(0), 1), x, flags=re.S)
    x = re.sub(r"<hp:default>.*?</hp:default>", lambda m: f(m.group(0), 2), x, flags=re.S)
    return x


# 원래 미주 정답 문단의 글자 모양(굴림 11pt 굵게, charPr 24) → 10pt 보통
src_cp = re.search(r'<hp:endNote .*?<hp:run charPrIDRef="(\d+)"><hp:ctrl><hp:autoNum', sec, re.S).group(1)
head, CP_A = add_item(head, "charPr", "charProperties", src_cp,
                      lambda x: re.sub(r'height="\d+"', 'height="1000"', x, count=1).replace("<hh:bold/>", "").replace("<hh:italic/>", ""))
# 'N.' 뒤 탭(19pt 자리) → '󰂼 '(15pt) 뒤 34pt에서 정답 시작, 내어쓰기 34pt로 둘째 줄(따름 문제 (2)…)도 (1)과 같은 자리
TABPOS, HANG = (1900, 3400) if BOOK in MAINB else (2400, 3900)   # 2026-11-19 사용자 '100번 이후 칸 띄기가 넓고' — 워크북은 세 자리 번호('100.' 20pt)가 들어가게
TAB_ITEM = ('<hp:switch><hp:case hp:required-namespace="http://www.hancom.co.kr/hwpml/2016/HwpUnitChar"><hh:tabItem pos="%d" type="LEFT" leader="NONE" unit="HWPUNIT"/></hp:case>'
            '<hp:default><hh:tabItem pos="%d" type="LEFT" leader="NONE"/></hp:default></hp:switch>' % (TABPOS, TABPOS * 2))
TP_A = max(int(x) for x in re.findall(r'<hh:tabPr id="(\d+)"', head)) + 1          # 탭 모양(빈 꼴 <hh:tabPr …/>가 있어 add_item 대신 직접)
_e = head.index("</hh:tabProperties>")
head = head[:_e] + '<hh:tabPr id="%d" autoTabLeft="0" autoTabRight="0">%s</hh:tabPr>' % (TP_A, TAB_ITEM) + head[_e:]
head = re.sub(r'<hh:tabProperties itemCnt="(\d+)"', lambda m: '<hh:tabProperties itemCnt="%d"' % (int(m.group(1)) + 1), head, count=1)
src_pp = re.search(r'<hp:endNote .*?<hp:p [^>]*paraPrIDRef="(\d+)"', sec, re.S).group(1)      # 원래 미주 정답 문단 모양
head, PP_A = add_item(head, "paraPr", "paraProperties", src_pp,
                      lambda x: re.sub(r'tabPrIDRef="\d+"', 'tabPrIDRef="%d"' % TP_A,
                                       margins(re.sub(r'horizontal="[A-Z_]+"', 'horizontal="LEFT"', x), -HANG, 0, 180 if TF else 250), count=1))   # 대수실전은 단원마다 한 쪽에 들어가게 180%
# 단원 띠
band_rect = re.search(r"<hp:rect\b(?:(?!<hp:rect\b).)*?faceColor=\"#008000\".*?</hp:rect>", msec, re.S).group(0)
if TF:
    band_rect = band_rect.replace("#008000", "#9166A5")
if BOOK in MAINB and not TF:
    band_run_cp = re.search(r'<hp:run charPrIDRef="(\d+)">(?:(?!<hp:run ).)*?faceColor="#008000"', sec, re.S).group(1)
    inner_pp = re.search(r'<hp:drawText\b.*?<hp:p [^>]*paraPrIDRef="(\d+)"', band_rect, re.S).group(1)
    head, PP_BT = add_item(head, "paraPr", "paraProperties", inner_pp,
                           lambda x: re.sub(r'<hh:heading type="NUMBER" idRef="\d+" level="\d+"/>', '<hh:heading type="NONE" idRef="0" level="0"/>', x))
else:
    # 띠 안 글자 모양(흰 14pt HY울릉도M 등)을 본책 머리에서 글꼴째 옮김, 띠 문단은 가운데 정렬
    band_run_cp = None
    inner_cp = re.search(r'<hp:drawText\b.*?<hp:run charPrIDRef="(\d+)"', band_rect, re.S).group(1)
    cx = re.search(r'<hh:charPr id="%s".*?</hh:charPr>' % inner_cp, mhead, re.S).group(0)
    LANGS = ("HANGUL", "LATIN", "HANJA", "JAPANESE", "OTHER", "SYMBOL", "USER")
    fr = dict(re.findall(r'(\w+)="(\d+)"', re.search(r"<hh:fontRef ([^/]*)/>", cx).group(1)))
    newref = {}
    for lang in LANGS:
        mf = re.search(r'<hh:fontface lang="%s".*?</hh:fontface>' % lang, mhead, re.S).group(0)
        face_xml = re.search(r'<hh:font id="%s" .*?</hh:font>' % fr[lang.lower()], mf, re.S).group(0)
        face = re.search(r'face="([^"]+)"', face_xml).group(1)
        m = re.search(r'(<hh:fontface lang="%s" fontCnt=")(\d+)(">)(.*?)(</hh:fontface>)' % lang, head, re.S)
        have = dict((b, a) for a, b in re.findall(r'<hh:font id="(\d+)" face="([^"]+)"', m.group(4)))
        if face not in have:
            n_ = int(m.group(2))
            head = head[:m.start()] + m.group(1) + str(n_ + 1) + m.group(3) + m.group(4) + re.sub(r'id="\d+"', 'id="%d"' % n_, face_xml, count=1) + m.group(5) + head[m.end():]
            have[face] = str(n_)
        newref[lang.lower()] = have[face]
    cx = re.sub(r"<hh:fontRef [^/]*/>", "<hh:fontRef %s/>" % " ".join('%s="%s"' % (l, newref[l]) for l in [x.lower() for x in LANGS]), cx)
    cx = re.sub(r'borderFillIDRef="\d+"', 'borderFillIDRef="1"', cx, count=1)
    CP_BT = max(int(x) for x in re.findall(r'<hh:charPr id="(\d+)"', head)) + 1
    _e = head.index("</hh:charProperties>")
    head = head[:_e] + re.sub(r'id="\d+"', 'id="%d"' % CP_BT, cx, count=1) + head[_e:]
    head = re.sub(r'<hh:charProperties itemCnt="(\d+)"', lambda m: '<hh:charProperties itemCnt="%d"' % (int(m.group(1)) + 1), head, count=1)
    band_rect = re.sub(r'(<hp:drawText\b.*?<hp:run charPrIDRef=")\d+', lambda m: m.group(1) + str(CP_BT), band_rect, count=1, flags=re.S)
    head, PP_BT = add_item(head, "paraPr", "paraProperties", src_pp,
                           lambda x: margins(re.sub(r'horizontal="[A-Z_]+"', 'horizontal="CENTER"', x), 0, 0, 100))
head, PP_B = add_item(head, "paraPr", "paraProperties", src_pp,
                      lambda x: margins(re.sub(r'horizontal="[A-Z_]+"', 'horizontal="LEFT"', x), 0, 1200, 100))
files["Contents/header.xml"] = head.encode("utf-8")

# 바탕쪽: 단원 이름 자리에 '빠른 정답'
for n in list(files):
    if re.match(r"Contents/masterpage\d+\.xml", n):
        mx = files[n].decode("utf-8")
        mx = mx.replace("<hp:t>%s</hp:t>" % UNITS[0], "<hp:t>빠른 정답</hp:t>").replace("<hp:t>1.</hp:t>", "<hp:t></hp:t>")
        mx = mx.replace("<hp:t>1. %s</hp:t>" % UNITS[0], "<hp:t>빠른 정답</hp:t>")
        mx = mx.replace("<hp:t>1.<hp:fwSpace/>%s</hp:t>" % UNITS[0].replace(" ", "<hp:fwSpace/>"), "<hp:t>빠른 정답</hp:t>")   # 대수실전 바탕쪽
        if BOOK == "c2w":   # 공통수학2 워크북 홀수 쪽 바탕쪽이 'CLIMATH ⓒ … 공통수학 1'로 잘못돼 있음(원본 11곳 모두) → 빠른 정답에선 2로
            mx = re.sub(r"(<hp:t>공통수학</hp:t>(?:(?!<hp:t>).)*<hp:t> </hp:t>(?:(?!<hp:t>).)*<hp:t>)1(</hp:t>)", r"\g<1>2\2", mx, flags=re.S)          # 워크북 바탕쪽은 '1. 다항식의 연산' 한 덩어리
        # 워크북 짝수 쪽 바탕쪽 제목은 문단 번호 매기기('1.' 자동) → '1. 빠른 정답'으로 나왔음(사용자 PDF 2026-11-19) → 번호 없는 문단 모양으로
        for mm_ in list(re.finditer(r'<hp:p [^>]*paraPrIDRef="(\d+)"[^>]*>(?:(?!<hp:p ).)*?<hp:t>빠른 정답</hp:t>', mx, re.S)):
            ppx = re.search(r'<hh:paraPr id="%s".*?</hh:paraPr>' % mm_.group(1), head, re.S).group(0)
            if '<hh:heading type="NUMBER"' in ppx or '<hh:heading type="OUTLINE"' in ppx:
                # 새 문단 모양을 더한 판은 한글에서 안 열렸음(사용자 2026-11-19 '워크북 빠른 정답 파일이 안 열려') →
                # 머리에 이미 있는, 번호만 없고 나머지가 같은 문단 모양을 씀(워크북 3~14단원 바탕쪽이 쓰는 134번)
                key = lambda x: re.sub(r'<hh:paraPr id="\d+"', "", re.sub(r"<hh:heading[^>]*/>", "", x))
                same = [q.group(1) for q in re.finditer(r'<hh:paraPr id="(\d+)".*?</hh:paraPr>', head, re.S)
                        if key(q.group(0)) == key(ppx) and '<hh:heading type="NONE"' in q.group(0)]
                if not same:
                    raise SystemExit("번호 없는 같은 문단 모양이 머리에 없음: paraPr %s" % mm_.group(1))
                pp_new = int(same[0])
                mx = mx.replace(mm_.group(0), mm_.group(0).replace('paraPrIDRef="%s"' % mm_.group(1), 'paraPrIDRef="%d"' % pp_new, 1), 1)
        files[n] = mx.encode("utf-8")
files["Contents/header.xml"] = head.encode("utf-8")

# 첫 문단(구역 정의·단 정의·꼬리말)
i0 = sec.index("<hp:p ")
d, j = 0, i0
for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", sec[i0:]):
    d += 1 if m.group(0).startswith("<hp:p ") else -1
    if d == 0:
        j = i0 + m.end()
        break
p0 = sec[i0:j]
run0 = re.match(r"<hp:p [^>]*><hp:run [^>]*>", p0).group(0)
keep = re.search(r"<hp:secPr\b.*?</hp:secPr>", p0, re.S).group(0)
keep += "".join(m.group(0) for m in re.finditer(r"<hp:ctrl><hp:(?:colPr|pageNum)\b(?:(?!</hp:ctrl>).)*</hp:ctrl>|<hp:ctrl><hp:(footer|header)\b.*?</hp:\1></hp:ctrl>", p0, re.S))
if START:
    keep += '<hp:ctrl><hp:newNum num="%d" numType="PAGE"/></hp:ctrl>' % START
first_open = re.sub(r'paraPrIDRef="\d+"', 'paraPrIDRef="%d"' % PP_B, run0, count=1)
first_open = re.sub(r'styleIDRef="\d+"', 'styleIDRef="0"', first_open, count=1)
NID = [3400000000]
EQID = [3500000000]


def nid():
    NID[0] += 1
    return str(NID[0])


def band(u, name):
    r = band_rect
    r = re.sub(r'(<hp:rect\b[^>]*?\bid=")\d+', lambda m: m.group(1) + nid(), r, count=1)
    r = re.sub(r'(<hp:rect\b[^>]*?\binstid=")\d+', lambda m: m.group(1) + nid(), r, count=1)
    r = re.sub(r"(<hp:drawText\b.*?<hp:p [^>]*?)paraPrIDRef=\"\d+\"", lambda m: m.group(1) + 'paraPrIDRef="%d"' % PP_BT, r, count=1, flags=re.S)
    r = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", r, flags=re.S)
    r = re.sub(r"(<hp:drawText\b.*?<hp:t>).*?(</hp:t>)", lambda m: m.group(1) + html.escape("%d. %s" % (u, name)) + m.group(2), r, count=1, flags=re.S)
    return '<hp:run charPrIDRef="%s">%s</hp:run><hp:run charPrIDRef="%d"><hp:t/></hp:run>' % (band_run_cp or CP_A, r, CP_A)


W_COL = (72852 - 4535 - 4535 - 2267 - 2268) // 2       # 단 너비(쪽 너비 − 왼쪽·오른쪽 여백 − 제본 여백 − 단 사이) ÷ 2


def eqfix(e):
    # 2026-11-19 사용자 '수식에 bold가 남아 있는 경우가 있어' — 미주 정답 수식의 bold/BOLD를 뺌(빠른 정답은 보통 굵기)
    def _clean(sc):
        sc = re.sub(r"(?i)\bbold(?![a-z])\s*", "", sc)
        sc = re.sub(r"(?i)\bbold(?=(?:ge|le|geq|leq|ne)\b)", "", sc)   # 'boldge'(공통수학2 워크북 184번)처럼 붙어 쓴 것
        bare = re.sub(r"\b(?:LEFT|RIGHT|left|right)\s*[{}]", " ", sc)   # 나뉜 조건제시법 'LEFT { x left| x' 의 큰 괄호는 세지 않음
        d = bare.count("{") - bare.count("}")          # 미주 수식에 'bold{37'처럼 닫는 괄호가 없던 것 → 짝 맞춤
        return sc + "}" * d if d > 0 else sc
    e = re.sub(r"(<hp:script[^>]*>)(.*?)(</hp:script>)", lambda m: m.group(1) + _clean(m.group(2)) + m.group(3), e, count=1, flags=re.S)
    EQID[0] += 1
    e = re.sub(r'(<hp:equation\b[^>]*?\bid=")\d+', lambda m: m.group(1) + str(EQID[0]), e, count=1)
    bu = int(re.search(r'baseUnit="(\d+)"', e).group(1))
    if bu != 1000:                                  # 정답 글자(10pt)와 같은 크기로
        k0 = 1000 / bu
        e = re.sub(r'baseUnit="\d+"', 'baseUnit="1000"', e, count=1)
        e = re.sub(r'<hp:sz width="(\d+)" widthRelTo="ABSOLUTE" height="(\d+)"',
                   lambda q: '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d"' % (int(int(q.group(1)) * k0), int(int(q.group(2)) * k0)), e, count=1)
    # 2026-12-27 받은 단원 파일(대수실전 4·5단원)에 분수 수식의 높이가 한 줄 높이로 들어 있어, 정답 줄이 다음 줄과 겹쳐 인쇄됨 → 분수 한 개짜리 정답은 제 크기로
    fr = re.search(r"<hp:script[^>]*>\s*(?:-|it-)?\s*\{(\w+)\} over \{(\w+)\}\s*</hp:script>", e); sz = re.search(r'<hp:sz width="(\d+)" widthRelTo="ABSOLUTE" height="(\d+)"', e)
    if fr and int(sz.group(2)) < 1900:
        w0 = int(sz.group(1)) + 360 * max(map(len, fr.groups())) ** .4
        e = e.replace(sz.group(0), '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="2345"' % w0, 1); e = re.sub(r'baseLine="\d+"', 'baseLine="65"', e, count=1)
    m = re.search(r'<hp:sz width="(\d+)" widthRelTo="ABSOLUTE" height="(\d+)"', e)
    avail = W_COL - HANG - 600
    if m and int(m.group(1)) > avail:              # 단보다 넓은 수식은 줄여서 맞춤
        k = avail / int(m.group(1))
        e = re.sub(r'<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="\d+"',
                   '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d"' % (avail, int(int(m.group(2)) * k)), e, count=1)
        e = re.sub(r'baseUnit="(\d+)"', lambda q: 'baseUnit="%d"' % int(int(q.group(1)) * k), e, count=1)
    return e


def ans_para(no, ls):
    parts = ['<hp:t>%d.<hp:tab width="%d" leader="0" type="1"/></hp:t>' % (no, TABPOS - (1000 if no > 9 else 500))]
    for li, ln in enumerate(ls):
        if li:
            parts.append("<hp:t><hp:lineBreak/></hp:t>")
        for k, v in ln:
            if k == "t":
                parts.append("<hp:t>%s</hp:t>" % v)
            elif k in ("tab", "x"):
                parts.append("<hp:t>%s</hp:t>" % v)
            elif k == "eq":
                parts.append(eqfix(v))
            elif k == "other":
                parts.append(v)
    return ('<hp:p id="%s" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="%d">%s<hp:t/></hp:run></hp:p>'
            % (nid(), PP_A, CP_A, "".join(parts)))


body = []
total = 0
for k, (u, name, ans) in enumerate(data):
    if k == 0:
        body.append(sec[:i0] + first_open + keep + "<hp:t/></hp:run>" + band(u, name) + "</hp:p>")
    else:
        body.append('<hp:p id="%s" paraPrIDRef="%d" styleIDRef="0" pageBreak="1" columnBreak="0" merged="0">%s</hp:p>' % (nid(), PP_B, band(u, name)))
    for n, ls in ans:
        body.append(ans_para(n, ls))
    total += len(ans)
if TF:                                                    # 1단원 문제 그림(바탕쪽·머리에서 안 쓰는 것)은 뺌
    used = "".join(files[n].decode("utf-8") for n in NAMES if n.startswith("Contents/") and n.endswith(".xml") and "section" not in n) + "".join(body)
    hpf = files["Contents/content.hpf"].decode("utf-8")
    for n in [n for n in NAMES if n.startswith("BinData/")]:
        iid = os.path.basename(n).rsplit(".", 1)[0]
        if 'binaryItemIDRef="%s"' % iid not in used:
            NAMES.remove(n)
            hpf = re.sub(r'<opf:item id="%s" [^>]*/>' % iid, "", hpf)
    files["Contents/content.hpf"] = hpf.encode("utf-8")
files["Contents/section0.xml"] = ("".join(body) + "</hs:sec>").encode("utf-8")
if "Preview/PrvText.txt" in files:
    files["Preview/PrvText.txt"] = "대수실전 빠른 정답".encode("utf-8") if TF else ("CLIMATH(%s) %s %s빠른 정답" % ("m" if BOOK in ("m1w", "ma", "maw") else "c", "대수" if BOOK in ("ma", "maw") else "공통수학2" if BOOK in ("c2c", "c2w") else "공통수학1",
                                                                     "워크북 " if BOOK in WBB else "")).encode("utf-8")
with zipfile.ZipFile(OUT, "w") as w:
    for n in NAMES:
        info = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(info, files[n])
multi = sum(1 for _, _, a in data for _, ls in a if len(ls) > 1)
print("단원", len(data), "문항", total, "여러 줄 정답", multi, "글자 숫자 → 수식", NUM_CNT[0], "->", OUT)
