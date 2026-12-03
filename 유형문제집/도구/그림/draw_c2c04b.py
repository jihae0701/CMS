# -*- coding: utf-8 -*-
"""CLIMATH(c) 공통수학2 4단원 '집합' 30번 문제 그림 — 특수 크기판 (2026-12-03 사용자 요청, 3단원 17·18·40·41번과 같은 조건)
글씨 비율 2배(22 → 44px), 선 굵기 1.8배. 기준 바꾸기는 draw_c2c03b를 불러 그대로 씀.
python 도구/그림/draw_c2c04b.py   (KATEX_DIR 필요) → 도구/그림/c2c04b_venn2.png, 폭은 c2c04b_widths.json
- c2c04b_venn2.png (image7): A = {−1, 0, 1}, B = {−2, 0, 2}, A∩B = {0} 벤 다이어그램
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import draw_c2c03b                      # 큰 글씨·굵은 선 모드(불러오면 바로 적용)
import mathfig as M
from mathfig import Frame, venn_set

D = 0.624                               # 두 원 중심 사이 반거리(반지름 1), 지금 그림과 같게


def venn2():
    F = Frame((-1.75, 1.75), (-1.12, 1.12), 100, 100, (10, 10, 10, 10))
    venn_set(F, -D, 0, 1, 1, "A", ang=109, gap=30)
    venn_set(F, D, 0, 1, 1, "B", ang=71, gap=30)
    F.lab((-1.0, 0.33), "-1", "cc"); F.lab((-1.0, -0.33), "1", "cc")
    F.lab((0, 0), "0", "cc")
    F.lab((1.0, 0.33), "-2", "cc"); F.lab((1.0, -0.33), "2", "cc")
    return F.render()


FIGS = {"c2c04b_venn2.png": (venn2, 10000, "image7")}

if __name__ == "__main__":
    wf = os.path.join(HERE, "c2c04b_widths.json")
    W = json.load(open(wf)) if os.path.exists(wf) else {}
    for name in sys.argv[1:] or FIGS:
        fn, w, img = FIGS[name]
        W[name] = {"image": img, "doc": M.fit_shoot(name, fn, w, HERE)}
    json.dump(W, open(wf, "w"), indent=1, sort_keys=True)
