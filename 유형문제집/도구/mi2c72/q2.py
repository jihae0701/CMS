Q=[]
def q(u,i,step,ty,stem,ans,sol,**k): Q.append(dict(u=u,i=i,step=step,ty=ty,stem=stem,ans=ans,sol=[s for s in sol.strip().split('\n') if s.strip()],**k))
q(6,'6-1',2,1,r'''점 $(a,~0)$에서 곡선 $y=(x-2)e ^{x}$에 서로 다른 두 개의 접선을 그을 수 있도록 하는 실수 $a$의 값의 범위를 구하시오.''','$a < it-2$ 또는 $a > 2$',r'''
$f(x)=(x-2)e ^{x}$으로 놓으면 $f'(x)=(x-1)e ^{x}$
접점의 좌표를 $(t,~(t-2)e ^{t} )$이라 하면 접선의 방정식은
$y-(t-2)e ^{t} =(t-1)e ^{t} (x-t)$
이 직선이 점 $(a,~0)$을 지나므로 $-(t-2)e ^{t} =(t-1)e ^{t} (a-t)$
$e ^{t} > 0$이므로 $t ^{2} -(a+2)t+a+2=0$ $cdots cdots$ ㉠
접선을 두 개 그을 수 있으려면 이차방정식 ㉠이 서로 다른 두 실근을 가져야 하므로
$D=(a+2) ^{2} -4(a+2)=(a+2)(a-2) > 0$
$THEREFORE ~ a < it-2$ 또는 $a > 2$''')
q(6,'6-2',2,3,r'''함수 $f(x)= {x ^{2} +5x-5} over {x-2}$의 극댓값과 극솟값의 합을 구하시오.''','$18$',r'''
$f'(x)= {(2x+5)(x-2)-(x ^{2} +5x-5)} over {(x-2) ^{2}} = {x ^{2} -4x-5} over {(x-2) ^{2}} = {(x+1)(x-5)} over {(x-2) ^{2}}$
$f'(x)=0$에서 $x= it-1$ 또는 $x=5$
$x < it-1$일 때 $f'(x) > 0$, $-1 < x < 2$, $2 < x < 5$일 때 $f'(x) < 0$, $x > 5$일 때 $f'(x) > 0$이므로
함수 $f(x)$는 $x= it-1$에서 극대, $x=5$에서 극소이다.
극댓값은 $f(-1)= {1-5-5} over {-3} =3$, 극솟값은 $f(5)= {25+25-5} over {3} =15$
따라서 구하는 합은 $3+15=18$''')
q(6,'6-3',2,4,r'''함수 $f(x)=a sin `x+b cos `x+2x$가 $x= {pi} over {2}$에서 극대이고, 곡선 $y=f(x)$의 한 변곡점의 $x$좌표가 ${3} over {4} pi$일 때, $f LEFT ( {3} over {4} pi RIGHT )$의 값을 구하시오. (단, $a$, $b$는 상수이다.)''','${3} over {2} pi$',r'''
$f'(x)=a cos `x-b sin `x+2$, $f''(x)= it-a sin `x-b cos `x$
$f' LEFT ( {pi} over {2} RIGHT ) = it-b+2=0$이므로 $b=2$
$f'' LEFT ( {3} over {4} pi RIGHT ) = it- {sqrt {2}} over {2} a+ {sqrt {2}} over {2} b=0$이므로 $a=b=2$
이때 $f'' LEFT ( {pi} over {2} RIGHT ) = it-2 < 0$이므로 $x= {pi} over {2}$에서 극대이다.
따라서 $f(x)=2 sin `x+2 cos `x+2x$이므로
$f LEFT ( {3} over {4} pi RIGHT ) =2 times {sqrt {2}} over {2} +2 times LEFT ( - {sqrt {2}} over {2} RIGHT ) + {3} over {2} pi = {3} over {2} pi$''')
q(6,'6-4',2,4,r'''곡선 $y=e ^{2-2x ^{2}}$의 변곡점 중에서 제$2$사분면 위의 점을 $rm P$라 하자. 이 곡선 위의 점 $rm P$에서의 접선과 $x$축, $y$축으로 둘러싸인 도형의 넓이를 구하시오.''','$e sqrt {e}$',r'''
$y'= it-4xe ^{2-2x ^{2}}$
$y''= it-4e ^{2-2x ^{2}} +16x ^{2} e ^{2-2x ^{2}} =4(2x+1)(2x-1)e ^{2-2x ^{2}}$
$y''=0$에서 $x= it- {1} over {2}$ 또는 $x= {1} over {2}$이고, 이 값의 좌우에서 $y''$의 부호가 바뀐다.
따라서 제$2$사분면 위의 변곡점은 ${rm P} LEFT ( - {1} over {2} ,~e ^{{3} over {2}} RIGHT )$이고, 이 점에서의 접선의 기울기는 $2e ^{{3} over {2}}$이다.
접선의 방정식은 $y=2e ^{{3} over {2}} LEFT ( x+ {1} over {2} RIGHT ) +e ^{{3} over {2}} =2e ^{{3} over {2}} (x+1)$
이 직선의 $x$절편은 $-1$, $y$절편은 $2e ^{{3} over {2}}$이므로 구하는 넓이는
${1} over {2} times 1 times 2e ^{{3} over {2}} =e ^{{3} over {2}} =e sqrt {e}$''')
q(6,'6-5',2,4,r'''곡선 $y= ln (x ^{2} +4)$의 두 변곡점을 $rm A$, $rm B$라 하자. 이 곡선 위의 두 점 $rm A$, $rm B$에서의 접선이 만나는 점을 $rm C$라 할 때, 삼각형 $rm ABC$의 넓이를 구하시오.''','$2$',r'''
$y'= {2x} over {x ^{2} +4}$, $y''= {2(x ^{2} +4)-2x times 2x} over {(x ^{2} +4) ^{2}} = {-2(x+2)(x-2)} over {(x ^{2} +4) ^{2}}$
$y''=0$에서 $x= it-2$ 또는 $x=2$이고, 이 값의 좌우에서 $y''$의 부호가 바뀌므로 변곡점의 좌표는
$(-2,~3 ln 2)$, $(2,~3 ln 2)$
점 $(2,~3 ln 2)$에서의 접선의 기울기는 ${4} over {8} = {1} over {2}$이므로 접선의 방정식은 $y= {1} over {2} x+3 ln 2-1$
곡선이 $y$축에 대하여 대칭이므로 두 접선의 교점은 ${rm C} (0,~3 ln 2-1)$
따라서 삼각형 $rm ABC$의 넓이는 ${1} over {2} times 4 times LEFT { 3 ln 2-(3 ln 2-1) RIGHT } =2$''')
q(6,'6-6',2,4,r'''$0 < x < 2 pi$에서 곡선 $y= sin ^{3} `x$의 변곡점의 개수를 구하시오.''','$5$',r'''
$y'=3 sin ^{2} `x cos `x$
$y''=6 sin `x cos ^{2} `x-3 sin ^{3} `x=3 sin `x(2 cos ^{2} `x- sin ^{2} `x)=3 sin `x(3 cos ^{2} `x-1)$
$y''=0$에서 $sin `x=0$ 또는 $cos `x= {sqrt {3}} over {3}$ 또는 $cos `x= it- {sqrt {3}} over {3}$
$0 < x < 2 pi$에서 $sin `x=0$의 해는 $x= pi$의 $1$개, $cos `x= {sqrt {3}} over {3}$, $cos `x= it- {sqrt {3}} over {3}$의 해는 각각 $2$개이고, 이 값의 좌우에서 $y''$의 부호가 바뀐다.
따라서 변곡점의 개수는 $1+2+2=5$''')
# ---- 7
q(7,'7-1',2,1,r'''함수 $f(x)=x ^{2} e ^{-x}$에 대하여 옳은 것만을 @에서 있는 대로 고르시오.''','ㄱ, ㄷ',r'''
$f'(x)=2xe ^{-x} -x ^{2} e ^{-x} = it-x(x-2)e ^{-x}$
$f''(x)=(2-2x)e ^{-x} -(2x-x ^{2} )e ^{-x} =(x ^{2} -4x+2)e ^{-x}$
ㄱ. $f'(x)$의 부호는 $x=2$의 좌우에서 양에서 음으로 바뀌므로 $x=2$에서 극댓값 $f(2)= {4} over {e ^{2}}$를 갖는다. (참)
ㄴ. $f''(x)=0$에서 $x=2- sqrt {2}$ 또는 $x=2+ sqrt {2}$이고 $2- sqrt {2} < x < 2$에서 $f''(x) < 0$이므로 이 구간에서 위로 볼록하다. (거짓)
ㄷ. $x=2- sqrt {2}$, $x=2+ sqrt {2}$의 좌우에서 $f''(x)$의 부호가 바뀌므로 두 변곡점의 $x$좌표의 합은 $(2- sqrt {2} )+(2+ sqrt {2} )=4$이다. (참)
따라서 옳은 것은 ㄱ, ㄷ이다.''',bogi=[r'ㄱ. $x=2$에서 극댓값 ${4} over {e ^{2}}$를 갖는다.',r'ㄴ. 곡선 $y=f(x)$는 구간 $(0,~2)$에서 아래로 볼록하다.',r'ㄷ. 곡선 $y=f(x)$의 두 변곡점의 $x$좌표의 합은 $4$이다.'])
q(7,'7-2',2,2,r'''양수 $a$에 대하여 닫힌구간 $[0,~a]$에서 함수 $f(x)=x ^{2} sqrt {a ^{2} -x ^{2}}$의 최댓값을 $g(a)$라 할 때, $lim _{a `rarrow `inf} {g(a)} over {sqrt {3} a ^{3} +2}$의 값을 구하시오.''','${2} over {9}$',r'''
$f'(x)=2x sqrt {a ^{2} -x ^{2}} - {x ^{3}} over {sqrt {a ^{2} -x ^{2}}} = {x(2a ^{2} -3x ^{2} )} over {sqrt {a ^{2} -x ^{2}}}$ (단, $0 < x < a$)
$f'(x)=0$에서 $x ^{2} = {2} over {3} a ^{2}$이므로 $x= {sqrt {6}} over {3} a$
$x= {sqrt {6}} over {3} a$의 좌우에서 $f'(x)$의 부호가 양에서 음으로 바뀌고 $f(0)=f(a)=0$이므로 최댓값은
$g(a)=f LEFT ( {sqrt {6}} over {3} a RIGHT ) = {2} over {3} a ^{2} times {sqrt {3}} over {3} a= {2 sqrt {3}} over {9} a ^{3}$
$THEREFORE ~ lim _{a `rarrow `inf} {g(a)} over {sqrt {3} a ^{3} +2} = lim _{a `rarrow `inf} {{2 sqrt {3}} over {9} a ^{3}} over {sqrt {3} a ^{3} +2} = {2} over {9}$''')
q(7,'7-3',3,2,r'''어느 수로의 단면은 그림과 같이 바닥과 두 옆면의 길이가 각각 $2 `rm m$인 등변사다리꼴 모양이다. 바닥과 옆면이 이루는 각의 크기를 $theta$라 할 때, 단면의 넓이의 최댓값을 구하시오. (단, ${pi} over {2} < theta < pi$)''','$3 sqrt {3} `rm m ^{2}$',r'''
단면의 넓이를 $S( theta )$라 하자. 사다리꼴의 높이는 $2 sin `( pi - theta )=2 sin ` theta$이고, 윗변의 길이는 $2+2 times 2 cos `( pi - theta )=2-4 cos ` theta$이므로
$S( theta )= {1} over {2} times LEFT { 2+(2-4 cos ` theta ) RIGHT } times 2 sin ` theta =4 sin ` theta (1- cos ` theta )$
$S'( theta )=4 cos ` theta (1- cos ` theta )+4 sin ^{2} ` theta = it-4(2 cos ` theta +1)( cos ` theta -1)$
${pi} over {2} < theta < pi$이므로 $S'( theta )=0$에서 $cos ` theta = it- {1} over {2}$, 즉 $theta = {2} over {3} pi$
$theta = {2} over {3} pi$의 좌우에서 $S'( theta )$의 부호가 양에서 음으로 바뀌므로 $S( theta )$는 이때 극대이면서 최대이다.
따라서 넓이의 최댓값은 $S LEFT ( {2} over {3} pi RIGHT ) =4 times {sqrt {3}} over {2} times {3} over {2} =3 sqrt {3}$ $({rm m} ^{2} )$''',fig='a73')
q(7,'7-4',3,2,r'''양수 $t$에 대하여 함수 $f(x)=t ln x-2x ^{2}$의 최댓값을 $g(t)$라 할 때, $g'(4e ^{3} )$의 값을 구하시오.''','${3} over {2}$',r'''
$x > 0$이고 $f'(x)= {t} over {x} -4x= {t-4x ^{2}} over {x}$
$f'(x)=0$에서 $x ^{2} = {t} over {4}$이므로 $x= {sqrt {t}} over {2}$ $(because ~x > 0)$
$x= {sqrt {t}} over {2}$의 좌우에서 $f'(x)$의 부호가 양에서 음으로 바뀌므로 이때 최댓값을 갖는다.
$g(t)=f LEFT ( {sqrt {t}} over {2} RIGHT ) =t ln {sqrt {t}} over {2} - {t} over {2} = {t} over {2} ln {t} over {4} - {t} over {2}$
$g'(t)= {1} over {2} ln {t} over {4} + {t} over {2} times {1} over {t} - {1} over {2} = {1} over {2} ln {t} over {4}$
$THEREFORE ~ g'(4e ^{3} )= {1} over {2} ln e ^{3} = {3} over {2}$''')
q(7,'7-5',3,3,r'''실수 전체의 집합에서 미분가능한 두 함수 $f(x)$, $g(x)$가 다음 조건을 모두 만족시킨다. 방정식 $f(x)=g(x)$의 서로 다른 실근의 개수의 최댓값과 최솟값을 각각 $M$, $m$이라 할 때, $M+m$의 값을 구하시오.''','$3$',r'''
$h(x)=f(x)-g(x)$로 놓으면 조건 (가)에서 $h(1) > 0$, $h(4)=0$
조건 (나), (다)에서 $x < 1$일 때 $h'(x) > 0$, $x > 1$일 때 $h'(x) < 0$이므로 함수 $h(x)$는 구간 $(- inf ,~1)$에서 증가하고, 구간 $(1,~ inf )$에서 감소한다.
$x > 1$에서 $h(x)$는 감소하고 $h(4)=0$이므로 방정식 $h(x)=0$의 실근은 $x=4$의 $1$개뿐이다.
$x < 1$에서 $h(x)$는 증가하고 $h(1) > 0$이므로 방정식 $h(x)=0$의 실근은 없거나 $1$개이다.
따라서 방정식 $f(x)=g(x)$의 서로 다른 실근은 $1$개 또는 $2$개이므로 $M=2$, $m=1$
$THEREFORE ~ M+m=3$''',cond=[r'(가) $f(1) > g(1)$, $f(4)=g(4)$',r"(나) $x > 1$일 때, $f'(x) < g'(x)$이다.",r"(다) $x < 1$일 때, $f'(x) > g'(x)$이다."])
q(7,'7-6',2,3,r'''두 함수 $f(x)=4 sqrt {x} + {2} over {x}$, $g(x)=3 ln x-3x$에 대하여 방정식 $f(x)=g(x)+k$가 서로 다른 두 실근을 갖도록 하는 정수 $k$의 최솟값을 구하시오.''','$10$',r'''
$f(x)=g(x)+k$에서 $4 sqrt {x} + {2} over {x} +3x-3 ln x=k$
$h(x)=4 sqrt {x} + {2} over {x} +3x-3 ln x$ $(x > 0)$로 놓으면
$h'(x)= {2} over {sqrt {x}} - {2} over {x ^{2}} +3- {3} over {x} = {2(x sqrt {x} -1)+3x(x-1)} over {x ^{2}}$
$0 < x < 1$일 때 $h'(x) < 0$, $x > 1$일 때 $h'(x) > 0$이므로 함수 $h(x)$는 $x=1$에서 극소이면서 최소이고 $h(1)=4+2+3=9$
또 $lim _{x `rarrow `0+} h(x)= inf$, $lim _{x `rarrow `inf} h(x)= inf$이므로 방정식 $h(x)=k$가 서로 다른 두 실근을 가지려면 $k > 9$이어야 한다.
따라서 정수 $k$의 최솟값은 $10$이다.''')
q(7,'7-7',3,4,r'''$x geq 0$일 때, 부등식 $8-x ^{2} leq ke ^{-x}$이 항상 성립하도록 하는 실수 $k$의 최솟값을 구하시오.''','$4e ^{2}$',r'''
$e ^{x} > 0$이므로 $8-x ^{2} leq ke ^{-x}$에서 $(8-x ^{2} )e ^{x} leq k$
$f(x)=(8-x ^{2} )e ^{x}$으로 놓으면
$f'(x)= it-2xe ^{x} +(8-x ^{2} )e ^{x} = it-(x+4)(x-2)e ^{x}$
$x geq 0$에서 $f'(x)=0$을 만족시키는 값은 $x=2$이고, $0 < x < 2$일 때 $f'(x) > 0$, $x > 2$일 때 $f'(x) < 0$이므로 $f(x)$는 $x=2$에서 최댓값 $f(2)=4e ^{2}$을 갖는다.
따라서 $k geq 4e ^{2}$이어야 하므로 실수 $k$의 최솟값은 $4e ^{2}$이다.''')
q(7,'7-8',3,5,r'''그림과 같이 수면으로부터 높이가 $5 `rm m$인 부두의 끝에서 배에 묶인 줄을 끌어당긴다. 줄의 길이가 $2 `rm m/s$의 속력으로 줄어들 때, 줄의 길이가 $13 `rm m$인 순간의 배가 끌려오는 속력을 구하시오. (단, 줄은 항상 팽팽하고, 배의 크기는 생각하지 않는다.)''','${13} over {6} `rm m/s$',r'''
$t$초 후의 줄의 길이를 $l `rm m$, 부두에서 배까지의 수평 거리를 $x `rm m$라 하면
$x ^{2} +5 ^{2} =l ^{2}$
양변을 $t$에 대하여 미분하면 $2x {dx} over {dt} =2l {dl} over {dt}$
$THEREFORE ~ {dx} over {dt} = {l} over {x} times {dl} over {dt}$
$l=13$일 때 $x= sqrt {13 ^{2} -5 ^{2}} =12$이고 ${dl} over {dt} = it-2$이므로
${dx} over {dt} = {13} over {12} times (-2)= it- {13} over {6}$
따라서 배가 끌려오는 속력은 ${13} over {6} `rm m/s$이다.''',fig='a78')
# ---- 8 STEP 1 (sub: 소문항)
I='다음 부정적분을 구하시오.'; D='다음 정적분의 값을 구하시오.'
def s(u,i,ty,sub,ans,sol,h=None): q(u,i,1,ty,(h or (I if u==8 else D))+'|'+'|'.join('(%d) $%s$'%(k+1,v) for k,v in enumerate(sub)),'   '.join('(%d) $%s$'%(k+1,v) for k,v in enumerate(ans)),sol)
s(8,'S8-1',1,[r'int {root {5} of {x} } dx',r'int {{4} over {x}} dx',r'int {{3x+4} over {x ^{2}}} dx',r'int {{x-4} over {sqrt {x} +2}} dx'],[r'{5} over {6} x root {5} of {x} +C',r'4 ln LEFT | x RIGHT | +C',r'3 ln LEFT | x RIGHT | - {4} over {x} +C',r'{2} over {3} x sqrt {x} -2x+C'],r'''
(1) $int {root {5} of {x} } dx= int {x ^{{1} over {5}}} dx= {5} over {6} x ^{{6} over {5}} +C= {5} over {6} x root {5} of {x} +C$
(2) $int {{4} over {x}} dx=4 int {{1} over {x}} dx=4 ln LEFT | x RIGHT | +C$
(3) $int {{3x+4} over {x ^{2}}} dx= int {LEFT ( {3} over {x} +4x ^{-2} RIGHT )} dx=3 ln LEFT | x RIGHT | - {4} over {x} +C$
(4) ${x-4} over {sqrt {x} +2} = {( sqrt {x} +2)( sqrt {x} -2)} over {sqrt {x} +2} = sqrt {x} -2$이므로
$int {{x-4} over {sqrt {x} +2}} dx= int {( sqrt {x} -2)} dx= {2} over {3} x sqrt {x} -2x+C$''')
s(8,'S8-2',1,[r'int {{(x+2) ^{3}} over {x ^{2}}} dx',r'int {{x ^{2} +5x} over {sqrt {x}}} dx'],[r'{1} over {2} x ^{2} +6x+12 ln LEFT | x RIGHT | - {8} over {x} +C',r'{2} over {5} x ^{2} sqrt {x} + {10} over {3} x sqrt {x} +C'],r'''
(1) $int {{(x+2) ^{3}} over {x ^{2}}} dx= int {{x ^{3} +6x ^{2} +12x+8} over {x ^{2}}} dx$
$= int {LEFT ( x+6+ {12} over {x} +8x ^{-2} RIGHT )} dx= {1} over {2} x ^{2} +6x+12 ln LEFT | x RIGHT | - {8} over {x} +C$
(2) $int {{x ^{2} +5x} over {sqrt {x}}} dx= int {LEFT ( x ^{{3} over {2}} +5x ^{{1} over {2}} RIGHT )} dx$
$= {2} over {5} x ^{{5} over {2}} + {10} over {3} x ^{{3} over {2}} +C= {2} over {5} x ^{2} sqrt {x} + {10} over {3} x sqrt {x} +C$''')
s(8,'S8-3',2,[r'int {(e ^{x+1} +3 ^{-x} )} dx',r'int {(2 ^{3x} -1)} dx',r'int {(5 ^{x} -1) ^{2}} dx',r'int {{9 ^{x} -4} over {3 ^{x} -2}} dx'],[r'e ^{x+1} - {3 ^{-x}} over {ln 3} +C',r'{2 ^{3x}} over {3 ln 2} -x+C',r'{25 ^{x}} over {2 ln 5} - {2 times 5 ^{x}} over {ln 5} +x+C',r'{3 ^{x}} over {ln 3} +2x+C'],r'''
(1) $int {(e ^{x+1} +3 ^{-x} )} dx= int {LEFT { e times e ^{x} + LEFT ( {1} over {3} RIGHT ) ^{x} RIGHT }} dx$
$=e ^{x+1} + {LEFT ( {1} over {3} RIGHT ) ^{x}} over {ln {1} over {3}} +C=e ^{x+1} - {3 ^{-x}} over {ln 3} +C$
(2) $int {(2 ^{3x} -1)} dx= int {(8 ^{x} -1)} dx= {8 ^{x}} over {ln 8} -x+C= {2 ^{3x}} over {3 ln 2} -x+C$
(3) $int {(5 ^{x} -1) ^{2}} dx= int {(25 ^{x} -2 times 5 ^{x} +1)} dx$
$= {25 ^{x}} over {ln 25} - {2 times 5 ^{x}} over {ln 5} +x+C= {25 ^{x}} over {2 ln 5} - {2 times 5 ^{x}} over {ln 5} +x+C$
(4) ${9 ^{x} -4} over {3 ^{x} -2} = {(3 ^{x} +2)(3 ^{x} -2)} over {3 ^{x} -2} =3 ^{x} +2$이므로
$int {{9 ^{x} -4} over {3 ^{x} -2}} dx= int {(3 ^{x} +2)} dx= {3 ^{x}} over {ln 3} +2x+C$''')
s(8,'S8-4',2,[r'int {(3 sin `x+4 cos `x)} dx',r'int {csc `x( cot `x+ sin `x)} dx'],[r'-3 cos `x+4 sin `x+C',r'- csc `x+x+C'],r'''
(1) $int {(3 sin `x+4 cos `x)} dx= it-3 cos `x+4 sin `x+C$
(2) $int {csc `x( cot `x+ sin `x)} dx= int {( csc `x cot `x+1)} dx= it- csc `x+x+C$''')
q(8,'S8-5',1,2,r'''곡선 $y=f(x)$가 원점을 지나고, 이 곡선 위의 점 $(x,~f(x))$에서의 접선의 기울기가 $2 cos `x- sin `x$일 때, $f LEFT ( {pi} over {2} RIGHT )$의 값을 구하시오.''','$1$',r'''
$f'(x)=2 cos `x- sin `x$이므로
$f(x)= int {(2 cos `x- sin `x)} dx=2 sin `x+ cos `x+C$
곡선 $y=f(x)$가 원점을 지나므로 $f(0)=1+C=0$에서 $C= it-1$
따라서 $f(x)=2 sin `x+ cos `x-1$이므로 $f LEFT ( {pi} over {2} RIGHT ) =2+0-1=1$''')
s(8,'S8-7',3,[r'int {{x ^{3}} over {x ^{4} +1}} dx',r'int {cot `2x} dx',r'int {{e ^{x}} over {e ^{x} +3}} dx',r'int {{1} over {x( ln x+2)}} dx'],[r'{1} over {4} ln (x ^{4} +1)+C',r'{1} over {2} ln LEFT | sin `2x RIGHT | +C',r'ln (e ^{x} +3)+C',r'ln LEFT | ln x+2 RIGHT | +C'],r'''
(1) $(x ^{4} +1)'=4x ^{3}$이므로 $int {{x ^{3}} over {x ^{4} +1}} dx= {1} over {4} int {{(x ^{4} +1)'} over {x ^{4} +1}} dx= {1} over {4} ln (x ^{4} +1)+C$
(2) $( sin `2x)'=2 cos `2x$이므로 $int {cot `2x} dx= int {{cos `2x} over {sin `2x}} dx= {1} over {2} int {{( sin `2x)'} over {sin `2x}} dx$
$= {1} over {2} ln LEFT | sin `2x RIGHT | +C$
(3) $(e ^{x} +3)'=e ^{x}$이므로 $int {{e ^{x}} over {e ^{x} +3}} dx= int {{(e ^{x} +3)'} over {e ^{x} +3}} dx= ln (e ^{x} +3)+C$
(4) $( ln x+2)'= {1} over {x}$이므로 $int {{1} over {x( ln x+2)}} dx= int {{( ln x+2)'} over {ln x+2}} dx= ln LEFT | ln x+2 RIGHT | +C$''')
s(8,'S8-8',3,[r'int {{2x ^{2} +7x+1} over {x+3}} dx',r'int {{5} over {(x-1)(x+4)}} dx'],[r'x ^{2} +x-2 ln LEFT | x+3 RIGHT | +C',r'ln LEFT | {x-1} over {x+4} RIGHT | +C'],r'''
(1) $2x ^{2} +7x+1=(x+3)(2x+1)-2$이므로
$int {{2x ^{2} +7x+1} over {x+3}} dx= int {LEFT ( 2x+1- {2} over {x+3} RIGHT )} dx=x ^{2} +x-2 ln LEFT | x+3 RIGHT | +C$
(2) ${5} over {(x-1)(x+4)} = {1} over {x-1} - {1} over {x+4}$이므로
$int {{5} over {(x-1)(x+4)}} dx= int {LEFT ( {1} over {x-1} - {1} over {x+4} RIGHT )} dx$
$= ln LEFT | x-1 RIGHT | - ln LEFT | x+4 RIGHT | +C= ln LEFT | {x-1} over {x+4} RIGHT | +C$''')
s(8,'S8-9',4,[r'int {xe ^{3x}} dx',r'int {x cos `2x} dx',r'int {(x-1) ln x} dx',r'int {x ^{3} ln x} dx'],[r'{1} over {3} xe ^{3x} - {1} over {9} e ^{3x} +C',r'{1} over {2} x sin `2x+ {1} over {4} cos `2x+C',r'LEFT ( {1} over {2} x ^{2} -x RIGHT ) ln x- {1} over {4} x ^{2} +x+C',r'{1} over {4} x ^{4} ln x- {1} over {16} x ^{4} +C'],r'''
(1) $u(x)=x$, $v'(x)=e ^{3x}$으로 놓으면 $u'(x)=1$, $v(x)= {1} over {3} e ^{3x}$이므로
$int {xe ^{3x}} dx= {1} over {3} xe ^{3x} - int {{1} over {3} e ^{3x}} dx= {1} over {3} xe ^{3x} - {1} over {9} e ^{3x} +C$
(2) $u(x)=x$, $v'(x)= cos `2x$로 놓으면 $u'(x)=1$, $v(x)= {1} over {2} sin `2x$이므로
$int {x cos `2x} dx= {1} over {2} x sin `2x- int {{1} over {2} sin `2x} dx= {1} over {2} x sin `2x+ {1} over {4} cos `2x+C$
(3) $u(x)= ln x$, $v'(x)=x-1$로 놓으면 $u'(x)= {1} over {x}$, $v(x)= {1} over {2} x ^{2} -x$이므로
$int {(x-1) ln x} dx= LEFT ( {1} over {2} x ^{2} -x RIGHT ) ln x- int {LEFT ( {1} over {2} x-1 RIGHT )} dx$
$= LEFT ( {1} over {2} x ^{2} -x RIGHT ) ln x- {1} over {4} x ^{2} +x+C$
(4) $u(x)= ln x$, $v'(x)=x ^{3}$으로 놓으면 $u'(x)= {1} over {x}$, $v(x)= {1} over {4} x ^{4}$이므로
$int {x ^{3} ln x} dx= {1} over {4} x ^{4} ln x- int {{1} over {4} x ^{3}} dx= {1} over {4} x ^{4} ln x- {1} over {16} x ^{4} +C$''')
q(8,'8-1',2,1,r'''$x > 0$에서 미분가능한 함수 $f(x)$에 대하여 $f'(x)= {(x-1) ^{2}} over {x}$이고 $f(1)= {1} over {2}$일 때, $f(2)$의 값을 구하시오.''','$ln 2$',r'''
$f(x)= int {{(x-1) ^{2}} over {x}} dx= int {LEFT ( x-2+ {1} over {x} RIGHT )} dx$
$= {1} over {2} x ^{2} -2x+ ln x+C$ $(because ~x > 0)$
$f(1)= {1} over {2} -2+C= {1} over {2}$이므로 $C=2$
따라서 $f(x)= {1} over {2} x ^{2} -2x+ ln x+2$이므로
$f(2)=2-4+ ln 2+2= ln 2$''')
q(8,'8-2',2,1,r'''함수 $f(x)= int {LEFT ( 2- {1} over {sqrt {x}} RIGHT ) ^{2}} dx$에 대하여 $f(1)=0$일 때, $f(4)$의 값을 구하시오.''','$4+2 ln 2$',r'''
$f(x)= int {LEFT ( 2- {1} over {sqrt {x}} RIGHT ) ^{2}} dx= int {LEFT ( 4-4x ^{- {1} over {2}} + {1} over {x} RIGHT )} dx$
$x > 0$이므로 $f(x)=4x-8 sqrt {x} + ln x+C$
$f(1)=4-8+C=0$이므로 $C=4$
따라서 $f(x)=4x-8 sqrt {x} + ln x+4$이므로
$f(4)=16-16+ ln 4+4=4+2 ln 2$''')
q(8,'8-3',3,2,r'''실수 전체의 집합에서 미분가능한 두 함수 $f(x)$, $g(x)$가 다음 조건을 모두 만족시킬 때, $f( ln 2)+g( ln 3)$의 값을 구하시오.''','${16} over {3}$',r'''
조건 (가)에서 $f(x)+g(x)= int {2e ^{2x}} dx=e ^{2x} +C _{1}$, $f(x)-g(x)= int {2e ^{-x}} dx= it-2e ^{-x} +C _{2}$
조건 (나)에서 $f(0)+g(0)=0$, $f(0)-g(0)=0$이므로 $1+C _{1} =0$, $-2+C _{2} =0$
$THEREFORE ~ C _{1} = it-1,~C _{2} =2$
$f(x)+g(x)=e ^{2x} -1$, $f(x)-g(x)= it-2e ^{-x} +2$를 연립하여 풀면
$f(x)= {1} over {2} (e ^{2x} -2e ^{-x} +1)$, $g(x)= {1} over {2} (e ^{2x} +2e ^{-x} -3)$
$f( ln 2)= {1} over {2} (4-1+1)=2$, $g( ln 3)= {1} over {2} LEFT ( 9+ {2} over {3} -3 RIGHT ) = {10} over {3}$
$THEREFORE ~ f( ln 2)+g( ln 3)=2+ {10} over {3} = {16} over {3}$''',cond=[r"(가) $f'(x)+g'(x)=2e ^{2x}$, $f'(x)-g'(x)=2e ^{-x}$",r'(나) $f(0)=0$, $g(0)=0$'])
q(8,'8-4',2,2,r'''$- {pi} over {2} < x < {pi} over {2}$에서 정의된 곡선 $y=f(x)$가 원점을 지나고, 곡선 위의 점 $(x,~f(x))$에서의 접선의 기울기가 ${2+3 sin `x} over {cos ^{2} `x}$일 때, $f LEFT ( {pi} over {3} RIGHT )$의 값을 구하시오.''','$2 sqrt {3} +3$',r'''
$f'(x)= {2+3 sin `x} over {cos ^{2} `x} =2 sec ^{2} `x+3 sec `x tan `x$이므로
$f(x)= int {(2 sec ^{2} `x+3 sec `x tan `x)} dx=2 tan `x+3 sec `x+C$
곡선 $y=f(x)$가 원점을 지나므로 $f(0)=3+C=0$에서 $C= it-3$
따라서 $f(x)=2 tan `x+3 sec `x-3$이므로
$f LEFT ( {pi} over {3} RIGHT ) =2 sqrt {3} +3 times 2-3=2 sqrt {3} +3$''')
q(8,'8-5',3,2,r'''$0 < x < pi$에서 정의된 함수 $f(x)$에 대하여 $f'(x)= sin `x+ cos `x$이고 $f(x)$의 극댓값이 $3 sqrt {2}$일 때, $f LEFT ( {pi} over {2} RIGHT )$의 값을 구하시오.''','$1+2 sqrt {2}$',r'''
$f'(x)=0$에서 $sin `x= it- cos `x$이므로 $x= {3} over {4} pi$ $(because ~0 < x < pi )$
$x= {3} over {4} pi$의 좌우에서 $f'(x)$의 부호가 양에서 음으로 바뀌므로 $f(x)$는 $x= {3} over {4} pi$에서 극대이다.
$f(x)= int {( sin `x+ cos `x)} dx= it- cos `x+ sin `x+C$이므로
$f LEFT ( {3} over {4} pi RIGHT ) = {sqrt {2}} over {2} + {sqrt {2}} over {2} +C= sqrt {2} +C=3 sqrt {2}$에서 $C=2 sqrt {2}$
따라서 $f(x)= it- cos `x+ sin `x+2 sqrt {2}$이므로 $f LEFT ( {pi} over {2} RIGHT ) =1+2 sqrt {2}$''')
q(8,'8-6',2,4,r'''곡선 $y=f(x)$ 위의 점 $(x,~y)$에서의 접선의 기울기가 $9x ^{2} ln x$이다. 이 곡선이 점 $(1,~3)$을 지날 때, $f(e)$의 값을 구하시오.''','$2e ^{3} +4$',r'''
$f'(x)=9x ^{2} ln x$에서 $u(x)= ln x$, $v'(x)=9x ^{2}$으로 놓으면 $u'(x)= {1} over {x}$, $v(x)=3x ^{3}$이므로
$f(x)= int {9x ^{2} ln x} dx=3x ^{3} ln x- int {3x ^{2}} dx=3x ^{3} ln x-x ^{3} +C$
곡선이 점 $(1,~3)$을 지나므로 $f(1)= it-1+C=3$에서 $C=4$
따라서 $f(x)=3x ^{3} ln x-x ^{3} +4$이므로
$f(e)=3e ^{3} -e ^{3} +4=2e ^{3} +4$''')
q(8,'8-7',2,4,r'''$x > it-3$에서 미분가능한 함수 $f(x)$에 대하여 $f'(x)=x ln (x+3)$이다. 함수 $f(x)$의 극솟값이 $5- {9} over {2} ln 3$일 때, $f(x)$의 극댓값을 구하시오.''','$1$',r'''
$f'(x)=0$에서 $x=0$ 또는 $x+3=1$이므로 $x= it-2$ 또는 $x=0$
$-3 < x < it-2$일 때 $f'(x) > 0$, $-2 < x < 0$일 때 $f'(x) < 0$, $x > 0$일 때 $f'(x) > 0$이므로
함수 $f(x)$는 $x= it-2$에서 극대, $x=0$에서 극소이다.
$f(x)= int {x ln (x+3)} dx= {1} over {2} x ^{2} ln (x+3)- {1} over {2} int {{x ^{2}} over {x+3}} dx$
$= {1} over {2} x ^{2} ln (x+3)- {1} over {2} int {LEFT ( x-3+ {9} over {x+3} RIGHT )} dx$
$= {1} over {2} (x ^{2} -9) ln (x+3)- {1} over {4} x ^{2} + {3} over {2} x+C$
$f(0)= it- {9} over {2} ln 3+C=5- {9} over {2} ln 3$이므로 $C=5$
따라서 극댓값은 $f(-2)=0-1-3+5=1$''')
q(8,'8-8',2,4,r'''원점을 지나는 곡선 $y=f(x)$ 위의 점 $(x,~y)$에서의 접선의 기울기가 $x ^{2} cos `2x$이다. 이 곡선이 점 $( pi ,~a)$를 지날 때, 실수 $a$의 값을 구하시오.''','${pi} over {2}$',r'''
$f(x)= int {x ^{2} cos `2x} dx= {1} over {2} x ^{2} sin `2x- int {x sin `2x} dx$
이때 $int {x sin `2x} dx= it- {1} over {2} x cos `2x+ int {{1} over {2} cos `2x} dx= it- {1} over {2} x cos `2x+ {1} over {4} sin `2x+C _{1}$이므로
$f(x)= {1} over {2} x ^{2} sin `2x+ {1} over {2} x cos `2x- {1} over {4} sin `2x+C$
곡선 $y=f(x)$가 원점을 지나므로 $f(0)=C=0$
$THEREFORE ~ a=f( pi )= {1} over {2} pi times 1= {pi} over {2}$''')
q(8,'8-9',2,4,r'''함수 $f(x)$가 $f'(x)=(x+1)e ^{x-2}$, $f(2)=5$를 만족시킬 때, $f(4)$의 값을 구하시오.''','$4e ^{2} +3$',r'''
$u(x)=x+1$, $v'(x)=e ^{x-2}$으로 놓으면 $u'(x)=1$, $v(x)=e ^{x-2}$이므로
$f(x)= int {(x+1)e ^{x-2}} dx=(x+1)e ^{x-2} - int {e ^{x-2}} dx$
$=(x+1)e ^{x-2} -e ^{x-2} +C=xe ^{x-2} +C$
$f(2)=2+C=5$이므로 $C=3$
따라서 $f(x)=xe ^{x-2} +3$이므로 $f(4)=4e ^{2} +3$''')
# ---- 9
s(9,'S9-1',1,[r'int _{1} ^{2} {{3+x} over {x ^{2}}} dx',r'int _{1} ^{4} {x( sqrt {x} -1)} dx',r'int _{0} ^{{pi} over {3}} {cos `x( tan `x+2)} dx',r'int _{1} ^{2} {{9 ^{x} -1} over {3 ^{x} +1}} dx'],[r'{3} over {2} + ln 2',r'{49} over {10}',r'{1} over {2} + sqrt {3}',r'{6} over {ln 3} -1'],r'''
(1) $int _{1} ^{2} {{3+x} over {x ^{2}}} dx= int _{1} ^{2} {LEFT ( {3} over {x ^{2}} + {1} over {x} RIGHT )} dx= left [ - {3} over {x} + ln x right ] _{1} ^{2}$
$= LEFT ( - {3} over {2} + ln 2 RIGHT ) -(-3)= {3} over {2} + ln 2$
(2) $int _{1} ^{4} {x( sqrt {x} -1)} dx= int _{1} ^{4} {LEFT ( x ^{{3} over {2}} -x RIGHT )} dx= left [ {2} over {5} x ^{{5} over {2}} - {1} over {2} x ^{2} right ] _{1} ^{4}$
$= LEFT ( {64} over {5} -8 RIGHT ) - LEFT ( {2} over {5} - {1} over {2} RIGHT ) = {49} over {10}$
(3) $int _{0} ^{{pi} over {3}} {cos `x( tan `x+2)} dx= int _{0} ^{{pi} over {3}} {( sin `x+2 cos `x)} dx= left [ - cos `x+2 sin `x right ] _{0} ^{{pi} over {3}}$
$= LEFT ( - {1} over {2} + sqrt {3} RIGHT ) -(-1)= {1} over {2} + sqrt {3}$
(4) $int _{1} ^{2} {{9 ^{x} -1} over {3 ^{x} +1}} dx= int _{1} ^{2} {(3 ^{x} -1)} dx= left [ {3 ^{x}} over {ln 3} -x right ] _{1} ^{2}$
$= LEFT ( {9} over {ln 3} -2 RIGHT ) - LEFT ( {3} over {ln 3} -1 RIGHT ) = {6} over {ln 3} -1$''')
q(9,'S9-3',1,1,r'''정적분 $int _{0} ^{{pi} over {2}} {LEFT | 2 cos `x-1 RIGHT |} dx$의 값을 구하시오.''','$2 sqrt {3} -2- {pi} over {6}$',r'''
$0 leq x leq {pi} over {2}$에서 $2 cos `x-1=0$이면 $x= {pi} over {3}$
$0 leq x leq {pi} over {3}$일 때 $2 cos `x-1 geq 0$, ${pi} over {3} leq x leq {pi} over {2}$일 때 $2 cos `x-1 leq 0$이므로
$int _{0} ^{{pi} over {2}} {LEFT | 2 cos `x-1 RIGHT |} dx= int _{0} ^{{pi} over {3}} {(2 cos `x-1)} dx+ int _{{pi} over {3}} ^{{pi} over {2}} {(1-2 cos `x)} dx$
$= left [ 2 sin `x-x right ] _{0} ^{{pi} over {3}} + left [ x-2 sin `x right ] _{{pi} over {3}} ^{{pi} over {2}}$
$= LEFT ( sqrt {3} - {pi} over {3} RIGHT ) + LEFT ( {pi} over {2} -2- {pi} over {3} + sqrt {3} RIGHT )$
$=2 sqrt {3} -2- {pi} over {6}$''')
s(9,'S9-4',2,[r'int _{0} ^{1} {{3} over {(3x+1) ^{3}}} dx',r'int _{0} ^{1} {{e ^{x} +2x} over {e ^{x} +x ^{2}}} dx'],[r'{15} over {32}',r'ln (e+1)'],r'''
(1) $3x+1=t$로 놓으면 $3= {dt} over {dx}$이고, $x=0$일 때 $t=1$, $x=1$일 때 $t=4$이므로
$int _{0} ^{1} {{3} over {(3x+1) ^{3}}} dx= int _{1} ^{4} {{1} over {t ^{3}}} dt= left [ - {1} over {2t ^{2}} right ] _{1} ^{4} = it- {1} over {32} + {1} over {2} = {15} over {32}$
(2) $e ^{x} +x ^{2} =t$로 놓으면 $e ^{x} +2x= {dt} over {dx}$이고, $x=0$일 때 $t=1$, $x=1$일 때 $t=e+1$이므로
$int _{0} ^{1} {{e ^{x} +2x} over {e ^{x} +x ^{2}}} dx= int _{1} ^{e+1} {{1} over {t}} dt= left [ ln t right ] _{1} ^{e+1} = ln (e+1)$''')
s(9,'S9-7',3,[r'int _{0} ^{{pi} over {4}} {x cos `2x} dx',r'int _{0} ^{1} {x ^{2} e ^{-x}} dx'],[r'{pi} over {8} - {1} over {4}',r'2- {5} over {e}'],r'''
(1) $int _{0} ^{{pi} over {4}} {x cos `2x} dx= left [ {1} over {2} x sin `2x right ] _{0} ^{{pi} over {4}} - int _{0} ^{{pi} over {4}} {{1} over {2} sin `2x} dx$
$= {pi} over {8} - left [ - {1} over {4} cos `2x right ] _{0} ^{{pi} over {4}} = {pi} over {8} - {1} over {4}$
(2) $int _{0} ^{1} {x ^{2} e ^{-x}} dx= left [ -x ^{2} e ^{-x} right ] _{0} ^{1} +2 int _{0} ^{1} {xe ^{-x}} dx$
$= it- {1} over {e} +2 LEFT { left [ -xe ^{-x} right ] _{0} ^{1} + int _{0} ^{1} {e ^{-x}} dx RIGHT }$
$= it- {1} over {e} +2 LEFT ( - {1} over {e} - {1} over {e} +1 RIGHT ) =2- {5} over {e}$''')
s(9,'S9-8',3,[r'int _{0} ^{pi} {x sin `3x} dx',r'int _{0} ^{1} {x times 3 ^{x}} dx'],[r'{pi} over {3}',r'{3} over {ln 3} - {2} over {( ln 3) ^{2}}'],r'''
(1) $int _{0} ^{pi} {x sin `3x} dx= left [ - {1} over {3} x cos `3x right ] _{0} ^{pi} + int _{0} ^{pi} {{1} over {3} cos `3x} dx$
$= {pi} over {3} + left [ {1} over {9} sin `3x right ] _{0} ^{pi} = {pi} over {3}$
(2) $int _{0} ^{1} {x times 3 ^{x}} dx= left [ {x times 3 ^{x}} over {ln 3} right ] _{0} ^{1} - int _{0} ^{1} {{3 ^{x}} over {ln 3}} dx$
$= {3} over {ln 3} - left [ {3 ^{x}} over {( ln 3) ^{2}} right ] _{0} ^{1} = {3} over {ln 3} - {2} over {( ln 3) ^{2}}$''')
q(9,'9-3',3,3,r'''실수 전체의 집합에서 연속인 도함수를 갖는 함수 $f(x)$가 다음 조건을 모두 만족시킬 때, $f(0)$의 값을 구하시오.''','$4$',r'''
조건 (나)에서 $u(x)=x-3$, $v'(x)=f'(x)$로 놓으면 $u'(x)=1$, $v(x)=f(x)$이므로
$int _{0} ^{3} {(x-3)f'(x)} dx= left [ (x-3)f(x) right ] _{0} ^{3} - int _{0} ^{3} {f(x)} dx$
$=3f(0)- int _{0} ^{3} {f(x)} dx$
조건 (가)에서 $int _{0} ^{3} {f(x)} dx=7$이므로 $3f(0)-7=5$
$THEREFORE ~ f(0)=4$''',cond=[r'(가) $int _{0} ^{3} {f(x)} dx=7$',r"(나) $int _{0} ^{3} {(x-3)f'(x)} dx=5$"])
q(9,'9-4',2,3,r'''함수 $f(x)=a ln x+b$에 대하여
     $f'(1)=2$, $int _{1} ^{e} {f(x)} dx=3e-1$
이 성립할 때, 두 상수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.''','$5$',r'''
$f'(x)= {a} over {x}$이므로 $f'(1)=a=2$
$int _{1} ^{e} {ln x} dx= left [ x ln x right ] _{1} ^{e} - int _{1} ^{e} {1} dx=e-(e-1)=1$이므로
$int _{1} ^{e} {f(x)} dx=2 int _{1} ^{e} {ln x} dx+ int _{1} ^{e} {b} dx=2+b(e-1)$
$2+b(e-1)=3e-1$에서 $b(e-1)=3(e-1)$이므로 $b=3$
$THEREFORE ~ a+b=2+3=5$''')
q(9,'9-5',2,4,r'''연속함수 $f(x)$가 모든 실수 $x$에 대하여
     $f(x)=x cos `x+ int _{0} ^{{pi} over {2}} {f(t)} dt$
를 만족시킬 때, $f( pi )$의 값을 구하시오.''','$- pi -1$',r'''
$int _{0} ^{{pi} over {2}} {f(t)} dt=k$ ($k$는 상수)로 놓으면 $f(x)=x cos `x+k$
$k= int _{0} ^{{pi} over {2}} {(t cos `t+k)} dt= left [ t sin `t right ] _{0} ^{{pi} over {2}} - int _{0} ^{{pi} over {2}} {sin `t} dt+ {pi} over {2} k$
$= {pi} over {2} -1+ {pi} over {2} k$
$LEFT ( 1- {pi} over {2} RIGHT ) k= {pi} over {2} -1$이므로 $k= it-1$
따라서 $f(x)=x cos `x-1$이므로 $f( pi )= it- pi -1$''')
# ---- 10
q(10,'10-1',3,1,r'''그림과 같이 중심각의 크기가 ${pi} over {2}$이고 반지름의 길이가 $4$인 부채꼴 $rm OAB$가 있다. $2$ 이상의 자연수 $n$에 대하여 호 $rm AB$를 $n$등분한 각 분점을 점 $rm A$에서 가까운 것부터 차례로 ${rm P} _{1} ,~ {rm P} _{2} ,~ cdots ,~ {rm P} _{n-1}$이라 하자. $1 leq k leq n-1$인 자연수 $k$에 대하여 점 $rm A$에서 선분 ${rm OP} _{k}$에 내린 수선의 발을 ${rm Q} _{k}$라 하고, 삼각형 ${rm OAQ} _{k}$의 넓이를 $S _{k}$라 할 때, $lim _{n `rarrow `inf} {pi} over {2n} sum _{k=1} ^{n-1} S _{k}$의 값을 구하시오.''','$4$',r'''
$angle {rm AOQ} _{k} = {k pi} over {2n}$이고 $overline {rm OA} =4$이므로
$overline {rm OQ _{k}} =4 cos ` {k pi} over {2n}$, $overline {rm AQ _{k}} =4 sin ` {k pi} over {2n}$
$THEREFORE ~ S _{k} = {1} over {2} times 4 cos ` {k pi} over {2n} times 4 sin ` {k pi} over {2n} =8 sin ` {k pi} over {2n} cos ` {k pi} over {2n}$
$k=n$일 때 $sin ` {pi} over {2} cos ` {pi} over {2} =0$이므로
$lim _{n `rarrow `inf} {pi} over {2n} sum _{k=1} ^{n-1} S _{k} = lim _{n `rarrow `inf} sum _{k=1} ^{n} 8 sin ` {k pi} over {2n} cos ` {k pi} over {2n} times {pi} over {2n}$
$= int _{0} ^{{pi} over {2}} {8 sin `x cos `x} dx= left [ 4 sin ^{2} `x right ] _{0} ^{{pi} over {2}} =4$''',fig='a101')
q(10,'10-3',2,5,r'''함수 $f(x)=x+ {1} over {2} sin `2x$ $LEFT ( 0 leq x leq {pi} over {2} RIGHT )$의 역함수를 $g(x)$라 할 때, 두 곡선 $y=f(x)$, $y=g(x)$로 둘러싸인 도형의 넓이를 구하시오.''','$1$',r'''
$f'(x)=1+ cos `2x geq 0$이므로 함수 $f(x)$는 증가하고, 두 곡선 $y=f(x)$, $y=g(x)$는 직선 $y=x$에 대하여 대칭이다.
$x+ {1} over {2} sin `2x=x$에서 $sin `2x=0$이므로 $x=0$ 또는 $x= {pi} over {2}$
$0 leq x leq {pi} over {2}$에서 $f(x) geq x$이므로 구하는 넓이는 곡선 $y=f(x)$와 직선 $y=x$로 둘러싸인 도형의 넓이의 $2$배이다.
$THEREFORE ~ 2 int _{0} ^{{pi} over {2}} {{1} over {2} sin `2x} dx= left [ - {1} over {2} cos `2x right ] _{0} ^{{pi} over {2}} = {1} over {2} + {1} over {2} =1$''')
q(10,'10-7',2,8,r'''매개변수 $t$로 나타낸 곡선
     $x=2 ln t$, $y=t+ {1} over {t}$ $(1 leq t leq a)$
의 길이가 ${8} over {3}$일 때, 상수 $a$의 값을 구하시오. (단, $a > 1$)''','$3$',r'''
${dx} over {dt} = {2} over {t}$, ${dy} over {dt} =1- {1} over {t ^{2}}$이므로
$LEFT ( {dx} over {dt} RIGHT ) ^{2} + LEFT ( {dy} over {dt} RIGHT ) ^{2} = {4} over {t ^{2}} + LEFT ( 1- {1} over {t ^{2}} RIGHT ) ^{2} = LEFT ( 1+ {1} over {t ^{2}} RIGHT ) ^{2}$
따라서 곡선의 길이는
$int _{1} ^{a} {LEFT ( 1+ {1} over {t ^{2}} RIGHT )} dt= left [ t- {1} over {t} right ] _{1} ^{a} =a- {1} over {a}$
$a- {1} over {a} = {8} over {3}$에서 $3a ^{2} -8a-3=0$, $(3a+1)(a-3)=0$
$a > 1$이므로 $a=3$''')
