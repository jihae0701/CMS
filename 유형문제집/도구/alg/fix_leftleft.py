# -*- coding: utf-8 -*-
"""한글 수식 집합 표현(조건제시법)에서 'left left|'처럼 left가 두 번 써진 것을 'left |'로 고친다(2026-12-03).
python 도구/alg/fix_leftleft.py 파일.hwpx …   (제자리에서 고침)
수식 글(hp:script)만 바꾸고 크기(hp:sz)는 그대로 둔다(저장된 크기가 이미 'C={x|x' 모양 값).
"""
import sys, re, zipfile, os, shutil

PAT = re.compile(r'(?i)\bleft\b([\s`~]*)\bleft\b[\s`~]*\|')

for fn in sys.argv[1:]:
    z = zipfile.ZipFile(fn)
    items = [(i, z.read(i.filename)) for i in z.infolist()]
    z.close()
    out = []
    n = 0
    for info, data in items:
        if info.filename == 'Contents/section0.xml':
            s = data.decode('utf-8')

            def f(m):
                global n
                new, k = PAT.subn('left |', m.group(2))
                n += k
                return m.group(1) + new + m.group(3)
            s = re.sub(r'(<hp:script[^>]*>)(.*?)(</hp:script>)', f, s, flags=re.S)
            assert not re.search(r'(?i)\bleft\b[\s`~]*\bleft\b', s)
            data = s.encode('utf-8')
        out.append((info, data))
    tmp = fn + '.tmp'
    with zipfile.ZipFile(tmp, 'w') as w:
        for info, data in out:
            w.writestr(info, data)
    shutil.move(tmp, fn)
    print(fn, n, '곳')
