# 100문제 넘는 단원의 문제를 꼭지·유형별로 적기: python3 list.py 단원
import sys; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f3/scr','/tmp/claude-0/s/143653487657/scratchpad/ns']
from core import *
def path(u): return S+{1:'f6',2:'ns/out89',3:'f3',4:'f6',5:'f4',6:'f6',7:'f3',8:'f3',9:'f4',10:'f6'}[u]+('' if u==2 else '/out')+f'/{u:02d}.hwpx'
def t(p):
    o=[]
    for e in p.iter():
        if any(a.tag==H+'endNote' for a in e.iterancestors()): continue
        if e.tag==H+'t': o.append(e.text or '')
        if e.tag==H+'script': o.append('$'+re.sub(r'[~`]|LEFT|RIGHT|rm ','',re.sub(r'\s+',' ',e.text or ''))+'$')
        if e.tag==H+'pic': o.append('[그림]')
    return re.sub(r'\s+',' ',''.join(o)).strip()
if __name__=='__main__':
    u=int(sys.argv[1]); x=U(u,path(u)); print(u,len(x.P)); a,b=(int(v) for v in (sys.argv[2:4] or (1,999)))
    for n in sorted(x.P):
        if not a<=n<=b: continue
        bd,l,tl=x.P[n]; q=' '.join(t(p) for p in bd); en=bd[0].find('.//'+H+'endNote'); an=''.join((e.text or '') if e.tag==H+'t' else '$'+(e.text or '')+'$' for e in en.find('.//'+H+'p').iter() if e.tag in(H+'t',H+'script'))
        print(n,q[:230].replace('다음 ',''),'|답',an.replace('[정답]','').strip()[:25])
        for p in tl:
            z=''.join(e.text or '' for e in p.iter(H+'t')).strip()
            if z: print('=====',re.sub(r'묶음 ?개체입니다\.?|사각형입니다\.?','',z)[:40],'그림' if 0 else '')
