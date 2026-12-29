import re,glob,json,os,sys
D='/tmp/claude-0/s/143653487657/scratchpad/ns1/t/'
HEAD=re.compile(r'^\[20\d\d년 [^\]]*고사 [^\]]*\]$'); 
WR=re.compile(r'^\s*[\[<(〈]?\s*(논술형|서답형|서술형|주관식|단답형)[^\n]{0,12}')
CIRC='①②③④⑤'
def split(t):
    L=[l for l in t.split('\n') if l.strip()]
    its=[];cur=[]
    A=sum(bool(HEAD.match(l)) for l in L)>8
    if A:
        for l in L:
            if HEAD.match(l) :
                if '정답' in l: continue
                if cur: its.append(cur)
                cur=[]
            else: cur.append(l)
        its.append(cur); its=its[1:]
    else:
        for l in L:
            if WR.match(l) and cur: its.append(cur);cur=[]
            cur.append(l)
            if re.search('⑤ *\\S',l) and '정답' not in l: its.append(cur);cur=[]
        if cur: its.append(cur)
    return its
def clean(it):
    ans='';o=[]
    for l in it:
        m=re.match(r'^\s*\[?정답\]?\s*(.*)$',l) or re.match(r'^\s*답\.\s*(.+)$',l) or re.match(r'^\s*([①-⑤])\s*$',l)
        if m and not ans: ans=m.group(1).strip();continue
        o.append(l)
    return '\n'.join(o),ans
out=[]
if __name__=='__main__':
    for f in sorted(glob.glob(D+'*.txt')):
        k=os.path.basename(f)[:-4]; its=split(open(f).read())
        r=[]
        for it in its:
            q,a=clean(it)
            if re.search(r'구하|\?|서술|풀',q): r.append((q,a))
        print(k,len(r),'정답없음',sum(not a for q,a in r))
        for i,(q,a) in enumerate(r,1): out.append(dict(id=f'{k}-{i}',src=k,q=q,ans=a))
    json.dump(out,open(D+'../items.json','w'),ensure_ascii=False,indent=1)
