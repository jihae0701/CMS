# -*- coding: utf-8 -*-
"""겹친 개체 id(수식·표·그림) 새로 매기기: python3 kh_ids.py 입력.hwpx 출력.hwpx"""
import sys, re, random, zipfile
src, out = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(src)
x = z.read('Contents/section0.xml').decode()
PAT = re.compile(r'(<hp:(?:equation|tbl|pic|rect|line|ellipse|polygon|container)\b[^>]*?\bid=")(\d+)(")')
used = set(m.group(2) for m in PAT.finditer(x)); seen = set(); n = 0
def f(m):
    global n
    i = m.group(2)
    if i in seen:
        while True:
            j = str(random.randint(1000000000, 2100000000))
            if j not in used:
                break
        used.add(j); n += 1
        return m.group(1) + j + m.group(3)
    seen.add(i)
    return m.group(0)
x = PAT.sub(f, x)
items = [(i, z.read(i.filename)) for i in z.infolist()]
with zipfile.ZipFile(out + '.tmp', 'w') as zo:
    for info, data in items:
        if info.filename == 'Contents/section0.xml':
            data = x.encode()
        zo.writestr(info, data, compress_type=info.compress_type)
import os; os.replace(out + '.tmp', out)
print(out, 'id 새로', n)
