import re,glob,pickle
def L(s):
    s=re.sub(r'<<(.*?)\|\|.*?>>',r'\1',s,flags=re.S); s=re.sub(r'\\(dfrac|tfrac)',r'\\frac',s)
    for _ in range(3): s=re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}',r'\1 over \2',s)
    s=re.sub(r'\\(?:p|s|tri|ang)(?=[A-Z{])','',s); s=re.sub(r'\\(begin|end)\{\w+\}','',s); s=s.replace('\\neq','ne '); s=re.sub(r'\{fig[^}]*\}|fig\S*png','',s); s=re.sub(r'\\overline',' bar ',s); s=re.sub(r'\\(left|right|!|,|;|:|quad|displaystyle|mathrm|text)','',s); s=s.replace('\\le','<=').replace('\\ge','>=').replace('\\',''); return s
I=[]
for f in sorted(glob.glob('/home/user/CMS/유형문제집/도구/g1m/u[0-9]*.txt')):
    s=open(f).read(); 
    for m in re.finditer(r'(?m)^##(\d+)\s*(.*?)\n(.*?)(?=^##\d|\Z)',s,re.S):
        q=L(m.group(3)); a=re.search(r'▶\s*(.*)',q); q=q.split('▶')[0]; q=re.sub(r'(?m)^= (.*)$',r'$\1$',q); q=q.replace('\n@','\n①').replace('[[','').replace(']]','')
        I.append(dict(subj='공통수학1',book='고1 모의고사 특강',unit=0,no=int(m.group(1)),seq=int(m.group(1)),sec='',q=q,ans='[정답] '+(a.group(1) if a else ''),sol='',multi=1,src=m.group(2).strip()))
pickle.dump(I,open('g1m2.pkl','wb')); print(len(I),I[8]['q'][:300])
