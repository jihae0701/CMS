# -*- coding: utf-8 -*-
"""IDML 문서의 도련(bleed)을 정함 (2026-12-06).
python set_bleed.py <입력.idml> <출력.idml> [mm=3]
- 사용자 'PDF 내보내기 파일 만들기(도련표기)': 문서 설정 > 도련 위·아래·안쪽·바깥쪽을 mm로(기본 3mm).
  인디자인에서 PDF로 내보낼 때 '표시 및 도련'에서 '문서 도련 설정 사용'을 켜면 이 값이 쓰임.
- 단원 표지 보라 글상자는 틀에서 이미 바깥쪽·위·아래로 약 3mm 넘게 그려져 있어(안쪽은 책등까지) 도련에 색이 찬다.
"""
import sys, re, zipfile

src, out = sys.argv[1:3]
MM = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
PT = MM * 72 / 25.4
z = zipfile.ZipFile(src)
names = z.namelist()
files = {n: z.read(n) for n in names}
p = files["Resources/Preferences.xml"].decode("utf-8")
n = 0
for k in ("DocumentBleedTopOffset", "DocumentBleedBottomOffset", "DocumentBleedInsideOrLeftOffset", "DocumentBleedOutsideOrRightOffset"):
    p, c = re.subn(r'(<DocumentPreference [^>]*\b%s=")[^"]*"' % k, lambda m: m.group(1) + repr(PT) + '"', p, count=1)
    n += c
assert n == 4, n
p = re.sub(r'(<DocumentPreference [^>]*\bDocumentBleedUniformSize=")[^"]*"', r'\1true"', p, count=1)
files["Resources/Preferences.xml"] = p.encode("utf-8")
with zipfile.ZipFile(out, "w") as w:
    for nm in names:
        info = z.getinfo(nm)
        zi = zipfile.ZipInfo(nm, date_time=info.date_time)
        zi.compress_type = zipfile.ZIP_STORED if nm == "mimetype" else zipfile.ZIP_DEFLATED
        w.writestr(zi, files[nm])
print("도련 %.1fmm (%.3fpt) ->" % (MM, PT), out)
