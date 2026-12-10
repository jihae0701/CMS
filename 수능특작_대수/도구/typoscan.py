# -*- coding: utf-8 -*-
"""dump 글에서 오타 의심 찾기"""
import sys, re
PAT = [
    (r'([가-힣]{1,3}) \1(?![가-힣])', '같은 말 반복'),
    (r'(을|를|이|가|은|는|의|에|로)\1(?![가-힣])', '조사 겹침?'),
    (r'[가-힣]  +[가-힣]', '두 칸'),
    (r'구하시요|만족시키는는|이다이다|선문|깂|이므르|이므로로|하자자|그러므로로|라하면|라 할때|할때|일때(?!문)|있는대로', '오타'),
    (r'⟧(이상|이하|미만|초과|또는|그리고)', '띄어쓰기'),
    (r'[(（][^)）⟦⟧]{0,40}$', '괄호?'),
    (r'\?\S', '물음표 뒤'),
    (r'\.\.(?!\.)', '점 두 개'),
    (r'[a-z]{2,}(?![^⟦]*⟧)', '영문 글자'),
]
cur = ''
for line in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'#### (\d+ \S+): (.*)', line)
    if not m:
        continue
    head, body = m.groups()
    for para in body.split('¶'):
        txt = re.sub(r'⟦[^⟧]*⟧', '⟦⟧', para)
        for p, what in PAT:
            for w in re.finditer(p, txt):
                if what == '영문 글자' and re.search(r'Clickhere|wstring|Direction|Help|Step|Warming|Main|Training|Perfect|Exercise|pixel', txt):
                    break
                if what == '괄호?' and txt.count('(') <= txt.count(')'):
                    continue
                s = max(0, w.start() - 20)
                print(head, what, '|', txt[s:w.end() + 20])
