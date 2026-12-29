# STEP 2 문항의 출처를 받은 시험지 글과 대조
import sys,re,glob,os,difflib
sys.path.insert(0,'scr'); from stru import *
han=lambda t:re.sub(r'[^가-힣]','',t); E='../hml25/'; Q=[]
for f in sorted(glob.glob(E+'[hgk]??_*.txt')+glob.glob(E+'[hgk]?_*.txt')):
    s=open(f,encoding='utf-8').read(); p=re.split(r'<<미주 .*?>>\n',s,flags=re.S)[1:]
    for i,t in enumerate(p,1): Q.append((os.path.basename(f)[:-4],i,t,han(re.split(r'\[출처\]',t)[0])))
for f in sorted(glob.glob(E+'k*.out')):
    s=open(f,encoding='utf-8',errors='replace').read(); pos=[];at=0
    for n in range(1,31):
        m=re.compile(r'^[ \t]*%d[ \t]*\.(?!\d)'%n,re.M).search(s,at)
        if m: pos.append((n,m.end())); at=m.end()
    for j,(n,a) in enumerate(pos): t=s[a:pos[j+1][1] if j+1<len(pos) else len(s)]; Q.append((os.path.basename(f)[:-4],n,t,han(re.split(r'\[정답\]|\[해설\]|\[20',t)[0])))
print(len(Q),sorted({q[0] for q in Q}))
RG={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(35,46),8:(34,44),9:(46,60),10:(30,33)}
for u,(a,b) in RG.items():
    _,G=groups(u)
    for n in range(a,b+1):
        t=''.join(show(p) for p in G[n]); t=re.split(r'<container:<rect:><rect:유형',t)[0]; src=re.search(r'20\d\d\D[^/$]*?번',t); body=t.replace(src[0],'') if src else t; h=han(re.sub(r'\$[^$]*\$|<\w+:','',body))
        r=sorted(((difflib.SequenceMatcher(None,h,q[3],False).ratio(),q) for q in Q if q[3] and .5<len(q[3])/max(1,len(h))<2),key=lambda x:-x[0])[:1]
        if r: r,q=r[0]; pt=re.findall(r'\[\s*\$?\d\$?\s*점',q[2]); print(f'{u}-{n}',src and src[0],'<->',q[0],q[1],'%.2f'%r,pt[:1])
