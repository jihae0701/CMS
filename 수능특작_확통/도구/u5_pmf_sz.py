# u5_pmf.py 결과의 새 수식 3개 크기를 사용자 수식 비율(약 83 HWPUNIT/px)로 맞춤
import sys, re, zipfile, os
src, dst = sys.argv[1], sys.argv[2]
SZ = {'rm P it (X = x)=a(5-x) ( x = 1,~2,~3,~4)': (18600, 1237, 85),
      'rm P it (X = x)=a LEFT ( {it}_{3} rm H _{it x} - {it}_{2} rm H _{it x} RIGHT ) it ( x = 1,~2,~3,~CDOTS ,~n)': (24400, 1485, 80),
      'rm E it (X)= sum _{k=1 } ^{n} k rm P it (X=k)': (10900, 2963, 63)}
z = zipfile.ZipFile(src); s = z.read('Contents/section0.xml').decode(); n = 0
def fix(m):
    global n
    el = m.group(0); sc = re.search(r'<hp:script>(.*?)</hp:script>', el, re.S).group(1)
    if sc not in SZ: return el
    W, H, BL = SZ[sc]; n += 1
    el = re.sub(r'(<hp:equation\b[^>]*\bbaseLine=")\d+"', r'\g<1>%d"' % BL, el, count=1)
    el = re.sub(r'(<hp:sz\b[^>]*\bwidth=")\d+"', r'\g<1>%d"' % W, el, count=1)
    return re.sub(r'(<hp:sz\b[^>]*\bheight=")\d+"', r'\g<1>%d"' % H, el, count=1)
s = re.sub(r'<hp:equation\b[^>]*>.*?</hp:equation>', fix, s, flags=re.S); assert n == 3, n
zo = zipfile.ZipFile(dst, 'w')
for it in z.infolist():
    d = z.read(it.filename)
    if it.filename == 'Contents/section0.xml': d = s.encode()
    zo.writestr(it, d, compress_type=it.compress_type)
zo.close(); print(dst, n)
