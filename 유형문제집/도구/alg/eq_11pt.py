"""수식 크기를 모두 11pt(baseUnit 1100)로 맞춘다. 폭·높이도 같은 비율로 키운다.
쓰기: python3 eq_11pt.py 파일.hwpx ..."""
import os, re, sys, zipfile

EQ = re.compile(r'<hp:equation [^>]*>\s*<hp:sz [^>]*>')


def fix(path, target=1100):
    z = zipfile.ZipFile(path); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
    s = files["Contents/section0.xml"].decode("utf-8")
    cnt = {}

    def g(m):
        e = m.group(0)
        base = int(re.search(r'baseUnit="(\d+)"', e).group(1))
        if base == target:
            return e
        cnt[base] = cnt.get(base, 0) + 1
        e = e.replace('baseUnit="%d"' % base, 'baseUnit="%d"' % target)
        for k in ("width", "height"):
            e = re.sub(r'(<hp:sz [^>]*?\b%s=")(\d+)' % k, lambda q: q.group(1) + str(round(int(q.group(2)) * target / base)), e, count=1)
        return e
    s = EQ.sub(g, s)
    files["Contents/section0.xml"] = s.encode("utf-8")
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w") as w:
        for i in infos:
            w.writestr(i, files[i.filename])
    os.replace(tmp, path)
    return cnt


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(os.path.basename(p), "바꾼 수식(원래 크기별):", fix(p))
