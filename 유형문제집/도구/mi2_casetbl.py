# '또는'이 든 큰 중괄호 조건식(cases 수식)을 표로: python3 mi2_casetbl.py 받은.hwpx 나갈.hwpx
# 꼴은 CLIMATH(M) 대수 4단원 54번과 같음(테두리 없는 표, 왼쪽 칸 'f(x)= pile{ it# it} right{', 가운데 식, 오른쪽 조건)
import sys,re,zipfile,html,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eqmeasure import measure
O=' 또는 '
F=[ # (찾을 수식 앞머리, 왼쪽 글, [(식, [조건 조각])])   조건 조각은 수식, O만 글자
 ('f(x)= cases {``{1} over {3x}','f(x)',[('{1} over {3x}',['(x< it -1',O,'x>1)']),('-2',['(-1<x<1)']),('- {1} over {4}',['(x=1)']),('- {3} over {4}',['(x= it -1)'])]),
 ('f(x)= {cases {-1~~~(-1<x<1)','f(x)',[('-1',['(-1<x<1)']),('{1} over {2}',['(x=1)']),('- {3} over {2}',['(x= it -1)']),('2x',['(x< it -1',O,'x>1)'])]),
 ('g(x)= cases {``f(x)&~(x<0~또는','g(x)',[('f(x)',['(x<0',O,'x> pi )']),('x`cos `x',['(0 le x le pi )'])]),
 ('f(n)= {cases {0&(a<n<a+4)','f(n)',[('0',['(a<n<a+4)']),('1',['(n=a',O,'n=a+4)']),('2',['(n<a',O,'n>a+4)'])])]
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
scr=lambda e:html.unescape(re.search(r'<hp:script[^>]*>([^<]*)',e)[1])
if __name__=='__main__':
    z=zipfile.ZipFile(sys.argv[1]); x=z.read('Contents/section0.xml').decode(); n=0
    al=sorted({a for f in F for r in f[2] for a in [r[0]]+r[1] if a!=O}); w=dict(zip(al,measure(al)[0]))
    R=re.compile(r'<hp:equation\b(?:(?!</hp:equation>).)*?</hp:equation>',re.S); nid=[max(int(i) for i in re.findall(r' id="(\d{6,10})"',x) if int(i)<2147483648)+1]
    def eq(e,t,W,H,B):
        q=re.sub(r'<hp:script[^>]*>[^<]*',lambda m:'<hp:script xml:space="preserve">'+esc(t),e)
        for p,v in ((r'(<hp:equation id=")\d+',nid[0]),(r'(baseLine=")\d+',B),(r'(<hp:sz width=")\d+',W),(r'(<hp:sz [^>]*?height=")\d+',H)): q=re.sub(p,lambda m:m[1]+str(v),q,count=1)
        nid[0]+=1; return q
    def small(e,t): return eq(e,t,int(68.8*w[t][0]+161+150*t.count('`')),*((2411,71) if 'over' in t else (1125,85)))
    def tc(c,r,rs,W,H,inner,ch): return ('<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="1"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0"><hp:p id="2147483648" paraPrIDRef="36" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="%s">%s</hp:run></hp:p></hp:subList><hp:cellAddr colAddr="%d" rowAddr="%d"/><hp:cellSpan colSpan="1" rowSpan="%d"/><hp:cellSz width="%d" height="%d"/><hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>'%(ch,inner,c,r,rs,W,H))
    def f(m):
        global n
        e=m[0]; t=scr(e)
        for head,lhs,rows in F:
            if t.startswith(head): break
        else:
            assert not('cases' in t and re.search('[가-힣]',t)),t
            return e
        n+=1; ch=re.findall(r'<hp:run charPrIDRef="(\d+)"',x[:m.start()])[-1]
        hs=[2693 if 'over' in a else 1502 for a,_ in rows]; T=sum(hs); k=(T-282+165)//1265; H=1265*k-165; B=round(100*(H/2+403)/H)
        W0=4200; wd=lambda s:sum(600+1000*len(a.strip()) if a==O else int(68.8*w[a][0]+161+112) for a in s)
        W1=max(int(68.8*w[a][0]+161+112+150*a.count('`')) for a,_ in rows)+1020+300; W2=max(wd(c) for _,c in rows)+1020+500
        o='<hp:tbl id="%d" zOrder="%s" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1" rowCnt="%d" colCnt="3" cellSpacing="0" borderFillIDRef="1" noAdjust="0"><hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/><hp:outMargin left="283" right="283" top="283" bottom="283"/><hp:inMargin left="0" right="0" top="0" bottom="0"/>'%(nid[0],re.search(r'zOrder="(\d+)"',e)[1],len(rows),W0+W1+W2,T); nid[0]+=1
        for i,(a,c) in enumerate(rows):
            o+='<hp:tr>'
            if i==0: o+=tc(0,0,len(rows),W0,T,eq(e,lhs+'= pile{  '+'# '.join(['it']*k)+'} right{   ',3916,H,B)+'<hp:t/>',ch)
            o+=tc(1,i,1,W1,hs[i],small(e,a)+'<hp:t/>',ch)+tc(2,i,1,W2,hs[i],''.join('<hp:t>'+s+'</hp:t>' if s==O else small(e,s) for s in c)+'<hp:t/>',ch)+'</hp:tr>'
        o+='</hp:tbl>'; print(x[:m.start()].count('<hp:endNote '),t[:30],'너비',W0+W1+W2,'중괄호 줄',k)
        aft=x[m.end():m.end()+20]
        return o+('<hp:t><hp:lineBreak/></hp:t>' if aft.startswith('<hp:t>') else '<hp:t/>')
    y=R.sub(f,x); assert n
    old=set(re.findall(r'<hp:p [^>]*>(?:(?!<hp:p ).)*?</hp:p>',x,re.S))
    # 표가 들어간 문단의 줄 자리 지우기
    for m in list(re.finditer(r'</hp:tbl>(?:<hp:t>|<hp:t/>)',y))[::-1]:
        if 'right{   </hp:script>' in y[y.rfind('<hp:tbl ',0,m.start()):m.start()]:
            e=y.find('</hp:p>',m.end()); s=y[m.end():e]; assert '<hp:p ' not in s; y=y[:m.end()]+re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>','',s,flags=re.S)+y[e:]
    with zipfile.ZipFile(sys.argv[2],'w') as o:
        for i in z.infolist(): o.writestr(i,y.encode() if i.filename=='Contents/section0.xml' else z.read(i.filename),compress_type=i.compress_type)
    I=re.findall(r'<hp:equation id="(\d+)"',y); print('표',n,'번호 겹침',len(I)-len(set(I)),'한글 든 수식',sum(bool(re.search('[㈀-㋿ᄀ-ᇿ㄰-㆏가-힣]',scr(e))) for e in R.findall(y)))
