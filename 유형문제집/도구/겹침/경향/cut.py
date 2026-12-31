# 100문제가 넘는 3·5·6·9단원에서 뺄 문제 추천(교재는 고치지 않음) → f7/gs/pv.html
import re
s=open('/tmp/claude-0/s/143653487657/scratchpad/f3/scr/rep.py').read().split("MV='1-80")[0]
s=re.sub(r"^B=\{.*$","B={u:R(S+(f'f6/out/{u:02d}.hwpx' if u==6 else f'f4/out/{u:02d}.hwpx' if u in(5,9) else f'f3/out/{u:02d}.hwpx')) for u in(3,5,6,9)}",s,flags=re.M); exec(s)
r3=open(S+'f3/scr/rep.py').read()
# 번호:(남길 번호, 까닭)
C={3:({7:(62,'같은 식을 인수분해하는 문제'),13:(64,'네 일차식의 곱을 완전제곱식으로 만드는 같은 풀이'),22:(68,'인수분해하여 큰 수를 대입하는 같은 풀이'),36:(23,'순허수가 될 조건을 묻는 쉬운 계산'),42:(41,'i의 거듭제곱에 계수를 붙인 합'),75:(74,'i의 거듭제곱에 계수를 붙인 합'),77:(76,'ω의 거듭제곱 값 구하기'),78:(76,'ω의 거듭제곱 값 구하기'),82:(47,'√a√b=-√ab에서 부호를 정하는 같은 풀이'),83:(45,'음수의 제곱근 [보기] 문제'),84:(20,'문자만 바꾼 거의 같은 문제'),94:(34,'켤레복소수 성질 [보기] 문제'),96:(73,'i의 거듭제곱으로 만든 f(n)의 합'),97:(None,'복소수를 좌표평면의 점에 대응시키는 문제라 지금 교육과정과 거리가 있음'),100:(60,'순서쌍 (m, n)의 개수를 구하는 같은 풀이 (60번은 STEP 2)'),113:(16,'정수 계수로 인수분해되는 사차식의 개수'),114:(115,'115번 풀이에 그대로 들어 있는 인수분해')},
 {95:(73,'i의 거듭제곱의 합'),108:(None,'인수정리와 정수근만으로 고르는 짧은 문제'),109:(None,'삼각형 넓이의 비를 쓰는 중학 도형 문제에 가까움')}),
5:({15:(65,'한 근이 1과 2 사이에 있을 조건'),50:(51,'축의 위치로 판단하는 [보기] 문제'),53:(40,'세 이차함수의 합의 근 (40번은 STEP 2)'),86:(83,'이차함수의 그래프와 직선의 위치 관계, 쉬운 계산'),87:(None,'STEP 4에 놓기에는 쉬운 한 단계 계산')},
 {48:(51,'축의 위치로 함숫값 비교'),64:(13,'두 근이 모두 한 수보다 크거나 작을 조건'),93:(None,'|y|가 들어간 곡선이라 최근 내신에서는 보기 어려움'),98:(60,'절댓값 방정식이 세 실근을 가질 조건')}),
6:({87:(24,'ω로 만든 z의 z×(z의 켤레) 값'),88:(75,'ㄷ이 75번과 같은 문제'),89:(57,'근을 대입하여 차수를 낮추는 같은 풀이'),90:(91,'서로 다른 정수의 곱으로 근을 찾는 같은 풀이')},
 {78:(74,'ω의 거듭제곱이 되풀이되는 합'),96:(None,'미지수가 3개인 연립방정식의 해가 무수히 많을 조건'),100:(36,'곱 꼴로 고쳐 푸는 부정방정식'),102:(None,'글이 길고 유리식 정리가 많은 활용')}),
9:({66:(6,'모두 자기 것이 아닌 것을 갖는 경우 (6·64번에 있음)'),71:(17,'영역에 색칠하는 같은 풀이'),87:(63,'자리 숫자의 합으로 나누어 세는 문제'),88:(6,'같은 자리에 오지 않게 늘어놓기'),89:(None,'배수의 개수를 세는 쉬운 계산'),90:(14,'지불할 수 있는 금액의 수'),91:(13,'약수의 개수로 2ˣ3ʸ 꼴 세기'),93:(22,'홀수끼리 이웃하지 않게 늘어놓는 같은 풀이'),95:(36,'순서가 정해진 배열'),96:(None,'지나는 순서를 직접 따져 세는 문제'),97:(74,'크기순·사전순으로 몇 번째인지 찾기'),98:(78,'조건에 맞게 대표 뽑기'),100:(61,'주사위 두 눈으로 만든 이차방정식'),101:(77,'좌석에 이웃하게 앉기'),102:(64,'자기 것이 아닌 것을 갖는 경우 (6·64번에 있음)'),105:(72,'이웃·이웃하지 않는 조건의 배열'),108:(None,'같은 것이 있는 순열을 여러 번 쓰는 문제'),109:(None,'같은 것이 있는 순열을 여러 번 쓰는 문제'),112:(43,'점을 이어 만드는 삼각형의 개수'),117:(34,'합이 3의 배수가 되는 경우'),118:(50,'만들 수 있는 수의 총합 (50번은 STEP 2)'),119:(None,'글과 표가 길고 풀이는 곱셈뿐')},
 {3:(46,'막대로 만드는 삼각형의 개수 (46번은 STEP 2)'),104:(81,'이웃하지 않게 늘어놓는 문자열'),114:(42,'원 위의 점으로 만드는 삼각형'),121:(None,'말판 이동을 하나씩 세는 문제')})}
ST={3:(48,60,83,116),5:(35,46,76,104),6:(37,51,83,103),9:(45,60,83,121)}
st=lambda u,n:1+sum(n>b for b in ST[u][:3])
for u,(a,b) in C.items():
    assert not set(a)&set(b) and all(st(u,n)!=2 for n in [*a,*b]) and all(k is None or (k not in a and k not in b) for k,_ in [*a.values(),*b.values()]),u
    assert ST[u][3]-len(a)==99
if __name__=='__main__':
    h=f'<!doctype html><meta charset=utf8><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script>{CSS}<style>.g{{grid-template-columns:1fr 1fr}}.g>div{{font-size:11px}}.tt{{border-collapse:collapse;width:100%;font-size:11.5px;margin:8px 0}}.tt th,.tt td{{border:1px solid #aaa;padding:4px 7px;text-align:center}}.tt th{{background:#eef3f8}}.tt td.l{{text-align:left}}h2{{break-after:avoid}}.fig img{{max-height:150px}}.k{{font-weight:700;color:#444}}h3{{font-size:13px;margin:10px 0 4px;break-after:avoid}}</style>'
    h+='<h1>SKYMATH 공통수학1 · 100문제가 넘는 단원에서 뺄 문제 추천</h1><p class=i0>추천만 적은 것이고 교재는 고치지 않았습니다. 번호는 지금 파일의 번호입니다. 먼저 뺄 문제를 모두 빼면 네 단원이 99문제씩 됩니다. STEP 2 모의고사 문제는 하나도 넣지 않았고, STEP 3은 유형마다 세 문제 이상 남습니다. 더 뺄 후보는 최근 경향 문제를 새로 넣을 자리를 만들 때 쓰시면 됩니다.</p>'
    h+='<table class=tt><tr><th>단원<th>지금<th>먼저 뺄 문제<th>빼고 나면<th>더 뺄 후보</tr>'
    for u,(a,b) in C.items(): h+=f'<tr><td>{u}. {UN[u]}<td>{ST[u][3]}<td class=l><b>{len(a)}문제</b>: {", ".join(map(str,a))}<td>99<td class=l>{", ".join(map(str,b))}</tr>'
    h+='</table>'
    for u,(a,b) in C.items():
        h+=f'<h2>{u}단원 {UN[u]}</h2>'
        for nm,L in (('먼저 뺄 문제',a),('더 뺄 후보',b)):
            h+=f'<h3>{nm} {len(L)}개</h3>'
            for n,(k,w) in L.items():
                x,y=B[u].item(n); r=''
                if k: q,z=B[u].item(k); r=f'<div class=k>남는 문제 {u}-{k}</div>{CUT(q)}<div class=a>답 {z}</div>'
                h+=f'<div class=i><div class=h>{u}-{n}<span>STEP {st(u,n)} · {w}</span></div><div class=g><div>{CUT(x)}<div class=a>답 {y}</div></div><div>{r}</div></div></div>'
    h+=r3[r3.index("<script>document"):r3.index("</script>'''")]+'</script>'
    def fx(m):
        z=m[1]; z=re.sub(r'(?<![\\])\bbar\s*(\\omega|z)',r'\\overline{\1}',z); z=re.sub(r'(?<![\\a-z])omega',r'\\omega',z); z=re.sub(r'sqrt-a',r'\\sqrt{-a}',z); z=re.sub(r'(?<!\\)sqrt-b',r'\\sqrt{-b}',z).replace('\\\\sqrt','\\sqrt')
        z=re.sub(r'\s*sup (\d)',r'^\1',z)
        z=re.sub(r'\{2\}over \{(-1\+ \\sqrt\{3\} i)\}',r'\\frac{2}{\1}',z)
        if z.startswith('f(n)= {\\begin'): z='f(n)='
        return 'data-t="'+z+'"'
    h=re.sub(r'data-t="([^"]*)"',fx,h)
    open(S+'f7/gs/pv.html','w').write(h.replace(r'\\end{cases}',r'\end{cases}'))
