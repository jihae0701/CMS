import sys
exec(open("bset.py").read().split("\nif __name__==")[0])
S1,B=pickle.load(open('AB.pkl','rb')); S1|={(4913,5217),(7463,7641),(164,2469)}
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
BK={'공통수학1':['CLIMATH(m) 본책','CLIMATH(m) 워크북','CLIMATH(c) 본책','CLIMATH(c) 워크북','CMStory 유형서','SKYMATH'],
'공통수학2':['CLIMATH(m) 본책','CLIMATH(m) 워크북','CLIMATH(c) 본책','CLIMATH(c) 워크북','CMStory 유형서'],
'대수':['CLIMATH(m) 본책','CLIMATH(m) 워크북','CLIMATH(c) 본책','SKYMATH'],
'미적분Ⅱ':['CLIMATH(m) 본책','CLIMATH(c) 본책']}
def where(a):
    n=a['no']; b=a['book']
    if b=='CLIMATH(m) 본책' and a['subj']=='공통수학2' and a['unit']==2 and n<=39: n+=38
    if b=='CMStory 유형서' and a['subj']=='공통수학2' and a['unit']==4: n+=184
    if '워크북' in b or '모의고사' in b: return f'{n}번'
    return f"{a['unit']}단원 {n}번"
GR={'delta':'δ','dots':'…','LRARROW':'↔','lrarrow':'↔','deg':'°','alpha':'α','beta':'β','gamma':'γ','theta':'θ','pi':'π','omega':'ω','inf':'∞','sum':'Σ','int':'∫','lim':'lim','times':'×','cdot':'·','cup':'∪','cap':'∩','subset':'⊂','emptyset':'∅','angle':'∠','triangle':'△','leq':'≤','geq':'≥','le':'≤','ge':'≥','ne':'≠','neq':'≠','cdots':'…','circ':'∘','CIRC':'∘','in':'∈','rarrow':'→','sim':'~','left':'','right':'','LEFT':'','RIGHT':'','rm':'','it':'','bold':'','of':'','DEG':'°','SMALLINTER':'∩','CUP':'∪','CAP':'∩','SUM':'Σ','prime':"′",'overline':'','bar':'','cases':'','matrix':'','pmatrix':'','lt':'<','gt':'>','smallsum':'Σ','div':'÷'}
def eq(s):
    s=re.sub(r'over(?:line|rightarrow)\s*|(?<![A-Za-z])it(?=right|RIGHT)','',s); s=re.sub(r'(?<![A-Za-z])(left|right|LEFT|RIGHT)(?![A-Za-z])|left(?=\{|x )',' ',s); s=re.sub(r'(sin|cos|tan)(theta|alpha|x)',r'\1 \2',s); s=s.replace('rarrow',' rarrow ').replace('subset',' subset ')
    s=re.sub(r'bar(?=alpha|beta|omega|gamma)','',s); s=re.sub(r'(?<=[\d ])(le|ge)(?=[a-z\d](?![a-z]{2}))|(?<= [a-z])(le|ge)(?=\d)|(?<=\d[lg]e[a-z])(le|ge)(?=\d)',lambda m:' '+(m[1] or m[2] or m[3])+' ',s)
    s=re.sub(r'_\{?\s*(?:it|IT)\s*\}?|수식입니다\.?|수식|lbrace|rbrace|rm(?=[A-Zbf-n]|\b)|_\{\s*\}|(?<![A-Za-z])(?:BOLD|bold)(?![A-Za-z])',' ',s)
    s=re.sub(r'(?<=\d)(over|root|sqrt|SQRT|leq|LEQ)|(?<![A-Za-z])(SMALLOVER|OVER)(?![A-Za-z])',lambda m:' '+(m[1] or 'over')+' ',s); s=re.sub(r'(?<![A-Za-z])root\s*',' sqrt ',s); s=re.sub(r'\bcases\s*\{?','',s) if 0 else re.sub(r'cases\s*(?=\{)','',s)
    s=re.sub(r'(?<![A-Za-z])(LEQ|GEQ|TIMES|CDOTS|DOTS|NEQ|RARROW|ALPHA|BETA|OVER|LEFT|RIGHT|SQRT|TRIANGLE|ANGLE)(?![A-Za-z])',lambda m:m[0].lower(),s)
    s=s.replace('`','').replace('~',' ').replace('_{it }','').replace('`','')
    P=lambda x:'('+x.strip()+')' if re.search(r'[+\-/ ]',x.strip()) else x.strip()
    s=re.sub(r'bar(?=[A-Z])','',s); s=re.sub(r'\bit(?=[a-z]\b)','',s)
    for _ in range(8):
        for _ in range(4):
            s=re.sub(r'\{([^{}]*)\}\s*over\s*\{([^{}]*)\}',lambda m:P(m[1])+'/'+P(m[2]),s)
            s=re.sub(r'(?:sqrt|SQRT)\s*\{([^{}]*)\}',lambda m:'√'+(m[1].strip() if len(m[1].strip())<2 or m[1].strip().isdigit() else '('+m[1].strip()+')'),s)
            s=re.sub(r'([\^_])\s*\{([^{}]*)\}',lambda m:m[1]+(P(m[2]) if '=' not in m[2] else m[2].strip())+' ',s)
        s=re.sub(r'\{([^{}]*)\}',r'\1',s,count=1)
    s=re.sub(r'(?:sqrt|SQRT)\s*','√',s); s=re.sub(r'\s*\bover\b\s*','/',s)
    s=re.sub(r'(rarrow|leq|geq|alpha|beta)(?=[a-z])',r'\1 ',s)
    s=re.sub(r'(?<![A-Za-z])[A-Za-z]{2,}(?![A-Za-z])',lambda m:GR.get(m[0],m[0]),s)
    s=re.sub(r'\s*#\s*',', ',s).replace('&',' '); s=re.sub(r'\^(\d)(?!\d)',lambda m:'⁰¹²³⁴⁵⁶⁷⁸⁹'[int(m[1])],s)
    s=re.sub(r'\s*([=+\-<>≤≥≠/(),^_])\s*',r'\1',s); return re.sub(r'\s+',' ',s).strip()
def fin(q):
    q=re.sub(r'\s+',' ',q).strip(); q=re.sub(r'\s+([,.⁰¹²³⁴⁵⁶⁷⁸⁹])',r'\1',q); q=re.sub(r'(?<=[\d)])\s+(?=[√π°])','',q)
    q=re.sub(r'(구하시오\.|것은\?) (\d\S*|유 제)( .*)?$',r'\1',q); q=re.sub(r'^(-?\d+) \d\d [가-힣].*유형$',r'\1',q); q=re.sub(r'^(-?\d+) \d\d [가-힣].*$',r'\1',q); q=q.replace('barAG','AG').replace('baralpha','α의 켤레').replace('barbeta','β의 켤레').replace('sintheta','sin θ').replace('costheta','cos θ').replace('tantheta','tan θ').replace('-1lekle2','-1≤k≤2').replace('15 over2','15/2').replace('보 기','보기').replace('수식 ','').replace('leftf(x)²-1','f(x)²-1').replace(':R->R',': R→R'); return re.sub(r'^\d{4}학년도 경찰대학 \d+번 \[4점\] ','',q)
def clue(a,n=58):
    q=a['q']; q=re.sub(r'\d{4}년\s*\d+월\s*고\s*\d[^\n]*\n','',q); q=re.sub(r'\[그림\]','',q)
    q=''.join(eq(x) if k%2 else x for k,x in enumerate(q.split('$')))
    q=re.split('[①②]|(?<!\\d)\\n① ',q)[0]; q=fin(q)
    return q if len(q)<=n else q[:n].rstrip()+'…'
def bad(a):
    c=clue(a); return (len(re.findall(r'[A-Za-z]{4,}|(?:[A-Za-z] ){3,}|오른쪽|\^\S*\^',c))+3*('위의 (가)' in c)+(not re.match('.{0,12}[가-힣]',c)),len(a['q']))
def ansr(a):
    s=a['ans'].replace('󰂼',''); s=re.split(r'단원종합문제|정답 및 풀이|연립이차부등식의 풀이|항등함수와 상수함수|\n\s*\n',s.strip())[0]; s=re.sub(r'\[?\s*정답\s*\]?','',s); s=''.join(eq(x) for x in s.split('$')); return fin(s)[:40]
AX={2686:"25",5587:'p(144) / m은 p(192)',275:'5',937:'2√5',963:'10/3',4290:'11/3',4318:'ㄱ,ㄴ,ㄷ',1295:'25/12',6023:'31/8',4844:'(서술형)',4857:'(서술형)',4926:'a=2, b=0',372:'k<-8 또는 -8<k<1',3720:'(가) |ab|-ab (나) ≥ (다) ab≥0'}
def ans(ms):
    for m in ms:
        if m in AX: return AX[m]
    c=[ansr(A[m]) for m in ms]; c=[x for x in c if x and '수식' not in x and not x.startswith('답') and len(x)<34]
    d=[x for x in c if not re.fullmatch('[①-⑤]',x)]; 
    if d: return min(d,key=len)
    m=ms[0]; k='①②③④⑤'.find(c[0]) if c else -1
    if k>=0:
        for m in ms:
            if ansr(A[m]) in '①②③④⑤' and ansr(A[m]):
                p=re.split('[①②③④⑤]',A[m]['q'])
                if len(p)>5: return eq(p['①②③④⑤'.index(ansr(A[m]))+1].replace('$','').split('|')[0])[:34]
                p=A[m]['q'].split('\n①')
                if len(p)>1: return eq(p[-1].split('|')['①②③④⑤'.index(ansr(A[m]))].replace('$',''))[:34]
        return c[0]
    return ''
def srcof(ms):
    for m in ms:
        x=re.search(r'(20\d\d년\s*\d+월\s*고\s*\d[^\n$\[]*?\d+번)',A[m]['q'][:80]+'\n'+str(A[m].get('src') or ''))
        if x: return re.sub(r'\s+',' ',x[1])
    return ''
# 묶기
par={}
for i,j in S1:
    a,b=find(i),find(j)
    if a!=b: par[max(a,b)]=min(a,b)
G=collections.defaultdict(list)
for x in {x for p in S1 for x in p}: G[find(x)].append(x)
rows=collections.defaultdict(list)
for ms in G.values():
    ms.sort(); sj=[A[m]['subj'] for m in ms if m not in gm]; assert len(set(sj))==1,(ms,sj)
    d=collections.defaultdict(list)
    for m in ms: d[A[m]['book']].append(where(A[m]))
    rows[sj[0]].append((ms,clue(min((A[m] for m in ms if m not in gm and m!=195),key=lambda a:bad(a))),ans(ms),srcof(ms),d))
# 대수 모의고사 특강(눈으로 확인한 것)
MM={2:(10,55),8:(8,58),14:(4,75),24:(1,49),30:(6,57),50:(6,59),71:(7,58),81:(10,50),82:(4,63),89:(1,46),98:(4,72),111:(2,60),114:(3,63),119:(9,56),121:(6,38),130:(6,39),171:(7,36),172:(6,52),192:(7,44)}
ID={(a['book'],a['unit'],a['no']):a['i'] for a in A if a['subj']=='대수'}
def addm(n,b,u,k):
    i=ID[b,u,k]
    for ms,_,_,_,d in rows['대수']:
        if i in ms: d['대수 모의고사 특강'].append(f'{n}번'); return
    a=A[i]; rows['대수'].append(([i],clue(a),ans([i]),srcof([i]),collections.defaultdict(list,{b:[where(a)],'대수 모의고사 특강':[f'{n}번']})))
for n,(u,k) in MM.items(): addm(n,'CLIMATH(m) 본책',u,k)
addm(180,'SKYMATH',4,43)
# 특강은 비교에서 뺌(사용자 요청)
for sj in list(rows):
    for r in rows[sj]:
        for b in [b for b in r[4] if '특강' in b]: del r[4][b]
    rows[sj]=[r for r in rows[sj] if len([b for b in r[4] if r[4][b]])>=2]
okey=lambda v:[int(x) for x in re.findall(r'\d+',v)]
def rk(sj):
    def f(r):
        d=r[4]
        for n,b in enumerate(BK[sj]):
            if d.get(b) and '단원' in d[b][0]:
                return (okey(d[b][0])[0] if 0 else n,okey(d[b][0]))
        return (9,[0])
    return f
for sj in rows: rows[sj].sort(key=rk(sj))
BM=[('SKYMATH',39,(3,51)),('SKYMATH',56,(6,32)),('SKYMATH',58,(5,47)),('SKYMATH',83,(7,53)),('SKYMATH',137,(6,34)),('SKYMATH',160,(3,60)),('SKYMATH',198,(7,38)),('CLIMATH(m) 워크북',57,(0,91))]
br=[]
same={('CLIMATH(m) 본책','CLIMATH(m) 워크북'),('CLIMATH(c) 본책','CLIMATH(c) 워크북')}
NO={(8314,8942),(8259,8886),(3805,4520),(8113,8833),(8562,9173),(8610,9246),(8126,8797),(8161,8802),(6144,7690),(6145,7520),(6148,7520),(5737,7865)}
for i,j,r,s in B:
    if (i,j) in NO or find(i)==find(j) or '특강' in A[i]['book']+A[j]['book']: continue
    a,b=A[i],A[j]
    if tuple(sorted((a['book'],b['book']))) in same: continue
    sj=b['subj'] if i in gm else a['subj']
    if BK[sj].index(a['book'])>BK[sj].index(b['book']): a,b=b,a
    br.append((sj,a['book'],where(a),b['book'],where(b),clue(a),ans([a['i']]),ans([b['i']])))
for b,n,(u,k) in []:
    a=A[ID[b,u,k]]; br.append(('대수',b,where(a),'대수 모의고사 특강',f'{n}번',clue(a),ans([a['i']]),''))
od=list(BK); br.sort(key=lambda r:(od.index(r[0]),BK[r[0]].index(r[1]),BK[r[0]].index(r[3]),okey(r[2])))
if __name__=='__main__':
    wb=Workbook(); F='맑은 고딕'; th=Side(style='thin',color='BFBFBF'); bd=Border(th,th,th,th); H=PatternFill('solid',fgColor='1F3864'); Z=PatternFill('solid',fgColor='E2EFDA')
    ft=lambda **k:Font(name=F,size=k.pop('size',10),**k)
    ws0=wb.active; ws0.title='요약'
    def head(ws,r,vals,c0=1):
        for c,v in enumerate(vals,c0):
            x=ws.cell(r,c,v); x.font=ft(bold=True,color='FFFFFF'); x.fill=H; x.border=bd; x.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    N={}
    for sj in od:
        ws=wb.create_sheet(sj); bs=BK[sj]; N[sj]=len(rows[sj])
        ws['A1']=f'{sj} – 교재끼리 겹치는 문제 {N[sj]}개'; ws['A1'].font=ft(size=14,bold=True)
        head(ws,3,['순번','문제 앞부분']+bs+['정답','출처']); ws.row_dimensions[3].height=32
        for n,(ms,c,an,sr,d) in enumerate(rows[sj],1):
            for k,v in enumerate([n,c]+[', '.join(d[b]) if d.get(b) else None for b in bs]+[an,sr or None],1):
                x=ws.cell(3+n,k,v); x.font=ft(); x.border=bd; x.alignment=Alignment(horizontal='left' if k==2 else 'center',vertical='center',wrap_text=True)
                if 3<=k<3+len(bs) and v: x.fill=Z
                if isinstance(v,str) and k!=1: x.data_type='s'; x.number_format='@'
            ws.row_dimensions[3+n].height=30
        for k,w in enumerate([6,50]+[13]*len(bs)+[17,22],1): ws.column_dimensions[L(k)].width=w
        ws.freeze_panes='C4'; ws.auto_filter.ref=f'A3:{L(4+len(bs))}{3+N[sj]}'
    ws=wb.create_sheet('비슷한 문제'); ws['A1']=f'숫자나 식만 다른 비슷한 문제 {len(br)}쌍(참고)'; ws['A1'].font=ft(size=14,bold=True)
    ws['A2']='글의 틀은 같고 숫자나 식, 묻는 것만 조금 다른 문제입니다. 같은 시리즈의 본책과 워크북 사이는 뺐습니다.'; ws['A2'].font=ft(color='595959')
    head(ws,3,['순번','과목','교재 1','번호 1','교재 2','번호 2','교재 1의 문제 앞부분','정답 1','정답 2'])
    for n,r in enumerate(br,1):
        for k,v in enumerate((n,)+r,1):
            x=ws.cell(3+n,k,v or None); x.font=ft(); x.border=bd; x.alignment=Alignment(horizontal='left' if k==7 else 'center',vertical='center',wrap_text=True)
            if isinstance(v,str) and v: x.data_type='s'
        ws.row_dimensions[3+n].height=30
    for k,w in enumerate([6,11,19,13,19,13,50,17,17],1): ws.column_dimensions[L(k)].width=w
    ws.freeze_panes='C4'; ws.auto_filter.ref=f'A3:I{3+len(br)}'
    ws=ws0; ws['A1']='교재끼리 겹치는 문제 – 요약'; ws['A1'].font=ft(size=15,bold=True)
    ws['A2']='칸의 수는 두 교재에 똑같이 들어 있는 문제의 개수입니다.'; ws['A2'].font=ft(color='595959'); r=4
    for sj in od:
        bs=BK[sj]; e=3+N[sj]; ws.cell(r,1,f'{sj}: 겹치는 문제 {N[sj]}개').font=ft(size=12,bold=True); r+=1
        head(ws,r,[None]+bs); ws.row_dimensions[r].height=32
        for p,b in enumerate(bs):
            r+=1; x=ws.cell(r,1,b); x.font=ft(bold=True); x.border=bd; x.alignment=Alignment(vertical='center'); ws.row_dimensions[r].height=20
            for q,_ in enumerate(bs):
                y=ws.cell(r,2+q); y.border=bd; y.alignment=Alignment(horizontal='center',vertical='center'); y.font=ft()
                if p==q: y.value='–'
                else: y.value=f"=SUMPRODUCT(({sj}!{L(3+p)}4:{L(3+p)}{e}<>\"\")*({sj}!{L(3+q)}4:{L(3+q)}{e}<>\"\"))"
        r+=2
    for t in ['살펴볼 때 참고하실 점',
      '· 같은 문제로 본 기준: 조건과 숫자가 같은 문제. 객관식·단답형만 다르거나 말투만 조금 다른 것도 같은 문제로 보았습니다.',
      '· 특강 교재(고1 모의고사, 대수 실전, 대수 모의고사, 기하)는 비교에서 뺐습니다.',
      '· 글을 완전히 새로 쓴 문제나 그림만으로 된 문제는 빠졌을 수 있습니다.',
      '· 스토리 라이트, 단원종합문제, 추출본은 우리 교재에서 뽑아 만든 책이라 뺐습니다. 스토리 라이트에서 새로 바꾼 문제는 다른 교재와 겹치지 않았습니다.',
      '· 미적분Ⅰ(SKYMATH)은 견줄 다른 교재가 없습니다. 미적분Ⅱ CLIMATH(m)은 만들어진 1~8단원만 보았습니다.']:
        c=ws.cell(r,1,t); c.font=ft(bold=not t.startswith('·')); r+=1
    ws.column_dimensions['A'].width=22
    for k in range(2,9): ws.column_dimensions[L(k)].width=15
    for w in wb:
        w.sheet_view.showGridLines=False; w.page_setup.orientation='landscape'; w.page_setup.paperSize=9; w.page_setup.fitToWidth=1; w.page_setup.fitToHeight=0; w.sheet_properties.pageSetUpPr.fitToPage=True
        if w.title!='요약': w.print_title_rows='3:3'
    wb.save('out/교재끼리_겹치는_문제_목록.xlsx'); print(N,len(br),len(S1))
