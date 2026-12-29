import pickle,re,collections,difflib,sys
sys.path.insert(0,'scr')
P,B,M=pickle.load(open('pool.pkl','rb')); T=pickle.load(open('tgt.pkl','rb'))
def load():
    D=[]
    for f in('c1','c2','c3'):
        for l in open(f'scr/{f}.txt'):
            l=l.rstrip('\n')
            if not l: continue
            v=[x.strip() for x in re.split(' ¦ ?|¦',l[2:])]
            if l[0]=='#': D.append(dict(id=v[0],sum=v[1],c=[]))
            else:
                assert len(v)==5,(len(v),l[:80]); D[-1]['c'].append(dict(n=int(v[0]),q=v[1],a=v[2],fig=v[3],memo=v[4]))
    return D
def nt(s): # LaTeX → 견주기 글
    s=re.sub(r'\([단][^)]*\)$','',s); s=s.replace('<br>','')
    while True:
        s2=re.sub(r'\\(?:mathrm|overline|bar)\s*\{([^{}]*)\}',r'\1',s); s2=re.sub(r'\\frac\s*(\{[^{}]*\}|\\?[a-z0-9]+?)\s*(\{[^{}]*\}|\\?[a-z0-9])',r'\1/\2',s2)
        if s2==s: break
        s=s2
    s=re.sub(r'\\begin\{cases\}|\\end\{cases\}|\\left|\\right|\\mathrm|\\overline|\\bar','',s).replace('\\\\','#').replace('\\sqrt','root').replace('\\le','<=').replace('\\ge','>=').replace('\\','')
    s=re.sub(r"[\s$.,(){}\[\]~`:?_]|nbsp;|&",'',s); s=re.sub('만족(하는|시키는|할|시킬|시킨)','만족',s); return re.sub('(구하시오|의값은|값은|것은)$','',s).lower()
if __name__=='__main__':
    D=load(); ids={x['id'] for x in D}; t={f"{x['u']}-{x['n']}" for x in T}; print(len(D),t-ids,ids-t)
    ns=[c['n'] for x in D for c in x['c']]; print(len(ns),[n for n in ns if ns.count(n)>1], collections.Counter(len(x['c']) for x in D))
    X=[(b,re.sub(r"[\s.,(){}\[\]~`:?_]|단.{0,2}이다$",'',b[1])) for b in B if '특강' not in b[5]]
    ix=collections.defaultdict(set)
    for k,(b,s) in enumerate(X):
        for g in {s[m:m+5] for m in range(len(s)-4)}: ix[g].add(k)
    R={}
    for x in D:
        for c in x['c']:
            s=nt(c['q']); C=collections.Counter()
            for g in {s[m:m+5] for m in range(len(s)-4)}:
                v=ix.get(g,())
                if len(v)<500:
                    for k in v: C[k]+=1
            o=[]
            for k,_ in C.most_common(50):
                b,bs=X[k]; sm=difflib.SequenceMatcher(None,s,bs,autojunk=False); o.append((round(sm.ratio(),3),re.sub(r'\D','',s)==re.sub(r'\D','',bs),k))
            o.sort(reverse=True); R[c['n']]=[(r,e,X[k][0][5],X[k][0][6],X[k][0][7],X[k][0][4],X[k][0][1],X[k][0][8]) for r,e,k in o[:3]]
    pickle.dump(R,open('near.pkl','wb'))
    for x in D:
        for c in x['c']:
            r=R[c['n']][0] if R[c['n']] else None
            if r and r[0]>=float(sys.argv[1]): print(x['id'],c['n'],r[0],'같은 수' if r[1] else '',r[5],r[2],r[3],r[4],'\n   ',nt(c['q'])[:200],'\n   ',r[6][:200],'=>',r[7])
