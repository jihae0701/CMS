# 6단원 STEP 3 유형 05 공통근에 넣을 추천 문제 PDF
import re
s=open('/tmp/claude-0/s/143653487657/scratchpad/f4/scr/pv.py').read().split("h=f'<!doc")[0]; exec(s)
M=lambda t:re.sub(r'\$(.+?)\$',lambda m:'<span class=m data-t="'+m[1].replace('&','&amp;').replace('<','&lt;')+'"></span>',t)
C=[('추천 1','중 · 공통인 근이 아닌 근까지 구하기',
 r'$0$이 아닌 실수 $k$에 대하여 두 삼차방정식 $x^3-6x+k=0$, $x^3+x^2-8x+k=0$이 공통인 근을 가질 때, 공통인 근이 아닌 네 근의 제곱의 합을 구하시오.','21',
 [r'공통인 근을 $\alpha$라 하면 $\alpha^3-6\alpha+k=0$ ⋯⋯ ㉠, $\alpha^3+\alpha^2-8\alpha+k=0$ ⋯⋯ ㉡',
  r'㉡$-$㉠을 하면 $\alpha^2-2\alpha=0$, $\alpha(\alpha-2)=0$ $\quad\therefore\ \alpha=0$ 또는 $\alpha=2$',
  r'$\alpha=0$이면 $k=0$이므로 조건을 만족시키지 않는다. 따라서 $\alpha=2$이고, ㉠에서 $8-12+k=0$ $\quad\therefore\ k=4$',
  r'$x^3-6x+4=(x-2)(x^2+2x-2)$, $x^3+x^2-8x+4=(x-2)(x^2+3x-2)$이므로 공통인 근이 아닌 네 근은 두 이차방정식 $x^2+2x-2=0$, $x^2+3x-2=0$의 근이다.',
  r'이차방정식의 근과 계수의 관계에 의하여 구하는 값은 $\{(-2)^2-2\times(-2)\}+\{(-3)^2-2\times(-2)\}=8+13=21$']),
 ('추천 2','중상 · 공통인 근이 두 개',
 r'두 삼차방정식 $x^3+x^2+ax+6=0$, $x^3-2x^2+bx-3=0$이 서로 다른 두 개의 공통인 근을 가질 때, 두 상수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.','5',
 [r'공통인 두 근은 두 방정식을 변끼리 뺀 $3x^2+(a-b)x+9=0$의 근이므로 $\frac{a-b}{3}=c$라 하면 $x^2+cx+3=0$의 두 근이다.',
  r'두 삼차방정식의 좌변은 모두 $x^2+cx+3$으로 나누어떨어지고, 상수항이 각각 $6$, $-3$이므로',
  r'$x^3+x^2+ax+6=(x^2+cx+3)(x+2)$, $x^3-2x^2+bx-3=(x^2+cx+3)(x-1)$',
  r'$x^2$의 계수를 비교하면 $c+2=1$, $c-1=-2$ $\quad\therefore\ c=-1$',
  r'$x$의 계수를 비교하면 $a=2c+3=1$, $b=3-c=4$이고, 이때 $x^2-x+3=0$은 서로 다른 두 근을 갖는다.',
  r'$\therefore\ a+b=5$']),
 ('추천 3','중상 · 공통인 근이 허근',
 r'사차방정식 $x^4+x^2+1=0$과 삼차방정식 $x^3+ax^2+bx-2=0$이 공통인 근을 가질 때, 두 실수 $a$, $b$에 대하여 $a^2+b^2$의 최댓값을 구하시오.','18',
 [r'$x^4+x^2+1=(x^2+x+1)(x^2-x+1)$이므로 사차방정식의 네 근은 모두 허근이다.',
  r'$a$, $b$가 실수이므로 삼차방정식이 공통인 허근을 가지면 그 켤레복소수도 근이다. 따라서 삼차방정식의 좌변은 $x^2+x+1$ 또는 $x^2-x+1$로 나누어떨어진다.',
  r'(ⅰ) $x^3+ax^2+bx-2=(x^2+x+1)(x-2)=x^3-x^2-x-2$일 때, $a=-1$, $b=-1$ $\quad\therefore\ a^2+b^2=2$',
  r'(ⅱ) $x^3+ax^2+bx-2=(x^2-x+1)(x-2)=x^3-3x^2+3x-2$일 때, $a=-3$, $b=3$ $\quad\therefore\ a^2+b^2=18$',
  r'(ⅰ), (ⅱ)에서 $a^2+b^2$의 최댓값은 $18$이다.']),
 ('추천 4','중하 · 기본',
 r'두 방정식 $x^3-2x^2-5x+6=0$, $x^2+kx+6=0$이 공통인 근을 갖도록 하는 모든 실수 $k$의 값의 합을 구하시오.','-7',
 [r'$x^3-2x^2-5x+6=(x-1)(x^2-x-6)=(x-1)(x+2)(x-3)$이므로 삼차방정식의 근은 $1$, $-2$, $3$이다.',
  r'이차방정식 $x^2+kx+6=0$이 이 중 하나를 근으로 가져야 하므로',
  r'(ⅰ) 근이 $1$일 때, $1+k+6=0$ $\quad\therefore\ k=-7$',
  r'(ⅱ) 근이 $-2$일 때, $4-2k+6=0$ $\quad\therefore\ k=5$',
  r'(ⅲ) 근이 $3$일 때, $9+3k+6=0$ $\quad\therefore\ k=-5$',
  r'따라서 모든 실수 $k$의 값의 합은 $-7+5+(-5)=-7$'])]
h=f'<!doctype html><meta charset=utf8><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script>{CSS}<style>.g{{grid-template-columns:.85fr 1.15fr}}.sol p{{font-size:10.8px}}</style><h1>6단원 STEP 3 유형 05 공통근 · 추가할 문제 추천</h1><p class=i0>모두 새로 만든 문제입니다. 올려 주신 1학년 1학기 내신 시험지에는 공통근 문제가 없었습니다.</p>'
x,y=B[6].item(69); assert '1-' in x and 'abc' in x.replace(' ','')
h+=f'<h2>지금 있는 문제</h2><div class=i><div class=h>6단원 69번</div><div class=g><div>{CUT(x)}<div class=a>답 {y}</div></div><div class=sol><div class=k>해설</div>{sol(6,69)}</div></div></div><h2>추천 문제</h2>'
for a,b,q,y,S_ in C: h+=f'<div class=i><div class=h>{a}<span>{b}</span></div><div class=g><div><p>{M(q)}</p><div class=a>답 {M("$"+y+"$")}</div></div><div class=sol><div class=k>해설</div>'+''.join(f'<p>{M(z)}</p>' for z in S_)+'</div></div></div>'
h+=t[t.index("<script>document"):t.index("</script>'''")]+'</script>'
open('gs/pv.html','w').write(h)
