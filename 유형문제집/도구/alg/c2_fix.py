# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 사용자 파일 손질 (2026-12-01 사용자 '미주 글씨 굵기 굵게 되어 있는 것 수정, 각도 표시만 고칠 거 있는지 확인').
내어 쓰기·문단은 건드리지 않음(공통수학1(c)과 같은 서식).
1) 본문 미주 표시가 1pt가 아닌 것 → 1pt. 미주와 문제 글이 한 run에 있으면 미주만 따로 run으로 떼어 1pt.
2) 미주(해설) 둘째 문단부터 굵게 된 run → 보통 굵기. '[다른 풀이]', '[참고]' 같은 [..] 표지와 그림만 있는 run은 그대로.
   (첫 문단 '번호 + 정답' 줄은 공통수학1(c)처럼 굵게 둠.)
3) 수식 속 각도: DEG, ^{CIRC} → °(U+00B0, '90 °' 꼴).
python c2_fix.py <hwpx> ...   (제자리)
"""
import re, sys, zipfile

DEG = re.compile(r'(<hp:script[^>]*>[^<]*?)\s*(?<![A-Za-z])DEG(?![A-Za-z])')
CIRC = re.compile(r'(<hp:script[^>]*>[^<]*?\d)\s*\^\s*\{\s*CIRC\s*\}', re.I)


class Header:
    def __init__(self, h):
        self.h, self.cache = h, {}

    def blk(self, cid):
        return re.search(r'<hh:charPr id="%s" .*?</hh:charPr>' % cid, self.h, re.S).group(0)

    def clone(self, cid, key, fn):
        if (cid, key) in self.cache:
            return self.cache[(cid, key)]
        c = re.search(r'<hh:charProperties itemCnt="(\d+)"', self.h)
        nid = int(c.group(1))
        b = fn(self.blk(cid).replace('id="%s"' % cid, 'id="%d"' % nid, 1))
        self.h = self.h[:c.start()] + '<hh:charProperties itemCnt="%d"' % (nid + 1) + self.h[c.end():]
        e = self.h.index("</hh:charProperties>")
        self.h = self.h[:e] + b + self.h[e:]
        self.cache[(cid, key)] = str(nid)
        return str(nid)


def run_end(s, i):
    """i = '<hp:run ' 시작 위치 → 짝이 맞는 '</hp:run>' 끝 위치"""
    d, j = 0, i
    while True:
        a, b = s.find("<hp:run ", j), s.find("</hp:run>", j)
        if a != -1 and a < b:
            t = s.index(">", a)
            if s[t - 1] != "/":                # <hp:run …/> (빈 run)은 짝이 없음
                d += 1
            j = t + 1
        else:
            d -= 1; j = b + 9
            if d == 0:
                return j


def fix(path):
    zi = zipfile.ZipFile(path); items = [(i, zi.read(i.filename)) for i in zi.infolist()]; zi.close()
    H = next(k for k, (i, _) in enumerate(items) if i.filename == "Contents/header.xml")
    hd = Header(items[H][1].decode("utf-8"))
    st = dict(mark=0, split=0, unbold=0, deg=0)
    for k, (info, d) in enumerate(items):
        if not re.match(r"Contents/section\d+\.xml", info.filename):
            continue
        s = d.decode("utf-8")
        # 1) 미주 표시 1pt
        out, pos = [], 0
        for m in re.finditer(r'<hp:run charPrIDRef="(\d+)">((?:(?!</hp:run>|<hp:run ).)*?)<hp:ctrl><hp:endNote ', s, re.S):
            if m.start() < pos:
                continue
            cid = m.group(1)
            if re.search(r'height="(\d+)"', hd.blk(cid)).group(1) == "100":
                continue
            e = run_end(s, m.start())
            cs = m.end(2)
            ce = s.index("</hp:endNote></hp:ctrl>", cs) + len("</hp:endNote></hp:ctrl>")
            tiny = hd.clone(cid, "1pt", lambda b: re.sub(r'height="\d+"', 'height="100"', b, count=1))
            pre, rest = m.group(2), s[ce:e - len("</hp:run>")]
            vis = lambda x: re.search(r"<hp:t>[^<\s]", x) or any(t in x for t in ("<hp:equation", "<hp:rect", "<hp:pic", "<hp:tbl", "<hp:container"))
            new = ""
            if vis(pre):
                new += '<hp:run charPrIDRef="%s">' % cid + pre + "</hp:run>"; st["split"] += 1
            new += '<hp:run charPrIDRef="%s">' % tiny + ("" if vis(pre) else pre) + s[cs:ce]
            if vis(rest):
                new += "</hp:run>" + '<hp:run charPrIDRef="%s">' % cid + rest + "</hp:run>"; st["split"] += 1
            else:
                new += rest + "</hp:run>"
            out.append(s[pos:m.start()]); out.append(new); pos = e; st["mark"] += 1
        s = "".join(out) + s[pos:]
        # 2) 미주 둘째 문단부터 굵은 글자 → 보통
        def en(mm):
            e = mm.group(0)
            ps = list(re.finditer(r"<hp:p [^>]*>", e))
            if len(ps) < 2:
                return e
            head, body = e[:ps[1].start()], e[ps[1].start():]
            def rr(r):
                cid = r.group(1)
                if "<hh:bold/>" not in hd.blk(cid):
                    return r.group(0)
                j = run_end(body, r.start())
                inner = body[r.end():j]
                txt = "".join(re.findall(r"<hp:t>([^<]*)</hp:t>", inner)).strip()
                if txt.startswith("[") or (not txt and "<hp:equation" not in inner):
                    return r.group(0)
                st["unbold"] += 1
                return '<hp:run charPrIDRef="%s">' % hd.clone(cid, "nobold", lambda b: b.replace("<hh:bold/>", ""))
            body = re.sub(r'<hp:run charPrIDRef="(\d+)">', rr, body)
            return head + body
        s = re.sub(r"<hp:endNote .*?</hp:endNote>", en, s, flags=re.S)
        # 3) 각도
        for rx in (DEG, CIRC):
            while True:
                s, n = rx.subn(lambda q: q.group(1) + " °", s)
                st["deg"] += n
                if not n:
                    break
        items[k] = (info, s.encode("utf-8"))
    items[H] = (items[H][0], hd.h.encode("utf-8"))
    with zipfile.ZipFile(path, "w") as zo:
        for info, d in items:
            zo.writestr(info, d)
    return st


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p.split("/")[-1], fix(p))
