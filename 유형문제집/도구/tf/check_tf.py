# -*- coding: utf-8 -*-
"""TF 결과 점검: python3 도구/tf/check_tf.py <결과.hwpx> <원본 글.txt> <다듬은 글.txt>"""
import sys, re, os, zipfile, html
from lxml import etree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "..", "수식규칙", "hwp-equation-rules"))
import eqcheck as EC
f, src, new = sys.argv[1:4]
z = zipfile.ZipFile(f); assert z.testzip() is None and z.namelist()[0] == "mimetype"
for n in z.namelist():
    if n.endswith((".xml", ".hpf", ".rdf")):
        etree.fromstring(z.read(n))
X = z.read("Contents/section0.xml").decode(); hpf = z.read("Contents/content.hpf").decode()
bins = {re.sub(r"BinData/(\w+)\..*", r"\1", n) for n in z.namelist() if n.startswith("BinData/")}
ref = set(re.findall(r'binaryItemIDRef="(\w+)"', X)) | {r for n in z.namelist() if "masterpage" in n for r in re.findall(r'binaryItemIDRef="(\w+)"', z.read(n).decode())}
man = {i for i, h in re.findall(r'<opf:item id="(\w+)" href="(BinData[^"]+)"', hpf)}
print("그림 맞음", bins == ref == man, len(bins))
notes = [int(v) for v in re.findall(r'<hp:endNote number="(\d+)"', X)]; print("미주", notes == list(range(1, len(notes) + 1)), len(notes), "문항 문단", X.count('paraPrIDRef="37"'), "정답 표시", X.count("\U000f00bc"), "[정답]", X.count("[정답]"))
ids = re.findall(r'<hp:(?:tbl|pic|rect|container|equation) id="([1-9]\d*)"', X); print("겹친 id", len(ids) - len(set(ids)))
sc = [html.unescape(s) for s in re.findall(r"<hp:script>(.*?)</hp:script>", X)]
bad = {}
for s in sc:
    e = list(EC.check_script(s) or [])
    if s.count("{") != s.count("}") or len(re.findall(r"\bLEFT\b|\bleft\b", s)) != len(re.findall(r"\bRIGHT\b|\bright\b", s)): e.append("짝")
    if re.search(r"[가-힣ㄱ-ㅎ]", re.sub(r"BOX\{~\(?[가-힣]\)?~\}", "", s)): e.append("한글")
    if e: bad[s] = e
print("수식", len(sc), "문제", len(bad)); [print("  ", k, v) for k, v in list(bad.items())[:25]]
T = re.sub(r"<[^>]+>", "", re.sub(r"<hp:equation\b.*?</hp:equation>|<hp:shapeComment>.*?</hp:shapeComment>", "$", X, flags=re.S))
print("남은 말:", [w for w in ("여라", "만족하는", "입니다", "합니다", "해설 참조", "풀이 참조", "①", "②", "다음 중", "해설", "?") if w in T])
# 문항마다 숫자 차례가 원본과 다른 곳
norm = lambda s: re.sub(r"\D+", " ", re.sub(r"\{\{?(pic|fig)[^}]*\}|\[\[.*|image\d+", "", s)).split()
def split(t):
    return {int(m.group(1)): m.group(2) for m in re.finditer(r"^#(\d+)\n(.*?)(?=^#\d+\n|\Z)", t + "\n", re.S | re.M)}
import difflib
O = open(src, encoding="utf-8").read(); O = O[O.index("\n#1\n") + 1:]
O = re.sub(r"^\s*[①-⑤].*$", "", O, flags=re.M); a, b = split(O), split(open(new, encoding="utf-8").read())
ORD = None
if len(sys.argv) > 4:                                 # 고침표에 ORDER가 있으면 옛 번호로 되돌려 견줌
    import importlib.util
    sp = importlib.util.spec_from_file_location("fx", sys.argv[4]); fx = importlib.util.module_from_spec(sp); sp.loader.exec_module(fx); ORD = getattr(fx, "ORDER", None)
if ORD:
    b = {o: b[k + 1] for k, o in enumerate(ORD)}
for n in sorted(b):
    if n not in a:
        print(n, "옮겨 온 문항"); continue
    x, y = norm(a[n]), norm(b[n])
    if len(sys.argv) > 4:                             # 3단원부터: 상자가 두 번 뽑히므로 새로 생긴 수·없어진 수만 봄
        d = (sorted(set(y) - set(x)), sorted(set(x) - set(y)))
        if any(d): print(n, "새 수", *d[0], "| 없어진 수", *d[1])
        continue
    if x != y:
        print(n, [(o, x[i:j], y[k:l]) for o, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes() if o != "equal"][:9])
