# -*- coding: utf-8 -*-
"""SKYMATH 문제 그림용: 글자가 그림 밖으로 나가면 그 쪽 여백을 자동으로 늘려 다시 찍는다(2026-12-22).
fit(name, fn, target_w, out_dir): 글자 상자(실제 KaTeX 렌더링)를 재서 여백을 더하고 M.fit_shoot로 찍는다."""
import os, json
import mathfig as M
from mathfig import Frame

EXTRA = {}
_cur = [None]


def wrap(name, fn):
    def g():
        oinit = Frame.__init__

        def init(self, xr, yr, sx, sy, m):
            e = EXTRA.get(name, (0, 0, 0, 0))
            oinit(self, xr, yr, sx, sy, (m[0] + e[0], m[1] + e[1], m[2] + e[2], m[3] + e[3]))
        Frame.__init__ = init
        try:
            return fn()
        finally:
            Frame.__init__ = oinit
    g.__name__ = getattr(fn, "__name__", name)
    return g


def _rects(html, w, h):
    from playwright.sync_api import sync_playwright
    path = os.path.abspath("_skyfit.html")
    open(path, "w", encoding="utf-8").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=M.CHROME) if M.CHROME else p.chromium.launch()
        pg = b.new_page(viewport={"width": w + 800, "height": h + 800}, device_scale_factor=1)
        pg.goto("file://" + path)
        pg.wait_for_function("document.querySelectorAll('.lb .katex').length === document.querySelectorAll('.lb').length")
        pg.wait_for_timeout(150)
        r = pg.evaluate("""() => { const f = document.querySelector('#fig').getBoundingClientRect();
            return [...document.querySelectorAll('.lb .katex')].map(e => { const r = e.getBoundingClientRect();
            return [r.left - f.left, r.top - f.top, r.right - f.left, r.bottom - f.top]})}""")
        b.close()
    os.remove(path)
    return r


def fit(name, fn, target_w, out_dir, pad=6):
    g = wrap(name, fn)
    EXTRA.setdefault(name, [0, 0, 0, 0])
    for _ in range(5):
        if target_w is None:
            doc, w, h = M._fit(g, 10000)
        else:
            doc, w, h = M._fit(g, target_w)
        rs = _rects(doc, w, h)
        if not rs:
            break
        need = [max(0, pad - min(r[0] for r in rs)), max(0, pad - min(r[1] for r in rs)),
                max(0, max(r[2] for r in rs) - (w - pad)), max(0, max(r[3] for r in rs) - (h - pad))]
        if max(need) < 1:
            break
        EXTRA[name] = [a + int(b + 2.5) if b >= 1 else a for a, b in zip(EXTRA[name], need)]
    return M.fit_shoot(name, g, target_w, out_dir)
