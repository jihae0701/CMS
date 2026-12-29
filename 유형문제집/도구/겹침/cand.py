import pickle,re,difflib
A,P=pickle.load(open('pairs.pkl','rb'))
exec(open('rep.py').read().split("import difflib")[1].split("if m[0]")[0].replace('def D','import difflib\ndef D'))
lab=lambda a:f"{a['subj'][-2:]}|{a['book']}|{a['unit']}-{a['no']}"
def cl(t):
    t=re.sub(r'\{?figg1m_\d+\}?|x?14mm|개념대표문항|begin(cases|pmatrix|aligned)|end(cases|pmatrix|aligned)|cases|수식|유제','',t)
    t=t.replace('root','sqrt').replace('over','/').replace('neq','ne').replace('cdot','times').replace('bold','').replace('le0','<=0').replace('.','')
    return t
def an(s): return re.sub(r'정답|[^0-9ㄱ-ㅎ①-⑤/]','',s.split('ㄱ')[0] if 0 else s)
n=0;out=[]
for i,j,r,ej in sorted(P,key=lambda x:-x[2]):
    a,b=A[i],A[j]
    if a['num']==b['num'] and len(a['num'])>=2: continue
    x,y=cl(a['t']),cl(b['t']); nx,ny=re.sub(r'\D','',x),re.sub(r'\D','',y)
    r2=difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()
    pre=nx.startswith(ny) or ny.startswith(nx) or nx.endswith(ny) or ny.endswith(nx)
    aa,bb=an(a['ans']),an(b['ans']); sa=aa==bb and aa and aa not in '①②③④⑤'
    if (pre and r2>=.75 and min(len(nx),len(ny))>=1) or (sa and r2>=.88) or (r2>=.965):
        n+=1; print(i,j,r,round(r2,3),lab(a),'≡',lab(b),a['ans'][:18].replace('[정답]',''),'/',b['ans'][:18].replace('[정답]','')); print('    ',x[:40],'##',D(x,y)[:170])
print(n)
