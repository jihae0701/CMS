# 수식 속 ` 줄이기: python3 mi2c_tick.py 받은.hwpx 나갈.hwpx [--lim]  (--lim: 화살표 앞뒤 `n `rarrow `inf`는 하나씩 남김) (규칙은 clean). 폭은 뺀 ` 하나에 150씩 줄임(KaTeX로 잰 폭+250보다는 좁히지 않음)
import sys,re,zipfile,html; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eqmeasure import measure
FN=r'(?:sin|cos|tan|sec|csc|cot|ln|log)'
LIM='--lim' in sys.argv
OPN=r'(?:(?:LEFT|left)?[ ]*[|(\[]|[A-Za-z0-9{\\])'
def clean(t):
    """남기는 `: ① sin·cos·tan·sec·csc·cot·ln·log (지수·밑 포함) 뒤 각·진수 앞에 1개 ② dx·dt 따위 앞에 1개. 나머지는 모두 뺌"""
    if not t.strip('` '): return t
    if LIM:      # 1~5단원: 화살표·넓은 빈칸·조건식 줄 맞춤·로마 글자 뒤 함수를 살림
        t=re.sub(r'(?<=[A-Za-z0-9}])(?:[ ]*`[` ]*(?:rarrow|->)[` ]*|[ ]*(?:rarrow|->)[ ]*`[` ]*)(?=[\w{\-+(])',' ¤rarrow ¤',t)
        t=re.sub(r'(?i)\b(therefore|because)[ ]*`[ ]*`[` ]*',r'\1 ~',t)
        t=re.sub(r'(?<=[\w}])[ ]*`[ ]*`[` ]*(?=(?i:therefore|because)\b)',' ~~ ',t)
        t=re.sub(r'(?<!log)(?<!ln)(?<=[\w})|])(?<!log _\{\d\})[ ]*`[ ]*`[` ]*(?=(?:LEFT|left)?[ ]*\()',' ~',t)
        t=re.sub(r',[ ]*`[ ]*(?=[\w{\-])',',~',t); t=re.sub(r'(overline[ ]*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})[ ]*`[` ]*(?='+FN+r'\b)',r'\1 ¤',t)
        if 'cases' in t: t=re.sub(r'(?<=[#{}a-z0-9])(`{4,})(?=[^`]*?&)',lambda k:'~'*(len(k[1])//4),t)
        t=re.sub(r'(?<=alpha|theta)[ ]*`[` ]*(?='+FN+r'\b)',' ¤',re.sub(r'(?<=beta)[ ]*`[` ]*(?='+FN+r'\b)',' ¤',t))
        t=re.sub(r'(?<=[\w}])[ ]*`[` ]*:[` ]*|(?<=[\w}]):`[` ]*','¤:¤',t)
    # 남길 자리 표시
    u=re.sub(r'[ ]*`[` ]*(?=d[a-z]\b(?![ ]*\}[ ]*over))',' ¤',re.sub(r'`(`| )*(?=\s*$)','',re.sub(r',[ ]*`[ ]*`[` ]*(?=\S)',',~',t)))
    u=re.sub(r'(\b(?:rm )?'+FN+r'(?:[ ]*(?:\^|_)[ ]*(?:\{[^{}]*\}|[A-Za-z0-9]))?\}?)[ ]*`[` ]*(?=[A-Za-z0-9{(|\[]|LEFT|left)',r'\1 ¤',u)
    u=re.sub(r'(?<![A-Za-z\\])([a-z])[ ]*`[` ]*(?='+FN+r'\b)',r'\1 ¤',u)      # 글자 바로 뒤 함수(x`ln x)
    u=re.sub(r'(\{|=|^)[ ]*¤(?=d[a-z])',r'\1 ',u)      # 묶음 첫머리·등호 뒤 dx는 붙일 까닭이 없음
    u=u.replace('`',' '); u=re.sub(r' {2,}',' ',u); u=u.replace("¤",'`').strip()
    u=re.sub(r"\b([A-Za-z]) '",r"\1'",u)
    if LIM: u=re.sub(r' +,',',',u)
    return re.sub(r'((?:=|<|>|\b(?:leq?|geq?|LEQ|GEQ)\b) *)-',lambda k:(k[1] if k[1].endswith(' ') else k[1]+' ')+'it -',u)

z=zipfile.ZipFile(sys.argv[1]); x=z.read('Contents/section0.xml').decode(); esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
R=re.compile(r'<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script[^>]*>(.*?)</hp:script>(?:(?!</hp:equation>).)*?</hp:equation>',re.S)
S={html.unescape(m[1]) for m in R.finditer(x)}; P={s:clean(s) for s in S if clean(s)!=s and re.sub(' ','',clean(s))!=re.sub(' ','',s)}
al=sorted(set(P)|set(P.values())); r,_=measure(al); w={s:q for s,q in zip(al,r)}; bad=[s for s in al if w[s][3]]; print('바뀔 식',len(P),'못 잰',bad[:9],len(bad))
k=[0,0]; Q=set()
def f(m):
    s=html.unescape(m[1])
    if s not in P: return m[0]
    n=P[s]; k[0]+=1; q=m[0].replace('>'+m[1]+'</hp:script>','>'+esc(n)+'</hp:script>'); assert q!=m[0]
    W=int(re.search(r'<hp:sz width="(\d+)"',q)[1]); a,b=(w[s][0],w[n][0]) if not(w[s][3] or w[n][3]) else (1,1); g=s.count('`')-n.count('`'); N=max(W-150*g,min(W,int(68.8*b+61)+250) if b!=1 else 0); Q.add(m.start()); k[1]+=W-N
    return re.sub(r'(<hp:sz width=")\d+',r'\g<1>%d'%N,q,count=1)
x0=x; y=R.sub(f,x)
# 바뀐 수식이 든 문단의 저장된 줄 자리는 지워 한글이 다시 잡게 함
def lp(m):
    return re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>','',m[0],flags=re.S) if any(h in m[0] for h in NEW) else m[0]
NEW={'>'+esc(n)+'</hp:script>' for n in P.values()}; y=re.sub(r'<hp:p [^>]*>(?:(?!<hp:p ).)*?</hp:p>',lp,y,flags=re.S)
o=zipfile.ZipFile(sys.argv[2],'w')
for i in z.infolist(): o.writestr(i,y.encode() if i.filename=='Contents/section0.xml' else z.read(i.filename),compress_type=i.compress_type)
o.close(); print('고친 수식',k[0],'줄어든 폭 합',k[1],'`',sum(html.unescape(m[1]).count('`') for m in R.finditer(x)),'→',sum(html.unescape(m[1]).count('`') for m in R.finditer(y)))
