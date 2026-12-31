import pickle,re
Q=pickle.load(open('/tmp/claude-0/s/143653487657/scratchpad/ebs/pool2.pkl','rb'))
def g(name,pat,neg=None,mx=14,L=300):
    print('=====',name); c=0
    for i,x in enumerate(Q):
        q=re.sub(r'\s+',' ',x['q']); z=re.sub(r'[\s`~$]|it|LEFT|RIGHT|left|right|rm|\{|\}','',q)
        if re.search(pat,z) and not(neg and re.search(neg,z)):
            nr=x['near'][0] if x['near'] else (0,)*7
            print(i,x['id'],'|',re.sub(r'\$|LEFT|RIGHT|left|right|`|~','',q)[:L],'|답',x['a'][:16],'|',nr[0],nr[2],nr[3],nr[4]); c+=1
            if c>=mx: print('...'); break
