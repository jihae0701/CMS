# 2단원 완성본에서 STEP 3의 49·55번을 빼고(3단원으로 옮김) 번호·단 배치를 다시 맞춘다. python3 -I move02.py 넣을.hwpx 나올.hwpx
import re, sys, zipfile
zi = zipfile.ZipFile(sys.argv[1]); X = zi.read("Contents/section0.xml").decode()
X = re.sub(r"<hp:linesegarray>.*?</hp:linesegarray>", "", X, flags=re.S)
tops, d = [], 0
for m in re.finditer(r"<hp:p [^>]*>|</hp:p>", X):
    if m.group(0)[1] != "/":
        if d == 0:
            s0 = m.start()
        d += 1
    else:
        d -= 1
        if d == 0:
            tops.append((s0, m.end()))
HEAD, TAIL = X[:tops[0][0]], X[tops[-1][1]:]; T = [X[a:b] for a, b in tops]
num = lambda p: (re.search(r'<hp:endNote number="(\d+)"', p) or [0, None])[1]
at = {int(num(p)): i for i, p in enumerate(T) if num(p)}; end = next(i for i in range(at[55], len(T)) if "<hp:bookmark" in T[i])
blank = lambda p: not re.search(r"<hp:(endNote|equation|tbl|pic|rect|container|bookmark)\b", p) and not re.sub(r"<[^>]+>", "", p).strip()
def prob(n):
    q = T[at[n]:at[n + 1] if n < 55 else end]
    while blank(q[-1]):
        BL.append(q.pop())
    return q
BL = []; P = {n: prob(n) for n in range(49, 56)}; B = BL[0]
br = lambda q, c: [re.sub(r'pageBreak="\d" columnBreak="\d"', 'pageBreak="0" columnBreak="%d"' % c, q[0], count=1)] + q[1:]
new = br(P[50], 0) + [B] * 18 + br(P[51], 0) + [B] * 3 + br(P[52], 1) + [B] * 22 + br(P[53], 0) + [B] * 3 + br(P[54], 1) + [B] * 3
N = "".join(T[:at[49]] + new + T[end:])
k = iter(range(1, 99)); N = re.sub(r'(<hp:endNote number=")\d+', lambda m: m[1] + str(next(k)), N)
k = iter(range(1, 99)); N = re.sub(r'(<hp:autoNum num=")\d+(" numType="ENDNOTE")', lambda m: m[1] + str(next(k)) + m[2], N)
with zipfile.ZipFile(sys.argv[2], "w") as zo:
    for i in zi.infolist():
        zo.writestr(i, (HEAD + N + TAIL).encode() if i.filename == "Contents/section0.xml" else zi.read(i.filename), compress_type=i.compress_type)
