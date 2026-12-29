# 해설이 섞인 시험지용: 책 문항의 한글 5글자 조각이 시험 문항에 얼마나 들어 있는지
import re,sys,glob
S=sys.argv[1]; han=lambda t:re.sub(r'[^가-힣]','',t); g=lambda h:{h[i:i+5] for i in range(len(h)-4)}; Q=[]
for k in sys.argv[2:]:
    for x in re.split(r'\n(?=\d+\. )','\n'+open(f'{S}/{k}.out',encoding='utf-8').read()):
        m=re.match(r'\n?(\d+)\.',x)
        if m: Q.append((k,int(m[1]),g(han(x))))
for f in sorted(glob.glob('/home/user/CMS/유형문제집/도구/g1m/v2/u*.txt')):
    for b in re.split(r'\n(?=#)','\n'+open(f,encoding='utf-8').read()):
        m=re.match(r'\n?#(\d+) (.*)\n',b)
        if not m: continue
        h=g(han(re.sub(r'\\[a-z]+|\{fig[^}]*\}','',b[m.end():]))); r=max((len(h&q[2])/max(1,len(h)),q[0],q[1]) for q in Q)
        if r[0]>.6 or '원문' in m[2]: print(m[1],m[2],'%.2f'%r[0],r[1:])
