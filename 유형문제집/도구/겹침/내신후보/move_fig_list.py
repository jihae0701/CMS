import sys
exec(open('/tmp/claude-0/s/143653487657/scratchpad/f2/scr/sheet.py').read().split('print(len(IT))')[0])
F[4]=R('out89/04.hwpx')
import pair as PR
_t=PR.tx; PR.tx=lambda s:re.sub(r'(\s*_\{\s*\})+','',_t(re.sub(r'\bbarz\b','bar z',s)))
UN={1:'다항식의 연산',2:'항등식과 나머지정리',3:'인수분해와 복소수',4:'이차방정식',5:'이차함수',6:'여러 가지 방정식',7:'일이차부등식',8:'연립부등식',9:'순열과 조합',10:'행렬'}
ti={u:re.sub(r'\s+',' ',txt(r.G[0][0]))[:0] for u,r in F.items()}
M=[(1,16,6,'STEP 1 ω 문제들 곁(6-25)','x³=-1의 허근 ω로 푸는 문제입니다. ω는 6단원에서 처음 나옵니다.'),
(1,80,4,'STEP 4','이차방정식의 근과 계수의 관계로 풉니다.'),
(3,105,6,'STEP 4','z⁴+z=0을 풀어 z³=-1의 성질을 씁니다.'),
(3,106,1,'STEP 4, 1-81 곁','(ac+bd)²+(ad-bc)² 전개로 풀고 복소수·인수분해는 안 씁니다. 1-81과 같은 풀이입니다.'),
(4,9,8,'STEP 1, 8-28 곁','판별식 두 개로 연립이차부등식을 풉니다. 8-28과 같은 유형입니다.'),
(4,31,3,'STEP 1, 3-15 곁','x⁴ 꼴 식을 정수 계수로 인수분해하는 문제입니다.'),
(4,81,5,'STEP 4','절댓값이 있는 이차함수의 그래프와 직선이 세 점에서 만날 조건입니다. 5-59와 같은 유형입니다.'),
(4,86,8,'STEP 4','(p+3)(p-1)<0과 p<0을 함께 풉니다.'),
(4,92,7,'STEP 4','판별식으로 이차부등식을 세워 식의 값의 범위를 구합니다. 7-40과 같은 방법입니다.'),
(5,16,8,'STEP 1, 8-32 곁','이차부등식 세 개를 연립합니다.'),
(5,66,8,'STEP 4, 8-88 곁','(a+6)(a-2)>0과 다른 조건을 연립합니다.'),
(5,99,8,'STEP 4, 8-88 곁','1-2a+2-a²의 부호를 이차부등식으로 풉니다.'),
(6,6,7,'STEP 4, 7-86 곁','인수분해한 뒤 이차부등식 4a²-16a-1<0을 풉니다.'),
(6,63,8,'STEP 4, 8-90 곁','판별식, 합, 곱의 조건 세 개를 연립합니다.'),
(6,72,4,'STEP 3 유형 09, 4-77 곁','이차방정식 두 개의 공통근 문제로, 4-77과 거의 같은 유형입니다.'),
(6,100,4,'STEP 4','이차방정식 두 개의 근의 성질만 묻습니다.'),
(6,95,7,'STEP 4','판별식으로 이차부등식을 세워 최댓값을 구합니다. 7-68과 같은 방법입니다.'),
(6,96,7,'STEP 4','6-95와 같은 방법입니다.'),
(7,62,5,'STEP 3 유형 01, 5-48 곁','이차함수 그래프의 대칭과 최댓값 문제로, 부등식을 풀지 않습니다.'),
(7,66,5,'STEP 1, 5-19 곁','제한된 범위에서 이차함수의 최대·최소입니다. 5-19와 같은 유형입니다.')]
W=[(1,65,3,'','인수분해 공식 활용에 가깝지만 곱셈공식의 활용으로도 볼 수 있습니다.'),
(1,32,2,'','2-16과 같은 유형이지만 해설이 조립제법이라 1단원에 있어도 됩니다.'),
(4,83,3,'','완전제곱식으로 인수분해하는 문제인데 해설은 판별식을 씁니다.'),
(7,85,5,'','두 그래프의 교점 문제입니다. 해설은 무리식 부등식을 풀지만 이차함수의 그래프로도 풀립니다.')]
g3={3:[2,109],5:[74,81,101,103,105],6:[33,105,107],7:[37],9:[4,5,8,9,10,16,23,38,40,41,69,71,77,96,112,113,114,120,121],10:[35]}
g2={4:[33,44],5:[3,7,10,11,21,27,28,30,33,36,40,44,51,52,61,62,73,75,76,82,89,90,92],6:[9],7:[16,17,24,52,76,89],8:[24,61,62]}
g1={4:[34,45],6:[49],8:[42,43],9:[17,44,48,49,53,54,55,56,57,58,59,60,70,101]}
con=[(3,37),(7,12),(8,28),(8,5)]
cnt=lambda g:sum(map(len,g.values()))
if __name__=='__main__':
    IT=[]
    for u,r in F.items():
        if u==1: continue
        for n in r.G:
            for p in r.G[n]:
                for x in p.iter(H+'pic',H+'container'):
                    if x.find(H+'pos') is None or isen(x): continue
                    w,h=int(x.find(H+'sz').get('width')),int(x.find(H+'sz').get('height')); t=''.join(x.itertext())
                    if h<3400 or n==0 or (re.search('유형|STEP|개념',t) and h<5000): continue
                    IT.append((u,n,f'<img src="{img(r,x.find(".//{*}img").get("binaryItemIDRef"))[0]}" style="width:{w/75*.95:.0f}px">' if x.tag==H+'pic' else '<div style="zoom:.95">'+r.svg(x)+'</div>'))
    have={(u,n) for u,n,_ in IT}; al=[(u,n) for g in(g1,g2,g3) for u in g for n in g[u]]
    print('목록에 없는 그림',sorted(have-set(al)-set(con)),'그림 없는 번호',sorted(set(al)-have),'겹침',len(al)-len(set(al)),cnt(g3),cnt(g2),cnt(g1))
    def fig(g):
        o='';d=set()
        for u in g:
            o+=f'<h3>{u}단원 · {", ".join(map(str,g[u]))}번</h3><div class=fs>'
            for a,b,c in IT:
                if a==u and b in g[u]:
                    k=hash(c)
                    if (a,b,k) in d: continue
                    d.add((a,b,k)); o+=f'<div class=z><b>{a}-{b}</b><br>{c}</div>'
            o+='</div>'
        return o
    h=f'''<!doctype html><meta charset=utf8><title>찾은 목록</title><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script>{CSS}<style>
.fs{{display:flex;flex-wrap:wrap;gap:7px;align-items:flex-start}}.z{{border:1px solid #bbb;padding:3px 9px 7px;break-inside:avoid}}.z b{{color:#b00}}h3{{margin:12px 0 5px;font-size:14px;break-after:avoid}}.fs{{break-before:avoid}}table.l{{border-collapse:collapse;width:100%;font-size:12.5px}}.l td,.l th{{border:1px solid #bbb;padding:4px 7px;text-align:left;vertical-align:top}}.l th{{background:#eef3fa}}.l tr{{break-inside:avoid}}.g{{grid-template-columns:1.25fr 1fr}}</style>
<h1>SKYMATH 공통수학1 · 옮길 문제와 다시 그릴 그림</h1><p class=i0>번호는 지금 파일의 번호이고, 1단원은 다시 올려 주신 파일의 번호입니다. 교재에서 옮기거나 다시 그린 것은 아직 없습니다.</p>
<h2>1. 다른 단원이 더 맞는 문제 {len(M)}개</h2><table class=l><tr><th>지금 번호<th>옮길 단원<th>넣을 자리<th>까닭</tr>'''
    h+=''.join(f'<tr><td><b>{u}-{n}</b><td>{v}단원 {UN[v]}<td>{w}<td>{y}</tr>' for u,n,v,w,y in M)+'</table>'
    h+=f'<h3>옮겨도 되고 그대로 둬도 되는 문제 {len(W)}개</h3><table class=l><tr><th>지금 번호<th>옮긴다면<th>까닭</tr>'+''.join(f'<tr><td><b>{u}-{n}</b><td>{v}단원<td>{y}</tr>' for u,n,v,w,y in W)+'</table>'
    h+='''<h3>같은 문제가 두 번 들어 있는 것</h3><table class=l><tr><th>번호<th>제안</tr>
<tr><td><b>5-95 = 8-89</b><td>이차부등식을 쓰므로 8-89를 남기고 5-95를 지웁니다.</tr><tr><td><b>4-6 = 9-100 (1)</b><td>주사위 문제입니다. 9-100은 (2)가 이어지므로 그대로 두고, 4-6을 지우거나 숫자를 바꿉니다.</tr>
<tr><td><b>1-27 = 1-67</b><td>한쪽을 지우거나 숫자를 바꿉니다.</tr><tr><td><b>6-48 = 6-94</b><td>6-48은 STEP 2 기출이므로 남기고 6-94를 지우거나 바꿉니다.</tr></table>
<h2>옮길 문제 보기</h2>'''
    for u,n,v,w,y in M:
        a,x=F[u].item(n)
        h+=f'<div class=i><div class=h>{u}-{n}<span>→ {v}단원 {UN[v]} · {w}</span></div><div class=g><div>{a}<div class=a>답 {x}</div></div><div class=nt style="align-self:start">{y}</div></div></div>'
    h+=f'<h2 style="break-before:page">2. 먼저 다시 그릴 그림 ({cnt(g3)}문제)</h2><p class=i0>스캔이라 흐리거나, 입체 음영·원색·회색 칠이 남아 있어 그림 약속과 다른 것입니다.</p>'+fig(g3)
    h+=f'<h2 style="break-before:page">3. 모양을 맞추려면 다시 그릴 그림 ({cnt(g2)}문제)</h2><p class=i0>한글 도형으로 그린 그림입니다. 내용은 쓸 수 있지만 글자가 선에 걸리거나 붙고, 선 굵기와 축 이름 자리가 새 그림과 다릅니다. 여기 보이는 글자 자리는 한글 화면과 조금 다를 수 있습니다.</p>'+fig(g2)
    h+=f'<h2 style="break-before:page">4. 그대로 둬도 되는 그림 ({cnt(g1)}문제)</h2><p class=i0>이미 새로 그렸거나(4-34, 9-70), 선명한 기출 그림·삽화입니다. 9단원 35·45·83·92번은 표로 만든 그림이고, 3·7·8단원 개념 상자 안의 그림은 문제 그림이 아니라서 여기에 넣지 않았습니다.</p>'+fig(g1)
    h+='''<script>document.querySelectorAll('.m').forEach(e=>{try{katex.render(e.dataset.t,e,{throwOnError:true,strict:false})}catch(x){e.textContent='⟦'+e.dataset.t+'⟧';e.style.color='red'}})</script>'''
    open('gs/rep.html','w').write(h)
