import sys
import difflib
exec(open('build.py').read().split("if __name__")[0]); S1=S; best1=best
FS=open('final.py').read(); exec(FS.split("# 라이트에서")[0].replace("A,P=pickle.load(open('pairs.pkl','rb'))","")); exec("def pairs"+FS.split("def pairs")[1].split("LP=[]")[0])
A=pickle.load(open('fin1.pkl','rb'))[0]
def D(x,y):
    return " ‖ ".join(f"{x[max(0,a-3):b+1]}→{y[max(0,c-3):d+1]}" for op,a,b,c,d in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if op!="equal")
def trim(q):
    c=re.split(r'\n(?:\s*\n){4,}',q); o=c[0]
    if len(o.strip())<12 and len(c)>1: o+='\n'+c[1]; c=c[1:]
    for x in c[1:]:
        if re.search(r'\(가\)|\(나\)|ㄱ\s*\.|ㄴ\s*\.|보\s*기',x) and '대표문제' not in x: o+='\n'+x
        else: break
    return re.split(r'\n[^\n]*(?:유형|개념 대표|대표\s*문[제항])\s*\n',o+'\n')[0] if len(o)>60 else o
for a in A:
    q0=a['q']; a['q']=trim(q0); prep(a); a['q']=q0; a['t']=cl(a['t']); a['num']=re.sub(r'\D','',a['t'])
def job(k):
    if k in('공통수학1','공통수학2'): X=[a for a in A if (a['subj']==k or a['i'] in gm) and len(a['t'])>=10]
    else: X=[a for a in A if a['subj']==k and len(a['t'])>=10]
    return pairs(X)
from multiprocessing import Pool
def f2(s): return re.sub(r'over|frac','/',s)
if __name__=='__main__':
    with Pool() as p: R=sorted({x for r in p.map(job,['공통수학1','공통수학2','대수','미적분Ⅱ']) for x in r})
    pickle.dump((A,R),open('again.pkl','wb'))
    Sx={tuple(sorted(x)) for x in S1}; n=0; print(len(R))
    for i,j,r,_ in sorted(R,key=lambda x:-x[2]):
        if (i,j) in Sx or (i,j) in excl: continue
        a,b=A[i],A[j]; sv=f2(val(a))==f2(val(b)) and val(a) not in('','(가)')
        if (a['num']==b['num'] and len(a['num'])>1 and r>=.62) or (sv and r>=.80):
            n+=1; print(i,j,r,'수같음' if a['num']==b['num'] else '','답같음' if sv else '',a['book'],a['unit'],a['no'],'≡',b['book'],b['unit'],b['no'],val(a)[:16],'/',val(b)[:16],'\n    ',a['t'][:40],'##',D(a['t'],b['t'])[:200])
    print(n)
