# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 9단원 사용자 완성본(2026-12-13 받음, 65문항) 점검 뒤 고치기.
- 5번 문제: 첫 조건 sum _{k=1} ^{8} a_{3k-1} → ^{3}(해설은 a_2+a_5+a_8로 풀고, 8로는 답이 안 나옴).
- 6번 해설: 둘째 줄 끝 '+ CDOTS '를 지움(셋째 줄 (3²+…)과 순서가 꼬임), 'sum _{k=3} ^{10} k ^{3}' → k ^{2}.
- 13번 해설: 'left{a_n right'(닫는 괄호 없음) → 'LEFT { a_n RIGHT }'.
- 15번 해설: 'cdots+2^n-1' → 2^{n-1}, 끝에 '따라서 m=21, n=22이므로 mn=462' 줄을 더함.
- 17번 문제: '"{"a _{n} "}"' → 'LEFT { a _{n} RIGHT }', 예시 'a_2=101'(두 자리가 아님) → 'a_3=101'.
- 모든 수식: fix_m_review.generic(+ CDOTS +, left{, 굵게 등), 수식 속 탭 지움(6번 문제).
- 미주 첫 줄 ' 정답 ③' 꼴 10개 → ' [정답] '(글자 모양 32번). 단답형 9개는 답을 수식으로
  (5:112, 6:3025, 9:270, 13:n(n+1)(n+2)/6, 15:462, 16:56, 25:13/42, 50:250, 55:6), 5지선다 17번은 ' [정답] ⑤'.
python fix_m9_review.py   (제자리)
"""
import os, re, sys, zipfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_m_review import generic
from fix_trig_tick import SC, esc

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "CLIMATH_m", "대수", "9. 수열의 합.hwpx")

# (찾을 수식 전체 또는 일부, 바꿀 것, 폭 변화)
SUBS = [
    ("sum _{k=1} ^{8} a _{3k-1} =16", "sum _{k=1} ^{3} a _{3k-1} =16", 0),
    ("RIGHT ) + LEFT ( 2 ^{2} +3 ^{2} +4 ^{2} + CDOTS +10 ^{2} RIGHT ) + CDOTS ", "RIGHT ) + LEFT ( 2 ^{2} +3 ^{2} +4 ^{2} + CDOTS +10 ^{2} RIGHT )", -1900),
    ("sum _{k=3} ^{10} k ^{3} + CDOTS", "sum _{k=3} ^{10} k ^{2} + CDOTS", 0),
    ("cdots+2^n-1 =", "cdots+2^{n-1} =", 0),
    ('"{"a _{n} "}"', "LEFT { a _{n} RIGHT }", 0),
]
EXACT = [("left{a_n right", "LEFT { a_n RIGHT }", 400), ("a _{2} =101", "a _{3} =101", 0)]

z = zipfile.ZipFile(PATH); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
s = files["Contents/section0.xml"].decode("utf-8")
cnt = {}; gen = [0]; tabs = [0]


def f(m):
    sc = html.unescape(m.group(2)); new = sc; dw = 0
    for a, b, w in SUBS:
        if a in new:
            new = new.replace(a, b); cnt[a] = cnt.get(a, 0) + 1; dw += w
    for a, b, w in EXACT:
        if new == a:
            new = b; cnt[a] = cnt.get(a, 0) + 1; dw += w
    if "\t" in new:
        tabs[0] += new.count("\t"); new = new.replace("\t", " ")
    g = generic(new)
    if g != new:
        gen[0] += 1
    new = g
    if new == sc:
        return m.group(0)
    if dw:
        WADJ[esc(new)] = dw
    return m.group(1) + esc(new) + m.group(3)
WADJ = {}
s = SC.sub(f, s)


def fw(m):
    e = m.group(0); sc = re.search(r"<hp:script[^>]*>([^<]*)</hp:script>", e).group(1)
    if sc not in WADJ:
        return e
    return re.sub(r'(<hp:sz width=")(\d+)', lambda k: k.group(1) + str(int(k.group(2)) + WADJ[sc]), e, count=1)
s = re.sub(r"<hp:equation .*?</hp:equation>", fw, s, flags=re.S)

NEXT = [2100000600]


def eq(script, w, h=1125, base=85):
    NEXT[0] += 1
    return ('<hp:equation id="%d" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" '
            'version="Equation Version 60" baseLine="%d" textColor="#000000" baseUnit="1100" lineMode="CHAR" font="HancomEQN"><hp:sz width="%d" widthRelTo="ABSOLUTE" '
            'height="%d" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
            'horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="56" right="56" top="0" bottom="0"/>'
            '<hp:shapeComment>수식입니다.</hp:shapeComment><hp:script>%s</hp:script></hp:equation>') % (NEXT[0], base, w, h, esc(script))

FRAC = dict(h=2580, base=68)
ANS = {5: eq("112", 1575), 6: eq("3025", 2100), 9: eq("270", 1575), 13: eq("{n(n+1)(n+2)} over {6}", 5800, **FRAC), 15: eq("462", 1575),
       16: eq("56", 1050), 25: eq("{13} over {42}", 1600, **FRAC), 50: eq("250", 1575), 55: eq("6", 525)}
TAIL15 = ('<hp:p id="2147483648" paraPrIDRef="2" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="32"><hp:t>따라서 </hp:t>'
          + eq("m=21", 3162) + '<hp:t>, </hp:t>' + eq("n=22", 2937) + '<hp:t>이므로 </hp:t>' + eq("mn=462", 4287) + '<hp:t/></hp:run></hp:p>')
ans_fix = []


def fe(m):
    e = m.group(0)
    no = int(re.search(r'<hp:autoNum num="(\d+)"', e).group(1))
    p = re.search(r"<hp:p .*?</hp:p>", e, re.S)
    first = p.group(0)
    t = re.search(r"<hp:t> 정답 ([①②③④⑤])</hp:t>", first)
    if not t:
        return e
    new = re.sub(r'<hp:run charPrIDRef="\d+">', '<hp:run charPrIDRef="32">', first, count=1)
    rep = "<hp:t> [정답] </hp:t>" + ANS[no] + "<hp:t/>" if no in ANS else "<hp:t> [정답] %s</hp:t>" % t.group(1)
    new = new.replace(t.group(0), rep, 1)
    ans_fix.append(no)
    e = e[:p.start()] + new + e[p.end():]
    if no == 15:
        k = e.rindex("</hp:p>") + len("</hp:p>")
        e = e[:k] + TAIL15 + e[k:]
    return e
s = re.sub(r"<hp:endNote .*?</hp:endNote>", fe, s, flags=re.S)

files["Contents/section0.xml"] = s.encode("utf-8")
tmp = PATH + ".tmp"
with zipfile.ZipFile(tmp, "w") as w:
    for i in infos:
        w.writestr(i.filename, files[i.filename], compress_type=i.compress_type)
os.replace(tmp, PATH)
print("바꿈", cnt, "약속(generic) 수식", gen[0], "탭", tabs[0], "미주 첫 줄", ans_fix)
