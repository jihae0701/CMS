# 표시대로 바꾼 60자리를 완성된 한글 파일(out89)에서 읽어 확인용 PDF로: python3 scr/done88.py
import sys,re; sys.path.insert(0,'scr')
import data88, pair as PR
from pair import R,H,UN
from rec2 import new
_tx=PR.tx; PR.tx=lambda s:_tx(re.sub(r'\bbar (A[PBH]|P[ABH])\b',r'overline {rm \1}',s.replace('alpha beta over2','{alpha beta} over 2')) if 'alpha beta over2' in s or re.search(r'\{ *bar A',s) else s)   # 4-36 해설 식 보기용
src=open('scr/pair.py').read(); CSS=re.search(r"<style>.*?</style>",src,re.S)[0]
V='숫자 변형'; T={}
for x in '''1-40 추천 1 · 2025 화성고 3번
1-41 원래 문제 숫자 변형
1-42 추천 1 · EBS 고난도 중간 4번
1-43 원래 문제 · 적어 주신 식으로 수정
1-44 원래 문제 · 적어 주신 식으로 수정
1-45 추천 1 · 2026 은평고 7번
1-46 추천 1 · 2026 경기고 8번 (선분 AG 실선)
1-48 원래 문제 숫자 변형
1-50 원래 문제 숫자 변형
1-55 추천 1 · EBS 고난도 중간 1번
1-56 추천 2 · 2026 목동고 18번
1-58 추천 2 · 2026 수내고 10번
1-59 추천 1 · 2026 백암고 4번 (선분 AG 실선)
1-64 원래 문제 · 2.99로 수정
1-65 추천 2 · 2026 영동일고 5번
1-68 추천 1 · 2025 화성고 8번
2-2 추천 1 · 2026 이의고 10번
2-6 원래 문제 · x-3y=1로 수정
2-15 추천 2 수정 · 2026 백영고 12번
2-40 원래 문제 숫자 변형
2-41 추천 1 · 2026 광교고 10번
2-45 추천 1 · 2026 태원고 16번
2-46 원래 문제 숫자 변형
2-48 추천 1 수정 · 2026 서현고 22번
2-49 추천 2 · EBS 고난도 중간 42번
2-52 추천 2 · 2025 화성고 13번
2-58 추천 1 · 2025 백영고 14번 (단답형으로)
2-60 추천 1 수정 · 2026 권선고 12번
2-61 원래 문제 숫자 변형
2-68 원래 문제 그대로
2-84 원래 문제 숫자 변형 (단답형으로)
2-86 STEP 4에 새로 넣음 · 2026 보인고 14번
3-112 추천 1 · 2025 동탄국제고 17번
4-36 원래 문제로 되돌림
4-55 추천 2 수정 · EBS 고난도 중간 58번
4-56 추천 2 수정 · 2026 산본고 9번
4-71 표시가 없어 지금 교재 그대로 · 2026 수리고 19번
4-74 추천 2 · 2026 운유고 18번
5-26 추천 1 · 2025 선부고 16번
5-49 원래 문제로 되돌림
5-70 추천 1 · 2026 이의고 21번
5-75 원래 문제로 되돌림
5-91 원래 문제 숫자 변형
6-9 원래 문제로 되돌림
6-37 추천 1 · EBS 고난도 중간 36번
6-70 추천 2 · EBS 고난도 기말 4번
6-80 추천 2 · 2025 김포제일고 6번
7-56 원래 문제 숫자 변형
7-60 추천 1 · 2024 용인외대부고 16번
7-61 추천 1 · 2024 성문고 7번
7-63 표시가 없어 지금 교재 그대로 · 2026 관양고 18번
7-69 표시가 없어 지금 교재 그대로 · 2025 아름고 12번
7-81 추천 2 · 2025 경희고 10번
7-89 원래 문제로 되돌림
8-30 추천 2 · EBS 고난도 기말 10번
8-74 원래 문제 숫자 변형
8-89 추천 1 · EBS 고난도 기말 8번
8-93 원래 문제 숫자 변형
9-70 추천 2 · EBS 고난도 기말 19번
9-81 추천 1 · EBS 고난도 기말 26번'''.split('\n'): k,_,t=x.partition(' '); T[k]=t
assert len(T)==60
NT={'2-15':'첫 조건의 나누는 식을 x²+x로 바꿨습니다. x²+3x+2로 두면 f(0)을 알 수 없어 a, b가 정해지지 않습니다.',
'2-48':'x+4를 x-4로 바꿨습니다. x³-2x²+2x-1=(x-1)(x²-x+1)로 나누려면 f(1)이 필요합니다.',
'2-60':'적어 주신 좌변을 (x+1)⁵+2(x+1)³-3으로 읽었습니다.',
'4-36':'원래 한글 파일에도 그림이 없습니다.','4-56':'방정식을 x²-3x+3=0으로 바꾸고, 구하는 식은 적어 주신 보기(ex)를 썼습니다.',
'1-40':'시험지에 없던 선지는 지금 교재에 있던 것입니다.'}
del NT['1-40']
if __name__=='__main__':
    B={u:R(f'out89/{u:02d}.hwpx') for u in range(1,10)}
    h=f'''<!doctype html><meta charset=utf8><title>표시대로 바꾼 문제</title><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script>{CSS}<style>.g{{grid-template-columns:1fr 1fr}}.sol p{{font-size:10.8px}}</style>
<h1>SKYMATH 공통수학1 · 표시대로 바꾼 문제 확인용</h1><p class=i0>완성된 한글 파일에 들어간 문제(왼쪽)와 해설(오른쪽)입니다. 번호는 표시해 주신 PDF와 같은 번호입니다.</p>'''
    u0=0
    for k,t in T.items():
        u,n=map(int,k.split('-')); m=86 if k=='2-86' else new(u,n)
        if u!=u0: u0=u; h+=f'<h2>{u}단원 {UN[u]}</h2>'
        a,x=B[u].item(m); a=re.sub(r'<p class="">(?:(?!</p>).)*<span class=nb>2\. 항등식과 나머지정리</span>.*','',a) if k=='2-86' else a; sl=B[u].G[m][0].find('.//'+H+'endNote').find(H+'subList').findall(H+'p'); z0=re.split('<br>',re.sub(r'^\s*<br>','',B[u].inl(sl[0])),maxsplit=1)[1:]; s=''.join(f'<p>{z}</p>' for z in z0+[B[u].inl(p) for p in sl[1:]] if z.strip())
        s=re.sub(r'left:|top:',lambda z:z[0],s)
        h+=f'<div class=i><div class=h>{u}단원 {m}번<span>{t}</span></div><div class=g><div>{a}<div class=a>답 {x}</div>{"<div class=nt>"+NT[k]+"</div>" if k in NT else ""}</div><div class=sol><div class=k>해설</div>{s}</div></div></div>'
    h+='''<script>document.querySelectorAll('.m').forEach(e=>{try{katex.render(e.dataset.t,e,{throwOnError:true,strict:false})}catch(x){e.textContent='⟦'+e.dataset.t+'⟧';e.style.color='red'}})</script>'''
    open('gs/done.html','w').write(h)
