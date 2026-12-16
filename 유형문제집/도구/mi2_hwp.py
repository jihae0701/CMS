# -*- coding: utf-8 -*-
"""옛 한글(hwp 5.x) EBS 문항 파일 → 문항 목록(JSON, mi2_src.py와 같은 꼴) (CLIMATH(m) 미적분Ⅱ, 2026-12-15).

python3 -I 도구/mi2_hwp.py <교재.hwp> <출력.json> <그림zip>
EBS 'HWP문항파일' 꼴: 문항마다 '#강 / #쪽 / #번 / #문항코드' 줄 → [문제] … [정답/모범답안] … [해설] …
조각: ["t", 글] | ["e", 수식] | ["tab"] | ["br"] | ["pic", bin, w, h, 1] | ["tbl", [[[문단]…]…]]
그림은 <그림zip>(BinData/BINxxxx.ext)로 꺼내 두고 목록의 src로 씀(mi2_fill.py가 zip에서 읽음).
"""
import sys, re, json, zlib, struct, zipfile
import olefile

T_PARA, T_TEXT, T_CTRL, T_LIST, T_TBL, T_PIC, T_EQ = 66, 67, 71, 72, 77, 85, 88
EXT = {1, 2, 3, 11, 12, 14, 15, 16, 17, 18, 21, 22, 23}
INL = {4, 5, 6, 7, 8, 9, 19, 20}


BINMAP = {}   # DocInfo 그림 목록 차례 → 저장 번호 (기출의 미래 hwp는 첫 칸이 맨 끝 그림이라 하나씩 밀려 있었음, 2026-12-16)


def read_binmap(f):
    d = zlib.decompress(f.openstream("DocInfo").read(), -15)
    i, k = 0, 0
    while i < len(d):
        h = struct.unpack("<I", d[i:i + 4])[0]; i += 4
        tag, size = h & 0x3ff, h >> 20
        if size == 0xfff:
            size = struct.unpack("<I", d[i:i + 4])[0]; i += 4
        b = d[i:i + size]; i += size
        if tag == 18:   # HWPTAG_BIN_DATA
            k += 1
            if struct.unpack("<H", b[:2])[0] & 0xf in (1, 2):
                BINMAP[k] = struct.unpack("<H", b[2:4])[0]


def build(path):
    f = olefile.OleFileIO(path)
    read_binmap(f)
    d = zlib.decompress(f.openstream("BodyText/Section0").read(), -15)
    i, root, stack = 0, {"tag": -1, "lv": -1, "kids": []}, []
    stack = [root]
    while i < len(d):
        h = struct.unpack("<I", d[i:i + 4])[0]; i += 4
        tag, lv, size = h & 0x3ff, (h >> 10) & 0x3ff, h >> 20
        if size == 0xfff:
            size = struct.unpack("<I", d[i:i + 4])[0]; i += 4
        node = {"tag": tag, "lv": lv, "b": d[i:i + size], "kids": []}; i += size
        while stack[-1]["lv"] >= lv:
            stack.pop()
        stack[-1]["kids"].append(node); stack.append(node)
    return f, root


def find(node, tag):
    for k in node["kids"]:
        if k["tag"] == tag:
            return k
        r = find(k, tag)
        if r:
            return r
    return None


def para_segs(p):
    """문단 노드(66) → 조각열. 자식: 67 글, 71 조판 부호들(차례대로)"""
    text = next((k for k in p["kids"] if k["tag"] == T_TEXT), None)
    ctrls = [k for k in p["kids"] if k["tag"] == T_CTRL]
    out, ci = [], 0
    if text is None:
        return out
    b = text["b"]; n = len(b) // 2
    w = struct.unpack("<%dH" % n, b[:2 * n])
    j = 0; buf = []

    def flush():
        if buf:
            out.append(["t", struct.pack("<%dH" % len(buf), *buf).decode("utf-16le", "replace")]); buf.clear()
    while j < n:
        c = w[j]
        if c < 32:
            if c in EXT or c in INL:
                if c == 9:
                    flush(); out.append(["tab"])
                elif c in EXT:
                    cid = b[2 * j + 2:2 * j + 6][::-1].decode("latin1")
                    ct = ctrls[ci] if ci < len(ctrls) else None; ci += 1
                    flush()
                    if ct is not None:
                        out.extend(ctrl_segs(ct, cid))
                j += 8; continue
            if c == 10:
                flush(); out.append(["br"])
            j += 1; continue
        buf.append(c); j += 1
    flush()
    return out


def ctrl_segs(ct, cid):
    cid = ct["b"][:4][::-1].decode("latin1")
    if cid == "eqed":
        e = find(ct, T_EQ)
        if e:
            L = struct.unpack("<H", e["b"][4:6])[0]
            return [["e", e["b"][6:6 + 2 * L].decode("utf-16le", "replace")]]
        return []
    if cid == "gso ":
        pc = find(ct, T_PIC)
        if pc:
            bid = struct.unpack("<H", pc["b"][71:73])[0]
            bid = BINMAP.get(bid, bid)   # 그림 칸의 번호는 DocInfo 그림 목록의 차례(1부터) → 저장 이름 BINxxxx의 번호
            wd, ht = struct.unpack("<II", ct["b"][16:24])
            return [["pic", "BIN%04X" % bid, wd, ht, 1]]
        return []
    if cid == "tbl ":
        cells = {}
        kids = ct["kids"]
        cur = None
        for k in kids:
            if k["tag"] == T_LIST:
                b = k["b"]
                col, row = struct.unpack("<HH", b[8:12])
                cur = cells.setdefault((row, col), [])
            elif k["tag"] == T_PARA and cur is not None:
                cur.append({"segs": para_segs(k)})
        if not cells:
            return []
        R = max(r for r, c in cells) + 1
        rows = [[cells[(r, c)] for c in sorted(c for rr, c in cells if rr == r)] for r in range(R)]
        return [["tbl", rows]]
    return []


def flat(segs):
    s = []
    for g in segs:
        s.append(g[1] if g[0] == "t" else "$%s$" % g[1] if g[0] == "e" else " " if g[0] in ("tab", "br") else
                 "[그림]" if g[0] == "pic" else "[표]" if g[0] == "tbl" else "")
    return "".join(s).strip()


def main(src, dst, piczip):
    f, root = build(src)
    paras = [{"segs": para_segs(p)} for p in root["kids"] if p["tag"] == T_PARA]
    for q in paras:
        q["ft"] = flat(q["segs"])
    items, cur, mode, i = [], None, None, 0
    while i < len(paras):
        ft = paras[i]["ft"]
        tb = [g for g in paras[i]["segs"] if g[0] == "tbl"]
        cellt = [flat(q["segs"]) for g in tb for row in g[1] for cell in row for q in cell]
        if "#강" in cellt and "#번" in cellt:
            v = lambda key: cellt[cellt.index(key) + 1]
            cur = {"gang": v("#강"), "page": v("#쪽"), "no": int(v("#문항코드").split("-")[-1]), "bun": int(v("#번")),
                   "code": v("#문항코드"), "stem": [], "choice_paras": [], "ans": [], "sol": []}
            items.append(cur); mode = None; i += 1; continue
        if cur is not None:
            if ft.startswith("[문제]"):
                mode = "stem"
            elif ft.startswith("[정답/모범답안]"):
                mode = "ans"
            elif ft.startswith("[해설]"):
                mode = "sol"
            elif mode == "stem":
                if ft and ft[0] in "①②③④⑤":
                    cur["choice_paras"].append(paras[i])
                elif ft or any(g[0] in ("pic", "tbl", "e") for g in paras[i]["segs"]):
                    cur["stem"].append({"segs": paras[i]["segs"]})
            elif mode == "ans" and ft:
                cur["ans"] += paras[i]["segs"]
            elif mode == "sol":
                if ft or any(g[0] in ("pic", "tbl", "e") for g in paras[i]["segs"]):
                    cur["sol"].append({"segs": paras[i]["segs"]})
        i += 1
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from mi2_src import split_choices, pics_in, flat as flat2
    used = set()
    for it in items:
        it["choices"] = split_choices(it.pop("choice_paras"))
        it["id"] = "gm-%d" % it["no"]; it["part"] = "기출"; it["sec"] = "%s강" % it["gang"]; it["tag"] = ""; it["group"] = None
        it["ft"] = flat2([g for q in it["stem"] for g in q["segs"] + [["br"]]])
        for q in it["stem"] + it["sol"]:
            used.update(pics_in(q["segs"]))
        for c in it["choices"] or []:
            used.update(pics_in(c))
    names = {n[1].split(".")[0]: "/".join(n) for n in f.listdir() if n[0] == "BinData"}
    zo = zipfile.ZipFile(piczip, "w")
    pics = {}
    for b in sorted(used):
        if b in names:
            data = f.openstream(names[b]).read()
            try:
                data = zlib.decompress(data, -15)
            except Exception:
                pass
            zo.writestr(names[b], data); pics[b] = names[b]
    zo.close()
    json.dump({"src": piczip, "kind": "gm", "items": items, "pics": pics}, open(dst, "w"), ensure_ascii=False, indent=0)
    from collections import Counter
    print(dst, len(items), "문항", dict(Counter(i["sec"] for i in items)), "그림", len(pics))


if __name__ == "__main__":
    main(*sys.argv[1:4])
