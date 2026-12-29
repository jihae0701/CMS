import pickle,re,json,sys,html
sys.path.insert(0,'scr'); from chk import load,T,P
D=load(); t={f"{x['u']}-{x['n']}":x for x in T}
UN={'1':'다항식의 연산','2':'항등식과 나머지정리','3':'인수분해','4':'이차방정식','5':'이차함수','6':'여러 가지 방정식','7':'이차부등식','8':'연립부등식','9':'순열과 조합'}
DUP={231:'유형서 1단원 17번',909:'유형서 1단원 50번',897:'유형서 3단원 157번',758:'유형서 1단원 31번',458:'유형서 2단원 110번',804:'CLIMATH(c) 워크북 81번',331:'CLIMATH(c) 워크북 81번',682:'이 자리의 원래 문제',336:'CLIMATH(m) 본책 5단원 197번',720:'CMStory 라이트 6단원 347번',208:'CLIMATH(c) 워크북 264번',1022:'CLIMATH(m) 본책 8단원 323번',617:'유형서 8단원 420번',541:'유형서 9단원 484번',225:'CLIMATH(c) 본책 8단원 41번',597:'CLIMATH(m) 본책 10단원 366번'}
def src(n):
    m=re.match(r'20(\d\d)_(\d)-(\d)_(중간|기말)_(.+)-(\S+)$',P[n]['id'])
    return f"20{m[1]}년 {m[3]}학기 {m[4]} · {m[5]} {m[6]}번"
def oth(o): return ', '.join(f"{re.sub('CMStory 유형서','유형서',k).replace('(바뀐 문제)','').replace('스토리 라이트','CMStory 라이트')} {'·'.join(v)}" for k,v in o.items())
if __name__=='__main__':
    from collections import Counter
    c=Counter(len(x['c']) for x in D); nf=sum(1 for x in D for y in x['c'] if y['fig']); tot=sum(len(x['c']) for x in D)
    h=f'''<!doctype html><meta charset=utf8><title>SKYMATH 공통수학1 바꿀 문제 후보</title><link rel=stylesheet href=katex/katex.min.css><style>
@font-face{{font-family:N;src:url(R.ttf)}}@font-face{{font-family:N;font-weight:700;src:url(B.ttf)}}
body{{font:12.6px/1.72 N;color:#222;margin:0;word-break:keep-all}}h1{{font-size:20px;margin:0 0 6px}}.s{{color:#333;margin:0 0 12px;font-size:12px}}.s b{{color:#111}}
h2.u{{font-size:16px;margin:16px 0 8px;padding-bottom:4px;border-bottom:2px solid #2a4d8f;color:#2a4d8f;break-after:avoid}}
.i{{border:1px solid #bbb;border-radius:7px;margin:0 0 11px;padding:9px 13px 6px;break-inside:avoid}}.h{{font-size:14px;font-weight:700}}.h span{{font-size:11px;font-weight:400;color:#666;margin-left:8px}}
.o{{background:#f2f2f2;border-radius:5px;padding:4px 10px;margin:4px 0 5px;font-size:12px}}.c{{padding:6px 0 6px;border-top:1px dashed #ccc}}.o+.c{{border:0}}
.k{{display:inline-block;font-weight:700;border-radius:4px;padding:0 7px;background:#dfe7f5;color:#2a4d8f;font-size:11.5px;margin-right:7px}}.k.r{{background:#2a4d8f;color:#fff}}
.f{{font-size:11.5px;color:#444}}.g{{font-size:11px;color:#1b6e3c;border:1px solid #1b6e3c;border-radius:4px;padding:0 5px;margin-left:7px}}.w{{font-size:11.3px;color:#b3261e}}.m{{font-size:11.3px;color:#7a5200}}.a{{font-weight:700}}.x{{color:#b3261e;padding:3px 0 5px}}
table.t{{border-collapse:collapse;margin:4px 0 4px 20px}}.t td{{padding:1px 9px;text-align:center}}.t .d{{border-right:1px solid #333}}.t .u td:not(.d):not(.n){{border-bottom:1px solid #333}}.t .r{{border-left:1px solid #333}}
.katex{{font-size:1.06em}}</style>
<h1>SKYMATH 공통수학1 · 다른 교재와 겹치는 91문제의 바꿀 후보</h1><p class=s>후보 <b>{tot}문항</b>은 모두 올려 주신 내신 시험지에서 골랐고, 모든 정답을 직접 풀어 확인했습니다. 학교·시험·문항 번호를 함께 적었습니다.<br>
후보가 2개인 자리 {c[2]}곳, 1개인 자리 {c[1]}곳, 마땅한 후보가 없는 자리 {c[0]}곳입니다. <b>추천</b>은 원래 문제와 유형이 가깝고 우리 교재와 덜 닮은 쪽입니다.<br>
<span class=w>빨간 글</span>은 식은 다르지만 숫자만 바꾼 것처럼 꼴이 같은 문제가 우리 교재에 있다는 뜻입니다. <span class=g>그림</span>은 시험지에 그림이 있는 문항이며, 고르시면 그림도 함께 넣습니다. 보기 ①~⑤는 적지 않았습니다.</p>'''
    u=''
    for x in D:
        a=t[x['id']]; k=x['id'].split('-')
        if k[0]!=u: u=k[0]; h+=f'<h2 class=u>{u}단원 {UN[u]}</h2>'
        z=re.sub(r'\s+',' ',str(a['ans'])).strip()
        h+=f"<div class=i><div class=h>{k[0]}단원 {k[1]}번<span>겹치는 곳: {oth(a['other'])}</span></div><div class=o>원래 문제: {x['sum']} &nbsp;<span class=a>답 {html.escape(z)}</span></div>"
        if not x['c']: h+="<div class=x>내신 시험지에 같은 유형의 문제가 없어 후보를 넣지 못했습니다.</div>"
        for i,y in enumerate(x['c']):
            r=i==0 and y['n'] not in DUP
            h+=f"<div class=c><span class='k{' r' if r else ''}'>후보 {i+1}{' · 추천' if r else ''}</span><span class=f>{src(y['n'])}</span>{'<span class=g>그림</span>' if y['fig'] else ''}<div>{y['q']} &nbsp;<span class=a>답 {y['a']}</span></div>"
            if y['n'] in DUP: h+=f"<div class=w>숫자만 다른 같은 꼴: {DUP[y['n']]}</div>"
            if y['memo']: h+=f"<div class=m>{y['memo']}</div>"
            h+='</div>'
        h+='</div>'
    open('out/c.html','w').write(h)
    print(tot,c,nf); print([src(y['n']) for x in D for y in x['c']][::11]); print([oth(a['other']) for a in T][:12]); print({P[y['n']]['src'] for x in D for y in x['c'] if '평촌고' in P[y['n']]['src']}); print([a['ans'] for a in T])
