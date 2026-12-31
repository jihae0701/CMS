# -*- coding: utf-8 -*-
"""eqmeasure.measure와 같은 값을 주되 브라우저를 한 번만 띄움(문항마다 다시 띄우면 느림)."""
import atexit, inspect, os, re
import eqmeasure as E
from hwp2latex import convert
from playwright.sync_api import sync_playwright

JS = re.search(r'pg\.evaluate\("""(.*?)"""', inspect.getsource(E.measure), re.S).group(1)
_LIVE = {}


def _page(px):
    if px in _LIVE:
        return _LIVE[px]
    p = sync_playwright().start()
    b = p.chromium.launch(executable_path=E.CHROME)
    pg = b.new_page()
    path = "/tmp/_eqlive_%d_%d.html" % (os.getpid(), px)
    open(path, "w").write(E.PAGE % (E.KATEX, E.KATEX, px))
    pg.goto("file://" + path)
    os.remove(path)

    def bye():
        try:
            b.close(); p.stop()
        except Exception:
            pass
    atexit.register(bye)
    _LIVE[px] = pg
    return pg


def measure(scripts, px=16):
    latex = [convert(s) for s in scripts]
    return _page(px).evaluate(JS, latex), latex
