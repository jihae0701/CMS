import pickle,re,collections,difflib,itertools,unicodedata
A=pickle.load(open('items.pkl','rb'))+pickle.load(open('g1m.pkl','rb'))
G={'alpha':'α','beta':'β','gamma':'γ','theta':'θ','omega':'ω','pi':'π'}
def ne(s):
    s=s.lower(); s=re.sub(r'\b(left|right|rm|it|bold|roman|rmbold)\b','',s); s=re.sub(r'(left|right)(?=[\[\](){}|])','',s)
    s=re.sub(r'\brm(?=[a-z])','',s)
    s=s.replace('≤','<=').replace('≥','>=').replace('×','times'); s=re.sub(r'\bleq?\b|\bleqslant\b','<=',s); s=re.sub(r'\bgeq?\b','>=',s); s=re.sub(r'leq','<=',s); s=re.sub(r'geq','>=',s)
    s=re.sub(r'[_^]\{[\s{}_^`~]*\}|(?<=[\s}])[_^]\{\s*\}','',s); s=re.sub(r'\brarrow\b|->|→',' > ',s)
    s=re.sub(r'\bover\b|/',' / ',s); s=re.sub(r'\b(cdots|ldots|dots)\b|⋯|…','..',s); s=re.sub(r'\bprime\b',"'",s).replace('′',"'")
    s=re.sub(r"[\s`~{}$\\&]|_(?=\d*$)",'',s); s=s.replace('−','-').replace('*',''); return s
CH=re.compile(r'[①②]')
def prep(a):
    q=a['q']; q=re.split(r'\n\s*(?=[^\n]*(?:유형\s*\d|STEP|단원\s*(?:마무리|종합)|개념\s*\d|대표\s*문제))',q)[0] if len(q)>40 else q
    c=CH.search(q); body=q[:c.start()] if c and c.start()>15 else q
    body=re.sub(r'\[출처\].*|20\d\d(년|학년도)[^\n]{0,40}(번|\])(\s*\[\d점\])?|\[\s*\$?\d(\.\d)?\$?\s*점\s*\]','',body)
    z=[m.end() for m in re.finditer(r'구하시오|구하여라|고르시오|\?|서술하시오|증명하시오|보이시오|나타내시오|푸시오',body) if m.end()>12]
    if z and not re.search(r'\(가\)|\(나\)|ㄱ\.|보\s*기',body[z[-1]:]): body=body[:z[-1]]
    E=[ne(e) for e in re.findall(r'\$(.*?)\$',body)]; a['E']=[e for e in E if e]
    t=re.sub(r'\$(.*?)\$',lambda m:ne(m.group(1)),body); t=re.sub(r"[\s.,()\[\]~`·:?'“”\"]|\(단,?|최지혜|수식입니다\.?|그림",'',t)
    t=re.sub(r'만족(하는|시키는|할|시킬)',r'만족',t); t=re.sub(r'(구하시오|구하여라|의값은|값은|것은)$','',t); a['t']=t[:900]; a['body']=re.sub(r'\s+',' ',body).strip()
    a['num']=re.sub(r'[^0-9]','',t)
for i,a in enumerate(A): prep(a); a['i']=i
P=[]
for s in {a['subj'] for a in A}:
    X=[a for a in A if a['subj']==s and len(a['t'])>=12]
    ix=collections.defaultdict(set)
    for a in X:
        for g in {a['t'][k:k+9] for k in range(len(a['t'])-8)}: ix[g].add(a['i'])
    C=collections.Counter()
    for g,v in ix.items():
        if 2<=len(v)<=14:
            for p in itertools.combinations(sorted(v),2): C[p]+=1
    for (i,j),c in C.items():
        a,b=A[i],A[j]
        if a['book']==b['book']: continue
        m=min(len(a['t']),len(b['t']))
        if c<max(3,.25*(m-8)*.6): continue
        r=difflib.SequenceMatcher(None,a['t'],b['t'],autojunk=False).ratio()
        ea,eb=collections.Counter(a['E']),collections.Counter(b['E']); inter=sum((ea&eb).values()); ej=inter/max(1,max(sum(ea.values()),sum(eb.values())))
        if r>=.6 or ej>=.7: P.append((i,j,round(r,3),round(ej,2)))
pickle.dump((A,P),open('pairs.pkl','wb'))
h=collections.Counter((min(int(r*20),20)/20,ej>=.99) for _,_,r,ej in P); print(len(P)); 
for k in sorted(h): print(k,h[k])
