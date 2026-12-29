# STEP 2 출처를 우리 다른 교재의 출처와 대조
import sys,re,glob,os,difflib,zipfile
from multiprocessing import Pool
sys.path.insert(0,'scr'); from stru import *
han=lambda t:re.sub(r'[^가-힣]','',re.sub(r'\$[^$]*\$|<\w+:','',t)); SR=r'(?:19|20)\d\d(?:년|학년도)[^/$\[\]<]{0,22}?\d+번'
def one(f):
    o=[]
    try: r=etree.fromstring(zipfile.ZipFile(f).read('Contents/section0.xml'))
    except Exception: return o
    cur=None
    for p in r.findall(H+'p'):
        if p.find('.//'+H+'endNote') is not None: cur=[]; o.append(cur)
        if cur is not None: cur.append(show(p))
    R=[]
    for c in o:
        t=' '.join(c); m=re.search(SR,t)
        if m: R.append((os.path.basename(f),m[0],han(t.replace(m[0],''))[:260]))
    return R
if __name__=='__main__':
    fs=[f for f in glob.glob('/home/user/CMS/**/*.hwpx',recursive=True) if 'SKYMATH' not in f]
    with Pool(4) as P: A=[x for r in P.imap_unordered(one,fs,8) for x in r]
    print(len(fs),len(A)); RG={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(35,46),8:(34,44),9:(46,60),10:(30,33)}
    for u,(a,b) in RG.items():
        _,G=groups(u)
        for n in range(a,b+1):
            t=re.split(r'<container:<rect:><rect:유형',' '.join(show(p) for p in G[n]))[0]; m=re.search(SR,t); h=han(t.replace(m[0],'') if m else t)[:260]
            c={}
            for f,s,x in A:
                if abs(len(x)-len(h))<.35*len(h)+8 and difflib.SequenceMatcher(None,h,x,False).quick_ratio()>.85 and (q:=difflib.SequenceMatcher(None,h,x,False).ratio())>.85: c.setdefault(re.sub(r'\s+',' ',s),[]).append(round(q,2))
            print(f'{u}-{n}',m and m[0],'|',{k:(max(v),len(v)) for k,v in c.items()})
