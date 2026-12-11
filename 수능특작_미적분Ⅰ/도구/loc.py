import re,sys
pats={'over': r'\bover\s+(?!\{)\S|(?<=[0-9A-Za-z)])\s+over\b','kor': r'[가-힣]','caret': r'\^(?!\{)\s*[0-9A-Za-z]','sub': r'_(?!\{)\s*[0-9A-Za-z]','PI':r'\bPI\b','nin':r'[0-9]nin','CAP':r'\b(CAP|CUP|SUBSET|SMALLINTER)\b','fglue':r'\{f\}\s*LEFT|\bf LEFT \( [^)]*\^'}
def bal(e):
    d=0
    for c in e:
        d+= c=='{'; d-= c=='}'
        if d<0: return False
    return d==0
i=sys.argv[1]
t=open('/tmp/claude-0/s/369925512117/scratchpad/w/um/m%s_dump.txt'%i).read()
for blk in re.split(r'(?=^#### )',t,flags=re.M):
    m=re.match(r'#### (\d+) (문제|해설)',blk)
    if not m: continue
    key=m.group(1)+('q' if m.group(2)=='문제' else 's')
    for e in re.findall(r'⟦(.*?)⟧',blk,re.S):
        ks=[k for k,p in pats.items() if re.search(p,e)]
        if 'kor' in ks and re.search(r'cases|pile',e): ks.remove('kor')
        if not bal(e) and not re.search(r'left\|\s*$|^\s*(it\s*)?(right|RIGHT)\s*\}|pile',e.strip()): ks.append('BRACE')
        if ks: print(key,'[%s]'%','.join(ks),e[:260].replace('\n',' '))
