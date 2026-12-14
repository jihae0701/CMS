"""미주 1·3 객관식(①~⑤) → 보기(ㄱ~ㅁ) '모두 고르시오' 형으로 변환.

보기 상자(표+라벨 사각형)는 같은 파일 미주 2 문제의 것을 복제한다.
사용: python3 -I 도구/mc2bogi.py in.hwpx out.hwpx
"""
import re
import sys
import zipfile

SRC, DST = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(SRC)
x = zin.read("Contents/section0.xml").decode()

ENS = lambda: list(re.finditer(r"<hp:endNote\b.*?</hp:endNote>", x, re.S))
CIRC = "①②③④⑤"
JAMO = "ㄱㄴㄷㄹㅁ"
nid = [max(int(v) for v in re.findall(r'\b(?:id|instid)="(\d+)"', x)) + 1000]


def newid():
    nid[0] += 1
    return str(nid[0])


def renum(s):
    # tbl/pic/rect 의 id·instid 새로 부여
    s = re.sub(r'(<hp:(?:tbl|pic|rect) id=")\d+', lambda m: m.group(1) + newid(), s)
    return re.sub(r'instid="\d+"', lambda m: 'instid="%s"' % newid(), s)


nolseg = lambda s: re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", s, flags=re.S)

# ── 미주 2 문제에서 라벨 사각형·보기 표 문단 템플릿 추출
m2 = ENS()[1]
qa = x.rfind("<hp:p ", 0, m2.start())
LABEL = re.compile(r'<hp:rect id="\d+".*?</hp:rect>', re.S).search(x, m2.end()).group(0)
assert "보</hp:t>" in LABEL
ta = x.rfind("<hp:p ", 0, x.find("<hp:tbl ", m2.end()))
TBLP = x[ta:x.find("</hp:p>", x.find("</hp:tbl>", ta)) + 7]
assert "ㄱ. " in TBLP and TBLP.count("<hp:tbl ") == 1

# 내부 상자의 항목 문단(첫 항목) 형식
inner = re.search(r'(<hp:drawText[^>]*><hp:subList[^>]*>)(.*?)(</hp:subList>)', TBLP[TBLP.find('borderFillIDRef="19"'):], re.S)
ITEM_OPEN = re.match(r'<hp:p [^>]*>', inner.group(2)).group(0)
ITEM_RUN = re.search(r'<hp:run charPrIDRef="\d+">', inner.group(2)).group(0)
BOX_H_OLD = int(re.search(r'<hp:curSz width="29187" height="(\d+)"/>', TBLP).group(1))
TBL_H_OLD = int(re.search(r'<hp:tbl .*?<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="(\d+)"', TBLP, re.S).group(1))

JOBS = {
    0: dict(q_old="<hp:t>다음 수열 중 수렴하는 것은?</hp:t>",
            q_new=("<hp:t>다음 </hp:t>", "<hp:t>에서 수렴하는 수열을 모두 고르시오.</hp:t>"),
            ans="ㄹ",
            fix=[("over {1} ` RIGHT }", "over {2} ` RIGHT }")]),
    2: dict(q_old="<hp:t>일 때, 다음 수열 중 발산하는 것은?</hp:t>",
            q_new=("<hp:t>일 때, </hp:t>", "<hp:t>에서 발산하는 수열을 모두 고르시오.</hp:t>"),
            ans="ㄷ", fix=[]),
}

for k in sorted(JOBS, reverse=True):          # 뒤에서부터 고쳐 위치 보존
    J = JOBS[k]
    m = ENS()[k]
    en = m.group(0)
    # (c) 미주: 정답·풀이 번호
    c = CIRC[JAMO.index(J["ans"])]
    en = en.replace("<hp:t> 정답 %s</hp:t></hp:run>" % c,
                    '<hp:t> 정답 </hp:t></hp:run><hp:run charPrIDRef="59"><hp:t>%s</hp:t></hp:run>' % J["ans"], 1)
    assert "정답 </hp:t></hp:run><hp:run" in en
    for a, b in zip(CIRC, JAMO):
        assert en.count("<hp:t>%s </hp:t>" % a) == 1
        en = en.replace("<hp:t>%s </hp:t>" % a, "<hp:t>%s. </hp:t>" % b)

    # (b) 선택지 문단(①…⑤) → 보기 표 문단
    p1 = x.find("<hp:p ", m.end())
    end5 = x.find("</hp:p>", x.find("⑤", m.end())) + 7
    choices = x[p1:end5]
    assert choices.count("<hp:p ") == 3 and "①" in choices and "<hp:tbl" not in choices
    eqs = {}
    for a in CIRC:
        i = choices.find("%s </hp:t>" % a)
        j = choices.find("<hp:equation", i)
        e = choices[j:choices.find("</hp:equation>", j) + 14]
        for o, n in J["fix"]:
            if o in e:
                e = e.replace(o, n)
        eqs[a] = e
    items = "".join("%s%s<hp:t>%s. </hp:t>%s<hp:t/></hp:run></hp:p>" % (ITEM_OPEN, ITEM_RUN, b, eqs[a])
                    for a, b in zip(CIRC, JAMO))
    hs = [int(re.search(r'<hp:sz width="\d+" widthRelTo="ABSOLUTE" height="(\d+)"', eqs[a]).group(1)) for a in CIRC]
    box_h = sum(max(h, 1125) for h in hs) + 600 * 4 + 567 + 300
    t = nolseg(TBLP)
    t = t[:t.find(inner.group(1))] + inner.group(1) + items + inner.group(3) + t[t.find(inner.group(3), t.find(inner.group(1))) + len(inner.group(3)):]
    t = t.replace('<hp:curSz width="29187" height="%d"/>' % BOX_H_OLD, '<hp:curSz width="29187" height="%d"/>' % box_h)
    t = re.sub(r'(<hp:rotationInfo angle="0" centerX="14594" centerY=")\d+', lambda mm: mm.group(1) + str(box_h // 2), t)
    t = re.sub(r'(<hc:scaMatrix e1="3.432267" e2="0" e3="0" e4="0" e5=")[\d.]+', lambda mm: mm.group(1) + "%.6f" % (box_h / 8504), t)
    t = t.replace('height="%d" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1"' % TBL_H_OLD,
                  'height="%d" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1"' % (TBL_H_OLD - BOX_H_OLD + box_h), 1)
    t = renum(t)

    # (a) 문제 문단: 라벨 사각형 삽입
    q = x[x.rfind("<hp:p ", 0, m.start()):p1]
    assert q.count(J["q_old"]) == 1
    q2 = q.replace(J["q_old"], J["q_new"][0] + renum(LABEL) + J["q_new"][1])
    q2 = q2.replace(m.group(0), en)
    q2 = re.sub(r"<hp:linesegarray>(?:(?!<hp:linesegarray>).)*?</hp:linesegarray>(</hp:p>)$", r"\1", q2, flags=re.S)
    x = x[:x.rfind("<hp:p ", 0, m.start())] + q2 + t + x[end5:]
    print("미주 %d → 보기 %s, 정답 %s, 상자 높이 %d" % (k + 1, JAMO, J["ans"], box_h))

zout = zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = x.encode() if it.filename == "Contents/section0.xml" else zin.read(it.filename)
    zout.writestr(it, data, compress_type=zipfile.ZIP_STORED if it.filename == "mimetype" else zipfile.ZIP_DEFLATED)
zout.close()
