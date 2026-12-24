# 완성본 hwpx의 수식에서 '{a_{n}}^{2}'만 '{a_{n}}it^{2}'로 바꾼다(한글에서 위·아래 첨자가 이상하게 보이는 모양, 사용자 2단원 2026-12-24)
# 쓰기: python3 -I sup_it.py 넣을.hwpx 나올.hwpx
import re, sys, zipfile
PAT = re.compile(r"(_\{[^{}]*\}\s*\})\s*\^")


def fix(s):
    return PAT.sub(r"\1it^", s)


if __name__ == "__main__":
    zi = zipfile.ZipFile(sys.argv[1]); n = 0
    with zipfile.ZipFile(sys.argv[2], "w") as zo:
        for i in zi.infolist():
            d = zi.read(i.filename)
            if re.fullmatch(r"Contents/section\d+\.xml", i.filename):
                def rep(m):
                    global n
                    t = fix(m.group(2)); n += t != m.group(2)
                    return m.group(1) + t + m.group(3)
                d = re.sub(r"(<hp:script>)(.*?)(</hp:script>)", rep, d.decode(), flags=re.S).encode()
            zo.writestr(i, d, compress_type=i.compress_type)
    print("고친 수식", n)
