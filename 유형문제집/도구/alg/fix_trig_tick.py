# -*- coding: utf-8 -*-
"""삼각함수 이름 뒤 ` 넣기 (2026-12-11 사용자 '수식에 sin cos tan 뒤 각도 표시 사이에 `하나씩 들어간것도 확인했어?' → '응 다 고쳐줘').
약속(SKILL.md): 'sin` theta', 'cos`2x', 'a`sin`bx', 제곱이 붙으면 제곱 뒤 'sin^2` x', 괄호 앞도 'cos` LEFT (' (사용자 6단원 개념 상자 꼴).
- sin/cos/tan(+ ^…) 뒤 빈칸 줄에 `가 없으면 이름(제곱) 바로 뒤에 ` 하나를 넣음. 이미 있으면 그대로(두 개 이상 겹친 곳은 없었음).
- 뒤에 ~ 가 있거나 바로 뒤가 } ) = + , & # 이거나 수식 끝이면 건드리지 않음(알림).
- 수식 폭: ` 하나 = 1/4 em → 11pt 수식에서 275씩 늘림(높이·기준선 그대로).
python fix_trig_tick.py <hwpx> ...   (제자리)
"""
import re, sys, os, zipfile, html

EQ = re.compile(r"<hp:equation\b[^>]*>.*?</hp:equation>", re.S)
SC = re.compile(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", re.S)
TRIG = re.compile(r"(?<![A-Za-z])((?:sin|cos|tan)(?![A-Za-z])(?:\s*\^\s*(?:\{[^{}]*\}|[^\s{}`~]))?)([\s`~]*)(.?)")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tick(sc, skipped):
    n = [0]

    def f(m):
        head, sep, nxt = m.groups()
        if "`" in sep:
            return m.group(0)
        if "~" in sep or not nxt or nxt in "})=+,&#":
            skipped.append(sc.strip())
            return m.group(0)
        n[0] += 1
        return head + "`" + sep + nxt
    return TRIG.sub(f, sc), n[0]


def fix(path):
    z = zipfile.ZipFile(path); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
    s = files["Contents/section0.xml"].decode("utf-8")
    tot = [0, 0]
    skipped = []

    def g(m):
        e = m.group(0)
        sm = SC.search(e)
        new, k = tick(html.unescape(sm.group(2)), skipped)
        if not k:
            return e
        tot[0] += 1; tot[1] += k
        e = e[:sm.start()] + sm.group(1) + esc(new) + sm.group(3) + e[sm.end():]
        base = int(re.search(r'baseUnit="(\d+)"', e).group(1))
        return re.sub(r'(<hp:sz width=")(\d+)', lambda q: q.group(1) + str(int(q.group(2)) + k * base // 4), e, count=1)
    s = EQ.sub(g, s)
    files["Contents/section0.xml"] = s.encode("utf-8")
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w") as w:
        for i in infos:
            w.writestr(i, files[i.filename])
    os.replace(tmp, path)
    return tot, skipped


if __name__ == "__main__":
    for p in sys.argv[1:]:
        (ne, nt), sk = fix(p)
        print(os.path.basename(p), "수식 %d개, ` %d개 넣음" % (ne, nt), "건너뜀 %d" % len(sk), sk[:5])
