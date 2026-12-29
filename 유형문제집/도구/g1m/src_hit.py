# -*- coding: utf-8 -*-
"""고1 모의고사 특강 '원문 ○번' 10문항에 시험 이름 넣기(한 번만 실행): 2026 고1-2 1차 지필고사 HIT기출 4개와 문장·숫자·선지가 같은 것. HIT에 문항 번호가 없어 시험 이름까지만. python3 src_hit.py → uNN.txt 고침(그다음 make_v2.py)"""
import re
N = {69: "2022년 11월 고1", 71: "2017년 9월 고1", 83: "2019년 9월 고1", 84: "2018년 3월 고2", 85: "2017년 11월 고1", 88: "2018년 11월 고1", 92: "2020년 3월 고2", 93: "2018년 3월 고2", 94: "2018년 3월 고2", 95: "2018년 11월 고1"}
if __name__ == "__main__":
    done = set()
    for u in range(1, 16):
        p = "u%02d.txt" % u; t = open(p, encoding="utf-8").read()
        def f(m):
            n = int(m[2])
            if n not in N: return m[0]
            done.add(n); return m[1] + m[2] + (m[3] or "") + " " + N[n] + " [4점]" + (m[4] or "")
        open(p, "w", encoding="utf-8").write(re.sub(r"(?m)^(##?)(\d+)(-1)? 원문 \d+번( 변형)?$", f, t))
    assert done == set(N), set(N) - done; print(len(done), "문항 출처")
