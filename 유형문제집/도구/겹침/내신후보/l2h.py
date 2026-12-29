# LaTeX(후보 자료) -> 한글 수식 스크립트(수식 약속대로)
import re
TOK=re.compile(r'\\[a-zA-Z]+|\\.|\d+(?:\.\d+)?|\S')
SYM={'le':'leq','ge':'geq','leq':'leq','geq':'geq','ne':'!=','times':'times','therefore':'therefore','angle':'angle','pm':'PLUSMINUS','cap':'cap',
 **{k:k for k in 'alpha beta gamma delta theta pi'.split()}}
REL={'=','<','>','leq','geq','!='}
class P:
    def __init__(s,t): s.t=[x for x in TOK.findall(t) if x not in('\\left','\\right')]; s.i=0
    def pk(s): return s.t[s.i] if s.i<len(s.t) else None
    def nx(s): s.i+=1; return s.t[s.i-1]
    def arg(s):
        k=s.nx()
        if k=='{': return s.seq('}')
        if k[0].isdigit() and len(k)>1: s.i-=1; s.t[s.i]=k[1:]; return k[0]
        if k=='\\mathrm': return s.rm()
        s.i-=1; return s.join([s.atom()])
    def rm(s):
        k=s.nx()
        if k!='{': return 'rm '+k
        o=''
        while s.pk()!='}': o+=s.nx()
        s.nx(); return 'rm '+o
    def atom(s):
        k=s.nx()
        if k=='{':
            g=s.seq('}'); return ('{it}','c') if not g else (g,'p')
        if k in('\\left','\\right'): return s.atom()
        if k=='(':
            g=s.seq(')'); return (f'LEFT ( {g} RIGHT )','c') if 'over' in g else (f'({g})','p')
        if k=='\\{': return (f"LEFT {{ {s.seq(chr(92)+'}')} RIGHT }}",'c')
        if k=='|': return (f"left| {s.seq('|')} right|",'c')
        if k=='\\langle': return (f"LEFT < {s.seq(chr(92)+'rangle')} RIGHT >",'c')
        if k=='\\frac': a=s.arg(); b=s.arg(); return ('{%s} over {%s}'%(a,b),'c')
        if k=='\\sqrt': return ('sqrt {%s}'%s.arg(),'c')
        if k=='\\overline': return ('overline {%s}'%s.arg(),'o')
        if k=='\\bar': return ('bar {%s}'%s.arg(),'c')
        if k=='\\mathrm': return (s.rm(),'r')
        if k in'^_':
            if s.pk()=='\\circ': s.nx(); return ('°','c')
            if s.pk()=='{' and s.t[s.i+1]=='\\circ': s.i+=3; return ('°','c')
            return (k+'{%s}'%s.arg(),'c')
        if k=='\\cdots': return ('CDOTS','c')
        if k==',': return (',~','p')
        if k=='\\ ': return ('~','p')
        if k=='\\,': return ('`','p')
        if k=='\\\\': return ('#','p')
        if k=='\\begin':
            assert s.t[s.i:s.i+7]==list('{cases}'); s.i+=7; g=s.seq('\\end'); s.i+=7; return ('{cases{%s}}'%g,'c')
        if k[0]=='\\': return (SYM[k[1:]],'c')
        return (k,'p')
    def seq(s,end=None):
        A=[]
        while s.i<len(s.t):
            if s.pk()==end: s.nx(); return s.join(A)
            if s.pk()=='\\right' and end==')' : s.nx(); continue
            A.append(s.atom())
        assert end is None,(end,s.t); return s.join(A)
    def join(s,A):
        o=''; pr=None
        for j,(t,k) in enumerate(A):
            if t=='-' and pr and pr[0] in REL: t,k='it-','c'
            if t=='CDOTS' and pr and pr[0]=='+': t='it CDOTS it'
            if k=='c' and t[:2]=='^{' and pr and pr[1]=='o': o=o[:-len(pr[0])]+'{'+pr[0]+'}'+t; pr=(t,k); continue
            if k=='r':
                rest=''.join(x if y!='r' else '\0' for x,y in A[j+1:]).split('\0')[0]
                rest=re.sub(r'overline \{rm \w+\}|\b(leq|geq|times|over|sqrt|LEFT|RIGHT|left|right|therefore|angle|alpha|beta|pi|it)\b','',rest)
                if re.search('[a-z]',rest): t+=' it'
            if pr and (k!='p' or pr[1]!='p') and pr[0] not in('~','(',',~','`'): o+=' '
            o+=t; pr=(t,k)
        o=re.sub(r'  +',' ',o); o=re.sub(r'it- (?=[\w{])','it-',o); o=o.replace('!=','! =') if re.search(r'\d!=',o) else o; return o.replace(' ,~',',~').replace(',~~',',~')
def conv(t): return P(t).seq().strip()
def text(s):   # 글 전체: $...$만 바꿈
    q=s.split('$'); assert len(q)%2,s
    return '$'.join(conv(x) if i%2 else x for i,x in enumerate(q))
if __name__=='__main__':
    for x in [r'\frac12ab=2\sqrt3',r'\overline{\mathrm{BD}}^2+\overline{\mathrm{DG}}^2=-1',r'x<-1',r'\left(\frac ba+\frac ab\right)^2=\left(\frac{16}{4\sqrt3}\right)^2=\frac{16}3',r'\mathrm B\left(-\frac t2,t+3\right)',r'{}_9\mathrm C_2=36',r'\{P(x)-x\}^2',r'|\alpha|-|\beta|',r'\begin{cases}|x-a|<b\\x^2-4x-5\le0\end{cases}',r'\angle\mathrm{B}=90^\circ',r'\therefore\ a=-\frac38',r'\langle x-1,\ x^2+2x+3\rangle',r'a_1+a_2+\cdots+a_6',r'1,2,\cdots,7',r'\mathrm{ABCD-EFGH}',r'(1-2i+z)^2<0',r'\mathrm A(-1,0)',r'|a||x|-|a||x+25|\le5a',r'2^{103}=2^3\times(2^4)^{25}']: print(x,' => ',conv(x))
