# -*- coding: utf-8 -*-
"""객관식 → 단답형 (2026-12-14 미적분Ⅱ 1단원, 사용자 '어색하지 않으면 단답형으로 바꿔').
python 도구/mc2sa.py 입력.hwpx 출력.hwpx 미주번호,미주번호,…
- 문항: 보기 ①~⑤ 문단을 빈 문단으로(자리 유지), 물음 끝 '…은?'·'…는?' → '…을 구하시오.'·'…를 구하시오.'
- 미주 첫 줄 ' 정답 ④' → ' 정답 ' + 정답 보기의 수식(보기에 있던 수식 개체를 그대로 옮김)."""
import sys, re, zipfile
src, dst, ks = sys.argv[1], sys.argv[2], [int(a) for a in sys.argv[3].split(",")]
CIRC = "①②③④⑤"
z = zipfile.ZipFile(src)
x = z.read("Contents/section0.xml").decode("utf-8")
ms = list(re.finditer(r"<hp:endNote\b.*?</hp:endNote>", x, re.S))
T = lambda p: re.sub(r"<[^>]+>", "", re.sub(r"<hp:equation\b.*?</hp:equation>", "$", p, flags=re.S))
edits = []                                               # (start, end, new)
for k in ks:
    m = ms[k - 1]
    en = m.group(0)
    ans = re.search(r"<hp:t> 정답 ([①②③④⑤])</hp:t>", en)
    assert ans, k
    idx = CIRC.index(ans.group(1))
    # 문항 문단 끝 → 보기 문단들
    pe = x.find("</hp:p>", m.end()) + 7
    pos, chs, q_end = pe, [], None
    for pm in re.finditer(r"<hp:p [^>]*>.*?</hp:p>", x[pe:pe + 60000], re.S):
        t = T(pm.group(0)).strip()
        a, b = pe + pm.start(), pe + pm.end()
        if t.startswith("①") or (chs and re.match("[②③④⑤]", t)):
            chs.append((a, b))
            if "⑤" in t: break
        elif chs:
            break
    assert chs, k
    # 정답 보기 수식 꺼내기
    eqs = []
    for a, b in chs:
        p = x[a:b]
        for part in re.split(r"(?=[①②③④⑤])", re.sub(r"<hp:equation\b.*?</hp:equation>", lambda e: "\x00%d\x00" % (eqs.append(e.group(0)) or len(eqs) - 1), p, flags=re.S)):
            pass
    allp = "".join(x[a:b] for a, b in chs)
    toks = re.findall(r"[①②③④⑤]|<hp:equation\b.*?</hp:equation>", allp, re.S)
    eq, cur = None, None
    for t in toks:
        if t in CIRC: cur = t
        elif cur == ans.group(1) and eq is None: eq = t
    assert eq, k
    # 보기 문단 → 빈 문단(문단 모양 그대로)
    for a, b in chs:
        p = x[a:b]
        head = re.match(r"<hp:p [^>]*>", p).group(0)
        cp = re.search(r'<hp:run charPrIDRef="(\d+)"', p).group(1)
        edits.append((a, b, head + '<hp:run charPrIDRef="%s"/></hp:p>' % cp))
    # 물음 끝: 미주 뒤 ~ 첫 보기 문단 앞
    qa, qb = m.end(), chs[0][0]
    q = x[qa:qb]
    q2 = re.sub(r"(값|곱|합)은\?", r"\1을 구하시오.", q, count=1)
    assert q2 != q, (k, T(q)[-60:])
    edits.append((qa, qb, q2))
    # 미주 정답 줄
    en2 = en.replace(ans.group(0), "<hp:t> 정답 </hp:t>" + eq + "<hp:t/>", 1)
    edits.append((m.start(), m.end(), en2))
    print(k, "정답", ans.group(1), "→", re.search(r"<hp:script>(.*?)</hp:script>", eq).group(1), "| 물음 끝:", T(q2).strip()[-40:])
for a, b, new in sorted(edits, reverse=True):
    x = x[:a] + new + x[b:]
zo = zipfile.ZipFile(dst, "w")
for it in z.infolist():
    zo.writestr(it, x.encode("utf-8") if it.filename == "Contents/section0.xml" else z.read(it.filename), compress_type=it.compress_type)
zo.close()
