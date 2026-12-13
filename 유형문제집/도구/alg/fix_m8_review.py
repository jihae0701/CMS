# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 8단원 사용자 완성본(2026-12-13 받음, 69문항) 점검 뒤 고치기.
- 새로 들어온 문항(14·15·18·54번)의 첨자 괄호: 2^n-1 → 2^{n-1}, ar^n-1 → ar^{n-1}, S_2n·S_4n·r^2n·r^4n → {…}, 5^n+1 → 5^{n+1}, S_n-1 → S_{n-1},
  14번 'cdotleft{' → 'cdot LEFT {'(붙어 있어 괄호 짝이 깨짐).
- 모든 수식: fix_m_review.generic(left{ → LEFT { 등), 수식 속 탭 지움(46번).
- 미주 첫 줄: ' 정답 ' → ' [정답] '(14·15·17·18·46·54번, 글자 모양도 다른 미주와 같은 30번), 54번 답 '①' → 수식 -15(단답형).
python fix_m8_review.py   (제자리)
"""
import os, re, sys, zipfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_m_review import generic
from fix_trig_tick import SC, esc

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "CLIMATH_m", "대수", "8. 등차수열과 등비수열.hwpx")
SUBS = [(r"2\^n-1", "2^{n-1}"), (r"ar\^n-1", "ar^{n-1}"), (r"S_2n", "S_{2n}"), (r"S_4n", "S_{4n}"), (r"r\^2n", "r^{2n}"), (r"r\^4n", "r^{4n}"),
        (r"5\^n\+1", "5^{n+1}"), (r"S_n-1", "S_{n-1}"), (r"cdotleft\s*\{", "cdot LEFT {")]

z = zipfile.ZipFile(PATH); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
s = files["Contents/section0.xml"].decode("utf-8")
cnt = {a: 0 for a, b in SUBS}; gen = [0]; tabs = [0]


def f(m):
    sc = html.unescape(m.group(2)); new = sc
    for a, b in SUBS:
        new, k = re.subn(a, b, new); cnt[a] += k
    if "\t" in new:
        tabs[0] += new.count("\t"); new = new.replace("\t", " ")
    g = generic(new)
    if g != new:
        gen[0] += 1
    new = g
    return m.group(0) if new == sc else m.group(1) + esc(new) + m.group(3)
s = SC.sub(f, s)

ans_fix = [0]
EQ54 = ('<hp:equation id="1269699054" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" '
        'version="Equation Version 60" baseLine="85" textColor="#000000" baseUnit="1100" lineMode="CHAR" font="HancomEQN"><hp:sz width="2029" widthRelTo="ABSOLUTE" '
        'height="1125" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
        'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="56" right="56" top="0" bottom="0"/>'
        '<hp:shapeComment>수식입니다.</hp:shapeComment><hp:script>-15</hp:script></hp:equation><hp:t/>')


def fe(m):
    e = m.group(0)
    p = re.search(r"<hp:p .*?</hp:p>", e, re.S)
    first = p.group(0)
    if "<hp:t> 정답 " not in first:
        return e
    new = first.replace('<hp:run charPrIDRef="61">', '<hp:run charPrIDRef="30">', 1)
    if "<hp:t> 정답 ①</hp:t>" in new:
        new = new.replace("<hp:t> 정답 ①</hp:t>", "<hp:t> [정답] </hp:t>" + EQ54)
    else:
        new = new.replace("<hp:t> 정답 </hp:t>", "<hp:t> [정답] </hp:t>", 1)
    ans_fix[0] += 1
    return e[:p.start()] + new + e[p.end():]
s = re.sub(r"<hp:endNote .*?</hp:endNote>", fe, s, flags=re.S)

files["Contents/section0.xml"] = s.encode("utf-8")
tmp = PATH + ".tmp"
with zipfile.ZipFile(tmp, "w") as w:
    for i in infos:
        w.writestr(i, files[i.filename])
os.replace(tmp, PATH)
print("첨자 괄호", {k: v for k, v in cnt.items() if v}, "약속(generic) 수식", gen[0], "탭", tabs[0], "미주 첫 줄", ans_fix[0])
