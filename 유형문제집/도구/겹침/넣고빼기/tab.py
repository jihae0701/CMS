import json,os
S='/tmp/claude-0/s/143653487657/scratchpad/'; R=json.load(open(S+'f9/steps.json')); T='다항식의 연산/항등식과 나머지정리/인수분해와 복소수/이차방정식/이차함수/여러 가지 방정식/경우의 수 7/경우의 수 8/순열과 조합/행렬'.split('/')
import glob
for u in range(1,11):
    f=glob.glob(S+f'f3/z/{u}. *'); T[u-1]=os.path.basename(f[0]).split('. ',1)[1].split('(20')[0] if f else T[u-1]
print(T)
r='';A=[0]*5;B0=0
for u in range(1,11):
    c,g=R[f'{u}-1']; o=R[f'{u}-0'][0]; v=[c[str(k)] for k in range(1,5)]; t=sum(v); b=sum(o.values()); B0+=b
    for i,z in enumerate(v+[t]): A[i]+=z
    r+=f'<tr><th>{u}</th><td class=l>{T[u-1]}</td>'+''.join(f'<td><b>{v[k-1]}</b><i>{g[str(k)][0]}~{g[str(k)][1]}</i></td>' for k in range(1,5))+f'<td class=t><b>{t}</b></td><td>{b}</td><td>{"" if t==b else f"{t-b:+d}".replace("-","−")}</td></tr>'
r+='<tr class=s><th colspan=2>합계</th>'+''.join(f'<td><b>{z}</b></td>' for z in A)+f'<td>{B0}</td><td>{A[4]-B0:+d}</td></tr>'.replace('-','−')
new=[('2단원 42번','{f(x)}³이 들어 있는 항등식으로 다항식 정하기','영훈고 16번','⑤'),('4단원 56번','두 방정식의 근의 조건으로 이차함수의 식 정하기','권선고 14번','⑤'),('4단원 65번','계수를 잘못 보고 푼 이차방정식','용화여고 7번','−14'),('5단원 53번','f(t)가 계수로 들어 있는 방정식의 실근의 개수','목동고 14번','②'),('5단원 58번','이차함수와 일차함수의 합·차 조건','관악고 17번','④'),('5단원 72번','구간이 움직일 때의 최댓값과 최솟값','산본고 서술형 5번','29/4'),('5단원 77번','이차함수의 그래프와 직선이 만드는 도형의 넓이 (새 유형)','풍문고 11번','①'),('9단원 82번','조건에 따라 요일표에 배정하는 경우의 수','평촌고 기말','③')]
out=[('3단원',17,'7, 13, 22, 36, 42, 75, 77, 78, 82, 83, 84, 94, 96, 97, 100, 113, 114'),('4단원',1,'58 (고치기 전 71번과 같은 문제)'),('5단원',5,'15, 50, 53, 86, 87'),('6단원',4,'87, 88, 89, 90'),('9단원',22,'66, 71, 87, 88, 89, 90, 91, 93, 95, 96, 97, 98, 100, 101, 102, 105, 108, 109, 112, 117, 118, 119')]
h=f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:K;src:url(R.ttf)}}@font-face{{font-family:K;font-weight:700;src:url(B.ttf)}}*{{box-sizing:border-box}}body{{font:12.5px/1.5 K;color:#222;margin:0}}h1{{font-size:21px;margin:0 0 3px}}h2{{font-size:14.5px;margin:20px 0 6px}}p{{margin:0 0 10px;color:#555}}table{{border-collapse:collapse;width:99.7%}}td,th{{border:1px solid #b9c0cc;padding:4.5px 7px;text-align:center}}thead th{{background:#e9eef8}}.l{{text-align:left}}td i{{font-style:normal;color:#777;font-size:10.5px;margin-left:6px}}.t{{background:#f6f8fc}}.s td,.s th{{background:#eef1f7;font-weight:700}}</style>
<h1>SKYMATH 공통수학1 단원별·STEP별 문제 수</h1><p>작은 글씨는 그 STEP의 문제 번호이다. STEP 2(모의고사 기출)는 그대로이다.</p>
<table><thead><tr><th>단원</th><th>제목</th><th>STEP 1</th><th>STEP 2</th><th>STEP 3</th><th>STEP 4</th><th>전체</th><th>고치기 전</th><th>차이</th></tr></thead>{r}</table>
<h2>새로 넣은 문제 8개</h2><table><thead><tr><th>새 번호</th><th>유형</th><th>2026 내신 시험지</th><th>답</th></tr></thead>{"".join(f"<tr><td>{a}</td><td class=l>{b}</td><td>{c}</td><td>{d}</td></tr>" for a,b,c,d in new)}</table>
<h2>뺀 문제 49개 (고치기 전 번호)</h2><table><thead><tr><th>단원</th><th>개수</th><th>번호</th></tr></thead>{"".join(f"<tr><td>{a}</td><td>{b}</td><td class=l>{c}</td></tr>" for a,b,c in out)}</table>'''
open(S+'ns/gs/p8.html','w').write(h)
