import json,glob,re,pickle,collections,difflib,sys
from multiprocessing import Pool
S='/tmp/claude-0/s/143653487657/scratchpad/'
s=open(S+'ebs/scr/near.py').read().split('I=[(k')[0]
s=s.replace("def nz(s):\n","def nz(s):\n    s=s.replace('left','').replace('right','').replace('α','alpha').replace('β','beta').replace('−','-').replace('overline','bar').replace('leq','<=').replace('geq','>=').replace(' le ',' <= ')\n    s=re.sub(r'\\[?\\s*\\$?\\d\\$?\\s*\\.\\s*\\$?\\d\\$?\\s*점?\\s*\\]|\\[서\\S+ ?\\d*\\]|서답형 ?\\d*|\\[\\d점\\]','',s)\n")
exec(s)
Q=[]
for f in sorted(glob.glob(S+'ebs/*.json')):
    k=f.split('/')[-1][:-5]
    for x in json.load(open(f)):
        t=[l for l in x['q'] if not re.fullmatch(r'[A-Za-z0-9/+=]{50,}',l.strip())]
        q=' '.join(t); a=' '.join(x['sol'][:1]); Q.append(dict(id=f"{k}-{x['n']}",q=q,a=re.sub(r'\[?정답\]?:?','',a).strip()[:40],t=nz(q)[:600],im=len(x['im'])))
def f(i):
    s=Q[i]['t']; C=collections.Counter()
    for g in {s[m:m+5] for m in range(len(s)-4)}:
        v=ix.get(g,())
        if len(v)<500:
            for k in v: C[k]+=1
    o=[]
    for k,_ in C.most_common(40):
        bs=X[k][1][:600]; sm=difflib.SequenceMatcher(None,s,bs,autojunk=False); o.append((round(sm.ratio(),3),re.sub(r'\D','',s)==re.sub(r'\D','',bs),k))
    return sorted(o,reverse=True)[:4]
if __name__=='__main__':
    with Pool(4) as p: R=p.map(f,range(len(Q)),chunksize=8)
    for q,o in zip(Q,R): q['near']=[(r,e,X[k][0][5],X[k][0][6],X[k][0][7],X[k][0][1],X[k][0][8]) for r,e,k in o]
    pickle.dump(Q,open(S+'ebs/pool2.pkl','wb')); print(len(Q),collections.Counter(int((q['near'][0][0] if q['near'] else 0)*10) for q in Q))
