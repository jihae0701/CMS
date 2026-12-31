# 모자란 유형 추천 1을 8문제 넣고(2·4·5·9단원) 추천한 48문제를 뺌(3·5·6·9단원): python3 mod3.py → f8/out/{02,03,04,05,06,09}.hwpx, f8/map.json(옛 번호→새 번호, 뺀 것은 없음)
import sys; SHOW='show' in sys.argv; sys.argv=['x']
sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr','/home/user/CMS/유형문제집/도구/겹침/내신후보']
from list import *
sys.path.insert(0,'/home/user/CMS/유형문제집/도구/겹침/내신후보')
from eqmeasure import measure
from collections import Counter
from swappic import resize_pic
import l2h
G_='/home/user/CMS/유형문제집/도구/그림/'; TW=json.load(open(G_+'sky_widths.json'))
OUT={3:[7,13,22,36,42,75,77,78,82,83,84,94,96,97,100,113,114],5:[15,50,53,86,87],6:[87,88,89,90],9:[66,71,87,88,89,90,91,93,95,96,97,98,100,101,102,105,108,109,112,117,118,119]}
# 새 문제: 이름: (단원, 뒤에 넣을 번호, 조각, 답, 풀이). 조각 P 글, B 조건 상자, V 보기 상자, C 선택지, F 그림, T 새 유형 제목
C5=lambda *a:('C',a)
NEW={
'A':(2,41,[('P','최고차항의 계수가 양수인 다항식 $f(x)$가 모든 실수 $x$에 대하여'),('P','$\\{f(x)\\}^3=9x^2f(x)+36x^2+36x+8$'),('P','을 만족시킬 때, [보기]에서 옳은 것만을 있는 대로 고른 것은?'),('V',['ㄱ. $f(x)$를 $x$로 나눈 나머지는 $2$이다.','ㄴ. $f(x)$의 최고차항의 계수는 $3$이다.','ㄷ. $\\{f(x)\\}^3$을 $x(x-1)$로 나눈 나머지는 $117x+8$이다.']),C5('ㄱ','ㄱ, ㄴ','ㄱ, ㄷ','ㄴ, ㄷ','ㄱ, ㄴ, ㄷ')],'⑤',
 ['$f(x)$의 차수를 $n$이라 하면 주어진 식의 좌변의 차수는 $3n$, 우변의 차수는 $n+2$이므로 $3n=n+2$에서 $n=1$','따라서 $f(x)=ax+b$ $(a>0)$로 놓을 수 있다.','$x^3$의 계수를 비교하면 $a^3=9a$이고, $a>0$이므로 $a=3$','상수항을 비교하면 $b^3=8$에서 $b=2$이므로 $f(x)=3x+2$','이때 $(3x+2)^3=9x^2(3x+2)+36x^2+36x+8$이 성립한다.','ㄱ. $f(0)=2$이므로 나머지는 $2$이다. (참)','ㄴ. 최고차항의 계수는 $3$이다. (참)','ㄷ. 나머지를 $px+q$라 하면 $q=\\{f(0)\\}^3=8$, $p+q=\\{f(1)\\}^3=125$에서 $p=117$이므로 나머지는 $117x+8$이다. (참)','따라서 옳은 것은 ㄱ, ㄴ, ㄷ이다.']),
'B':(4,55,[('P','최고차항의 계수가 $1$인 이차함수 $f(x)$가 다음 조건을 만족시킬 때, $f(3)$의 값은?'),('B',['(가) 방정식 $f(x)=2$는 서로 다른 두 실근을 갖고, 두 근의 곱은 $3$이다.','(나) 방정식 $f(x)=2x+3$의 두 근의 차가 $2\\sqrt2$이다.']),C5(*'$16$ $20$ $24$ $28$ $32$'.split())],'⑤',
 ['(가)에서 방정식 $f(x)-2=0$의 두 근의 곱이 $3$이므로 $f(x)-2=x^2+ax+3$, 즉 $f(x)=x^2+ax+5$로 놓을 수 있다.','서로 다른 두 실근을 가지므로 $a^2-12>0$  …… ㉠','(나)에서 $x^2+ax+5=2x+3$, 즉 $x^2+(a-2)x+2=0$의 두 근의 차가 $2\\sqrt2$이므로','$(a-2)^2-4\\times2=(2\\sqrt2)^2$, $(a-2)^2=16$','따라서 $a=6$ 또는 $a=-2$이고, ㉠에서 $a=6$','$f(x)=x^2+6x+5$이므로 $f(3)=9+18+5=32$']),
'C':(4,64,[('P','어떤 학생이 계수가 실수인 이차방정식을 푸는데 $x$의 계수를 잘못 보고 풀었더니 한 근이 $3+\\sqrt2i$이었고, 상수항을 잘못 보고 풀었더니 한 근이 $\\sqrt2-5i$이었다. 이 이차방정식의 올바른 두 근을 $\\alpha$, $\\beta$라 할 때, $\\alpha^2+\\beta^2$의 값을 구하시오. (단, $x^2$의 계수는 바르게 보았고, $i=\\sqrt{-1}$이다.)')],'$-14$',
 ['계수가 실수이므로 잘못 보고 푼 두 이차방정식의 나머지 한 근은 각각 $3-\\sqrt2i$, $\\sqrt2+5i$이다.','$x$의 계수를 잘못 보고 풀었을 때 상수항은 바르게 보았으므로','$\\alpha\\beta=(3+\\sqrt2i)(3-\\sqrt2i)=9+2=11$','상수항을 잘못 보고 풀었을 때 $x$의 계수는 바르게 보았으므로','$\\alpha+\\beta=(\\sqrt2-5i)+(\\sqrt2+5i)=2\\sqrt2$','따라서 $\\alpha^2+\\beta^2=(\\alpha+\\beta)^2-2\\alpha\\beta=8-22=-14$']),
'D':(5,55,[('P','최고차항의 계수가 $1$인 이차함수 $f(x)$가 있다. $x$에 대한 방정식'),('P','$f(x)\\{f(x)+\\frac14f(t)\\}=0$'),('P','의 서로 다른 실근의 개수가 $3$이 되도록 하는 모든 실수 $t$의 값이 $-3$, $7$일 때, $f(0)$의 값은?'),C5(*'$-2$ $-1$ $0$ $1$ $2$'.split())],'②',
 ['$f(x)=0$ 또는 $f(x)=-\\frac14f(t)$','$f(x)=(x-p)^2-q$라 하자. 서로 다른 실근의 개수가 $3$이려면 두 방정식 중 하나는 서로 다른 두 실근을, 다른 하나는 중근을 가져야 한다.','(ⅰ) $f(x)=0$이 중근을 갖는 경우, $q=0$이므로 $-\\frac14f(t)>0$에서 $f(t)<0$이다. 그런데 $f(t)=(t-p)^2\\geq0$이므로 이를 만족시키는 $t$의 값은 없다.','(ⅱ) $f(x)=-\\frac14f(t)$가 중근을 갖는 경우, $q>0$이고 $-\\frac14f(t)=-q$에서 $f(t)=4q$','즉, $(t-p)^2=5q$의 두 근이 $-3$, $7$이므로 $p=\\frac{-3+7}2=2$, $5q=(7-2)^2=25$에서 $q=5$','따라서 $f(x)=(x-2)^2-5$이므로 $f(0)=4-5=-1$']),
'E':(5,59,[('P','이차항의 계수가 $1$인 이차함수 $f(x)$와 일차항의 계수가 $3$인 일차함수 $g(x)$가 다음 조건을 만족시킬 때, $f(7)$의 값은?'),('B',['(가) $f(0)+g(0)=f(6)+g(6)=8$','(나) 함수 $y=f(x)-g(x)$의 그래프가 $x$축과 접한다.']),C5(*'$-8$ $-4$ $4$ $8$ $12$'.split())],'④',
 ['$f(x)+g(x)$는 이차항의 계수가 $1$인 이차식이고, (가)에서 $x=0$, $x=6$일 때의 값이 모두 $8$이므로','$f(x)+g(x)=x(x-6)+8=x^2-6x+8$','$g(x)=3x+c$라 하면 $f(x)=x^2-9x+8-c$이므로','$f(x)-g(x)=x^2-12x+8-2c$','(나)에서 이차방정식 $x^2-12x+8-2c=0$의 판별식을 $D$라 하면','$\\frac D4=36-(8-2c)=0$에서 $c=-14$','따라서 $f(x)=x^2-9x+22$이므로 $f(7)=49-63+22=8$']),
'F':(5,72,[('P','서로 다른 두 정수 $p$, $q$에 대하여 이차함수 $f(x)=(x-p)(x-q)+\\frac54$가 다음 조건을 만족시킨다. 함수 $f(x)$의 최솟값이 $1$일 때, $f(5)$의 값을 구하시오.'),('B',['$n\\leq x\\leq n+2$에서 함수 $f(x)$의 최댓값과 최솟값의 곱이 $f(n)\\times f(n+2)$의 값과 같지 않도록 하는 모든 자연수 $n$의 값은 $1$, $2$이다.'])],'$\\frac{29}4$',
 ['이차함수 $y=f(x)$의 그래프의 축의 방정식은 $x=\\frac{p+q}2$이고, $f(x)$의 최솟값은 $-\\frac{(p-q)^2}4+\\frac54$이다.','최솟값이 $1$이므로 $(p-q)^2=1$','$\\frac{p+q}2=m$이라 하면 $f(x)=(x-m)^2+1$','$m\\leq n$ 또는 $m\\geq n+2$이면 최댓값과 최솟값은 $f(n)$, $f(n+2)$이므로 두 값의 곱이 같다.','$n<m<n+2$이면 최솟값은 $1$이고 $f(n)>1$, $f(n+2)>1$이므로 두 값의 곱은 같지 않다.','즉, $n<m<n+2$를 만족시키는 자연수 $n$이 $1$, $2$뿐이다.','$p$, $q$는 정수이고 $(p-q)^2=1$에서 $p+q$는 홀수이므로 $m$은 정수가 아니고, $1<m<3$, $2<m<4$에서 $2<m<3$','따라서 $m=\\frac52$이므로 $f(5)=(5-\\frac52)^2+1=\\frac{29}4$']),
'G':(5,76,[('T','06','이차함수의 그래프와 직선이 만드는 도형의 넓이'),('P','그림과 같이 이차함수 $y=-x^2+2$의 그래프와 직선 $y=x+k$가 만나는 두 점을 각각 $\\mathrm A$, $\\mathrm B$라 하고, 두 점 $\\mathrm A$, $\\mathrm B$에서 $x$축에 내린 수선의 발을 각각 $\\mathrm{A}_1$, $\\mathrm{B}_1$, 직선 $y=x+k$와 $x$축이 만나는 점을 $\\mathrm C$라 하자.'),('F','skc5_77n.png'),('P','두 삼각형 $\\mathrm{ACA}_1$, $\\mathrm{BCB}_1$의 넓이를 각각 $S_1$, $S_2$라 하자. $S_1=S_2$일 때, $S_1+S_2$의 값은? (단, $k$는 상수이다.)'),C5('$\\frac74$','$\\frac83$','$3$','$\\frac72$','$\\frac{16}3$')],'①',
 ['두 점 $\\mathrm A$, $\\mathrm B$의 $x$좌표를 각각 $\\alpha$, $\\beta$ $(\\alpha>\\beta)$라 하면 $\\alpha$, $\\beta$는 이차방정식 $-x^2+2=x+k$, 즉 $x^2+x+k-2=0$의 두 근이므로','$\\alpha+\\beta=-1$, $\\alpha\\beta=k-2$','점 $\\mathrm C$의 $x$좌표는 $-k$이고, 직선 $y=x+k$의 기울기가 $1$이므로 두 삼각형 $\\mathrm{ACA}_1$, $\\mathrm{BCB}_1$은 직각이등변삼각형이다.','$S_1=S_2$이면 두 삼각형은 합동이므로 점 $\\mathrm C$는 선분 $\\mathrm{A}_1\\mathrm{B}_1$의 중점이다.','즉, $-k=\\frac{\\alpha+\\beta}2=-\\frac12$에서 $k=\\frac12$','$(\\alpha-\\beta)^2=(\\alpha+\\beta)^2-4\\alpha\\beta=1-4\\times(-\\frac32)=7$','두 삼각형의 직각을 낀 변의 길이는 모두 $\\frac{\\alpha-\\beta}2$이므로','$S_1+S_2=2\\times\\frac12\\times(\\frac{\\alpha-\\beta}2)^2=\\frac{(\\alpha-\\beta)^2}4=\\frac74$']),
'H':(9,83,[('P','월요일부터 금요일까지 총 $5$일 동안 진행되는 스포츠 주간에 서로 다른 네 종목 $\\mathrm A$, $\\mathrm B$, $\\mathrm C$, $\\mathrm D$를 활동하기 위한 스포츠 활동 신청서가 있다. 매일 서로 다른 두 종목씩 하루도 빠짐없이 활동하도록 다음 규칙에 따라 스포츠 활동 신청서를 작성하는 경우의 수는? (단, 종목을 신청하는 순서는 고려하지 않는다.)'),('B',['(가) 각 종목은 $2$일 또는 $3$일을 선택하여 활동한다.','(나) 종목 $\\mathrm A$와 종목 $\\mathrm B$는 하루만 같은 요일에 활동한다.']),C5(*'$600$ $840$ $1020$ $1200$ $1440$'.split())],'③',
 ['두 종목 $\\mathrm A$, $\\mathrm B$를 함께 활동하는 요일을 정하는 경우의 수는 $5$이다.','남은 $4$일 중 $\\mathrm A$, $\\mathrm B$를 활동하는 날은 각각 $1$일 또는 $2$일이고, 서로 겹치지 않는다.','(ⅰ) $\\mathrm A$, $\\mathrm B$를 각각 $1$일씩 더 활동하는 경우','요일을 정하는 경우의 수는 $4\\times3=12$이고, 남은 $2$일은 $\\mathrm C$, $\\mathrm D$를 함께 활동한다. 또 $\\mathrm A$, $\\mathrm B$를 활동하는 $2$일에 각각 $\\mathrm C$ 또는 $\\mathrm D$를 정하는데, 두 종목이 모두 $3$일 이하이어야 하므로 경우의 수는 $2$이다. 즉, $12\\times2=24$','(ⅱ) $\\mathrm A$, $\\mathrm B$를 각각 $1$일, $2$일 또는 $2$일, $1$일 더 활동하는 경우','요일을 정하는 경우의 수는 $2\\times4\\times{}_3\\mathrm C_2=24$이고, 남은 $1$일은 $\\mathrm C$, $\\mathrm D$를 함께 활동한다. 또 $\\mathrm A$, $\\mathrm B$ 중 하나만 활동하는 $3$일에 $\\mathrm C$ 또는 $\\mathrm D$를 정하는데, 각각 $1$일 또는 $2$일이어야 하므로 경우의 수는 $2^3-2=6$이다. 즉, $24\\times6=144$','(ⅲ) $\\mathrm A$, $\\mathrm B$를 각각 $2$일씩 더 활동하는 경우','요일을 정하는 경우의 수는 ${}_4\\mathrm C_2=6$이고, 이 $4$일에 $\\mathrm C$, $\\mathrm D$를 각각 $2$일씩 정하는 경우의 수는 ${}_4\\mathrm C_2=6$이다. 즉, $6\\times6=36$','따라서 구하는 경우의 수는 $5\\times(24+144+36)=1020$']),
}
# 다시 맞출 단(그 밖의 단은 그대로)
PLAN={
2:[[39,40],[41,'A'],[42,43,44],[45,46,47],[48,49,50],[51,52],[53,54,55],[56,57],[58,59]],
3:[[6,8],[9,10],[11,12],[14,15],[20,21],[34,35],[37,38],[41,43],[73,74,76],[79,80,81],[85,86],[87,88,89],[90,91,92],[93,95],[98,99],[101,102],[103,104],[111,112],[115,116]],
4:[[53,54],[55,'B'],[56,57,58],[59,60,61],[62,63],[64,'C'],[65,66,67]],
5:[[16,17],[47,48],[49,51],[52,54],[55,'D'],[56,57,58],[59,'E'],[69,70,71],[72,'F',73],[74,75],[76,'G'],[85,88]],
6:[[84,85,86],[91,92]],
9:[[61,62,63],[64,65],[67,68],[69,70],[78,79],[80,81],[82,83],['H'],[84,85,86],[92,94,99],[103,104,106],[107,110],[111,113],[114,115],[116,120],[121]]}
def conv(t):
    o=[]
    for i,x in enumerate(t.split('$')): o.append(re.sub(r' +',' ',l2h.conv(x.replace('\\geq','\\ge').replace('\\leq','\\le'))) if i%2 else x)
    return '$'.join(o)
D={}
for k,(u,m,q,a,s) in NEW.items():
    f=lambda c:(c[0],c[1]) if c[0]=='F' else c if c[0]=='T' else (c[0],conv(c[1])) if c[0]=='P' else (c[0],[conv(z) for z in c[1]])
    D[k]=dict(u=u,m=m,q=[f(c) for c in q],a=conv(a),s=[conv(z) for z in s])
def eqs(d):
    for c in d['q']:
        if c[0] in 'PBVC':
            for t in ([c[1]] if c[0]=='P' else c[1]): yield from t.split('$')[1::2]
    for t in [d['a'],*d['s']]: yield from t.split('$')[1::2]
al=sorted({e for d in D.values() for e in eqs(d)}); res,_=measure(al); EQ={}
print('못 잰 식',[a for a,r in zip(al,res) if r[3] or r[0]<3])
for sc,r in zip(al,res):
    w,h,asc=r[:3]; EQ[sc]=(int(68.8*w+61),int(max(1125,57.14*h+303)) if h>20.5 else 1313 if '^' in sc else 1125,int(max(50,min(90,111.7*(asc/h)-2.6))) if h else 85)
if SHOW:
    for k,d in D.items():
        print('##',k); [print('  ',c) for c in d['q']]; print('  답',d['a']); [print('    ',t) for t in d['s']]
    sys.exit()
def noseg(p):
    for g in list(p.iter(H+'linesegarray')): g.getparent().remove(g)
def txt(p): return ''.join(t.text or '' for t in p.iter(H+'t'))
TPB={2:75,4:55,5:55,9:82}         # 상자를 본뜰 문제
CH={2:('0','2','56',7522),4:('24',None,'20',7396),5:('41','2','37',7284),9:('29',None,'64',6759)}   # 선택지 문단·글자·탭
ST={2:('112','113','55','56'),4:('54','55','74','20'),5:('112','49','70','37'),9:('57','58','63','64')}   # 붙는 문단·뒤 600 띄는 문단·번호 글자·본문 글자
MAP={}; LOG=[]
for u,plan in PLAN.items():
    x=U(u,path(u)); L=x.L; ORD=sorted(x.P); nid=[max(int(e.get('id')) for e in x.root.iter() if (e.get('id') or '').isdigit() and int(e.get('id'))<2147483000)+500]
    def ID(): nid[0]+=1; return str(nid[0])
    # ---- 원래 높이: 줄 정보의 높이와 떠 있는 개체의 끝 가운데 큰 것, 같은 단 다음 문제와의 자리 차로 견줌
    HT={}; TH={}
    for n in ORD:
        h=0; ext=0
        for p in x.P[n][0]:
            for t in('pic','container','tbl','rect'):
                for e in top(p,H+t):
                    po=e.find(H+'pos')
                    if po is not None and po.get('treatAsChar')=='0' and e.get('textWrap')!='BEHIND_TEXT': ext=max(ext,h+int(po.get('vertOffset'))+int(e.find(H+'sz').get('height'))) if int(po.get('vertOffset'))<100000 else ext
            h+=L.height(p)
        HT[n]=max(h,ext)
    for i,n in enumerate(ORD[:-1]):
        t=x.P[n][2]
        if not t: continue
        v0,v1=x.vp(n),x.vp(ORD[i+1]); est=sum(L.height(p) for p in t)
        if any(isbrk(p) for p in t) and v1: TH[n]=v1
        elif v0 is not None and v1 and v1>v0+x.h(n)+len(x.P[n][1])*BL: TH[n]=v1-v0-x.h(n)-sum(L.height(p) for p in x.P[n][1])
        else: TH[n]=est
        if abs(TH[n]-est)>1500: print('  제목 높이',u,n,TH[n],'문단 어림',est)
    # ---- 새 문제 만들기
    db={}
    if u==5: T59=copy.deepcopy(x.P[59][2][0]); H59=TH[59]
    for k,d in D.items():
        if d['u']!=u: continue
        m=d['m']; near=sorted((n for n in ORD if isinstance(n,int) and n<m+40),key=lambda n:abs(n-m))
        PP,PG,CN,CT=ST[u]; assert L.p[PP]==(0,0,160,0,0,0) and L.p[PG]==(0,600,160,0,0,0); SY={v:next(q.get('styleIDRef') for q in x.root.iter(H+'p') if q.get('paraPrIDRef')==v) for v in(PP,PG)}
        ok=[n for n in near if any(top(p,H+'equation') for p in x.P[n][0])]
        hn=next(n for n in ok if [r.get('charPrIDRef') for r in x.P[n][0][0].findall(H+'run') if r.find('.//'+H+'endNote') is not None]==[CN]); hd=x.P[hn][0][0]
        en=hd.find('.//'+H+'endNote'); sl=en.find(H+'subList')
        ET=next(e for n in ok for p in x.P[n][0] for e in top(p,H+'equation') if e.get('baseUnit')=='1100')
        SR=[(e,p) for n in ok for p in x.P[n][0][0].find('.//'+H+'endNote').find(H+'subList').findall(H+'p')[1:] if L.p[p.get('paraPrIDRef')]==(0,0,160,0,0,0) for e in p.iter(H+'equation') if e.get('baseUnit')=='1100']; ES,sp=SR[0]; SC=sp.find(H+'run').get('charPrIDRef')
        assert L.c[CT][0]==L.c[SC][0]==1000,(k,L.c[CT],L.c[SC])
        def eq(sc,t):
            e=copy.deepcopy(t); e.tail=None; e.set('id',ID()); w,h,b=EQ[sc]; e.set('baseLine',str(b)); z=e.find(H+'sz'); z.set('width',str(w)); z.set('height',str(h)); e.find(H+'script').text=sc; return e
        VB=None
        if u==2: VB=copy.deepcopy(next(r for r in top(x.P[75][0][0],H+'rect'))); VB.tail=None
        def fill(r,s,t):
            for j,g in enumerate(s.split('$')):
                if j%2: r.append(eq(g,t)); continue
                a=g.split('[보기]') if VB is not None and t is ET else [g]
                for i,c in enumerate(a):
                    if i: v=copy.deepcopy(VB); noseg(v); v.set('id',ID()); v.set('instid',ID()); r.append(v)
                    if c: etree.SubElement(r,H+'t').text=c
        def para(ppr,sty,cpr):
            q=etree.Element(H+'p')
            for a,b in(('id','0'),('paraPrIDRef',ppr),('styleIDRef',sty),('pageBreak','0'),('columnBreak','0'),('merged','0')): q.set(a,b)
            r=etree.SubElement(q,H+'run'); r.set('charPrIDRef',cpr); return q,r
        gap=lambda i:PG if i+1==len(Q) or Q[i+1][0]=='C' else PP   # 선택지 앞 글과 한 문단 문제는 뒤를 띔
        def box(lines,v):
            src=next(p for p in x.P[TPB[u]][0] if any(not e.getparent().tag==H+'x' for e in top(p,H+'tbl'))); q=copy.deepcopy(src); q.tail=None; noseg(q); q.set('id','0'); q.set('pageBreak','0'); q.set('columnBreak','0')
            t=next(q.iter(H+'tbl')); r=next(t.iter(H+'rect'))
            for e in q.findall(H+'run'):
                if not any(z is t for z in e.iter()): q.remove(e)
            tr=t.getparent()
            for e in list(tr):
                if e is not t: tr.remove(e)
            etree.SubElement(tr,H+'t')
            s=r.find(H+'drawText').find(H+'subList'); ps=s.findall(H+'p'); cr=[z.get('charPrIDRef') for z in ps[0].iter(H+'run') if txt(z).strip()][0]; mp='7' if u==2 else ps[0].get('paraPrIDRef'); assert L.p[mp][:3]==(0,0,160)
            for z in ps: s.remove(z)
            hh=0
            for l in lines: z,rr=para(mp,'0',cr); fill(rr,l,ET); s.append(z); hh+=L.height(z,False,width=28338)
            hh-=33; r.find(H+'curSz').set('height',str(int(hh))); r.find(H+'rotationInfo').set('centerY',str(int(hh/2))); r.find('.//'+HC+'scaMatrix').set('e5',f'{hh/8504:.6f}'); t.find(H+'sz').set('height',str(int(hh+(1608 if v else 1000)))); t.set('id',ID()); 
            for e in t.iter(H+'rect',H+'pic',H+'container'):
                e.set('id',ID()); e.set('instid',ID())
            return q
        # 첫 문단(번호 + 미주)
        Q=[c for c in d['q'] if c[0]!='T']; p=copy.deepcopy(hd); p.tail=None; noseg(p); p.set('pageBreak','0'); p.set('columnBreak','0'); p.set('paraPrIDRef',gap(0)); p.set('styleIDRef',SY[gap(0)]); n=p.find('.//'+H+'endNote'); n.set('instId',ID())
        er=next(r for r in p.findall(H+'run') if r.find('.//'+H+'endNote') is not None)
        for r in p.findall(H+'run'):
            if r is not er: p.remove(r)
        for c in list(er):
            if c.tag!=H+'ctrl': er.remove(c)
        assert len(er)==1; r=etree.SubElement(p,H+'run'); r.set('charPrIDRef',CT); fill(r,Q[0][1],ET)
        z=n.find(H+'subList'); qs=z.findall(H+'p'); a=qs[0]; kr=next(r for r in a.findall(H+'run') if r.find('.//'+H+'autoNum') is not None)
        for q in qs[1:]: z.remove(q)
        for r in a.findall(H+'run'):
            if r is not kr: a.remove(r)
        for c in list(kr):
            if c.tag!=H+'ctrl': kr.remove(c)
        kr.set('charPrIDRef',SC); a.set('paraPrIDRef',sp.get('paraPrIDRef')); a.set('styleIDRef',sp.get('styleIDRef')); fill(kr,' [정답] '+d['a'],ES)
        for t in d['s']: q,r=para(sp.get('paraPrIDRef'),sp.get('styleIDRef'),SC); fill(r,t,ES); z.append(q)
        body=[p]
        for ci,c in enumerate(Q[1:],1):
            if c[0]=='P': q,r=para(gap(ci),SY[gap(ci)],CT); fill(r,c[1],ET); body.append(q)
            elif c[0] in 'BV': body.append(box(c[1],c[0]=='V'))
            elif c[0]=='F':
                cen=next(z for n in (44,36,49) for z in x.P[n][0] if L.p[z.get('paraPrIDRef')][:3]==(0,0,160) and (top(z,H+'pic') or top(z,H+'container')) and not txt(z).strip() ); q,r=para(cen.get('paraPrIDRef'),cen.get('styleIDRef'),CT)
                b=open(G_+c[1],'rb').read(); w,h=struct.unpack('>II',b[16:24]); W=TW[c[1]]; pt=next(e for e in x.root.iter(H+'pic') if e.find(H+'pos') is not None and not any(a.tag in(H+'endNote',H+'container') for a in e.iterancestors()) and int(e.find(H+'sz').get('height'))>3300)
                y=copy.deepcopy(pt); y.tail=None
                for s in y.findall(H+'shapeComment'): y.remove(s)
                im='image1300'; assert f'"{im}"' not in x.hp; db[im]=b; y=etree.fromstring(re.sub(r'binaryItemIDRef="[^"]*"',f'binaryItemIDRef="{im}"',resize_pic(etree.tostring(y,encoding='unicode'),W,round(h*W/w))))
                y.set('id',ID()); y.set('instid',ID()); y.set('textWrap','TOP_AND_BOTTOM'); y.set('textFlow','BOTH_SIDES'); po=y.find(H+'pos')
                for a_,b_ in dict(treatAsChar='1',affectLSpacing='0',flowWithText='1',allowOverlap='0',vertRelTo='PARA',horzRelTo='PARA',vertAlign='TOP',horzAlign='LEFT',vertOffset='0',horzOffset='0').items(): po.set(a_,b_)
                for a_ in('left','right','top','bottom'): y.find(H+'outMargin').set(a_,'0')
                r.append(y); etree.SubElement(r,H+'t'); body.append(q)
            elif c[0]=='C':
                pp,sty,cp,tab=CH[u]; sty=sty or next(z.get('styleIDRef') for z in x.root.iter(H+'p') if z.get('paraPrIDRef')==pp); g=c[1]
                def put(r,L_):
                    # 앞 글의 폭에 맞춰 탭 폭을 정함(한글이 다시 계산함)
                    t=None
                    for i,(no,s) in enumerate(L_):
                        if i:
                            if t is None: t=etree.SubElement(r,H+'t')
                            tb=etree.SubElement(t,H+'tab')
                            wd=EQ[L_[i-1][1].strip('$')][0] if '$' in L_[i-1][1] else sum(L.cw(ch,cp) for ch in L_[i-1][1])
                            tb.set('width',str(max(1000,int(9870-1330-wd)))); tb.set('leader','0'); tb.set('type','1'); tb.tail=no+' '
                        else: t=etree.SubElement(r,H+'t'); t.text=no+' '
                        if '$' in s: r.append(eq(s.strip('$'),ET)); t=None
                        elif len(t): t[-1].tail+=s
                        else: t.text+=s
                N_='①②③④⑤'
                for I in((0,1,2),(3,4)): q,r=para(pp,sty,cp); put(r,[(N_[i],g[i]) for i in I]); body.append(q)
        b,l,t=x.P[m]; i=x.root.index((b+l)[-1])+1; nt=[]
        T=[c for c in d['q'] if c[0]=='T']
        if T:
            s=copy.deepcopy(T59); assert headp(s); s.tail=None; noseg(s); s.set('columnBreak','0'); s.set('pageBreak','0'); TT=[e for e in s.iter(H+'t') if (e.text or '').strip()]; assert [e.text.strip() for e in TT]==['04','절댓값 기호를 포함한 식의 그래프와 직선의 위치 관계','유형'],[e.text for e in TT]; TT[0].text,TT[1].text=T[0][1],T[0][2]
            for e in s.iter(H+'container',H+'rect'):
                if e.get('id')!='0': e.set('id',ID())
                e.set('instid',ID())
            nt=[s]; TH_new=H59
        for j,q in enumerate(nt+body): x.root.insert(i+j,q)
        x.P[k]=(body,[],t); x.P[m]=(b,l,nt); ORD.insert(ORD.index(m)+1,k); HT[k]=sum(L.height(p,False) for p in body)
        if t: TH[k]=TH.pop(m)
        if T: TH[m]=TH_new
        LOG.append(f'{u} 새 문제 {k}: {m} 뒤, 본뜬 문제 {hn}, 높이 {[round(L.height(q,False)) for q in body]}')
    # ---- 빼기
    for n in OUT.get(u,[]):
        b,l,t=x.P[n]; i=ORD.index(n)
        for p in b+l: x.root.remove(p)
        if t: m=ORD[i-1]; assert not x.P[m][2],(u,n,m); x.P[m]=(*x.P[m][:2],t); TH[m]=TH[n]
        ORD.remove(n); del x.P[n]
    # ---- 단 배치
    def blk(n):
        for m in sorted((m for m in ORD if x.P[m][1]),key=lambda m:abs(ORD.index(m)-ORD.index(n))):
            for p in x.P[m][1]:
                if L.p[p.get('paraPrIDRef')][:3]==(0,0,160) and abs(L.height(p,False)-BL)<30 and p.find(H+'run') is not None and not p.findall('.//'+H+'t/*'): t=copy.deepcopy(p); noseg(t); t.set('columnBreak','0'); t.set('pageBreak','0'); return t
    TPL={n:blk(n) for c in plan for n in c}; inplan={n for c in plan for n in c}
    for c in plan:
        i=ORD.index(c[0]); assert ORD[i:i+len(c)]==c,(u,c,ORD[i:i+len(c)]); pv=ORD[i-1]; pt=x.P[pv][2]; y0=TH[pv] if pt else 0
        hs=[HT[n]+(TH[n] if x.P[n][2] and n!=c[-1] else 0) for n in c]; free=COL-y0-sum(hs)-2*BL
        if len(c)==2 and not x.P[c[0]][2] and not y0 and hs[0]<18000: g=min(max(41000-hs[0],8*BL),free*.6); k=[round(g/BL),int((free-g)/BL)]
        else: k=[int(free/len(c)/BL)]*len(c)
        if len(c)==1: k=[min(k[0],20)]
        assert min(k)>=8,(u,c,y0,hs,k)
        for n,m in zip(c,k):
            b,l,t=x.P[n]; nb=[copy.deepcopy(TPL[n]) for _ in range(m)]
            for p in l: x.root.remove(p)
            j=x.root.index(b[-1])
            for z,p in enumerate(nb): x.root.insert(j+1+z,p)
            x.P[n]=(b,nb,t)
        if pv not in inplan:
            b,l,t=x.P[pv]; keep=[]; vs=[int(p.find(H+'linesegarray')[0].get('vertpos')) if p.find(H+'linesegarray') is not None and len(p.find(H+'linesegarray')) else None for p in l]
            for j,(p,v) in enumerate(zip(l,vs)):
                over=(v is not None and (v>COL-2*BL or (j and vs[j-1] is not None and v<vs[j-1])))
                if over or (v is None and j>=len(l)-2): x.root.remove(p)
                else: keep.append(p)
            if len(keep)<len(l): LOG.append(f'{u} 앞 단 {pv}의 빈 줄 {len(l)}→{len(keep)}')
            x.P[pv]=(b,keep,t)
        f0=(pt or x.P[c[0]][0])[0]
        if not any(isbrk(p) for p in pt or [f0]): f0.set('columnBreak','1')
        for n in c:
            for p in (x.P[n][0][:1] if n!=c[0] or pt else [])+(x.P[n][2] if n!=c[-1] else []): p.set('columnBreak','0'); p.set('pageBreak','0')
        nx=x.P[c[-1]][2] or (x.P[ORD[i+len(c)]][0] if i+len(c)<len(ORD) else [])
        if nx and i+len(c)<len(ORD) and not any(isbrk(p) for p in (x.P[c[-1]][2] or nx[:1])): nx[0].set('columnBreak','1')
        LOG.append(f'{u} {c} 시작 {y0} 높이 {[round(h) for h in hs]} 빈 줄 {k}')
    num=0
    for a in x.root.iter(H+'autoNum'):
        if a.get('numType')=='ENDNOTE': num+=1; a.set('num',str(num))
    assert num==len(ORD)
    for i,k in enumerate(ORD,1): MAP[f'{u}-{k}']=f'{u}-{i}'
    F=x.F; F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True)
    F['Contents/content.hpf']=x.hp.replace('</opf:manifest>',''.join(f'<opf:item id="{i}" href="BinData/{i}.png" media-type="image/png" isEmbeded="1"/>' for i in db)+'</opf:manifest>').encode()
    o=zipfile.ZipFile(S+f'f8/out/{u:02d}.hwpx','w')
    for i in x.INF: o.writestr(i,F[i.filename],compress_type=i.compress_type)
    for i,b in db.items(): o.writestr(f'BinData/{i}.png',b,compress_type=zipfile.ZIP_DEFLATED)
    o.close(); print(u,'문항',num)
json.dump(MAP,open(S+'f8/map.json','w')); [print(l) for l in LOG]
