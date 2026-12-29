import sys,re
sys.path.insert(0,'scr'); from sel import *
from l2h import text,conv
OV={ # 문제 글을 손본 것
'1-42':r"다음 조건을 만족시키는 $a$, $b$, $c$, $x$, $y$, $z$에 대하여 $a^3+b^3+c^3+(x+y)(y+z)(z+x)$의 값은?<br>(가) $a+b+c=5$, $a^2+b^2+c^2=31$, $\frac1a+\frac1b+\frac1c=-\frac35$<br>(나) $x+y+z=3$, $x^2+y^2+z^2=5$, $xyz=1$",
'1-68':r"$x=\sqrt7-2$일 때, $\frac{2x^4+9x^3-5x^2+3x+3}{x^3+4x^2-3x+6}=a+b\sqrt7$이다. 유리수 $a$, $b$에 대하여 $ab$의 값은?",
'2-30':r"$2023^{2025}-2022^{2024}$의 일의 자리의 수는?",
'2-58':r"최고차항의 계수가 $1$인 삼차다항식 $P(x)$가 다음 조건을 만족시킬 때, $P(x)$에서 $x$의 계수는?<br>(가) $P(x)$를 $x-1$로 나누었을 때의 나머지는 $2$이다.<br>(나) $xP(x)$를 $x-2$로 나누었을 때의 나머지는 $6$이다.<br>(다) $x^2P(x)$를 $x-3$으로 나누었을 때의 나머지는 $36$이다.",
'2-61':r"다음은 사차다항식 $P(x)=x^4+ax^3+bx^2+cx+d$를 조립제법을 이용하여 $x-2$로 나눈 몫과 나머지를 구하고, 그 몫을 다시 $x-1$로 나눈 몫과 나머지를 구하는 과정의 일부이다. $P(3)$의 값은? (단, $a$, $b$, $c$, $d$는 상수이다.)",
'3-112':r"$30$ 이하의 자연수 $n$에 대하여 다항식 $P(x)=x^4+4x^2-n^2-2n+3$이 다음 조건을 만족시킬 때, 모든 $n$의 값의 합은?<br>@$P(k)$가 소수가 되게 하는 정수 $k$가 존재한다.",
'9-70':r"그림과 같은 $4$개의 영역 $\mathrm A$, $\mathrm B$, $\mathrm C$, $\mathrm D$를 서로 다른 $4$가지 색으로 칠하려고 한다. 같은 색을 중복하여 사용해도 좋으나 인접하는 영역은 서로 다른 색으로 칠할 때, 칠하는 경우의 수를 구하시오. (단, 한 영역에는 한 가지 색만 칠한다.)",
'5-40':r"이차함수 $h(x)=x^2+ax+b$의 그래프는 축의 방정식이 $x=3$이고, $x$축과 두 점 $\mathrm A$, $\mathrm B$에서 만난다. $\overline{\mathrm{AB}}=2$일 때, 두 이차함수 $f(x)=x^2-2(a+b)x+(a+b-2)$, $g(x)=x^2+\frac b2x+2a$의 그래프와 $x$축의 교점 중에서 $x$좌표의 최댓값과 최솟값의 합은? (단, $a$, $b$는 상수이다.)",
}
FIG={'1-37':'skc1_37','1-44':'skc1_44','1-58':'skc1_58','1-59':'skc1_59','2-61':'skc2_61','4-36':'skc4_36','5-36':'skc5_36','5-44':'skc5_44','5-49':'skc5_49','6-9':'skc6_9','9-60':'skc9_60','9-70':'skc9_70'}
SHORT={'1-45','3-58','5-91','9-70'}
# 시험지 보기
CH={}; AN={}
for b in open('raw.txt').read().split('\n## '):
    h,*r=b.split('\n'); k=h.replace('## ','').split()[0]; body=' '.join(r)
    AN[k]=re.search(r'ans=(.*?) len',h)[1]
    if k in SHORT: continue
    c=re.split('[①②③④⑤]',body)[1:6]; assert len(c)==5,k; CH[k]=[re.split(r'\[풀이',x)[0].strip() for x in c]
SOL={}
for f in('sol1','sol2','sol3'):
    for b in open(f'scr/{f}.txt').read().strip().split('# ')[1:]:
        h,*r=b.strip().split('\n'); k,_,o=h.partition(' ¦ ')
        SOL[k.strip()]=[x for x in r if x.strip()]
        if o: CH[k.strip()]=['$'+x.strip()+'$' for x in o.split(' ; ')]
SOL={k:v for k,v in SOL.items()}
CH['1-59']=['$60$','$64$','$68$','$72$','$76$']; AN['1-59']='①'; AN['2-30']='④'
D={}
for x,c in SEL:
    k=x['id']
    if k=='1-59': c=next(y for y in x['c'] if y['n']==884)
    q=OV.get(k,c['q']).split('<br>'); d=dict(id=k,n=c['n'],stem=[],cond=[],bogi=[],post=[],fig=FIG.get(k))
    for s in q:
        if s[0]=='@': d['cond'].append(s[1:])
        elif re.match(r'\([가나다]\) ',s): d['cond'].append(s)
        elif re.match(r'[ㄱㄴㄷ]\. ',s): d['bogi'].append(s)
        elif d['cond'] or d['bogi']: d['post'].append(s)
        else: d['stem'].append(s)
    assert len(d['stem'])==1,k
    d['ch']=CH.get(k); d['ans']=AN[k] if k not in SHORT else {'1-45':'$32$','3-58':'$2$','5-91':'최댓값: $8$, 최솟값: $-1$','9-70':'$48$'}[k]
    if k=='7-69': d['stem']=[x.replace('는 실수)','는 실수이다.)') for x in d['stem']]; assert '실수이다' in d['stem'][0]
    d['sol']=SOL[k]; assert (k in FIG)==bool(c['fig']) or k=='2-61',k
    for f in('stem','cond','bogi','post','sol'): d[f]=[text(s) for s in d[f]]
    d['ans']=text(d['ans'])
    if d['ch']: d['ch']=[('$'+conv(s[1:-1])+'$' if s[0]=='$' and re.search(r'\\',s) else s) if s[0]=='$' else (f'${s}$' if re.fullmatch(r'-?\d+',s) else s) for s in d['ch']]
    D[k]=d
assert len(D)==83
if __name__=='__main__':
    # 정답 대조: 후보 정답값이 정답 번호의 보기와 같은지
    val={x['id']:c['a'] for x,c in SEL}; val['1-59']='60'; val['2-30']='7'
    for k,d in D.items():
        if d['ch']:
            i='①②③④⑤'.index(d['ans']); v=val[k].strip('$'); w=d['ch'][i].strip('$')
            if re.sub(r'\s','',w)!=re.sub(r'\s','',conv(v) if re.search('[$\\\\]|^-?\\d',val[k]) else v): print('다름?',k,v,'|',w)
    for k in ('1-35','2-24','4-74','5-70','6-37','7-45','8-30','9-81','2-60','9-60'): print(k,D[k])
