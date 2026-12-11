# -*- coding: utf-8 -*-
"""미주 안 글자 글꼴을 다른 미주와 같게 (2026-12-11 사용자 '응 글꼴도 맞춰줘').
미주 안에서 가장 많이 쓰인 글자 모양(대수(m)은 굴림)의 글꼴과 다른 글꼴(나눔고딕 등)을 쓰는 run은,
그 글자 모양을 복사해 fontRef만 보통 글자 모양의 것으로 바꾼 새 모양을 씀(크기·자간 등 그대로, 본문은 손대지 않음).
python endnote_font.py <hwpx> ...   (제자리)
"""
import re, sys, zipfile, os, collections
EN = re.compile(r"<hp:endNote\b.*?</hp:endNote>", re.S)
RUN = re.compile(r'<hp:run charPrIDRef="(\d+)">')
FR = re.compile(r"<hh:fontRef [^/]*/>")


def fix(path):
    zi = zipfile.ZipFile(path); items = [(i, zi.read(i.filename)) for i in zi.infolist()]; zi.close()
    H = next(k for k, (i, _) in enumerate(items) if i.filename == "Contents/header.xml")
    h = items[H][1].decode("utf-8")
    faces = {}
    for lang, body in re.findall(r'<hh:fontface lang="(\w+)"[^>]*>(.*?)</hh:fontface>', h, re.S):
        faces[lang.lower()] = dict(re.findall(r'<hh:font id="(\d+)" face="([^"]+)"', body))

    def blk(cid):
        return re.search(r'<hh:charPr id="%s" .*?</hh:charPr>' % cid, h, re.S).group(0)

    def face(cid):
        fr = dict(re.findall(r'(\w+)="(\d+)"', FR.search(blk(cid)).group(0)))
        return tuple(faces[l][fr[l]] for l in ("hangul", "latin"))
    sec = [k for k, (i, _) in enumerate(items) if re.match(r"Contents/section\d+\.xml", i.filename)]
    use = collections.Counter(r for k in sec for en in EN.findall(items[k][1].decode("utf-8")) for r in RUN.findall(en))
    norm = use.most_common(1)[0][0]
    nf, nref = face(norm), FR.search(blk(norm)).group(0)
    new, n = {}, [0]
    for k in sec:
        s = items[k][1].decode("utf-8")

        def run(m):
            nonlocal h
            cid = m.group(1)
            if face(cid) == nf:
                return m.group(0)
            if cid not in new:
                b = FR.sub(nref, blk(cid).replace('id="%s"' % cid, "id=\"__\"", 1), count=1)
                c = re.search(r'<hh:charProperties itemCnt="(\d+)"', h)
                nid = int(c.group(1))
                b = b.replace('id="__"', 'id="%d"' % nid, 1)
                h = h[:c.start()] + '<hh:charProperties itemCnt="%d"' % (nid + 1) + h[c.end():]
                e = h.index("</hh:charProperties>")
                h = h[:e] + b + h[e:]
                new[cid] = str(nid)
            n[0] += 1
            return '<hp:run charPrIDRef="%s">' % new[cid]
        s = EN.sub(lambda m: RUN.sub(run, m.group(0)), s)
        items[k] = (items[k][0], s.encode("utf-8"))
    items[H] = (items[H][0], h.encode("utf-8"))
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w") as zo:
        for info, d in items:
            zo.writestr(info, d)
    os.replace(tmp, path)
    return n[0], new, nf


if __name__ == "__main__":
    for f in sys.argv[1:]:
        k, new, nf = fix(f)
        print(os.path.basename(f), "보통 글꼴", nf, "바꾼 run", k, new)
