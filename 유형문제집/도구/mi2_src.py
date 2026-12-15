# -*- coding: utf-8 -*-
"""라이트쎈·수학의 바이블(미적분) hwpx에서 문항을 꺼내 문항 목록(JSON)으로 만든다 (CLIMATH(c) 미적분Ⅱ 문제 채우기, 2026-12-15).

python3 -I 도구/mi2_src.py <교재.hwpx> <출력.json> [lite|bible]

문항 = {id, no(미주 번호), part(A 개념/B 유형/R 유형 Review | ex 예제·유제/basic 기본다지기/adv 실력다지기),
        sec(소단원 '02-1 급수' 또는 '유형 01 급수의 합'), tag(대표문제·B0·서술형…), stem([문단]), group(묶음 머리 문단),
        choices([5개 조각열] 또는 None), ans(조각열), sol([문단]), pics{bin: 파일}}
문단 = {"segs": [조각]}; 조각 = ["t", 글] | ["e", 수식] | ["tab"] | ["br"] | ["pic", bin, w, h] | ["tbl", [[[문단]...]...]] | ["box", [문단]]
"""
import sys, re, json, zipfile, io
from lxml import etree

NS = {"hp": "http://www.hancom.co.kr/hwpml/2011/paragraph"}
HP = "{%s}" % NS["hp"]


def L(tag):
    return HP + tag


def segs_of_p(p, en_out=None):
    """문단 → 조각열. 미주는 en_out에 (번호, 문단들)로 모은다"""
    out = []
    for run in p.findall(L("run")):
        for c in run:
            tag = etree.QName(c).localname
            if tag == "t":
                if c.text:
                    out.append(["t", c.text])
                for k in c:
                    kt = etree.QName(k).localname
                    if kt == "tab":
                        out.append(["tab"])
                    elif kt == "lineBreak":
                        out.append(["br"])
                    if k.tail:
                        out.append(["t", k.tail])
            elif tag == "equation":
                sc = c.find(L("script"))
                out.append(["e", sc.text or "" if sc is not None else ""])
            elif tag == "pic":
                img = c.find(".//{http://www.hancom.co.kr/hwpml/2011/core}img")
                sz = c.find(L("curSz"))
                pos = c.find(L("pos"))
                out.append(["pic", img.get("binaryItemIDRef"), int(sz.get("width")), int(sz.get("height")),
                            int(pos.get("treatAsChar")) if pos is not None else 1])
            elif tag == "tbl":
                rows = []
                for tr in c.findall(L("tr")):
                    row = []
                    for tc in tr.findall(L("tc")):
                        sl = tc.find(L("subList"))
                        row.append([{"segs": segs_of_p(q, en_out)} for q in sl.findall(L("p"))] if sl is not None else [])
                    rows.append(row)
                out.append(["tbl", rows])
            elif tag in ("rect", "container", "ellipse", "polygon"):
                paras = []
                for dt in c.iter(L("drawText")):
                    sl = dt.find(L("subList"))
                    if sl is not None:
                        paras += [{"segs": segs_of_p(q, en_out)} for q in sl.findall(L("p"))]
                for pc in c.iter(L("pic")):
                    img = pc.find(".//{http://www.hancom.co.kr/hwpml/2011/core}img")
                    sz = pc.find(L("curSz"))
                    paras.append({"segs": [["pic", img.get("binaryItemIDRef"), int(sz.get("width")), int(sz.get("height")), 1]]})
                out.append(["box", paras, tag])
            elif tag == "ctrl":
                en = c.find(L("endNote"))
                if en is not None and en_out is not None:
                    sl = en.find(L("subList"))
                    en_out.append((int(en.get("number")), [{"segs": segs_of_p(q)} for q in sl.findall(L("p"))]))
    return out


def flat(segs, deep=True):
    s = []
    for g in segs:
        if g[0] == "t":
            s.append(g[1])
        elif g[0] == "e":
            s.append("$" + g[1] + "$")
        elif g[0] == "tab":
            s.append(" ")
        elif g[0] == "pic":
            s.append("[그림]")
        elif g[0] == "tbl" and deep:
            for row in g[1]:
                for cell in row:
                    for q in cell:
                        s.append(" " + flat(q["segs"]))
        elif g[0] == "box" and deep:
            for q in g[1]:
                s.append(" " + flat(q["segs"]))
    return " ".join("".join(s).split())


CIRC = "①②③④⑤"
TAG_RE = re.compile(r"^(대표문제|서술형|B\s*\$?-\$?|B0|B\+|B\s*-|도전|평가원\s*기출|교육청\s*기출|수능\s*기출|기출|[ABC]\s*\$?[-+0]\$?)(\s+(서술형|도전))?$")


TITLES = {}


def parse(path, kind):
    z = zipfile.ZipFile(path)
    secs = sorted(n for n in z.namelist() if re.match(r"Contents/section\d+\.xml", n))
    tops, top_sec = [], []
    for si, n in enumerate(secs):
        root = etree.fromstring(z.read(n))
        ps = root.findall(L("p"))
        tops += ps; top_sec += [si] * len(ps)
    bins = {n.split("/")[1].split(".")[0]: n for n in z.namelist() if n.startswith("BinData/")}

    # 바이블: 기본다지기·실력다지기 띠 그림(가로로 긴 그림) 자리
    from PIL import Image
    banner = {}
    if kind == "bible":
        for k, p in enumerate(tops):
            for pc in p.iter(L("pic")):
                b = pc.find(".//{http://www.hancom.co.kr/hwpml/2011/core}img").get("binaryItemIDRef")
                try:
                    w, h = Image.open(io.BytesIO(z.read(bins[b]))).size
                except Exception:
                    continue
                if w > 1500 and h < 220:
                    banner[k] = "basic" if not banner else "adv"

    # 고쟁이: STEP 띠 그림(크기로 알아봄) — STEP 1 3836×338, STEP 2 2468×317, STEP 3 2609×314
    GJ_BAN = {(3836, 338): "S1", (2468, 317): "S2", (2609, 314): "S3"}
    gj_ban_bins = {}
    if kind == "gj":
        for b, path in bins.items():
            try:
                sz = Image.open(io.BytesIO(z.read(path))).size
            except Exception:
                continue
            if sz in GJ_BAN:
                gj_ban_bins[b] = GJ_BAN[sz]
    items, cur, part, sec, tag, group = [], None, {"lite": "A", "gj": "S1"}.get(kind, "ex"), "", "", None
    for k, p in enumerate(tops):
        if k in banner:
            part, sec, cur = banner[k], {"basic": "기본다지기", "adv": "실력다지기"}[banner[k]], None
            continue
        ens = []
        sg = segs_of_p(p, ens)
        if kind == "gj":
            bb = [g[1] for g in sg if g[0] == "pic" and g[1] in gj_ban_bins]
            if bb:
                part = gj_ban_bins[bb[0]]; cur = None
            sg = [g for g in sg if not (g[0] == "pic" and g[1] in gj_ban_bins)]
        ft = flat(sg)
        if kind == "sn":
            if not ens:
                m = re.match(r"^Level\s*([123])\b", ft)
                if m:
                    part = "L" + m.group(1); cur = None; continue
                m = re.match(r"^\W*예제\s*(\d)\s*/?\s*(.*)$", ft)
                if m and len(ft) < 80:
                    part = "ex"; cur = None; continue
            sec = "%02d강" % (top_sec[k] + 1)
        if not ens:
            if not ft:
                continue
            m = re.match(r"^(?:\[그림\]\s*)?유형\s*(\d\d)\s+(.*)$", ft)
            if kind == "gj" and m:
                title = re.sub(r"\s*유형\s*\d\d\s*$", "", m.group(2)) if re.search(r"유형\s*\d\d\s*$", m.group(2)) else ""
                sec = "유형 %s" % m.group(1); tag = ""; group = None; cur = None
                if title:
                    TITLES[sec] = title
                continue
            m = re.match(r"^(\d\d-\d)\s+(\S.*?)\s+(묶음 개체입니다\.|개념 NOTE)", ft)
            if kind == "lite" and re.match(r"^\d\d-\d\b", ft) and "개념 NOTE" in ft:
                part = "A"; tag = ""; group = None; cur = None
                m = re.match(r"^(\d\d-\d)\s+(.*?)\s+(?:묶음 개체입니다\.\s*)?개념 NOTE", ft)
                sec = (m.group(1) + " " + m.group(2)) if m else ft[:30]
                continue
            if kind == "lite" and "유형 Master" in ft[:20]:
                part = "B"; cur = None; continue
            if kind == "lite" and ft.startswith("유형 Review"):
                part = "R"; sec = "유형 Review"; cur = None; tag = ""; continue
            m = re.match(r"^(.*?)\s*유형\s+(\d\d)\b", ft)
            if kind == "lite" and m and len(m.group(1)) < 200 and sg and sg[0][0] in ("tbl", "box"):
                sec = "유형 %s %s" % (m.group(2), m.group(1).strip()); cur = None; tag = ""; group = None
                continue
            if TAG_RE.match(ft) or ft in ("대표문제",):
                tag = ft; cur = None; continue
            if re.match(r"^\[\s*\d{3,4}\s*[-~]\s*\d{3,4}\s*\]", ft):      # 묶음 머리(A단계)
                group = {"segs": sg}; cur = None; continue
            if kind == "bible" and re.match(r"^(예제|유제|정석|기본|실력)\b", ft) and len(ft) < 12:
                cur = None; continue
            if cur is not None:
                if ft[0] in CIRC and re.search("[①②③④⑤]", ft):
                    cur["choice_paras"].append({"segs": sg})
                else:
                    cur["stem"].append({"segs": sg})
            continue
        # 미주가 있는 문단 → 새 문항 (한 문단에 미주가 여러 개면 첫 미주만 문항, 나머지는 같은 문항의 덧붙은 미주)
        no, enp = ens[0]
        cur = {"id": "%s-%d" % (kind, no), "no": no, "part": part, "sec": sec, "tag": tag, "group": group,
               "stem": [{"segs": sg}], "choice_paras": [], "en": enp, "more_en": [e for e in ens[1:]]}
        items.append(cur)
        tag = ""
    # 선택지·정답·풀이 정리
    for it in items:
        it["choices"] = split_choices(it.pop("choice_paras"))
        en = it.pop("en")
        first = en[0]["segs"] if en else []
        if kind == "gj":                       # 고쟁이 미주 첫머리의 '정답' 그림 표지
            while first and (first[0][0] == "pic" or (first[0][0] == "t" and not first[0][1].strip())):
                first = first[1:]
        ans = []
        for g in first:
            if g[0] == "t":
                t = re.sub(r"^\s*(답|정답)\s*[.:)]?\s*", "", g[1]) if not ans else g[1]
                if t.strip():
                    ans.append(["t", t])
            else:
                ans.append(g)
        it["ans"] = ans
        it["sol"] = en[1:]
        it["ft"] = flat([g for q in it["stem"] for g in q["segs"] + [["br"]]])
        if it["group"]:
            it["ft"] = "〔" + flat(it["group"]["segs"]) + "〕 " + it["ft"]
    used = set()
    for it in items:
        for q in it["stem"] + it["sol"] + ([it["group"]] if it["group"] else []):
            for b in pics_in(q["segs"]):
                used.add(b)
        for c in it["choices"] or []:
            for b in pics_in(c):
                used.add(b)
    return items, {b: bins[b] for b in used if b in bins}


def pics_in(segs):
    for g in segs:
        if g[0] == "pic":
            yield g[1]
        elif g[0] == "tbl":
            for row in g[1]:
                for cell in row:
                    for q in cell:
                        yield from pics_in(q["segs"])
        elif g[0] == "box":
            for q in g[1]:
                yield from pics_in(q["segs"])


def split_choices(paras):
    if not paras:
        return None
    segs = []
    for q in paras:
        segs += q["segs"] + [["tab"]]
    out, curc = [], None
    for g in segs:
        if g[0] == "t" and re.search("[①②③④⑤]", g[1]):
            parts = re.split("([①②③④⑤])", g[1])
            for x in parts:
                if x and x in CIRC:
                    curc = []
                    out.append(curc)
                elif x and curc is not None and x.strip():
                    curc.append(["t", x.strip()])
        elif curc is not None and g[0] not in ("tab", "br"):
            curc.append(g)
    return out if len(out) == 5 else None


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    kind = sys.argv[3] if len(sys.argv) > 3 else "lite"
    items, pics = parse(src, kind)
    for it in items:
        if it["sec"] in TITLES:
            it["title"] = TITLES[it["sec"]]
    json.dump({"src": src, "kind": kind, "items": items, "pics": pics, "titles": TITLES}, open(dst, "w"), ensure_ascii=False, indent=0)
    from collections import Counter
    print(dst, len(items), "문항", dict(Counter(i["part"] for i in items)), "그림", len(pics))
