# -*- coding: utf-8 -*-
"""수식 괄호·막대 짝, 분모 속 '=' 보고: python3 kh_scan.py dump.txt"""
import sys, re
for ln, line in enumerate(open(sys.argv[1]), 1):
    for m in re.finditer(r'⟦(.*?)⟧', line):
        s = m.group(1); why = []
        if s.count('(') != s.count(')'): why.append('()')
        if s.count('{') != s.count('}'): why.append('{}')
        b = len(re.findall(r'(?<![A-Za-z])vert(?![A-Za-z])|\|', s))
        if b % 2 and not re.search(r'LEFT\s*\{.*left\s*\|', s): why.append('|')
        if re.search(r'over\s*\{[^{}]*=', s): why.append('over=')
        if why:
            print(ln, ' '.join(why), '|', line[max(0, m.start() - 25):m.end() + 25].strip())
