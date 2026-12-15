# 고쟁이 목록: 해설 쪽 문항 번호가 그림(2200×1178)으로 된 곳에서 정답·풀이가 한 문항씩 밀려 붙은 것 바로잡기
import json, sys, shutil
def mark(p):
    return any(g and g[0] == 'pic' and len(g) > 3 and (g[2], g[3]) == (2200, 1178) for g in p['segs'])
for path in sys.argv[1:]:
    c = json.load(open(path))
    items = c['items']
    stream, anchor = [], []
    for it in items:
        paras = ([{'segs': it['ans']}] if it['ans'] else []) + it['sol']
        st = len(stream)
        pos = [i for i, p in enumerate(paras) if mark(p)]
        anchor.append((st + pos[0], True) if pos else (st, False))
        stream += paras
    n = 0
    for k, it in enumerate(items):
        a, m = anchor[k]
        b = anchor[k + 1][0] if k + 1 < len(items) else len(stream)
        blk = stream[a:b]
        if m:
            segs = blk[0]['segs']
            i = max(j for j, g in enumerate(segs) if g and g[0] == 'pic' and (g[2], g[3]) == (2200, 1178))
            ans, sol = [g for g in segs[i + 1:]], blk[1:]
        else:
            if it['ans']:
                ans, sol = blk[0]['segs'], blk[1:]
            else:
                ans, sol = [], blk
        if ans != it['ans'] or sol != it['sol']:
            n += 1
        it['ans'], it['sol'] = ans, sol
    shutil.copy(path, path + '.bak') if not __import__('os').path.exists(path + '.bak') else None
    json.dump(c, open(path, 'w'), ensure_ascii=False)
    print(path, '바뀐 문항', n)
