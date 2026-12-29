import re,zipfile,glob,os,html,pickle,unicodedata
from multiprocessing import Pool
from lxml import etree
H='{http://www.hancom.co.kr/hwpml/2011/paragraph}'
R='/home/user/CMS/유형문제집/'; S='/tmp/claude-0/s/143653487657/scratchpad/'
B={('공통수학1','CLIMATH(m) 본책'):R+'기본서/[0-9]*.hwpx',('공통수학1','CMStory 유형서'):R+'공통수학1/[01][0-9]_*.hwpx',('공통수학1','CLIMATH(c) 본책'):R+'CLIMATH_c/공통수학1/[0-9]*.hwpx',
('공통수학1','CLIMATH(c) 워크북'):R+'CLIMATH_c/공통수학1_워크북/*.hwpx',('공통수학1','CLIMATH(m) 워크북'):R+'CLIMATH_m/공통수학1_워크북/*사용자수정본.hwpx',('공통수학1','SKYMATH'):S+'skc/out/*.hwpx',
('공통수학2','CLIMATH(m) 본책'):R+'공통수학2/기본서/[0-9]*.hwpx',('공통수학2','CMStory 유형서'):R+'공통수학2/유형서/[01]*.hwpx',('공통수학2','CLIMATH(c) 본책'):R+'CLIMATH_c/공통수학2/[0-9]*.hwpx',
('공통수학2','CLIMATH(c) 워크북'):R+'CLIMATH_c/공통수학2_워크북/*.hwpx',('공통수학2','CLIMATH(m) 워크북'):R+'CLIMATH_m/공통수학2_워크북/CLIMATH(m)_공통수학2_워크북.hwpx',
('대수','CLIMATH(c) 본책'):R+'CLIMATH_c/대수/[0-9]*.hwpx',('대수','CLIMATH(m) 본책'):R+'CLIMATH_m/대수/[0-9]*.hwpx',('대수','CLIMATH(m) 워크북'):R+'CLIMATH_m/대수/워크북/*.hwpx',('대수','SKYMATH'):S+'sky/out/*.hwpx',
('대수','대수 실전 특강'):'TF',('미적분Ⅱ','CLIMATH(c) 본책'):R+'CLIMATH_c/미적분2/[0-9]*.hwpx',('미적분Ⅱ','CLIMATH(m) 본책'):R+'CLIMATH_m/미적분2/[0-9]*.hwpx',('미적분Ⅰ','SKYMATH'):S+'sk1/out/*.hwpx'}
TF=[S+'send_tf1227/2026_TF_겨울방학특강교재_대수_실전_1.등차수열과_등비수열원리합계삭제_및_추가_70완료.hwpx',S+'tfin/in/u2.hwpx',S+'tfin/in2/u3.hwpx',S+'send_tf1227/2026_TF_겨울방학특강교재_대수_실전_4.지수_50완료.hwpx']+glob.glob(S+'send_tf5/*.hwpx')+[S+'tfin/in2/u6.hwpx']+glob.glob(S+'send_tf7/*.hwpx')+glob.glob(S+'send_tf8/*.hwpx')+[S+'tfin/in2/u9.hwpx',S+'tfin/in2/u10.hwpx']
def txt(e):
    o=[]
    def w(x):
        if x.tag==H+'endNote' or x.tag in(H+'header',H+'footer',H+'shapeComment'): return
        if x.tag==H+'script': o.append(' $'+re.sub(r'\s+',' ',x.text or '')+'$ ');return
        if x.tag==H+'t': o.append(x.text or '')
        if x.tag==H+'pic': o.append('[그림]')
        for c in x:
            w(c)
            if x.tag==H+'t' and c.tail: o.append(c.tail)
        if x.tag==H+'p': o.append('\n')
    w(e); return ''.join(o)
def nte(e): return re.sub(r'\s+',' ',txt(e))
def go(a):
    (subj,book),unit,f=a; I=[]
    z=zipfile.ZipFile(f); seq=0
    for n in sorted((x for x in z.namelist() if re.match(r'Contents/section\d+\.xml',x)),key=lambda s:int(re.findall(r'\d+',s)[0])):
        r=etree.fromstring(z.read(n)); cur=None
        for p in r.findall(H+'p'):
            es=list(p.iter(H+'endNote'))
            if es:
                an=es[0].find('.//'+H+'autoNum'); seq+=1
                cur=dict(subj=subj,book=book,unit=unit,no=int(an.get('num')) if an is not None else 0,seq=seq,sec=n,q='',multi=len(es),ans='')
                sl=es[0].find(H+'subList'); t=''.join(txt(q) for q in list(sl)[:1]); cur['ans']=re.sub(r'\s+',' ',t)[:80]; cur['sol']=re.sub(r'\s+',' ',''.join(txt(q) for q in sl))[:1500]
                I.append(cur)
            if cur is not None and len(cur['q'])<2500: cur['q']+=txt(p)
    return I
if __name__=='__main__':
    J=[]
    for k,g in B.items():
        F=TF if g=='TF' else sorted(glob.glob(g.replace('(','[(]').replace(')','[)]')) or [x for x in glob.glob(os.path.dirname(g)+'/*.hwpx') if '워크북.hwpx' in x and '견본' not in x])
        F=[f for f in F if not re.search('사용자수정본|교체후보|추가문항|_1[25][0-9]|391번',os.path.basename(f)) or ('워크북' in f and k[1]=='CLIMATH(m) 워크북')]
        if g=='TF': J+=[(k,i,f) for i,f in enumerate(F,1)]
        else: J+=[(k,int(re.match(r'(\d+)',os.path.basename(f)).group(1)) if re.match(r'\d',os.path.basename(f)) else 0,f) for f in F]
    with Pool() as p: A=[x for I in p.map(go,J) for x in I]
    pickle.dump(A,open('items.pkl','wb'))
    from collections import Counter
    for k,v in Counter((a['subj'],a['book']) for a in A).items(): print(k,v,sorted({a['unit'] for a in A if (a['subj'],a['book'])==k}),'files',sum(j[0]==k for j in J))
