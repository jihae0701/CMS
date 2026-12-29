import pickle,re,difflib,collections,itertools
src=open('match.py').read().split("for i,a in enumerate(A): prep(a)")[0].replace("A=pickle.load(open('items.pkl','rb'))+pickle.load(open('g1m.pkl','rb'))","")
exec(src)
A,P=pickle.load(open('pairs.pkl','rb'))
cs=open('cand.py').read(); exec(cs[cs.index('def cl('):cs.index('n=0;out')])
# 라이트에서 새로 바뀐 문제만
L=pickle.load(open('lite.pkl','rb')); base=len(A); new=[]
for a in L: prep(a)
U=collections.defaultdict(list)
for a in A:
    if a['book']=='CMStory 유형서': U[a['subj'],a['unit']].append(a['t'])
for a in L:
    if not any(a['t']==t or difflib.SequenceMatcher(None,a['t'],t,autojunk=False).ratio()>.985 for t in U[a['subj'],a['unit']]): new.append(a)
for k,a in enumerate(new): a['i']=base+k; a['book']='스토리 라이트(바뀐 문제)'
print('라이트 새 문제',len(new),collections.Counter((a['subj'],a['unit']) for a in new))
A+=new
def pairs(X,only=None):
    ix=collections.defaultdict(set)
    for a in X:
        for g in {a['t'][k:k+9] for k in range(len(a['t'])-8)}: ix[g].add(a['i'])
    C=collections.Counter()
    for v in ix.values():
        if 2<=len(v)<=20:
            for p in itertools.combinations(sorted(v),2):
                if only is None or p[1]>=only: C[p]+=1
    o=[]
    for (i,j),c in C.items():
        a,b=A[i],A[j]
        if a['book']==b['book'] or (only and only<=i): continue
        if a['book']=='CMStory 유형서' and b['book'].startswith('스토리') and 0: continue
        r=difflib.SequenceMatcher(None,a['t'],b['t'],autojunk=False).ratio()
        if r>=.6: o.append((i,j,round(r,3),0))
    return o
LP=[]
for s in('공통수학1','공통수학2'): LP+=pairs([a for a in A if a['subj']==s and len(a['t'])>=12],base)
print('라이트 짝',len(LP))
# 과목이 다른 책끼리
ex={}
for a in A[:base]:
    if len(a['t'])>=25: ex.setdefault(a['t'],[]).append(a)
print('과목 다른데 완전 같은 글:',[(v[0]['subj'],v[0]['book'],v[0]['unit'],v[0]['no'],v[1]['subj'],v[1]['book'],v[1]['unit'],v[1]['no']) for v in ex.values() if len({x['subj'] for x in v})>1])
pickle.dump((A,P,LP,base),open('fin0.pkl','wb'))
for i,j,r,_ in sorted(LP,key=lambda x:-x[2]):
    if r<.86: continue
    a,b=A[i],A[j]; same=a['num']==b['num']
    print(i,j,r,'같은숫자' if same else '',a['subj'],a['book'],a['unit'],a['no'],'≡',b['book'],b['unit'],b['no'],'|',a['body'][:90],a['ans'][5:20],'/',b['ans'][5:20])
