# 개념·유형 제목 번호 훑기: python3 tit.py [폴더]
import sys; A=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
def P(u):
    for d in A+['f8']:
        if os.path.exists(S+f'{d}/out/{u:02d}.hwpx'): return S+f'{d}/out/{u:02d}.hwpx'
    return path(u)
if __name__=='__main__':
  for u in range(1,11):
    x=U(u,P(u)); print('##',u,P(u)[-14:])
    for n,ps in [(0,x.pre)]+[(n,x.P[n][2]) for n in sorted(x.P)]:
        for p in ps:
            for c in top(p,H+'container')+top(p,H+'rect'):
                if any(a.tag in(H+'container',H+'rect') for a in c.iterancestors()): continue
                r=[''.join(t.text or '' for t in q.iter(H+'t')).strip() for q in ([c] if c.tag==H+'rect' else c.iter(H+'rect'))]; r=[z for z in r if z]
                if any(re.fullmatch(r'\d\d?',z) or 'STEP' in z or z in('유형','개념') for z in r): print('  ',n,'뒤',[z[:34] for z in r][:5])
