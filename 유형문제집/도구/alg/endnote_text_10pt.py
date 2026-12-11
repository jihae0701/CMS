# -*- coding: utf-8 -*-
"""미주 안 글자 중 10pt가 아닌 11pt 글자를 10pt로 (2026-12-11 사용자 '응 10pt로 맞춰줘').
대수(m) 완성본 몇 미주는 첫 줄('정답' 줄)·해설 글이 11pt 글자 모양을 써서 다른 미주(10pt)보다 큼.
글자 모양을 복사해 높이만 1000으로 바꾼 새 모양을 만들어 미주 안 run에만 씀(글꼴·자간 등은 그대로, 본문은 손대지 않음).
python endnote_text_10pt.py <hwpx> ...   (제자리)
"""
import re, sys, zipfile, os
EN = re.compile(r"<hp:endNote\b.*?</hp:endNote>", re.S)
RUN = re.compile(r'<hp:run charPrIDRef="(\d+)">')


def fix(path):
    zi = zipfile.ZipFile(path); items = [(i, zi.read(i.filename)) for i in zi.infolist()]; zi.close()
    H = next(k for k, (i, _) in enumerate(items) if i.filename == "Contents/header.xml")
    h = items[H][1].decode("utf-8")
    new, n = {}, [0]
    for k, (info, d) in enumerate(items):
        if not re.match(r"Contents/section\d+\.xml", info.filename):
            continue
        s = d.decode("utf-8")

        def run(m):
            nonlocal h
            cid = m.group(1)
            if re.search(r'<hh:charPr id="%s" height="(\d+)"' % cid, h).group(1) != "1100":
                return m.group(0)
            if cid not in new:
                blk = re.search(r'<hh:charPr id="%s" .*?</hh:charPr>' % cid, h, re.S).group(0)
                c = re.search(r'<hh:charProperties itemCnt="(\d+)"', h)
                nid = int(c.group(1))
                blk = re.sub(r'height="\d+"', 'height="1000"', blk.replace('id="%s"' % cid, 'id="%d"' % nid, 1), count=1)
                h = h[:c.start()] + '<hh:charProperties itemCnt="%d"' % (nid + 1) + h[c.end():]
                e = h.index("</hh:charProperties>")
                h = h[:e] + blk + h[e:]
                new[cid] = str(nid)
            n[0] += 1
            return '<hp:run charPrIDRef="%s">' % new[cid]
        s = EN.sub(lambda m: RUN.sub(run, m.group(0)), s)
        items[k] = (info, s.encode("utf-8"))
    items[H] = (items[H][0], h.encode("utf-8"))
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w") as zo:
        for info, d in items:
            zo.writestr(info, d)
    os.replace(tmp, path)
    return n[0], new


if __name__ == "__main__":
    for f in sys.argv[1:]:
        k, new = fix(f)
        print(os.path.basename(f), "10pt로 바꾼 미주 글자 run", k, new)
