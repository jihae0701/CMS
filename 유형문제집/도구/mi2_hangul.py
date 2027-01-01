# 수식 속 한글·ㄱㄴ·㉠㉡을 수식 밖 글자로: python3 mi2_hangul.py 받은.hwpx 나갈.hwpx
import sys,re,zipfile,html,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eqmeasure import measure
K='[㈀-㋿ᄀ-ᇿ㄰-㆏가-힣]'
def split(t):
    """수식 글 → [('e',수식)|('t',글자)] (고칠 것 없으면 None)"""
    if not re.search(K,t): return None
    if 'cases' in t: return None      # 큰 중괄호 조건식 안의 한글은 그대로 둠(선생님 말씀)
    t=t.replace('{f(x) `dx + int _{0} ^{1} {f(x) `dx} ( BECAUSE ㉠)}','f(x) `dx + int _{0} ^{1} f(x) `dx ( BECAUSE ㉠)')
    m=re.fullmatch(r'(.*?)[ `]*(\()?[ ]*(because|BECAUSE)[ `]*('+K+r'(?:,[ `~]*'+K+r')*)(\))?',t)
    if m:
        o=[('e',m[1])] if m[1].strip() else []
        return o+([('t',' (' if o else '(')] if m[2] else [])+[('e',m[3]),('t',' '+re.sub(r',[ `~]*',', ',m[4])+(m[5] or ''))]
    m=re.fullmatch(r'('+K+r')([+\-])('+K+')',t)
    if m: return [('t',m[1]),('e',m[2]),('t',m[3])]
    m=re.fullmatch(r'(.*?)[ `~]*('+K+r'(?:,[ `~]*'+K+r')*)[ `]*',t)
    if m: return ([('e',m[1]),('t',' '+re.sub(r',[ `~]*',', ',m[2]))] if m[1].strip() else [('t',re.sub(r',[ `~]*',', ',m[2]))])
    raise SystemExit('모르는 꼴: '+t)
if __name__=='__main__':
    esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    z=zipfile.ZipFile(sys.argv[1]); x=z.read('Contents/section0.xml').decode(); n=0
    # M 3단원 50번: 넓이의 비가 분수 안에 글로 있던 것 → S_1, S_2
    R=re.compile(r'<hp:equation\b(?:(?!</hp:equation>).)*?</hp:equation>',re.S); scr=lambda e:html.unescape(re.search(r'<hp:script[^>]*>([^<]*)',e)[1])
    ids=[int(i) for i in re.findall(r'<hp:equation id="(\d+)"',x)]; nid=[max(ids)+1]
    sc={scr(e) for e in R.findall(x)}; SPL={t:split(t) for t in sc if '삼각형' not in t}; SPL={t:v for t,v in SPL.items() if v}
    al=sorted({t for t in SPL}|{b for v in SPL.values() for a,b in v if a=='e'}|{'S _{1}','S _{2}','{S _{1}} over {S _{2}}','rm OPR','rm OQP'}); w=dict(zip(al,measure(al)[0]))
    def mk(e,t,width=None,height=None,base=None):
        q=re.sub(r'(<hp:script[^>]*>)[^<]*',lambda m:m[1]+esc(t),e); q=re.sub(r'(<hp:equation id=")\d+',lambda m:m[1]+str(nid[0]),q,count=1); nid[0]+=1
        W=width or int(68.8*w[t][0]+311 if len(t)>4 else 68.8*w[t][0]+161)
        q=re.sub(r'(<hp:sz width=")\d+',lambda m:m[1]+str(W),q,count=1)
        if height: q=re.sub(r'(<hp:sz [^>]*?height=")\d+',lambda m:m[1]+str(height),q,count=1)
        if base: q=re.sub(r'(baseLine=")\d+',lambda m:m[1]+str(base),q,count=1)
        return q
    def f(m):
        global n
        e=m[0]; t=scr(e)
        if t not in SPL: return e
        n+=1; W=int(re.search(r'<hp:sz width="(\d+)"',e)[1]); o=''
        for k,v in SPL[t]:
            if k=='t': o+='<hp:t>'+v+'</hp:t>'; continue
            o+=mk(e,v,min(W,int(68.8*w[v][0]+311+150*v.count('`'))) if len(v)>4 else None)
        return o
    y=R.sub(f,x)
    a=[e for e in R.findall(y) if '삼각형' in scr(e)]
    if a:
        e=a[0]; i=y.index(e); j=y.rfind('<hp:t>라 하자. 점 </hp:t>',0,i); assert j>0 and i-j<6000; T=lambda s:'<hp:t>'+s+'</hp:t>'
        q=lambda t,h,b:mk(e,t,None,h,b)
        y=y[:i]+q('{S _{1}} over {S _{2}}',2411,71)+y[i+len(e):]
        y=y[:j]+T('라 하고, 두 삼각형 ')+q('rm OPR',1125,84)+T(', ')+q('rm OQP',1125,84)+T('의 넓이를 각각 ')+q('S _{1}',1350,84)+T(', ')+q('S _{2}',1350,84)+T('라 하자. 점 ')+y[j+len('<hp:t>라 하자. 점 </hp:t>'):]; n+=1
    def lp(m):
        return re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>','',m[0],flags=re.S)
    new=set(re.findall(r'<hp:equation id="(\d+)"',y))-set(map(str,ids))
    # 글자만 남은 문단까지: 앞뒤 본문이 달라진 문단의 줄 자리를 지움
    P=re.compile(r'<hp:p [^>]*>(?:(?!<hp:p ).)*?</hp:p>',re.S); old=set(P.findall(x)); y=P.sub(lambda m:lp(m) if m[0] not in old else m[0],y)
    with zipfile.ZipFile(sys.argv[2],'w') as o:
        for i in z.infolist(): o.writestr(i,y.encode() if i.filename=='Contents/section0.xml' else z.read(i.filename),compress_type=i.compress_type)
    left=sum(bool(re.search(K,scr(e)) and 'cases' not in scr(e)) for e in R.findall(y)); idl=re.findall(r'<hp:equation id="(\d+)"',y); print('고친 수식',n,'남은 한글',left,'번호 겹침',len(idl)-len(set(idl)))
