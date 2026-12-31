exec(open('show.py').read().split('for a in sys')[0])
def L():
    for i,p in enumerate(P0): yield 'P%d'%i,p['q'],p['ans']
    for z in Q: yield z['id'],z['q'],z['a']
A=[(i,re.sub(r'[\s`~$]|LEFT|RIGHT|left|right|rm|it','',q)[:700],q,a) for i,q,a in L()]
def f(t,rx,neg=None,mx=14):
    r=[(i,q,a) for i,z,q,a in A if re.search(rx,z) and not(neg and re.search(neg,z))]; print('=====',t,len(r))
    for i,q,a in r[:mx]: print(i,'|',c(q,210),'|',c(a,14))
