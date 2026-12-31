# 단원 1~5.  (단원, 추천번호, 스텝, 유형번호(STEP2) 또는 개념번호(STEP1), 문제, 정답, 풀이줄)   $…$ 수식, \n 줄바꿈, | 새 문단
Q=[]
def q(u,i,step,ty,stem,ans,sol,**k): Q.append(dict(u=u,i=i,step=step,ty=ty,stem=stem,ans=ans,sol=[s for s in sol.strip().split('\n') if s.strip()],**k))
q(1,'1-1',2,4,r'''수열 $LEFT { a _{n} RIGHT }$이 모든 자연수 $n$에 대하여
     ${6n-1} over {n+2} leq 3a _{n} leq a _{n} + {4n+3} over {n+2}$
을 만족시킬 때, $lim _{n `rarrow `inf} a _{n}$의 값을 구하시오.''','$2$',r'''
${6n-1} over {n+2} leq 3a _{n}$에서 $a _{n} geq {6n-1} over {3n+6}$
$3a _{n} leq a _{n} + {4n+3} over {n+2}$에서 $a _{n} leq {4n+3} over {2n+4}$
$THEREFORE ~ {6n-1} over {3n+6} leq a _{n} leq {4n+3} over {2n+4}$
이때 $lim _{n `rarrow `inf} {6n-1} over {3n+6} =2$, $lim _{n `rarrow `inf} {4n+3} over {2n+4} =2$이므로
수열의 극한의 대소 관계에 의하여 $lim _{n `rarrow `inf} a _{n} =2$''')
q(1,'1-2',2,4,r'''수열 $LEFT { a _{n} RIGHT }$에서 $a _{1} =2$이고 모든 자연수 $n$에 대하여
     $a _{n} +4n < a _{n+1} < a _{n} +4n+3$
을 만족시킬 때, $lim _{n `rarrow `inf} {a _{n}} over {3n ^{2} +1}$의 값을 구하시오.''','${2} over {3}$',r'''
$4n < a _{n+1} -a _{n} < 4n+3$의 $n$에 $1,~2,~3,~ cdots ,~n-1$을 차례로 대입하여 변끼리 더하면
$sum _{k=1} ^{n-1} 4k < a _{n} -a _{1} < sum _{k=1} ^{n-1} (4k+3)$ (단, $n geq 2$)
$2n(n-1) < a _{n} -2 < 2n(n-1)+3(n-1)$
$THEREFORE ~ 2n ^{2} -2n+2 < a _{n} < 2n ^{2} +n-1$
각 변을 $3n ^{2} +1$로 나누면
${2n ^{2} -2n+2} over {3n ^{2} +1} < {a _{n}} over {3n ^{2} +1} < {2n ^{2} +n-1} over {3n ^{2} +1}$
이때 $lim _{n `rarrow `inf} {2n ^{2} -2n+2} over {3n ^{2} +1} = lim _{n `rarrow `inf} {2n ^{2} +n-1} over {3n ^{2} +1} = {2} over {3}$이므로
$lim _{n `rarrow `inf} {a _{n}} over {3n ^{2} +1} = {2} over {3}$''')
q(1,'1-3',2,6,r'''수열 $LEFT { {3 ^{n} times k ^{n+1} +2} over {12 ^{n} +5 ^{n+1}} RIGHT }$이 수렴하도록 하는 정수 $k$의 개수를 구하시오.''','$8$',r'''
분자, 분모를 $12 ^{n}$으로 나누면
${3 ^{n} times k ^{n+1} +2} over {12 ^{n} +5 ^{n+1}} = {k times LEFT ( {k} over {4} RIGHT ) ^{n} + {2} over {12 ^{n}}} over {1+5 times LEFT ( {5} over {12} RIGHT ) ^{n}}$
$k=0$이면 $0$에 수렴한다.
$k != 0$이면 수열 $LEFT { LEFT ( {k} over {4} RIGHT ) ^{n} RIGHT }$이 수렴해야 하므로
$-1 < {k} over {4} leq 1$에서 $-4 < k leq 4$
따라서 정수 $k$는 $-3,~-2,~-1,~0,~1,~2,~3,~4$의 $8$개이다.''')
q(1,'1-5',2,7,r'''그림과 같이 자연수 $n$에 대하여 직선 $x=n$이 두 곡선 $y=4 ^{x}$, $y=2 ^{x}$과 만나는 점을 각각 ${rm P} _{n}$, ${rm Q} _{n}$이라 하자. 삼각형 ${rm OP} _{n} {rm Q} _{n}$의 넓이를 $a _{n}$이라 할 때, $lim _{n `rarrow `inf} {a _{n+1}} over {a _{n}}$의 값을 구하시오. (단, $rm O$는 원점이다.)''','$4$',r'''
두 점의 좌표는 ${rm P} _{n} (n,~4 ^{n} )$, ${rm Q} _{n} (n,~2 ^{n} )$이므로
$a _{n} = {1} over {2} times (4 ^{n} -2 ^{n} ) times n = {n(4 ^{n} -2 ^{n} )} over {2}$
$THEREFORE ~ lim _{n `rarrow `inf} {a _{n+1}} over {a _{n}} = lim _{n `rarrow `inf} {(n+1)(4 ^{n+1} -2 ^{n+1} )} over {n(4 ^{n} -2 ^{n} )}$
$= lim _{n `rarrow `inf} {n+1} over {n} times lim _{n `rarrow `inf} {4-2 times LEFT ( {1} over {2} RIGHT ) ^{n}} over {1- LEFT ( {1} over {2} RIGHT ) ^{n}}$
$=1 times 4=4$''',fig='a15')
q(1,'1-6',2,7,r'''그림과 같이 원 $x ^{2} +y ^{2} =9 ^{n} +4$ $(n=1,~2,~3,~ cdots )$ 위의 점 ${rm P} _{n} (3 ^{n} ,~2)$에서의 접선이 $x$축과 만나는 점을 ${rm Q} _{n}$이라 하자. 삼각형 ${rm OP} _{n} {rm Q} _{n}$의 넓이를 $a _{n}$이라 할 때, $lim _{n `rarrow `inf} {a _{n+1}} over {a _{n}}$의 값을 구하시오. (단, $rm O$는 원점이다.)''','$3$',r'''
원 위의 점 ${rm P} _{n} (3 ^{n} ,~2)$에서의 접선의 방정식은
$3 ^{n} x+2y=9 ^{n} +4$
$y=0$을 대입하면 $x= {9 ^{n} +4} over {3 ^{n}}$이므로 ${rm Q} _{n} LEFT ( {9 ^{n} +4} over {3 ^{n}} ,~0 RIGHT )$
$a _{n} = {1} over {2} times {9 ^{n} +4} over {3 ^{n}} times 2= {9 ^{n} +4} over {3 ^{n}}$
$THEREFORE ~ lim _{n `rarrow `inf} {a _{n+1}} over {a _{n}} = lim _{n `rarrow `inf} LEFT ( {9 ^{n+1} +4} over {3 ^{n+1}} times {3 ^{n}} over {9 ^{n} +4} RIGHT )$
$= {1} over {3} times lim _{n `rarrow `inf} {9 ^{n+1} +4} over {9 ^{n} +4} = {1} over {3} times 9=3$''',fig='a16')
# ---- 2
q(2,'2-1',2,3,r'''수열 $LEFT { a _{n} RIGHT }$에 대하여 $sum _{n=1} ^{inf} (na _{n} -3)=5$일 때, $lim _{n `rarrow `inf} {4n ^{2} a _{n} +3} over {n ^{2} a _{n} +2n}$의 값을 구하시오.''','${12} over {5}$',r'''
$sum _{n=1} ^{inf} (na _{n} -3)$이 수렴하므로 $lim _{n `rarrow `inf} (na _{n} -3)=0$
$THEREFORE ~ lim _{n `rarrow `inf} na _{n} =3$
구하는 식의 분자, 분모를 $n$으로 나누면
$lim _{n `rarrow `inf} {4n ^{2} a _{n} +3} over {n ^{2} a _{n} +2n} = lim _{n `rarrow `inf} {4na _{n} + {3} over {n}} over {na _{n} +2} = {4 times 3+0} over {3+2} = {12} over {5}$''')
q(2,'2-2',2,3,r'''두 수열 $LEFT { a _{n} RIGHT }$, $LEFT { b _{n} RIGHT }$에 대하여 옳은 것만을 @에서 있는 대로 고르시오.''','ㄱ, ㄷ',r'''
ㄱ. $sum _{n=1} ^{inf} (a _{n} -2)$가 수렴하면 $lim _{n `rarrow `inf} (a _{n} -2)=0$이므로 $lim _{n `rarrow `inf} a _{n} =2$이다. (참)
ㄴ. [반례] $a _{n} = {1} over {n}$, $b _{n} =0$이면 $lim _{n `rarrow `inf} (a _{n} +b _{n} )=0$이지만 $sum _{n=1} ^{inf} (a _{n} +b _{n} )= sum _{n=1} ^{inf} {1} over {n}$은 발산한다. (거짓)
ㄷ. $sum _{n=1} ^{inf} (a _{n} +b _{n} )$이 수렴한다고 하면 $sum _{n=1} ^{inf} a _{n}$이 수렴하므로 $sum _{n=1} ^{inf} b _{n} = sum _{n=1} ^{inf} LEFT { (a _{n} +b _{n} )-a _{n} RIGHT }$도 수렴한다. 이는 $sum _{n=1} ^{inf} b _{n}$이 발산한다는 조건에 모순이므로 $sum _{n=1} ^{inf} (a _{n} +b _{n} )$은 발산한다. (참)
따라서 옳은 것은 ㄱ, ㄷ이다.''',bogi=[r'ㄱ. $sum _{n=1} ^{inf} (a _{n} -2)$가 수렴하면 $lim _{n `rarrow `inf} a _{n} =2$이다.',r'ㄴ. $lim _{n `rarrow `inf} (a _{n} +b _{n} )=0$이면 $sum _{n=1} ^{inf} (a _{n} +b _{n} )$은 수렴한다.',r'ㄷ. $sum _{n=1} ^{inf} a _{n}$이 수렴하고 $sum _{n=1} ^{inf} b _{n}$이 발산하면 $sum _{n=1} ^{inf} (a _{n} +b _{n} )$은 발산한다.'])
q(2,'2-3',3,3,r'''수열 $LEFT { a _{n} RIGHT }$에 대하여 $sum _{n=1} ^{inf} (3a _{n} -12)=18$일 때, $lim _{n `rarrow `inf} LEFT ( 2a _{n} -4n+ sum _{k=1} ^{n} a _{k} RIGHT )$의 값을 구하시오.''','$14$',r'''
$sum _{n=1} ^{inf} (3a _{n} -12)$가 수렴하므로 $lim _{n `rarrow `inf} (3a _{n} -12)=0$
$THEREFORE ~ lim _{n `rarrow `inf} a _{n} =4$
또 $sum _{n=1} ^{inf} (3a _{n} -12)=3 sum _{n=1} ^{inf} (a _{n} -4)=18$이므로 $sum _{n=1} ^{inf} (a _{n} -4)=6$
$sum _{k=1} ^{n} (a _{k} -4)= sum _{k=1} ^{n} a _{k} -4n$이므로
$lim _{n `rarrow `inf} LEFT ( 2a _{n} -4n+ sum _{k=1} ^{n} a _{k} RIGHT ) = lim _{n `rarrow `inf} 2a _{n} + lim _{n `rarrow `inf} sum _{k=1} ^{n} (a _{k} -4)$
$=2 times 4+6=14$''')
q(2,'2-4',2,5,r'''수열 $LEFT { a _{n} RIGHT }$이 다음 조건을 모두 만족시킬 때, 급수 $sum _{n=1} ^{inf} (-1) ^{n} a _{n}$의 합을 구하시오. (단, $p$, $q$는 상수이다.)''','$- {2} over {7}$',r'''
조건 (나)에서 $sum _{n=1} ^{inf} a _{n}$이 수렴하므로 $lim _{n `rarrow `inf} a _{n} =0$
조건 (가)에서 $lim _{n `rarrow `inf} LEFT { LEFT ( {2} over {5} RIGHT ) ^{n} +3-p RIGHT } =3-p=0$
$THEREFORE ~ p=3,~a _{n} = LEFT ( {2} over {5} RIGHT ) ^{n}$
따라서 $(-1) ^{n} a _{n} = LEFT ( - {2} over {5} RIGHT ) ^{n}$이므로
$sum _{n=1} ^{inf} (-1) ^{n} a _{n} = {- {2} over {5}} over {1- LEFT ( - {2} over {5} RIGHT )} = it- {2} over {7}$''',cond=[r'(가) $a _{n} = LEFT ( {2} over {5} RIGHT ) ^{n} +3-p$',r'(나) $sum _{n=1} ^{inf} a _{n} =q$'])
q(2,'2-5',2,4,r'''두 급수 $sum _{n=1} ^{inf} a _{n}$, $sum _{n=1} ^{inf} b _{n}$이 수렴하고
     $sum _{n=1} ^{inf} (3a _{n} +b _{n} )=11$, $sum _{n=1} ^{inf} (a _{n} -2b _{n} )= it-1$
일 때, 급수 $sum _{n=1} ^{inf} (4a _{n} -b _{n} )$의 합을 구하시오.''','$10$',r'''
$sum _{n=1} ^{inf} a _{n} = alpha$, $sum _{n=1} ^{inf} b _{n} = beta$라 하면
$sum _{n=1} ^{inf} (3a _{n} +b _{n} )=3 alpha + beta =11$ $cdots cdots$ ㉠
$sum _{n=1} ^{inf} (a _{n} -2b _{n} )= alpha -2 beta = it-1$ $cdots cdots$ ㉡
㉠, ㉡을 연립하여 풀면 $alpha =3,~ beta =2$
$THEREFORE ~ sum _{n=1} ^{inf} (4a _{n} -b _{n} )=4 alpha - beta =4 times 3-2=10$''')
q(2,'2-6',2,5,r'''급수
     $sin ^{2} ` theta + sin ^{2} ` theta cos ` theta + sin ^{2} ` theta cos ^{2} ` theta + cdots$
의 합이 ${18} over {13}$일 때, $tan ` theta$의 값을 구하시오. (단, $0 < theta < {pi} over {2}$)''','${12} over {5}$',r'''
주어진 급수는 첫째항이 $sin ^{2} ` theta$, 공비가 $cos ` theta$인 등비급수이고 $0 < cos ` theta < 1$이므로 수렴한다.
그 합은 ${sin ^{2} ` theta} over {1- cos ` theta} = {1- cos ^{2} ` theta} over {1- cos ` theta} =1+ cos ` theta$
$1+ cos ` theta = {18} over {13}$이므로 $cos ` theta = {5} over {13}$
$0 < theta < {pi} over {2}$이므로 $sin ` theta = sqrt {1- LEFT ( {5} over {13} RIGHT ) ^{2}} = {12} over {13}$
$THEREFORE ~ tan ` theta = {sin ` theta} over {cos ` theta} = {12} over {5}$''')
q(2,'2-7',2,5,r'''등식 $sum _{n=1} ^{inf} ( cos `x) ^{n-1} = {2} over {3}$를 만족시키는 실수 $x$의 값을 모두 구하시오. (단, $0 < x < 2 pi$)''',r'$x= {2} over {3} pi$ 또는 $x= {4} over {3} pi$',r'''
주어진 급수는 첫째항이 $1$, 공비가 $cos `x$인 등비급수이므로 수렴하려면 $-1 < cos `x < 1$이어야 한다.
이때 ${1} over {1- cos `x} = {2} over {3}$에서 $1- cos `x= {3} over {2}$
$THEREFORE ~ cos `x= it- {1} over {2}$
이는 $-1 < cos `x < 1$을 만족시키고, $0 < x < 2 pi$이므로
$x= {2} over {3} pi$ 또는 $x= {4} over {3} pi$''')
q(2,'2-8',3,7,r'''그림과 같이 반지름의 길이가 $8$인 원을 그린다. 이 원의 반지름을 지름으로 하는 두 원을 처음 원에 내접하도록 그리고, 새로 그린 두 원의 반지름을 지름으로 하는 두 원을 각각의 원에 내접하도록 그린다. 이와 같은 과정을 한없이 반복할 때, 그려지는 모든 원의 넓이의 합을 구하시오.''','$128 pi$',r'''
처음 원의 넓이는 $pi times 8 ^{2} =64 pi$
$n$번째 그린 원의 반지름의 길이는 그 전에 그린 원의 반지름의 길이의 ${1} over {2}$이므로 원 하나의 넓이는 ${1} over {4}$이 되고, 원의 개수는 $2$배가 된다.
따라서 새로 그린 원의 넓이의 합은 첫째항이 $64 pi$, 공비가 ${1} over {4} times 2= {1} over {2}$인 등비수열을 이룬다.
구하는 넓이의 합은 ${64 pi} over {1- {1} over {2}} =128 pi$''',fig='a28')
# ---- 3
q(3,'3-1',2,3,r'''그림과 같이 양수 $k$에 대하여 직선 $y=k$가 두 곡선 $y= LEFT ( {1} over {5} RIGHT ) ^{x} -1$, $y=5 ^{x} -1$과 만나는 점을 각각 $rm A$, $rm B$라 하고, 점 $rm B$를 지나고 $x$축에 수직인 직선이 곡선 $y= LEFT ( {1} over {5} RIGHT ) ^{x} -1$과 만나는 점을 $rm C$라 하자. $lim _{k `rarrow `0+} {overline {rm AB}} over {overline {rm BC}}$의 값을 구하시오.''','${1} over {ln `5}$',r'''
$5 ^{x} -1=k$에서 $x= log _{5} (k+1)$, $LEFT ( {1} over {5} RIGHT ) ^{x} -1=k$에서 $x= it- log _{5} (k+1)$이므로
$overline {rm AB} =2 log _{5} (k+1)$
점 $rm C$의 $y$좌표는 $LEFT ( {1} over {5} RIGHT ) ^{log _{5} (k+1)} -1= {1} over {k+1} -1= it- {k} over {k+1}$이므로
$overline {rm BC} =k+ {k} over {k+1} = {k(k+2)} over {k+1}$
$THEREFORE ~ lim _{k `rarrow `0+} {overline {rm AB}} over {overline {rm BC}} = lim _{k `rarrow `0+} LEFT { {log _{5} (1+k)} over {k} times {2(k+1)} over {k+2} RIGHT }$
$= {1} over {ln `5} times 1= {1} over {ln `5}$''',fig='a31')
q(3,'3-2',3,1,r'''공기의 저항을 받으며 떨어지는 어느 물체의 속도는 점점 빨라지다가 일정한 값에 한없이 가까워진다. 이 물체가 떨어지기 시작한 지 $t$초 후의 속도를 $v(t)$ $rm m/s$라 하면
     $v(t)= {60} over {k} (1-e ^{-kt} )$ ($k$는 양수)
이 성립한다고 한다. $lim _{t `rarrow `inf} v(t)=15$일 때, 상수 $k$의 값을 구하시오.''','$4$',r'''
$k>0$이므로 $lim _{t `rarrow `inf} e ^{-kt} = lim _{t `rarrow `inf} {1} over {e ^{kt}} =0$
$THEREFORE ~ lim _{t `rarrow `inf} v(t)= lim _{t `rarrow `inf} {60} over {k} (1-e ^{-kt} )= {60} over {k}$
${60} over {k} =15$이므로 $k=4$''')
q(3,'3-3',3,3,r'''함수 $f(x)$가 $x>0$인 모든 실수 $x$에 대하여 부등식
     $2e ln x leq f(x) leq 2e ^{x} -2e$
를 만족시킬 때, $lim _{x `rarrow `1} {f(x)} over {x ^{2} +2x-3}$의 값을 구하시오.''','${e} over {2}$',r'''
$x>1$일 때, $x ^{2} +2x-3=(x-1)(x+3)>0$이므로
${2e ln x} over {(x-1)(x+3)} leq {f(x)} over {x ^{2} +2x-3} leq {2(e ^{x} -e)} over {(x-1)(x+3)}$
$0 < x < 1$일 때, $(x-1)(x+3) < 0$이므로 부등호의 방향이 반대로 바뀐다.
이때 $x-1=t$로 놓으면 $x `rarrow `1$일 때 $t `rarrow `0$이므로
$lim _{x `rarrow `1} {2e ln x} over {(x-1)(x+3)} = lim _{t `rarrow `0} LEFT { {ln (1+t)} over {t} times {2e} over {t+4} RIGHT } = {e} over {2}$
$lim _{x `rarrow `1} {2(e ^{x} -e)} over {(x-1)(x+3)} = lim _{t `rarrow `0} LEFT ( {e ^{t} -1} over {t} times {2e} over {t+4} RIGHT ) = {e} over {2}$
따라서 함수의 극한의 대소 관계에 의하여 $lim _{x `rarrow `1} {f(x)} over {x ^{2} +2x-3} = {e} over {2}$''')
q(3,'3-4',2,3,r'''곡선 $y=e ^{3x}$ 위의 서로 다른 두 점 ${rm A} (0,~1)$, ${rm P} (t,~e ^{3t} )$에 대하여 $overline {rm AQ} = overline {rm PQ}$인 $x$축 위의 점 $rm Q$의 $x$좌표를 $f(t)$라 할 때, $lim _{t `rarrow `0} f(t)$의 값을 구하시오.''','$3$',r'''
점 $rm Q$의 좌표는 $(f(t),~0)$이고 $overline {rm AQ} ^{2} = overline {rm PQ} ^{2}$이므로
$LEFT { f(t) RIGHT } ^{2} +1= LEFT { f(t)-t RIGHT } ^{2} +e ^{6t}$
$2tf(t)=t ^{2} +e ^{6t} -1$
$t != 0$이므로 $f(t)= {t} over {2} + {e ^{6t} -1} over {2t}$
$THEREFORE ~ lim _{t `rarrow `0} f(t)= lim _{t `rarrow `0} LEFT ( {t} over {2} + {e ^{6t} -1} over {6t} times 3 RIGHT ) =0+1 times 3=3$''')
q(3,'3-5',2,4,r'''함수 $f(x)=x ^{2} ln x+ax$가 $lim _{x `rarrow `1} {f(x)+2} over {x ^{4} -1} =b$를 만족시킬 때, 두 상수 $a$, $b$에 대하여 $ab$의 값을 구하시오.''','${1} over {2}$',r'''
$x `rarrow `1$일 때 (분모)$`rarrow `0$이고 극한값이 존재하므로 (분자)$`rarrow `0$이다.
즉 $f(1)+2=a+2=0$이므로 $a= it-2$
$f(x)=x ^{2} ln x-2x$에서 $f'(x)=2x ln x+x-2$이므로 $f'(1)= it-1$
$f(1)= it-2$이므로
$b= lim _{x `rarrow `1} {f(x)-f(1)} over {x-1} times lim _{x `rarrow `1} {1} over {(x+1)(x ^{2} +1)} = {1} over {4} f'(1)= it- {1} over {4}$
$THEREFORE ~ ab=(-2) times LEFT ( - {1} over {4} RIGHT ) = {1} over {2}$''')
q(3,'3-6',3,4,r'''온도가 $25 `°rm C$인 실내에서 온도가 $85 `°rm C$인 물이 식기 시작한 지 $t$분 후의 물의 온도를 $y `°rm C$라 하면
     $y=25+60a ^{t}$ (단, $0 < a < 1$)
이 성립한다고 한다. 다음 물음에 답하시오.|(1) 도함수 $y'$을 구하시오.|(2) $10$분 후의 물의 온도가 $55 `°rm C$일 때, 이 순간의 물의 온도의 순간변화율을 구하시오.''',r"(1) $y'=60a ^{t} ln a$   (2) $-3 ln 2$ $(°rm C/$분$)$",r'''
(1) $y'=60a ^{t} ln a$
(2) $t=10$일 때 $y=55$이므로 $25+60a ^{10} =55$
$THEREFORE ~ a ^{10} = {1} over {2}$
양변에 자연로그를 취하면 $10 ln a= it- ln 2$이므로 $ln a= it- {ln 2} over {10}$
따라서 $t=10$에서의 순간변화율은
$60a ^{10} ln a=60 times {1} over {2} times LEFT ( - {ln 2} over {10} RIGHT ) = it-3 ln 2$ $(°rm C/$분$)$''')
q(3,'3-7',2,4,r'''구간 $(1,~ inf )$에서 미분가능한 함수 $f(x)$에 대하여 $g(x)=f(x) ln x$라 하자. $lim _{h `rarrow `0} {g(e+h)-f(e+h)} over {3h} =2$일 때, $f(e)$의 값을 구하시오.''','$6e$',r'''
$k(x)=g(x)-f(x)=f(x)( ln x-1)$로 놓으면 $k(e)=0$이고 함수 $k(x)$는 미분가능하다.
$lim _{h `rarrow `0} {g(e+h)-f(e+h)} over {3h} = {1} over {3} lim _{h `rarrow `0} {k(e+h)-k(e)} over {h} = {1} over {3} k'(e)$
$k'(x)=f'(x)( ln x-1)+ {f(x)} over {x}$이므로 $k'(e)= {f(e)} over {e}$
${1} over {3} times {f(e)} over {e} =2$이므로 $f(e)=6e$''')
# ---- 4
q(4,'4-2',2,2,r'''$3 sin ` alpha + cos ` beta =2$, $3 cos ` alpha - sin ` beta = sqrt {3}$일 때, $sin `( alpha - beta )$의 값을 구하시오.''','$- {1} over {2}$',r'''
$3 sin ` alpha + cos ` beta =2$의 양변을 제곱하면
$9 sin ^{2} ` alpha +6 sin ` alpha cos ` beta + cos ^{2} ` beta =4$ $cdots cdots$ ㉠
$3 cos ` alpha - sin ` beta = sqrt {3}$의 양변을 제곱하면
$9 cos ^{2} ` alpha -6 cos ` alpha sin ` beta + sin ^{2} ` beta =3$ $cdots cdots$ ㉡
㉠, ㉡을 변끼리 더하면
$9+6( sin ` alpha cos ` beta - cos ` alpha sin ` beta )+1=7$
$10+6 sin `( alpha - beta )=7$
$THEREFORE ~ sin `( alpha - beta )= it- {1} over {2}$''')
q(4,'4-3',2,2,r'''그림과 같이 $overline {rm AB} =4$, $overline {rm BC} =5 sqrt {2}$인 삼각형 $rm ABC$에서 변 $rm AC$ 위의 한 점 $rm D$에 대하여 $tan `( angle {rm ABD} )= {1} over {4}$, $tan `( angle {rm DBC} )= {3} over {5}$이다. 삼각형 $rm ABC$의 넓이를 구하시오.''','$10$',r'''
$angle {rm ABD} = alpha$, $angle {rm DBC} = beta$라 하면 $angle {rm ABC} = alpha + beta$이고
$tan `( alpha + beta )= {tan ` alpha + tan ` beta} over {1- tan ` alpha tan ` beta} = {{1} over {4} + {3} over {5}} over {1- {1} over {4} times {3} over {5}} = {{17} over {20}} over {{17} over {20}} =1$
$0 < alpha + beta < pi$이므로 $alpha + beta = {pi} over {4}$
따라서 삼각형 $rm ABC$의 넓이는
${1} over {2} times 4 times 5 sqrt {2} times sin ` {pi} over {4} = {1} over {2} times 4 times 5 sqrt {2} times {sqrt {2}} over {2} =10$''',fig='a43')
q(4,'4-4',3,2,r'''그림과 같이 원에 내접하는 사각형 $rm ABCD$에 대하여 $angle {rm ABC} = alpha$, $angle {rm ACD} = beta$라 하자. $sin ` alpha = {4} over {5}$, $cos ` beta = {5} over {13}$일 때, $sin `( angle {rm DAC} )$의 값을 구하시오. (단, ${pi} over {2} < alpha < pi$)''','${56} over {65}$',r'''
사각형 $rm ABCD$가 원에 내접하므로 $angle {rm ADC} = pi - alpha$
삼각형 $rm ACD$에서 $angle {rm DAC} = pi -( pi - alpha )- beta = alpha - beta$
${pi} over {2} < alpha < pi$이므로 $cos ` alpha = it- sqrt {1- LEFT ( {4} over {5} RIGHT ) ^{2}} = it- {3} over {5}$
$0 < beta < {pi} over {2}$이므로 $sin ` beta = sqrt {1- LEFT ( {5} over {13} RIGHT ) ^{2}} = {12} over {13}$
$THEREFORE ~ sin `( angle {rm DAC} )= sin `( alpha - beta )= sin ` alpha cos ` beta - cos ` alpha sin ` beta$
$= {4} over {5} times {5} over {13} - LEFT ( - {3} over {5} RIGHT ) times {12} over {13} = {56} over {65}$''',fig='a44')
q(4,'4-5',2,6,r'''$0 < x < {pi} over {2}$에서 정의된 함수 $f(x)=3 sin `x- sqrt {3} cos `x$에 대하여 곡선 $y=f(x)$와 $x$축이 만나는 점을 $rm P$라 할 때, 곡선 $y=f(x)$ 위의 점 $rm P$에서의 접선의 기울기를 구하시오.''','$2 sqrt {3}$',r'''
$3 sin `x- sqrt {3} cos `x=0$에서 $tan `x= {sqrt {3}} over {3}$
$0 < x < {pi} over {2}$이므로 $x= {pi} over {6}$
$f'(x)=3 cos `x+ sqrt {3} sin `x$이므로 점 $rm P$에서의 접선의 기울기는
$f' LEFT ( {pi} over {6} RIGHT ) =3 times {sqrt {3}} over {2} + sqrt {3} times {1} over {2} =2 sqrt {3}$''')
# ---- 5
q(5,'5-1',2,3,r'''매개변수 $theta$로 나타낸 함수 $x=1+3 cos ` theta$, $y=4-3 sin ` theta$에 대하여 $theta = alpha$에 대응하는 곡선 위의 점에서의 접선이 직선 $y= it- {1} over {2} x+3$과 수직일 때, $sec ^{2} ` alpha$의 값을 구하시오.''','${5} over {4}$',r'''
${dx} over {d theta} = it-3 sin ` theta$, ${dy} over {d theta} = it-3 cos ` theta$이므로
${dy} over {dx} = {-3 cos ` theta} over {-3 sin ` theta} = cot ` theta$ (단, $sin ` theta != 0$)
$theta = alpha$에 대응하는 점에서의 접선이 직선 $y= it- {1} over {2} x+3$과 수직이므로
$cot ` alpha =2$에서 $tan ` alpha = {1} over {2}$
$THEREFORE ~ sec ^{2} ` alpha =1+ tan ^{2} ` alpha =1+ {1} over {4} = {5} over {4}$''')
q(5,'5-2',2,3,r'''매개변수 $t$로 나타낸 함수 $x=2t- sin `2t$, $y=t ^{3} -5$에 대하여 $lim _{t `rarrow `0} {dy} over {dx}$의 값을 구하시오.''','${3} over {4}$',r'''
${dx} over {dt} =2-2 cos `2t$, ${dy} over {dt} =3t ^{2}$이므로
${dy} over {dx} = {3t ^{2}} over {2(1- cos `2t)}$ (단, $cos `2t != 1$)
$1- cos `2t=2 sin ^{2} `t$이므로
$lim _{t `rarrow `0} {dy} over {dx} = lim _{t `rarrow `0} {3t ^{2}} over {4 sin ^{2} `t} = {3} over {4} lim _{t `rarrow `0} LEFT ( {t} over {sin `t} RIGHT ) ^{2} = {3} over {4}$''')
q(5,'5-3',2,4,r'''곡선 $2x ^{3} -y ^{3} +axy+b=0$ 위의 점 $(0,~2)$에서의 ${dy} over {dx}$의 값이 $1$일 때, 두 상수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.''','$14$',r'''
점 $(0,~2)$가 곡선 위의 점이므로 $-8+b=0$에서 $b=8$
$2x ^{3} -y ^{3} +axy+b=0$의 각 항을 $x$에 대하여 미분하면
$6x ^{2} -3y ^{2} {dy} over {dx} +ay+ax {dy} over {dx} =0$
$x=0$, $y=2$, ${dy} over {dx} =1$을 대입하면 $-12+2a=0$이므로 $a=6$
$THEREFORE ~ a+b=6+8=14$''')
q(5,'5-4',3,4,r'''그림과 같이 길이가 $13 `rm m$인 막대가 지면에 수직인 벽에 걸쳐 있다. 지면에 닿아 있는 막대의 한쪽 끝과 벽 사이의 거리가 $x `rm m$일 때, 벽에 닿아 있는 다른 한쪽 끝의 높이를 $y `rm m$라 하자. 이 막대가 지면과 벽을 따라 미끄러질 때, 다음을 구하시오. (단, 막대의 두께는 고려하지 않는다.)|(1) $x$, $y$ 사이의 관계식|(2) $x=5$일 때, ${dy} over {dx}$의 값''',r'(1) $x ^{2} +y ^{2} =169$   (2) $- {5} over {12}$',r'''
(1) 막대, 지면, 벽이 이루는 삼각형은 빗변의 길이가 $13$인 직각삼각형이므로 $x ^{2} +y ^{2} =169$
(2) $x ^{2} +y ^{2} =169$의 각 항을 $x$에 대하여 미분하면 $2x+2y {dy} over {dx} =0$
$THEREFORE ~ {dy} over {dx} = it- {x} over {y}$ (단, $y != 0$)
$x=5$일 때 $y= sqrt {169-25} =12$ $(because ~y>0)$이므로 ${dy} over {dx} = it- {5} over {12}$''',fig='a54')
q(5,'5-5',2,6,r'''함수 $f(x)= {1} over {2x-1}$에 대하여 $lim _{x `rarrow `1} {f'(x)-a} over {x-1} =b$일 때, 두 상수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.''','$6$',r'''
$f'(x)= it- {2} over {(2x-1) ^{2}}$
$x `rarrow `1$일 때 (분모)$`rarrow `0$이고 극한값이 존재하므로 (분자)$`rarrow `0$이다.
즉 $f'(1)-a=0$이므로 $a=f'(1)= it-2$
따라서 $b= lim _{x `rarrow `1} {f'(x)-f'(1)} over {x-1} =f''(1)$이고
$f''(x)= {8} over {(2x-1) ^{3}}$이므로 $b=f''(1)=8$
$THEREFORE ~ a+b= it-2+8=6$''')
q(5,'5-6',2,6,r'''함수 $f(x)=e ^{2x} ( sin `x- cos `x)$에 대하여 $f''(0)$의 값을 구하시오.''','$1$',r'''
$f'(x)=2e ^{2x} ( sin `x- cos `x)+e ^{2x} ( cos `x+ sin `x)$
$=e ^{2x} (3 sin `x- cos `x)$
$f''(x)=2e ^{2x} (3 sin `x- cos `x)+e ^{2x} (3 cos `x+ sin `x)$
$=e ^{2x} (7 sin `x+ cos `x)$
$THEREFORE ~ f''(0)=1$''')
