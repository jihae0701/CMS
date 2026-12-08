# -*- coding: utf-8 -*-
"""개념 상자 번호 (1)(2)… → ⑴⑵… (2026-12-08).
python concept_num_circle.py <hwpx> ...   (제자리에서 고침)
- 사용자: '개념 상자 번호가 ⑴⑵⑶⑷이 맞아' (CLIMATH(m) 대수 1단원 완성본과 같은 꼴).
- 고치는 곳: 미주(해설) 밖, 글상자(hp:drawText = 개념 상자) 안의 글자(hp:t)에서 번호처럼 쓰인 '(n)' —
  글자 맨 앞이거나 빈칸·태그 바로 뒤에 오는 것만. '최대·최소(1)'처럼 글자에 붙은 것, 수식 안 f(1) 등은 그대로.
"""
import sys, re, zipfile

CIRC = "⑴⑵⑶⑷⑸⑹⑺⑻⑼"
for f in sys.argv[1:]:
    z = zipfile.ZipFile(f)
    names = z.namelist()
    files = {n: z.read(n) for n in names}
    infos = {n: z.getinfo(n) for n in names}
    z.close()
    total = 0
    for n in names:
        if not re.match(r"Contents/section\d+\.xml$", n):
            continue
        s = files[n].decode("utf-8")
        # 태그를 차례로 훑으며 미주 깊이·글상자 깊이를 셈(<hp:endNotePr> 등은 미주가 아님; 글상자는 겹칠 수 있음)
        out, pos, en, dt = [], 0, 0, 0
        for m in re.finditer(r"<hp:endNote[ >]|</hp:endNote>|<hp:drawText[ >]|</hp:drawText>|<hp:t>(.*?)</hp:t>", s, re.S):
            tag = m.group(0)
            if tag.startswith("<hp:endNote"): en += 1
            elif tag == "</hp:endNote>": en -= 1
            elif tag.startswith("<hp:drawText"): dt += 1
            elif tag == "</hp:drawText>": dt -= 1
            elif en == 0 and dt > 0:
                new, k = re.subn(r"(?<![^\s>])\(([1-9])\)", lambda x: CIRC[int(x.group(1)) - 1], tag)
                if k:
                    out.append(s[pos:m.start()]); out.append(new); pos = m.end(); total += k
        out.append(s[pos:])
        parts = out
        files[n] = "".join(parts).encode("utf-8")
    with zipfile.ZipFile(f, "w") as w:
        for n in names:
            zi = zipfile.ZipInfo(n, date_time=infos[n].date_time)
            zi.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
            w.writestr(zi, files[n])
    print(f, "바꾼 번호", total)
