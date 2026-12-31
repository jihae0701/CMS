import sys,re,json,os,base64; S='/tmp/claude-0/s/143653487657/scratchpad/'; os.chdir(S+'ns'); sys.path[:0]=['scr']
import pair as PR
from pair import R,H
_t=PR.tx; PR.tx=lambda s:re.sub(r'(\s*_\{\s*\})+','',_t(re.sub(r'\bbarz\b','bar z',re.sub(r'rm[\s~`{]*angle',lambda m:'angle rm '+'{'*m[0].count('{'),re.sub(r'(\d)(LEFT|RIGHT)',r'\1 \2',s.replace('BECAUSE','because').replace('TRIANGLE','triangle').replace('ANGLE','angle').replace('rm angle','angle rm').replace('over{','over {').replace('\U000f005a',' QPQ ')))))).replace('QPQ',r'\parallel ')
MAP=json.load(open(S+'f3/map.json')); UN={1:'다항식의 연산',2:'항등식과 나머지정리',3:'인수분해와 복소수',4:'이차방정식',5:'이차함수',6:'여러 가지 방정식',7:'일이차부등식',8:'연립부등식',9:'순열과 조합',10:'행렬'}
B={u:R('out89/02.hwpx' if u==2 else S+f'f3/out/{u:02d}.hwpx') for u in UN}
CSS=re.search(r"<style>.*?</style>",open('scr/pair.py').read(),re.S)[0]
MVF=lambda s:re.sub(r'(<p class="">)(오|오른쪽 ?)(<div class=fig>.*?</div>)',r'\1\3\2',s)
CUT=lambda s:MVF(re.sub(r'<p class="">(?:(?!</p>).)*<span class=nb>(?:\d+\. ?(?:'+'|'.join(UN.values())+r'|일·이차부등식))</span>.*','',s))
MV='1-80 3-106 4-9 4-31 4-81 4-86 4-92 5-16 5-66 5-99 6-6 6-63 6-72 6-95 6-96 6-100 7-62 7-66'.split()
def sol(u,n):
    P=B[u].G[n][0].find('.//'+H+'endNote').find(H+'subList').findall(H+'p'); z=re.split('<br>',re.sub(r'^\s*<br>','',B[u].inl(P[0])),maxsplit=1)
    return (f'<p>{z[1]}</p>' if len(z)>1 else '')+''.join(f'<p>{x}</p>' for p in P[1:] if (x:=B[u].inl(p)).strip())
h=f'''<!doctype html><meta charset=utf8><title>옮긴 문제와 새 그림</title><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script>{CSS}<style>.g{{grid-template-columns:1fr 1fr}}.sol p{{font-size:10.8px}}table{{border-collapse:collapse;font-size:11.5px;width:100%}}.tt{{columns:2;column-gap:16px}}.tt td,.tt th{{border:1px solid #bbb;padding:3px 7px;text-align:center}}.tt tr{{break-inside:avoid}}.og img{{max-width:78%;max-height:230px}}</style>
<h1>SKYMATH 공통수학1 · 옮긴 문제와 새 그림</h1><p class=i0>고친 한글 파일에서 읽었습니다. 화살표 왼쪽은 지난번 파일의 번호, 오른쪽은 새 번호입니다.</p>
<h2>옮긴 문제 18개</h2><div class=tt><table><tr><th>전 번호<th>새 번호</tr>'''+''.join(f'<tr><td>{a.replace("-","단원 ")}번<td><b>{MAP[a].replace("-","단원 ")}번</b></tr>' for a in MV)+'</table></div>'
for a in MV:
    u,n=map(int,MAP[a].split('-')); x,y=B[u].item(n); h+=f'<div class=i><div class=h>{a.replace("-","단원 ")}번 → {u}단원 {n}번<span>{UN[u]}</span></div><div class=g><div>{CUT(x)}<div class=a>답 {y}</div></div><div class=sol><div class=k>해설</div>{sol(u,n)}</div></div></div>'
h+='<h2>다시 그린 문제 그림 31문제</h2><p class=i0>왼쪽이 고친 파일의 문제, 오른쪽이 원래 그림입니다.</p>'
g3={3:[2,109],5:[74,81,101,103,105],6:[33,105,107],7:[37],9:[4,5,8,9,10,16,23,38,40,41,69,71,77,96,112,113,114,120,121],10:[35]}
for v,L in g3.items():
    for n in L:
        a=f'{v}-{n}'; u,m=map(int,MAP[a].split('-')); x,y=B[u].item(m); im=''.join(f'<img src="data:image/png;base64,{base64.b64encode(open(S+f"f3/orig/{a}{s}.png","rb").read()).decode()}">' for s in(('',) if a!='5-105' else ('',)))
        h+=f'<div class=i><div class=h>{u}단원 {m}번<span>{"전 번호 "+str(n)+"번" if n!=m else "번호 그대로"}</span></div><div class=g><div>{CUT(x)}</div><div class=og><div class=k>원래 그림</div>{im}</div></div></div>'
h+='''<script>document.querySelectorAll('.m').forEach(e=>{try{katex.render(e.dataset.t,e,{throwOnError:true,strict:false})}catch(x){e.textContent='⟦'+e.dataset.t+'⟧';e.style.color='red'}})</script>'''
open('gs/mv.html','w').write(h)
