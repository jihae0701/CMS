# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 3단원 '지수함수' 사용자 편집수정안(2026-12-03)을 우리 규칙대로 고침.
python 도구/alg/fix_u3_edit.py <편집수정안.hwpx> <출력.hwpx>     (그 다음 text2eq.py, 그림 교체는 hwpx_swapimg.py)
사용자: '문제는 그대로 둬. 이제 우리 규칙에 맞게 편집 수정 + 그림 그려줘'. 문항 구성·답은 그대로 두고, 새로 들어온 문항의
- 한글 수식 문법 오류(지수 묶음 빠짐: 3^x+a → 3^{x+a}, a^bx-1 → a^{bx-1}, 9^-x → 9^{-x}, 5 over2 → {5} over {2},
  RMP → rm P, cdotscdots → cdots cdots, 2cdot2 → 2 cdot 2 …)와 해설의 빠진 항·잘못된 부등호(59번 ㉡ +8, 21번 (ⅱ) g(x)≥0),
- 문구('근이 합' → '근의 합', '만족하는' → '만족시키는', '구하여라' → '구하시오', '정답' → '[정답]', 다른풀이 그림 표지 → '[다른 풀이]'),
- 모양(문제 글 글자 모양 46 → 31(자간 0), 문단 스타일 0 → 2, 문제 그림 문단 → 8(가운데), 조건 상자 아래 문장 문단 44 → 39)
를 고친다. 바꾼 수식의 크기는 eqstyle.sizes()(빌더와 같은 KaTeX 측정)로 다시 잰다.
"""
import re, sys, zipfile, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import eqstyle

NEW = {7, 14, 15, 17, 18, 21, 23, 24, 26, 30, 33, 35, 55, 59, 60, 64}   # 사용자가 새로 넣거나 바꾼 문항(미주 번호)

# (문항, 'Q'|'A'|'QA', 옛 수식, 새 수식) — 수식 문자열은 XML 그대로(&lt; 등)
EQ = [
    (7, "QA", "y = 3^x+a +b", "y=3^{x+a} +b"),
    (7, "A", "y = 3^x+a +1", "y=3^{x+a} +1"),
    (7, "A", "3^0+a +1 = 10", "3^{0+a} +1=10"),
    (30, "QA", "2^ x + 2^ y+1", "2^x +2^{y+1}"),
    (30, "A", "2^ x + 2^ y+1 ", "2^x +2^{y+1}"),
    (30, "A", "2^ x + 2 ^y+1", "2^x +2^{y+1}"),
    (30, "A", "=2^x +2 times2^y =2^ x + 2^y + 2^y", "=2^x +2 times 2^y =2^x +2^y +2^y"),
    (30, "A", "GEQ 3 root {3} of {2^x 2^y 2^y} =3 root3 of 2^x+2y =3 root 3 of2^6 =12",
     "GEQ 3 root {3} of {2^x times 2^y times 2^y} =3 root {3} of {2^{x+2y}} =3 root {3} of {2^6} =12"),
    (33, "Q", "y=9^ x + 9^-x -6(3^x +3^ -x ) +5", "y=9^x +9^{-x} -6(3^x +3^{-x} )+5"),
    (33, "A", "3^ x +3^-x =t", "3^x +3^{-x} =t"),
    (33, "A", "3^-x &gt;0", "3^{-x} &gt;0"),
    (33, "A", "3^ x  + 3^ -x =t", "3^x +3^{-x} =t"),
    (33, "A", "3^ 2x +2+3^ -2x =t^2 ", "3^{2x} +2+3^{-2x} =t^2"),
    (33, "A", "9^ x + 9^ -x =t^ 2 -2", "9^x +9^{-x} =t^2 -2"),
    (33, "A", "=9^ x +9^ -x -6(3^ x +3^-x ) +5", "=9^x +9^{-x} -6(3^x +3^{-x} )+5"),
    (33, "A", "( t ge2)", "(t ge 2)"),
    (33, "A", "y=9^x +9^-x -6(3^x +3^-x ) +5", "y=9^x +9^{-x} -6(3^x +3^{-x} )+5"),
    (55, "QA", "y = 2^x+k", "y=2^{x+k}"),
    (55, "A", "y = 2^x+k ", "y=2^{x+k}"),
    (55, "A", "cdotscdots`", "cdots cdots`"),
    (55, "A", "2^2+k &lt; 78", "2^{2+k} &lt;78"),
    (55, "A", "2 &lt; 2^k &lt; 39 over 2 ", "2&lt;2^k &lt; {39} over {2}"),
    (55, "Q", "x_1 &lt;0 ,~0 &lt; x _ 2 &lt; 2 ", "x_1 &lt;0,~0&lt;x_2 &lt;2"),
    (59, "QA", "RMP,~Q", "rm P,~Q"),
    (59, "QA", "RMP", "rm P"),
    (59, "QA", "RMQ", "rm Q"),
    (59, "A", "-4cdot3  ^{2a} =k CDOT 3  ^{2a}", "-4 cdot 3^{2a} +8=k cdot 3^{2a}"),
    (60, "QA", "f(x) =a^bx-1", "f(x)=a^{bx-1}"),
    (60, "A", "f(x) = a^bx-1", "f(x)=a^{bx-1}"),
    (60, "A", "f(x)= a^bx-1", "f(x)=a^{bx-1}"),
    (60, "QA", "g(x)=a^1-bx", "g(x)=a^{1-bx}"),
    (60, "Q", "f(2) +g(2)= 5 over2", "f(2)+g(2)= {5} over {2}"),
    (60, "A", "f(2)+g(2) = 5 over2", "f(2)+g(2)= {5} over {2}"),
    (60, "A", "a^b-1 =a^1-b", "a^{b-1} =a^{1-b}"),
    (60, "A", "g(2)= a^-1", "g(2)=a^{-1}"),
    (60, "A", "a+ a^-1 = 5 over2", "a+a^{-1} = {5} over {2}"),
    (60, "A", "a= 1 over2", "a= {1} over {2}"),
    (60, "A", "f(2-x)=a^b(2-x)-1", "f(2-x)=a^{b(2-x)-1}"),
    (60, "A", "a^b(2-x)-1 = a^1-bx", "a^{b(2-x)-1} =a^{1-bx}"),
]

# 글자 고침 (문항, 'Q'|'A', 옛, 새, 개수)
TXT = [
    (14, "Q", "의 모든 근이 합을", "의 모든 근의 합을", 1),
    (18, "Q", "을 만족하는 ", "을 만족시키는 ", 1),
    (59, "Q", "의 값을 구하여라.", "의 값을 구하시오.", 1),
    (7, "A", "<hp:t> 정답 </hp:t>", "<hp:t> [정답] </hp:t>", 1),
    (30, "A", "<hp:t> 정답 </hp:t>", "<hp:t> [정답] </hp:t>", 1),
    (33, "A", "<hp:t> 정답 </hp:t>", "<hp:t> [정답] </hp:t>", 1),
]

SC = re.compile(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", re.S)


def split(xml):
    """미주 기준으로 [('pre', 글), ('A', 미주k), ('Q', 미주 k 뒤 글) …]"""
    parts = re.split(r"(<hp:endNote\b.*?</hp:endNote>)", xml, flags=re.S)
    out, k = [], 0
    for p in parts:
        if p.startswith("<hp:endNote"):
            k += 1
            out.append([k, "A", p])
        else:
            out.append([k, "Q", p])
    return out


def fix_scripts(seg, k, kind, log):
    rules = [(o, n) for (kk, where, o, n) in EQ if kk == k and kind in where]

    def f(m):
        sc = m.group(2)
        new = sc
        for o, n in rules:
            if sc == o:
                new = n
                break
        # 숫자에 붙은 cdot·times 띄우기(한글 수식이 '2cdot2'를 한 낱말로 읽지 않게)
        new = re.sub(r"(?<=\d)(cdot|times)(?=\d)", r" \1 ", new)
        new = re.sub(r"(?<=\d)(cdot|times)\b", r" \1", new)
        new = re.sub(r"\b(cdot|times)(?=\d)", r"\1 ", new)
        if new != sc:
            log.append((k, kind, sc, new))
        return m.group(1) + new + m.group(3)
    return SC.sub(f, seg)


def resize(xml, changed):
    """바뀐 수식(새 script)의 hp:sz·baseLine을 eqstyle.sizes 값으로"""
    news = sorted({html.unescape(n) for (_, _, _, n) in changed})
    S = eqstyle.sizes(news)

    def f(m):
        e = m.group(0)
        sc = html.unescape(SC.search(e).group(2))
        if sc not in S or e.find('data-fixed') >= 0:
            return e
        W, H, BL = S[sc]
        e = re.sub(r'(<hp:sz width=")\d+(" widthRelTo="ABSOLUTE" height=")\d+', lambda q: q.group(1) + str(W) + q.group(2) + str(H), e, count=1)
        e = re.sub(r'baseLine="\d+"', 'baseLine="%d"' % BL, e, count=1)
        return e
    return f, S


def main(src, dst):
    zi = zipfile.ZipFile(src)
    xml = zi.read("Contents/section0.xml").decode("utf8")
    segs = split(xml)
    log = []
    for s in segs:
        k, kind, body = s
        if k in NEW:
            if kind == "Q":
                cut = body.find("묶음 개체")     # 다음 유형·개념 상자부터는 손대지 않음
                cut = len(body) if cut < 0 else body.rfind("<hp:p ", 0, cut)
                body = fix_scripts(body[:cut], k, "Q", log) + body[cut:]
            else:
                body = fix_scripts(body, k, "A", log)
            for kk, where, o, n, cnt in TXT:
                if kk == k and where == kind:
                    assert body.count(o) == cnt, (k, o, body.count(o))
                    body = body.replace(o, n)
                    log.append((k, kind, o, n))
        s[2] = body
    # 수식 규칙이 하나도 빠짐없이 쓰였는지
    used = {(k, o) for (k, _, o, _) in log}
    for kk, where, o, n in EQ:
        assert (kk, o) in used, ("안 쓰인 규칙", kk, o)

    # 21번 해설 (ⅰ)(ⅱ): '…인 경우 x의 범위는⏎즉 …인 x의 범위이므로 …' → '…인 경우, 즉 …인 x의 값의 범위는 …', (ⅱ)의 g(x)≤0 → g(x)≥0
    s21 = [s for s in segs if s[0] == 21 and s[1] == "A"][0]
    b = s21[2]
    pat = re.compile(r'(<hp:t>인 경우 </hp:t>)(<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>x`</hp:script></hp:equation>)<hp:t>의 범위는<hp:lineBreak/>즉 </hp:t>', re.S)
    b, n1 = pat.subn(r'<hp:t>인 경우, 즉 </hp:t>', b)
    b, n2 = re.subn(r'(<hp:script>x`</hp:script></hp:equation>)<hp:t>의 범위이므로 </hp:t>', r'\1<hp:t>의 값의 범위는 </hp:t>', b)
    assert n1 == 2 and n2 == 2, (n1, n2)
    i = b.find("<hp:t>(ⅱ) </hp:t>")
    j = b.find("<hp:script>g(x) LEQ 0</hp:script>", i)
    assert i > 0 and j > 0
    b = b[:j] + "<hp:script>g(x) GEQ 0</hp:script>" + b[j + len("<hp:script>g(x) LEQ 0</hp:script>"):]
    b, n3 = re.subn(r'<hp:t>따라서 모든 자연수는 </hp:t>', '<hp:t>따라서 자연수 </hp:t><hp:equation id="1263569991" zOrder="0" numberingType="EQUATION" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" version="Equation Version 60" baseLine="85" textColor="#000000" baseUnit="1100" lineMode="CHAR" font="HancomEQN"><hp:sz width="711" widthRelTo="ABSOLUTE" height="1125" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="56" right="56" top="0" bottom="0"/><hp:shapeComment>수식입니다.</hp:shapeComment><hp:script>x</hp:script></hp:equation><hp:t>의 값은 </hp:t>', b)
    assert n3 == 1, n3
    log.append((21, "A", "(ⅰ)(ⅱ) 문장", "고침"))
    s21[2] = b

    # 60번 해설: '다른풀이' 그림 표지 → [다른 풀이] 글
    s60 = [s for s in segs if s[0] == 60 and s[1] == "A"][0]
    b = s60[2]
    b, n4 = re.subn(r'<hp:run charPrIDRef="25"><hp:pic\b(?:(?!</hp:pic>).)*?binaryItemIDRef="image25".*?</hp:pic><hp:t/></hp:run>',
                    '<hp:run charPrIDRef="25"><hp:t>[다른 풀이]</hp:t></hp:run>', b, flags=re.S)
    assert n4 == 1, n4
    s60[2] = b
    log.append((60, "A", "다른풀이 그림", "[다른 풀이]"))

    # 모양: 새 문항의 문제 문단(미주 밖, 맨 위 문단)
    for s in segs:
        k, kind, body = s
        if k not in NEW or kind != "Q":
            continue
        cut = body.find("묶음 개체")
        cut = len(body) if cut < 0 else body.rfind("<hp:p ", 0, cut)
        head, tail = body[:cut], body[cut:]

        def para(m):
            p = m.group(0)
            pp = re.search(r'paraPrIDRef="(\d+)"', p).group(1)
            if pp in ("23", "44", "52", "3", "38", "15"):
                p = p.replace('<hp:run charPrIDRef="46">', '<hp:run charPrIDRef="31">')
                p = re.sub(r'^(<hp:p [^>]*?)styleIDRef="0"', r'\1styleIDRef="2"', p)
                p = re.sub(r'^(<hp:p [^>]*?)paraPrIDRef="(3|38|52)"', r'\1paraPrIDRef="8"', p)
                p = re.sub(r'^(<hp:p [^>]*?)paraPrIDRef="44"', r'\1paraPrIDRef="39"', p)
                p = re.sub(r'^(<hp:p [^>]*?)paraPrIDRef="15"', r'\1paraPrIDRef="42"', p)
            return p
        # 미주가 든 문단은 미주 앞까지가 이전 조각에 있으므로, 문단 시작 태그는 앞 조각에 있다 → 조각 안의 문단 + 앞 조각 끝 문단 머리를 함께 고침
        head = re.sub(r'<hp:p [^>]*>(?:(?!<hp:p ).)*?</hp:p>', para, head, flags=re.S)
        head = head.replace('<hp:run charPrIDRef="46">', '<hp:run charPrIDRef="31">', 3) if k in (7, 30, 33, 55, 59, 60) else head
        s[2] = head + tail
    # 미주가 든 문단 머리(앞 조각의 마지막 '<hp:p …>'): 스타일 0 → 2, 글자 46 → 31
    for idx, s in enumerate(segs):
        if s[1] == "A" and s[0] in NEW:
            prev = segs[idx - 1]
            j = prev[2].rfind("<hp:p ")
            hp = prev[2][j:]
            hp2 = re.sub(r'^(<hp:p [^>]*?)styleIDRef="0"', r'\1styleIDRef="2"', hp)
            hp2 = hp2.replace('<hp:run charPrIDRef="46">', '<hp:run charPrIDRef="31">')
            prev[2] = prev[2][:j] + hp2

    out = "".join(s[2] for s in segs)
    # 새 문항 사이의 빈 줄(문단 44·글자 46·스타일 0) → 다른 문항의 빈 줄과 같게(문단 39·글자 31·스타일 2)
    out, n5 = re.subn(r'<hp:p id="(\d+)" paraPrIDRef="44" styleIDRef="0"( pageBreak="0" columnBreak="0" merged="0"><hp:run) charPrIDRef="46"/>(<hp:linesegarray>(?:(?!</hp:p>).)*?</hp:linesegarray>)?</hp:p>',
                      r'<hp:p id="\1" paraPrIDRef="39" styleIDRef="2"\2 charPrIDRef="31"/>\3</hp:p>', out, flags=re.S)
    # 미주 표시 글자: 50(1pt 흰색) → 다른 문항과 같은 72(1pt 흰색)
    out, n6 = re.subn(r'<hp:run charPrIDRef="50"><hp:ctrl><hp:endNote', '<hp:run charPrIDRef="72"><hp:ctrl><hp:endNote', out)
    log.append((0, "-", "빈 줄 %d, 미주 표시 %d" % (n5, n6), "모양 맞춤"))
    f, S = resize(out, log)
    changed_new = {html.unescape(n) for (_, _, _, n) in log if not n.startswith("<") and n not in ("고침", "[다른 풀이]")}
    out = re.sub(r"<hp:equation\b[^>]*>.*?</hp:equation>",
                 lambda m: f(m) if html.unescape(SC.search(m.group(0)).group(2)) in changed_new else m.group(0), out, flags=re.S)

    zo = zipfile.ZipFile(dst, "w")
    for it in zi.infolist():
        if it.filename == "BinData/image25.png":
            continue
        data = zi.read(it.filename)
        if it.filename == "Contents/section0.xml":
            data = out.encode("utf8")
        elif it.filename == "Contents/content.hpf":
            data = re.sub(rb'<opf:item id="image25"[^>]*/>', b"", data)
        zo.writestr(it, data, compress_type=it.compress_type)
    zo.close()
    for r in log:
        print("%02d %s | %s -> %s" % r)
    print(len(log), "곳")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
