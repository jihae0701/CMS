# 극한 화살표 앞뒤에 `를 하나씩: python3 mi2c_arrow.py 받은.hwpx 나갈.hwpx   ('n rarrow inf'·'x->0' → 'n `rarrow `inf'). 늘어난 만큼 수식 폭도 늘림
import sys,re,zipfile,html
def fix(t):
    if 'rarrow' not in t and '->' not in t: return t
    if 'lim' not in t and re.search(r'`{3,} *->',t): return t      # 함수를 바꾸는 표시(f(x) -> x+1)는 극한이 아님
    u=re.sub(r'[ `]*(?:\brarrow\b|(?<!-)->)[ `~]*(?=\S)',' `rarrow `',t)
    return u[1:] if u.startswith(' `rarrow') else u
if __name__=='__main__':
    esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    z=zipfile.ZipFile(sys.argv[1]); x=z.read('Contents/section0.xml').decode()
    R=re.compile(r'<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>(.*?)</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>',re.S)
    P={s:fix(s) for s in {html.unescape(m[1]) for m in R.finditer(x)}}; P={a:b for a,b in P.items() if a!=b}
    k=[0,0]
    def f(m):
        s=html.unescape(m[1])
        if s not in P: return m[0]
        q=m[0].replace('>'+m[1]+'</hp:script>','>'+esc(P[s])+'</hp:script>'); assert q!=m[0]; k[0]+=1
        d=(100 if 'lim' in s else 150)*max(0,P[s].count('`')-s.count('`')); k[1]+=d
        return re.sub(r'(<hp:sz width=")(\d+)',lambda g:g[1]+str(int(g[2])+d),q,count=1)
    y=R.sub(f,x); NEW={'>'+esc(n)+'</hp:script>' for n in P.values()}
    y=re.sub(r'<hp:p [^>]*>(?:(?!<hp:p ).)*?</hp:p>',lambda m:re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>','',m[0],flags=re.S) if any(h in m[0] for h in NEW) else m[0],y,flags=re.S)
    with zipfile.ZipFile(sys.argv[2],'w') as o:
        for i in z.infolist(): o.writestr(i,y.encode() if i.filename=='Contents/section0.xml' else z.read(i.filename),compress_type=i.compress_type)
    print('고친 수식',k[0],'늘어난 폭',k[1])
