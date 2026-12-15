"""미적분Ⅱ 1단원: STEP 1 일곱째 번호 06→07, '조사하여라'→'조사하시오',
보기형 1·3번 물음을 '…것만을 있는 대로 고르시오'(보기 약속)로.
사용: python3 -I 도구/mi2_u1_wording.py in.hwpx out.hwpx"""
import re, sys, zipfile
zin = zipfile.ZipFile(sys.argv[1]); x = zin.read("Contents/section0.xml").decode()
ms = [m for m in re.finditer(r'<hp:p [^>]*paraPrIDRef="25" styleIDRef="6"[^>]*>', x)]
nums = []
for m in ms:
    e = x.find("</hp:p>", m.end()); nums.append((m.end(), e, re.sub(r"<[^>]+>", "", x[m.end():e]).strip()))
assert [n for *_, n in nums] == ["01", "02", "03", "04", "05", "06", "06"], nums
a, e, _ = nums[6]
seg = x[a:e]; assert len(re.findall(r">06<", seg)) == 1, seg[:300]
x = x[:a] + re.sub(r">06<", ">07<", seg) + x[e:]
assert x.count("조사하여라") == 2
x = x.replace("조사하여라", "조사하시오")
for o, n in [("<hp:t>에서 수렴하는 수열을 모두 고르시오.</hp:t>", "<hp:t>의 수열 중 수렴하는 것만을 있는 대로 고르시오.</hp:t>"),
             ("<hp:t>에서 발산하는 수열을 모두 고르시오.</hp:t>", "<hp:t>의 수열 중 발산하는 것만을 있는 대로 고르시오.</hp:t>")]:
    assert x.count(o) == 1; x = x.replace(o, n)
zout = zipfile.ZipFile(sys.argv[2], "w", zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    zout.writestr(it, x.encode() if it.filename == "Contents/section0.xml" else zin.read(it.filename),
                  compress_type=zipfile.ZIP_STORED if it.filename == "mimetype" else zipfile.ZIP_DEFLATED)
zout.close()
