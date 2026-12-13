# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 10단원 사용자 완성본(2026-12-13 받음, 55문항) 점검 뒤 고치기.
- 괄호 짝: 2·5·27·41번 '{a_{n+1}it ^{2}' 꼴(닫는 괄호 빠짐) → '{a_{n+1}} it ^{2}', 23번 표의 'a_{n} +a_{n+1}} over {2}' → '{a_{n} +a_{n+1}} over {2}'.
- 첨자: 23번 'a_n+2', 35·54번 'a_n+1'(표 왼쪽 칸, a_n + 2로 보임) → a_{n+2}, a_{n+1}.
  같은 칸의 'cases{pile{it#it#it'(큰 중괄호만 그리는 꼴)는 그대로.
- 13번 해설: '{1TIMES' → '{1 TIMES', '다른풀이' 그림 표시(image2) → 글자 문단 '[다른 풀이]'.
- 31번 문제: '구하여라' → '구하시오'.
- 모든 수식: fix_m_review.generic(bold, 합의 줄임표 등), 수식 속 탭 지움.
- 미주 첫 줄: 13번 ' 정답 ③' → ' [정답] ' + 수식 20(단답형), 30·31번 ' 정답 ' → ' [정답] '. 글자 모양은 다른 미주와 같은 17번.
python fix_m10_review.py   (제자리)
"""
import os, re, sys, zipfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_m_review import generic
from fix_trig_tick import SC, esc

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "CLIMATH_m", "대수", "10. 수학적 귀납법.hwpx")
SUBS = [("{a_{n+1} it  ^{2} = {a_{n}}it ^{2}", "{a_{n+1}} it ^{2} = {a_{n}} it ^{2}"),
        ("{a_{n+1}it ^{2} =a_{n} a_{n+2}", "{a_{n+1}} it ^{2} =a_{n} a_{n+2}"),
        ("{S_{n}it ^{2} - {S_{n-1}it ^{2}", "{S_{n}} it ^{2} - {S_{n-1}} it ^{2}"),
        ("{a_{k+1}it ^{2} =a_{k+1} (", "{a_{k+1}} it ^{2} =a_{k+1} ("),
        ("a_n+2  = cases{pile", "a_{n+2}  = cases{pile"), ("a_n+1` = cases{pile", "a_{n+1}` = cases{pile"),
        ("{1TIMES (3", "{1 TIMES (3")]
EXACT = [("a_{n} +a_{n+1}} over {2}", "{a_{n} +a_{n+1}} over {2}")]

z = zipfile.ZipFile(PATH); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
s = files["Contents/section0.xml"].decode("utf-8")
cnt = {}; gen = [0]; tabs = [0]


def f(m):
    sc = html.unescape(m.group(2)); new = sc
    for a, b in SUBS:
        if a in new:
            new = new.replace(a, b); cnt[a] = cnt.get(a, 0) + 1
    for a, b in EXACT:
        if new == a:
            new = b; cnt[a] = cnt.get(a, 0) + 1
    if "\t" in new:
        tabs[0] += new.count("\t"); new = new.replace("\t", " ")
    g = generic(new)
    if g != new:
        gen[0] += 1
    new = g
    return m.group(0) if new == sc else m.group(1) + esc(new) + m.group(3)
s = SC.sub(f, s)

n = s.count("<hp:t>의 값을 구하여라. </hp:t>")
s = s.replace("<hp:t>의 값을 구하여라. </hp:t>", "<hp:t>의 값을 구하시오. </hp:t>")

EQ20 = ('<hp:equation id="2100000901" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" '
        'version="Equation Version 60" baseLine="85" textColor="#000000" baseUnit="1100" lineMode="CHAR" font="HancomEQN"><hp:sz width="1050" widthRelTo="ABSOLUTE" '
        'height="1125" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
        'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="56" right="56" top="0" bottom="0"/>'
        '<hp:shapeComment>수식입니다.</hp:shapeComment><hp:script>20</hp:script></hp:equation><hp:t/>')
ans = []; alt = [0]


def fe(m):
    e = m.group(0)
    p = re.search(r"<hp:p .*?</hp:p>", e, re.S); first = p.group(0)
    if "<hp:t> 정답 " not in first:
        new = first
    else:
        new = re.sub(r'<hp:run charPrIDRef="\d+">', '<hp:run charPrIDRef="17">', first, count=1)
        new = new.replace("<hp:t> 정답 ③</hp:t>", "<hp:t> [정답] </hp:t>" + EQ20).replace("<hp:t> 정답 </hp:t>", "<hp:t> [정답] </hp:t>")
        ans.append(int(re.search(r'<hp:autoNum num="(\d+)"', e).group(1)))
    e = e[:p.start()] + new + e[p.end():]

    def pic(k):
        q = k.group(0)
        if 'binaryItemIDRef="image2"' not in q:
            return q
        alt[0] += 1
        return re.sub(r"<hp:run charPrIDRef=\"\d+\">.*</hp:run>", '<hp:run charPrIDRef="17"><hp:t>[다른 풀이]</hp:t></hp:run>', q, flags=re.S)
    return re.sub(r"<hp:p (?:(?!<hp:p ).)*?</hp:p>", pic, e, flags=re.S)
s = re.sub(r"<hp:endNote .*?</hp:endNote>", fe, s, flags=re.S)

files["Contents/section0.xml"] = s.encode("utf-8")
tmp = PATH + ".tmp"
with zipfile.ZipFile(tmp, "w") as w:
    for i in infos:
        w.writestr(i.filename, files[i.filename], compress_type=i.compress_type)
os.replace(tmp, PATH)
print("바꿈", cnt, "generic", gen[0], "탭", tabs[0], "구하여라", n, "미주 첫 줄", ans, "다른 풀이", alt[0])
