import re,json,glob,pickle,collections,difflib
from multiprocessing import Pool
src=open('match.py').read(); 
exec(src.split("A=pickle.load")[0]); exec("G={"+src.split("\nG={")[1].split("for i,a in enumerate(A)")[0])
bs=open('build.py').read()
exec(open('cand.py').read().split("def cl")[0].split("A=pickle")[0]) if False else None
A,_=pickle.load(open('again.pkl','rb'))
O='/home/user/CMS/유형문제집/원본/'
P=[]
for f in sorted(glob.glob(O+'공통수학1_내신*.json')+glob.glob(O+'수학상*.json')):
    for x in json.load(open(f))['items']:
        if x['unit'] in('확통','도형(공통수학2)') and '중간' not in x['src'] and '2024_1-1' in x['src'] or x['unit']=='확통': continue
        q=re.sub(r'(?m)^\[20\d\d년[^\]]*\]$|^.*(내신기출문제|출제범위|고등학교|공통수학1 /|1학년$).*$\n?','',x['q'])
        a=dict(x); a['q']=q
        # 풀이 떼기: 물음 뒤 ~ 보기 앞은 풀이
        prep(a); a['t']=re.sub(r'\[?\d\.\d점\]?','',a['t']); a['num']=re.sub(r'\D','',a['t']); P.append(a)
def cl(s): return s.replace('over','/').replace('{','').replace('}','').replace('sqrt','root').replace('≤','<=')
for a in P: a['t']=cl(a['t'])[:600]
B=[(a['i'],cl(a['t'])[:600],a['num'],collections.Counter(cl(e) for e in a['E'] if len(e)>2),a['subj'],a['book'],a['unit'],a['no'],a['ans']) for a in A if a['subj'] in('공통수학1','공통수학2') and len(a['t'])>=8]
ix=collections.defaultdict(set)
for k,b in enumerate(B):
    for g in {b[1][m:m+6] for m in range(len(b[1])-5)}: ix[g].add(k)
def f(n):
    a=P[n]; C=collections.Counter()
    for g in {a['t'][m:m+6] for m in range(len(a['t'])-5)}:
        v=ix.get(g,())
        if len(v)<400:
            for k in v: C[k]+=1
    ea=collections.Counter(cl(e) for e in a['E'] if len(e)>2); out=[]
    for k,c in C.most_common(60):
        b=B[k]; s=difflib.SequenceMatcher(None,a['t'],b[1],autojunk=False); r=s.ratio(); mb=sum(m.size for m in s.get_matching_blocks() if m.size>=4)/max(1,len(b[1]))
        ej=sum((ea&b[3]).values())/max(1,sum(b[3].values()))
        out.append((round(max(r,mb*.95),3),round(r,3),round(ej,2),a['num']==b[2],k))
    return sorted(out,reverse=True)[:4]
if __name__=='__main__':
    with Pool() as p: M=p.map(f,range(len(P)),chunksize=10)
    pickle.dump((P,B,M),open('../ns/pool.pkl','wb'))
    h=collections.Counter(int((m[0][0] if m else 0)*20)/20 for m in M); print(len(P),sorted(h.items()))
    # 내신끼리
