# -*- coding: utf-8 -*-
"""대수(m) 워크북 후처리 (2026-12-13): 본책 M 완성본과 같은 수식 약속을 모든 구역(section*.xml)에 건다.
- fix_m_review.generic: '<-' → '< it-', DEG → °, ldots → cdots, bold 벗김, left{/right} → LEFT {/RIGHT }, 조건제시법 `|` → left|
- fix_trig_tick.tick: sin/cos/tan 뒤 ` 하나(폭은 ` 하나에 baseUnit/4씩 늘림)
python wb_post.py <워크북.hwpx>   (제자리)
"""
import os, re, sys, zipfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_m_review import generic
from fix_trig_tick import tick, EQ, SC, esc


def fix(path):
    z = zipfile.ZipFile(path); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
    tot = dict(gen=0, tick_eq=0, ticks=0, skipped=[])
    for name in sorted(n for n in files if re.match(r"Contents/section\d+\.xml$", n)):
        s = files[name].decode("utf-8")

        def g(m):
            e = m.group(0)
            sm = SC.search(e)
            sc = html.unescape(sm.group(2))
            new = generic(sc)
            if new != sc:
                tot["gen"] += 1
            new, k = tick(new, tot["skipped"])
            if new == sc:
                return e
            e = e[:sm.start()] + sm.group(1) + esc(new) + sm.group(3) + e[sm.end():]
            if k:
                tot["tick_eq"] += 1; tot["ticks"] += k
                base = int(re.search(r'baseUnit="(\d+)"', e).group(1))
                e = re.sub(r'(<hp:sz width=")(\d+)', lambda q: q.group(1) + str(int(q.group(2)) + k * base // 4), e, count=1)
            return e
        files[name] = EQ.sub(g, s).encode("utf-8")
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w") as w:
        for i in infos:
            w.writestr(i, files[i.filename])
    os.replace(tmp, path)
    return tot


if __name__ == "__main__":
    for p in sys.argv[1:]:
        t = fix(p)
        print(os.path.basename(p), "약속 고친 수식 %d, 삼각함수 뒤 ` %d개(수식 %d), 건너뜀 %d" % (t["gen"], t["ticks"], t["tick_eq"], len(t["skipped"])), t["skipped"][:5])
