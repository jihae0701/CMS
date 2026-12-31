# 뽑은 문제를 풀이 글을 뺀 앞부분끼리 우리 교재와 다시 대조
exec(open('show.py').read().split('for a in sys')[0])
import difflib
def cut(s): 
    m=re.search(r'일때|구하|라할때|값은|경우의수',s); return s
for a in sys.argv[1:]:
    q=P0[int(a[1:])]['q'] if a[0]=='P' and a[1:].isdigit() else ID[a]['q']
    q=re.sub(r'\[\s*\$?\d[^\]]*점\s*\]','¶',q); q=re.split(r'¶|①',q)[0]
    s=nz(q)[:400]; C=collections.Counter()
    for g in {s[m:m+4] for m in range(len(s)-3)}:
        for k,x in enumerate(()): pass
    o=[]
    G={s[m:m+4] for m in range(len(s)-3)}
    for x in X:
        t=x[1][:400]; h=sum(g in t for g in G)/max(1,len(G))
        if h>.3: o.append((round(difflib.SequenceMatcher(None,s,t,autojunk=False).ratio(),2),round(h,2),x[0][5],x[0][6],x[0][7],t[:150]))
    o.sort(reverse=True); print('##',a,s[:110]); [print('   ',*z) for z in o[:2]]
