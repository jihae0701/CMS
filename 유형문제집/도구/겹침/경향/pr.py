import pickle,re,sys
J,SK,X,Y=pickle.load(open('/tmp/claude-0/s/143653487657/scratchpad/f7/sim.pkl','rb'))
def nz(s): return re.sub(r'[\s`~$]+|LEFT|RIGHT|(?<![a-zA-Z])(?:rm|it|bold)(?![a-z])|left(?=[({|])|right(?=[)}|])|itcdotsit','',s).replace('LEQ','le').replace('leq','le').replace('GEQ','ge').replace('geq','ge').replace('root','sqrt')
def yr(s): m=re.match(r'(20\d\d)',s); return m[1] if m else '2026'
def sc(s): return re.sub(r'.*[ _]','',re.sub(r'\s*$','',s))
JJ=[(z[0],yr(z[1]),z[1],nz(z[2]),z[2],z[3]) for z in J]; SS=[(a,b,nz(q),q) for a,b,q in SK]
ex={}
for _,y,s,_,_,_ in JJ: ex.setdefault(y,set()).add(s)
def pr(name,rx,no=None,show=2,n=170):
    h=[z for z in JJ if re.search(rx,z[3]) and not(no and re.search(no,z[3]))]; k=[z for z in SS if re.search(rx,z[2]) and not(no and re.search(no,z[2]))]
    c={y:len({z[2] for z in h if z[1]==y}) for y in sorted(ex)}
    print(f'■ {name}: 문항 {len(h)}, 시험 {c} | SKY {len(k)}: '+' '.join(z[0] for z in k)[:150])
    for z in h[:show]: print('    ',z[0],re.sub(r'\s+',' ',re.sub(r'LEFT|RIGHT|[`~$]','',z[4]))[:n])
print({y:len(v) for y,v in ex.items()})
