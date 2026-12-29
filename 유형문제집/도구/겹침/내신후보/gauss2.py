import sys; sys.path.insert(0,'scr'); from stru import *
import re
for u in range(1,11):
    root,G=groups(u)
    for n,P in G.items():
        q=' '.join(show(p) for p in P); e=P[0].find('.//'+H+'endNote') if n else None
        s=show2=''.join((x.text or '') for x in e.iter() if x.tag in(H+'t',H+'script')) if e is not None else ''
        t=q+' '
        a=re.search(r'가우스|정수 부분|넘지 않는 최대|크지 않은 최대|이하의 최대 ?의? ?정수|최대의 정수',t)
        t0=[(x.text or '') for p in P for x in p.iter(H+'script')]; b=[z for z in t0 if re.search(r'\[|LBRACK|rfloor|LFLOOR|lfloor',z)]
        if a or b: print(f'## {u}-{n}', '말' if a else '', b[:3], '\n   ', re.sub(r'\s+',' ',t)[:420])
