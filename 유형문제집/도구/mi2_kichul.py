#!/usr/bin/env python3
"""단원별 모의고사 기출 hml → 출처표(md). 문항 글은 저장하지 않고 출처·정답만 적음.
python3 -I mi2_kichul.py <나올.md> <단원=파일.hml> …
출처 꼴(사용자 약속): '2020년 9월 고3 18번 [4점]', 선택과목 체제는 '2025년 9월 고3 미적분 28번 [4점]', 수능만 '2026학년도 수능 미적분 28번 [4점]'"""
import re, sys
import xml.etree.ElementTree as T


def tx(e, note=True):
    if e.tag == "ENDNOTE" and not note: return ""
    if e.tag == "CHAR": return "".join(e.itertext())
    if e.tag == "SCRIPT": return " $" + (e.text or "") + "$ "
    return "".join(tx(c, note) for c in e)


def src(s):
    """원본 표기 → 약속한 꼴. '미적분 > 25 > 33' 의 뒤 숫자는 공통 22 + 확통 8 을 더한 차례 → 표기에 앞 숫자가 없으면 8을 뺌"""
    y, sy, org, gr, kind, rest, pt = re.match(r"(\d+)년\((\d+)학년도\) (\S+) (고[23]) (공통|이과|문과) (.*?) \[(\d)점\]", s).groups()
    q = [int(x) for x in re.findall(r"> (\d+)", rest)]; new = kind == "공통"
    if new and len(q) == 2: assert q[1] - q[0] == 8, s
    no = q[0] if len(q) == 2 or not new or q[0] <= 22 else q[0] - 8; sel = "미적분 " if new and no > 22 else ""
    m = re.match(r"(\d+)월", rest); tail = "%s%d번 [%s점]" % (sel, no, pt)
    if not m: return "%s학년도 수능 예시문항 %s" % (sy, tail)
    if org == "평가원" and int(m[1]) == 11: return "%s학년도 수능 %s" % (sy, tail)
    return "%s년 %d월 %s %s" % (y, int(m[1]), gr, tail)


def items(path):
    out, last = [], ""
    for sec in T.parse(path).getroot().iter("SECTION"):
        for p in sec.findall("P"):
            e, t = p.find(".//ENDNOTE"), tx(p, False)
            if e is not None:
                a = re.search(r"\[정답\](.*?)\[해설\]", tx(e), re.S); out.append([last, re.sub(r"(?i)\b(rm|bold|it)\b|[\s$`{}]+", "", a[1]) if a else "?", t]); last = ""
            elif out and not re.search(r"20\d\d년.*점\]", t): out[-1][2] += t                       # 물음의 다음 문단
            m = re.search(r"20\d\d년(?:(?!20\d\d년).)*점\]\s*$", t.strip())
            if m: last = m[0]
    assert all(s for s, *_ in out); return out


if __name__ == "__main__":
    o = []
    for a in sys.argv[2:]:
        u, f = a.split("=", 1); L = items(f); o += ["", "## %s (%d문항)" % (u, len(L)), "", "| 차례 | 출처 | 정답 |", "|---|---|---|"] + ["| %d | %s | %s |" % (i, src(s), v) for i, (s, v, _) in enumerate(L, 1)]
    open(sys.argv[1], "w", encoding="utf-8").write("# 미적분Ⅱ 단원별 모의고사 기출 출처표\n\n사용자가 올린 단원별 기출 한글 파일의 문항 차례·출처·정답. 문항 글은 저장하지 않음(원본은 사용자 보관).\n" + "\n".join(o) + "\n")
