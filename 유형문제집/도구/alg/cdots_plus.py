# -*- coding: utf-8 -*-
"""합의 줄임표를 '+ it CDOTS it +' 한 꼴로 (2026-12-13 사용자 '+ it CDOTS it + 이게맞아').
python cdots_plus.py 파일.hwpx …   (제자리, 모든 구역)
- +cdots+, + cdots +, +` CDOTS `+, + it cdotsit +, + IT cdotsIT + 등(fix_m_review.CDOTS_PLUS) → '+ it CDOTS it +'.
  부호가 번갈아 나오는 '- cdots +'는 '- it CDOTS it +', 식 끝의 '+ cdots'는 '+ it CDOTS'.
- 빠지는 ` 하나마다 수식 폭을 baseUnit/4만큼 줄임(fix_trig_tick의 반대). 그 밖의 꼴(times cdots times, ,~ CDOTS ,~)은 그대로.
"""
import os, re, sys, zipfile, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_m_review import CDOTS_PLUS, cdots_plus
from fix_trig_tick import esc

NEW = "+ it CDOTS it +"
EQ = re.compile(r"<hp:equation .*?</hp:equation>", re.S)


def fix_eq(m, cnt):
    e = m.group(0)
    sm = re.search(r"(<hp:script[^>]*>)([^<]*)(</hp:script>)", e)
    sc = html.unescape(sm.group(2)); ticks = [0]

    def r(k):
        n = cdots_plus(k.group(0))
        if n != k.group(0):
            cnt[0] += 1; ticks[0] += k.group(0).count("`")
        return n
    new = CDOTS_PLUS.sub(r, sc)
    if new == sc:
        return e
    e = e[:sm.start(2)] + esc(new) + e[sm.end(2):]
    if ticks[0]:
        bu = int(re.search(r'baseUnit="(\d+)"', e).group(1))
        e = re.sub(r'(<hp:sz width=")(\d+)', lambda k: k.group(1) + str(max(1, int(k.group(2)) - ticks[0] * bu // 4)), e, count=1)
    return e


for path in sys.argv[1:]:
    z = zipfile.ZipFile(path); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
    cnt = [0]
    for n in files:
        if re.match(r"Contents/section\d+\.xml$", n):
            files[n] = EQ.sub(lambda m: fix_eq(m, cnt), files[n].decode("utf-8")).encode("utf-8")
    if cnt[0]:
        tmp = path + ".tmp"
        with zipfile.ZipFile(tmp, "w") as w:
            for i in infos:
                w.writestr(i.filename, files[i.filename], compress_type=i.compress_type)
        os.replace(tmp, path)
    print(os.path.basename(path), "바꾼 줄임표", cnt[0])
