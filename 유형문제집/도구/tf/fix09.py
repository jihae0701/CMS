# -*- coding: utf-8 -*-
"""TF 대수 실전 9단원 '삼각함수의 그래프' 고침표 (2026-12-24). 번호는 모두 원본 번호, ORDER에서 새 차례로 바꾼다."""
V = 4
BOGIPIC = "image11"
ANS = {1: "ㄱ, ㄴ, ㄷ", 2: "ㄴ, ㄷ", 3: "$sqrt {3}$", 4: "${1} over {2}$", 5: "$- {7} over {4}$", 6: "$2+2 pi$", 7: "ㄴ, ㄷ", 8: "${4} over {5}$", 9: "$1$", 10: "${2} over {3} pi$", 11: "${2} over {3} pi$", 12: "$-1$", 13: "$a le it-1$", 14: "$2$", 15: "$0 le a le {9} over {4}$",
       16: "$- {9} over {8} <k<0$", 17: "$7$", 18: "$cos ` 1$", 19: "$0$", 20: "$- {sqrt {3} +1} over {2}$", 21: "${1} over {2}$", 22: "${4} over {3}$", 23: "$- {sqrt {3}} over {3}$", 35: "$0 le theta < {pi} over {2}$ 또는 ${3} over {2} pi < theta <2 pi$"}
_same = lambda t: t
STEMF = {
    1: """모든 실수 $x$에 대하여 $f(x+ pi )=f(x)$가 성립하는 함수만을 [보기]에서 있는 대로 고르시오.
[[bogi
ㄱ. $f(x)= sin ` 2x$
ㄴ. $f(x)= tan ` 2x$
ㄷ. $f(x)= left| cos ` x right|$
]]""",
    2: """$0<a<b<2 pi$인 두 실수 $a$, $b$에 대하여 $tan ` a= tan ` b$일 때, [보기]에서 옳은 것만을 있는 대로 고르시오.
[[bogi
ㄱ. $sin ` a times sin ` b>0$
ㄴ. $cos ` a times cos ` b<0$
ㄷ. $b-a= pi$
]]""",
    3: "$tan ` 3x= tan ` 30 °$, $tan ` 4x= tan ` 100 °$일 때, $tan ` 6x$의 값을 구하시오.",
    4: """함수 $f(x)$가 다음 조건을 만족시킬 때, $f LEFT ( {19} over {3} RIGHT )$의 값을 구하시오.
[[cond
(가) $0 le x<3$에서 $f(x)= cases {sin ` {pi} over {2} x & ~ (0 le x<1) # 1 & ~ (1 le x<2) # sin ` {pi} over {2} x+1 & ~ (2 le x<3)}$
(나) 모든 실수 $x$에 대하여 $f(x)=f(x+3)$이다.
]]""",
    5: "함수 $f(x)= sin LEFT ( {pi} over {2} -x RIGHT ) - cos ^{2} ` ( pi +x)$의 최솟값을 $m$, 최댓값을 $M$이라 할 때, $M+m$의 값을 구하시오.",
    6: "그림은 양수 $a$, $b$, $c$에 대하여 함수 $y=a sin ` (bx-c)$의 그래프이다. $a+b+c$의 최솟값을 구하시오.\n{fig image12 13776 13512}",
    7: """그림은 함수 $y= sin ` x$ ($0 le x le pi$)와 직선 $y=x$를 나타낸 것이다. $0< alpha < beta < pi$를 만족시키는 $alpha$, $beta$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오.
{fig image14 14616 10344}
[[bogi
ㄱ. ${beta} over {alpha} > {sin ` alpha} over {sin ` beta}$
ㄴ. $beta sin ` alpha > alpha sin ` beta$
ㄷ. $beta - alpha > sin ` beta - sin ` alpha$
]]""",
    8: "그림과 같이 중심이 $rm O$이고 반지름의 길이가 $80 rm m$인 모터사이클 트랙과 반지름의 길이가 $100 rm m$인 관람석이 동심원을 이루고 있다. 관람객 $rm A$가 트랙을 도는 모터사이클 선수 $rm B$를 바라보는 각의 크기를 $theta$, 즉 $angle {rm OAB} = theta$라 할 때, $sin ` theta$의 최댓값을 구하시오. (단, 관람객과 선수의 눈높이는 생각하지 않는다.)\n{fig image16 12312 11280}",
    9: "$0 le x le pi$일 때, 방정식 $a sin ` x=b cos ` x$의 서로 다른 실근의 개수를 구하시오. (단, $a$, $b$는 상수이고 $ab!=0$이다.)",
    10: "그림과 같이 두 함수 $y= tan ` x$, $y= tan ` x+2$의 그래프와 $y$축 및 직선 $x= {pi} over {3}$로 둘러싸인 부분의 넓이를 구하시오.\n{fig image18 10344 12960}",
    11: "이차방정식 $x^{2} +x+k=0$의 한 허근을 $cos ` theta +i sin ` theta$라 할 때, $k theta$의 값을 구하시오. (단, $k$는 실수이고 $0< theta < pi$, $i= sqrt {-1}$이다.)",
    12: "이차방정식 $x^{2} -mx+m=0$의 두 실근을 $sin ` theta$, $cos ` theta$라 하고 $sin ^{3} ` theta + cos ^{3} ` theta =n$이라 할 때, $m+n$의 값을 구하시오. (단, $m$은 상수이다.)",
    13: "모든 실수 $x$에 대하여 부등식 $sin ^{2} ` x+(a+2) cos ` x-(2a+1) ge 0$이 성립할 때, 실수 $a$의 값의 범위를 구하시오.",
    14: "$- {pi} over {2} <x< {pi} over {2}$인 모든 실수 $x$에 대하여 부등식 $tan ^{4} ` x+1 ge k tan ^{2} ` x$가 성립할 때, 양수 $k$의 최댓값을 구하시오.",
    15: "방정식 $sin ^{2} ` theta - cos ` theta -a+1=0$을 만족시키는 $theta$가 존재하도록 하는 실수 $a$의 값의 범위를 구하시오.",
    16: "방정식 $2 sin ^{2} ` x- sin ` x-1=k$가 서로 다른 네 실근을 갖도록 하는 상수 $k$의 값의 범위를 구하시오.\n&(단, $0 le x<2 pi$)",
    17: "방정식 $sin ` pi x= {3} over {10} x$의 서로 다른 실근의 개수를 구하시오.",
    18: "$0 le x le pi$에서 함수 $f(x)= cos ` ( sin ` x)$의 최댓값을 $M$, 최솟값을 $m$이라 할 때, $Mm$의 값을 구하시오.",
    19: "그림과 같이 원 $x^{2} +y^{2} =1$ 위를 움직이는 점 $rm P it (x,~y)$에 대하여 동경 $rm OP$가 나타내는 각의 크기를 $theta$라 하자. 함수 $f( theta )$를 $f( theta )=4x+2y^{2}$으로 정의할 때, $f( theta )$의 최댓값과 최솟값의 합을 구하시오. (단, $rm O$는 원점이다.)\n{fig image23 12000 11520}",
    20: "$0 le x le pi$, $0 le y le pi$인 두 실수 $x$, $y$에 대하여 $sin ` ( pi sin ` x)+ cos ` ( pi cos ` y)=2$일 때, $sin ` (x+y)+ cos ` (x+y)$의 최솟값을 구하시오.",
    21: "$0 le x<2 pi$에서 방정식 $tan ` x+ {3} over {tan ` x} =2 sqrt {3}$의 모든 해의 합을 $alpha$라 할 때, $cos ` alpha$의 값을 구하시오.",
    22: "$0<x< {5} over {2} pi$에서 방정식 $sin ` x= {4} over {5}$의 세 실근을 $alpha$, $beta$, $gamma$ ($alpha < beta < gamma$)라 할 때, $tan ` ( alpha + beta + gamma )$의 값을 구하시오.",
    23: "$0 le theta le pi$에서 $x$에 대한 이차방정식 $x^{2} -(4 cos ` theta )x+6 sin ` theta =0$이 서로 다른 두 음의 실근을 갖도록 하는 $theta$의 값의 범위가 $alpha < theta < beta$일 때, $tan ` ( alpha + beta )$의 값을 구하시오.",
    24: "함수 $y=2 cos ` (4x-3)$의 주기를 $a pi$, 함수 $y= tan ` {x} over {2} +2$의 주기를 $b pi$라 할 때, ${b} over {a}$의 값을 구하시오.",
    25: "자연수 $a$와 정수 $b$에 대하여 함수 $y=a sin ` ( pi x+1)+b$의 주기를 $p$라 하자. 이 함수의 최댓값이 $10$이고 최솟값을 $m$이라 할 때, $m ge p$를 만족시키는 순서쌍 $(a,~b)$의 개수를 구하시오.",
    27: "$0 le x< pi$에서 방정식 $4 cos ^{2} ` x-3=0$의 두 실근을 $alpha$, $beta$ ($alpha < beta$)라 할 때, $alpha +2 beta$의 값을 구하시오.",
    26: "$0 le x<2 pi$에서 방정식 $2 sin ` x+ sqrt {2} =0$의 두 실근을 $alpha$, $beta$ ($alpha < beta$)라 할 때, $beta - alpha$의 값을 구하시오.",
    28: "$0 le x<2 pi$에서 방정식 $2 sin ^{2} ` x-3 cos ` x=0$의 두 실근을 $alpha$, $beta$ ($alpha < beta$)라 할 때, $beta - alpha$의 값을 구하시오.",
    32: "그림과 같이 함수 $y= cos ` pi x$의 그래프와 직선 $y=k$가 만나는 점의 $x$좌표 중 양수인 것을 작은 것부터 차례대로 $a$, $4b$, $5b$, $cdots$라 하자. 함수 $y= tan ` (a+b) pi x+3$의 주기를 구하시오. (단, $a$, $b$는 상수이고, $0<k<1$이다.)\n{fig image33 14327 10165}",
    33: "$0 le x le 2 pi$일 때, 방정식 $2 cos ^{2} ` x- sin ` x-1=0$을 만족시키는 모든 $x$의 값의 합을 구하시오.",
    37: "$0 le x<2 pi$에서 방정식 $2 cos ` x+ sqrt {3} =0$의 두 실근을 $alpha$, $beta$ ($alpha < beta$)라 할 때, $beta - alpha$의 값을 구하시오.",
    38: "그림은 세 양수 $a$, $b$, $c$에 대하여 함수 $y=a sin ` (bx-c)$의 그래프이다. ${abc} over {pi}$의 최솟값을 구하시오.\n{fig image37 19470 11082}",
    39: "그림과 같이 함수 $y= sin ` {k} over {2} x$ ($x>0$)의 그래프와 직선 $y=a$ ($0<a<1$)의 교점의 $x$좌표 중 가장 작은 수를 $alpha$, 두 번째로 작은 수를 $beta$라 하고, 직선 $y= it-a$와의 교점의 $x$좌표 중 가장 작은 수를 $gamma$, 두 번째로 작은 수를 $delta$라 하자. $cos ` ( alpha + beta + gamma + delta )= {1} over {2}$을 만족시키는 양수 $k$의 최댓값을 구하시오.\n{fig image38 17539 11135}",
    40: """어느 지역의 $t$월의 월평균 기온 $T(t)$ ℃가
=$T(t)=6+12 cos ` {pi} over {6} (t-1)$
일 때, 이 지역의 월평균 기온이 영하인 달은 $m$월부터 $M$월까지이다. $m+M$의 값을 구하시오. (단, $m$, $M$은 $12$ 이하의 자연수이다.)""",
}
ASK = {n: _same for n in STEMF}
SOLF = {
    1: """모든 실수 $x$에 대하여 $f(x+ pi )=f(x)$가 성립하려면 함수 $f(x)$의 주기가 ${pi} over {n}$ ($n$은 자연수) 꼴이어야 한다.
ㄱ. $f(x)= sin ` 2x$의 주기는 ${2 pi} over {2} = pi$이므로 $f(x+ pi )=f(x)$가 성립한다.
ㄴ. $f(x)= tan ` 2x$의 주기는 ${pi} over {2}$이므로 $f(x+ pi )=f LEFT ( x+ {pi} over {2} RIGHT ) =f(x)$가 성립한다.
ㄷ. $f(x)= left| cos ` x right|$의 주기는 $y= cos ` x$의 주기의 ${1} over {2}$인 $pi$이므로 $f(x+ pi )=f(x)$가 성립한다.
따라서 조건을 만족시키는 함수는 ㄱ, ㄴ, ㄷ이다.""",
    2: """함수 $y= tan ` x$의 주기는 $pi$이고 $0<a<b<2 pi$이므로 $tan ` a= tan ` b$이면 $b=a+ pi$이다. (단, $0<a< pi$, $a!= {pi} over {2}$)
ㄱ. $0<a< pi$, $pi <b<2 pi$이므로 $sin ` a>0$, $sin ` b<0$
∴ $sin ` a times sin ` b<0$ (거짓)
ㄴ. (i) $0<a< {pi} over {2}$이면 $pi <b< {3} over {2} pi$이므로 $cos ` a>0$, $cos ` b<0$
(ii) ${pi} over {2} <a< pi$이면 ${3} over {2} pi <b<2 pi$이므로 $cos ` a<0$, $cos ` b>0$
(i), (ii)에서 $cos ` a times cos ` b<0$ (참)
ㄷ. $b=a+ pi$이므로 $b-a= pi$ (참)
따라서 옳은 것은 ㄴ, ㄷ이다.""",
    3: """함수 $y= tan ` x$의 주기는 $pi$, 즉 $180 °$이므로
$tan ` 3x= tan ` 30 °$에서 $3x=180 ° times m+30 °$ ($m$은 정수) …… ㉠
$tan ` 4x= tan ` 100 °$에서 $4x=180 ° times n+100 °$ ($n$은 정수) …… ㉡
㉡$-$㉠을 하면 $x=180 ° times (n-m)+70 °$이므로
$6x=180 ° times 6(n-m)+420 °$
∴ $tan ` 6x= tan ` 420 ° = tan ` (360 ° +60 ° )= tan ` 60 ° = sqrt {3}$""",
    4: """조건 (나)에서 $f(x+3)=f(x)$이므로 함수 $f(x)$는 주기가 $3$인 주기함수이다.
$f LEFT ( {19} over {3} RIGHT ) =f LEFT ( 3 times 2+ {1} over {3} RIGHT ) =f LEFT ( {1} over {3} RIGHT )$
이때 $0 le {1} over {3} <1$이므로 조건 (가)에 의하여
$f LEFT ( {1} over {3} RIGHT ) = sin LEFT ( {pi} over {2} times {1} over {3} RIGHT ) = sin ` {pi} over {6} = {1} over {2}$""",
    6: """함수 $y=a sin ` (bx-c)$의 최댓값이 $2$, 최솟값이 $-2$이고 $a>0$이므로 $a=2$
또, 주기가 $2$이고 $b>0$이므로 ${2 pi} over {b} =2$ ∴ $b= pi$
따라서 $y=2 sin ` ( pi x-c)=2 sin ` pi LEFT ( x- {c} over {pi} RIGHT )$이고, 주어진 그래프는 함수 $y=2 sin ` pi x$의 그래프를 $x$축의 방향으로 $2n-1$ ($n$은 정수)만큼 평행이동한 것이므로
${c} over {pi} =2n-1$ ∴ $c=(2n-1) pi$
이때 $c>0$이므로 $c$의 최솟값은 $n=1$일 때 $pi$이다.
따라서 $a+b+c$의 최솟값은 $2+ pi + pi =2+2 pi$""",
    7: """그림과 같이 네 점 $rm A$, $rm B$, $rm P$, $rm Q$를 정하자.
{fig image13 17952 10056}
ㄱ. [반례] $alpha = {pi} over {2}$, $beta = {5} over {6} pi$이면 $alpha sin ` alpha = {pi} over {2}$, $beta sin ` beta = {5} over {6} pi times {1} over {2} = {5} over {12} pi$
따라서 $alpha sin ` alpha > beta sin ` beta$이므로 ${beta} over {alpha} < {sin ` alpha} over {sin ` beta}$ (거짓)
ㄴ. 함수 $y= sin ` x$ ($0<x< pi$)의 그래프는 위로 볼록하므로
(직선 $rm OP$의 기울기)$>$(직선 $rm OQ$의 기울기)
따라서 ${sin ` alpha} over {alpha} > {sin ` beta} over {beta}$이므로 $beta sin ` alpha > alpha sin ` beta$ (참)
ㄷ. 두 함수 $y= sin ` x$, $y=x$의 그래프에서
(직선 $rm PQ$의 기울기)$<$(직선 $y=x$의 기울기)
따라서 ${sin ` beta - sin ` alpha} over {beta - alpha} <1$이므로 $beta - alpha > sin ` beta - sin ` alpha$ (참)
따라서 옳은 것은 ㄴ, ㄷ이다.""",
    8: """{fig image15 12432 11376}
그림과 같이 점 $rm A$를 고정시키고 점 $rm B$를 한 바퀴 회전시키면 직선 $rm AB$가 트랙인 원에 접할 때 $theta$의 값이 최대가 되고, $theta$는 예각이므로 이때 $sin ` theta$의 값도 최대가 된다.
따라서 $angle {rm ABO} =90 °$일 때 $sin ` theta$의 최댓값은 ${80} over {100} = {4} over {5}$""",
    9: """$x= {pi} over {2}$이면 $a sin ` x=a$, $b cos ` x=0$이고 $a!=0$이므로 $x= {pi} over {2}$는 방정식의 근이 아니다.
$x!= {pi} over {2}$이면 $cos ` x!=0$이므로 주어진 방정식의 양변을 $a cos ` x$로 나누면
$tan ` x= {b} over {a}$
$0 le x le pi$에서 함수 $y= tan ` x$의 그래프와 직선 $y= {b} over {a}$는
(i) ${b} over {a} >0$이면 $0<x< {pi} over {2}$에서 한 번 만난다.
(ii) ${b} over {a} <0$이면 ${pi} over {2} <x< pi$에서 한 번 만난다.
(i), (ii)에서 $a$, $b$의 값에 관계없이 서로 다른 실근의 개수는 $1$이다.""",
    10: """함수 $y= tan ` x+2$의 그래프는 함수 $y= tan ` x$의 그래프를 $y$축의 방향으로 $2$만큼 평행이동한 것이다.
따라서 구하는 넓이는 네 점 $(0,~0)$, $LEFT ( {pi} over {3},~0 RIGHT )$, $LEFT ( {pi} over {3},~2 RIGHT )$, $(0,~2)$를 꼭짓점으로 하는 직사각형의 넓이와 같으므로
${pi} over {3} times 2= {2} over {3} pi$""",
    11: """이차방정식 $x^{2} +x+k=0$의 계수가 실수이고 한 근이 $cos ` theta +i sin ` theta$이므로 다른 한 근은 $cos ` theta -i sin ` theta$이다.
근과 계수의 관계에 의하여
$( cos ` theta +i sin ` theta )+( cos ` theta -i sin ` theta )= it-1$ …… ㉠
$( cos ` theta +i sin ` theta )( cos ` theta -i sin ` theta )=k$ …… ㉡
㉠에서 $2 cos ` theta = it-1$, $cos ` theta = it- {1} over {2}$
∴ $theta = {2} over {3} pi$ (∵ $0< theta < pi$)
㉡에서 $k= cos ^{2} ` theta + sin ^{2} ` theta =1$
∴ $k theta = {2} over {3} pi$""",
    12: """이차방정식 $x^{2} -mx+m=0$의 두 실근이 $sin ` theta$, $cos ` theta$이므로 근과 계수의 관계에 의하여
$sin ` theta + cos ` theta =m$, $sin ` theta cos ` theta =m$
이때 $sin ^{2} ` theta + cos ^{2} ` theta =( sin ` theta + cos ` theta )^{2} -2 sin ` theta cos ` theta$에서
$1=m^{2} -2m$, $m^{2} -2m-1=0$ ∴ $m=1 +- sqrt {2}$
그런데 $-1 le sin ` theta le 1$, $-1 le cos ` theta le 1$에서 $-1 le sin ` theta cos ` theta le 1$, 즉 $-1 le m le 1$이므로
$m=1- sqrt {2}$
∴ $n= sin ^{3} ` theta + cos ^{3} ` theta$
$=( sin ` theta + cos ` theta )( sin ^{2} ` theta - sin ` theta cos ` theta + cos ^{2} ` theta )$
$=m(1-m)=m-m^{2} =m-(2m+1)$ (∵ $m^{2} =2m+1$)
$= it-m-1= it-(1- sqrt {2} )-1= sqrt {2} -2$
∴ $m+n=(1- sqrt {2} )+( sqrt {2} -2)= it-1$""",
    13: """$sin ^{2} ` x+(a+2) cos ` x-(2a+1) ge 0$에서 $sin ^{2} ` x=1- cos ^{2} ` x$이므로
$cos ^{2} ` x-(a+2) cos ` x+2a le 0$
이때 $cos ` x=t$ ($-1 le t le 1$)로 놓으면
$t^{2} -(a+2)t+2a le 0$
$f(t)=t^{2} -(a+2)t+2a$라 하자.
{fig image19 10872 10224}
$-1 le t le 1$에서 $f(t) le 0$이려면 그림과 같아야 하므로
$f(1)=1-a-2+2a=a-1 le 0$ ∴ $a le 1$ …… ㉠
$f(-1)=1+a+2+2a=3a+3 le 0$ ∴ $a le it-1$ …… ㉡
㉠, ㉡에서 구하는 실수 $a$의 값의 범위는 $a le it-1$""",
    14: """$tan ^{2} ` x=t$로 놓으면 $- {pi} over {2} <x< {pi} over {2}$에서 $t ge 0$이고 주어진 부등식은 $t^{2} +1 ge kt$
(i) $t=0$일 때, $1 ge 0$이므로 부등식이 항상 성립한다.
(ii) $t>0$일 때, $t^{2} +1 ge kt$에서 $t+ {1} over {t} ge k$
$t>0$이므로 산술평균과 기하평균의 관계에 의하여
$t+ {1} over {t} ge 2 sqrt {t times {1} over {t}} =2$ (단, 등호는 $t=1$일 때 성립)
따라서 부등식이 항상 성립하려면 $k le 2$
(i), (ii)에 의하여 $k le 2$이므로 양수 $k$의 최댓값은 $2$이다.""",
    15: """$sin ^{2} ` theta - cos ` theta -a+1=0$에서 $sin ^{2} ` theta - cos ` theta =a-1$
이 방정식을 만족시키는 $theta$가 존재하려면 함수 $y= sin ^{2} ` theta - cos ` theta$의 그래프와 직선 $y=a-1$이 만나야 한다.
$cos ` theta =t$로 놓으면 $-1 le t le 1$이고
$y= sin ^{2} ` theta - cos ` theta =(1-t^{2} )-t= it- LEFT ( t+ {1} over {2} RIGHT )^{2} + {5} over {4}$
$t= it- {1} over {2}$일 때 최댓값 ${5} over {4}$, $t=1$일 때 최솟값 $-1$을 가지므로
$-1 le a-1 le {5} over {4}$ ∴ $0 le a le {9} over {4}$""",
    16: """$2 sin ^{2} ` x- sin ` x-1=k$에서 $sin ` x=t$로 놓으면 $-1 le t le 1$이고
$2t^{2} -t-1=k$ …… ㉠
함수 $y=2t^{2} -t-1=2 LEFT ( t- {1} over {4} RIGHT )^{2} - {9} over {8}$의 그래프와 직선 $y=k$는 다음과 같다.
{fig image20 16872 14616}
$-1< alpha <1$일 때, 방정식 $sin ` x= alpha$는 $0 le x<2 pi$에서 그림과 같이 서로 다른 두 실근을 갖는다.
{fig image21 15744 10776}
또, $alpha = +- 1$일 때 방정식 $sin ` x= alpha$는 한 실근만을 갖는다.
따라서 주어진 방정식이 서로 다른 네 실근을 가지려면 방정식 ㉠이 $-1<t<1$에서 서로 다른 두 실근을 가져야 한다.
이때 $t=1$에서 $y=0$, $t= it-1$에서 $y=2$이므로 구하는 상수 $k$의 값의 범위는
$- {9} over {8} <k<0$""",
    17: """함수 $y= sin ` pi x$의 주기는 ${2 pi} over {pi} =2$이므로 함수 $y= sin ` pi x$의 그래프와 직선 $y= {3} over {10} x$는 그림과 같다.
{fig tf9_s17 27500 9000}
두 그래프의 교점의 개수가 $7$이므로 방정식 $sin ` pi x= {3} over {10} x$의 서로 다른 실근의 개수는 $7$이다.""",
    18: """$sin ` x=t$로 놓으면 $0 le x le pi$에서 $0 le t le 1$이고 $f(x)= cos ` t$
$0 le t le 1$에서 $cos ` t$의 값은 $t$의 값이 커지면 작아지므로 $t=0$일 때 최댓값 $cos ` 0=1$, $t=1$일 때 최솟값 $cos ` 1$을 갖는다.
따라서 $M=1$, $m= cos ` 1$이므로 $Mm= cos ` 1$""",
    19: """점 $rm P it (x,~y)$가 원 $x^{2} +y^{2} =1$ 위의 점이므로 $x= cos ` theta$, $y= sin ` theta$
$f( theta )=4x+2y^{2} =4 cos ` theta +2 sin ^{2} ` theta$
$=4 cos ` theta +2(1- cos ^{2} ` theta )= it-2 cos ^{2} ` theta +4 cos ` theta +2$
$cos ` theta =t$로 놓으면 $-1 le t le 1$이고
$f( theta )= it-2t^{2} +4t+2= it-2(t-1)^{2} +4$
$t=1$일 때 최댓값 $4$, $t= it-1$일 때 최솟값 $-4$를 가지므로 최댓값과 최솟값의 합은 $0$이다.""",
    20: """$-1 le sin ` ( pi sin ` x) le 1$, $-1 le cos ` ( pi cos ` y) le 1$이므로 $sin ` ( pi sin ` x)+ cos ` ( pi cos ` y)=2$이려면
$sin ` ( pi sin ` x)=1$, $cos ` ( pi cos ` y)=1$
$0 le x le pi$에서 $0 le pi sin ` x le pi$이므로 $pi sin ` x= {pi} over {2}$, $sin ` x= {1} over {2}$
∴ $x= {pi} over {6}$ 또는 $x= {5} over {6} pi$
$0 le y le pi$에서 $- pi le pi cos ` y le pi$이므로 $pi cos ` y=0$, $cos ` y=0$ ∴ $y= {pi} over {2}$
(i) $x+y= {pi} over {6} + {pi} over {2}$일 때
$sin ` (x+y)+ cos ` (x+y)= sin LEFT ( {pi} over {2} + {pi} over {6} RIGHT ) + cos LEFT ( {pi} over {2} + {pi} over {6} RIGHT )$
$= cos ` {pi} over {6} - sin ` {pi} over {6} = {sqrt {3}} over {2} - {1} over {2} = {sqrt {3} -1} over {2}$
(ii) $x+y= {5} over {6} pi + {pi} over {2} = {4} over {3} pi$일 때
$sin ` (x+y)+ cos ` (x+y)= sin LEFT ( pi + {pi} over {3} RIGHT ) + cos LEFT ( pi + {pi} over {3} RIGHT )$
$= it-sin ` {pi} over {3} - cos ` {pi} over {3} = it- {sqrt {3}} over {2} - {1} over {2} = it- {sqrt {3} +1} over {2}$
(i), (ii)에 의하여 구하는 최솟값은 $- {sqrt {3} +1} over {2}$""",
    23: """이차방정식 $x^{2} -(4 cos ` theta )x+6 sin ` theta =0$의 판별식을 $D$라 하면
(i) ${D} over {4} =4 cos ^{2} ` theta -6 sin ` theta >0$에서 $4(1- sin ^{2} ` theta )-6 sin ` theta >0$
$2 sin ^{2} ` theta +3 sin ` theta -2<0$, $(2 sin ` theta -1)( sin ` theta +2)<0$
이때 $sin ` theta +2>0$이므로 $sin ` theta < {1} over {2}$
(ii) (두 근의 합)$=4 cos ` theta <0$에서 $cos ` theta <0$
(iii) (두 근의 곱)$=6 sin ` theta >0$에서 $sin ` theta >0$
(i), (ii), (iii)에서 $0< sin ` theta < {1} over {2}$, $cos ` theta <0$
{fig image26 25895 12911}
그림 $1$에서 $0< sin ` theta < {1} over {2}$의 해는
$0< theta < {pi} over {6}$ 또는 ${5} over {6} pi < theta < pi$ …… ㉠
그림 $2$에서 $cos ` theta <0$의 해는
${pi} over {2} < theta le pi$ …… ㉡
㉠, ㉡의 공통부분은 ${5} over {6} pi < theta < pi$이므로 $alpha = {5} over {6} pi$, $beta = pi$
∴ $tan ` ( alpha + beta )= tan LEFT ( pi + {5} over {6} pi RIGHT ) = tan LEFT ( 2 pi - {pi} over {6} RIGHT ) = it-tan ` {pi} over {6} = it- {sqrt {3}} over {3}$""",
    34: """$9^{cos ^{2} ` x} times LEFT ( {1} over {3} RIGHT )^{sin ` x} -3<0$에서 $3^{2 cos ^{2} ` x- sin ` x} <3^{1}$
밑이 $1$보다 크므로 $2 cos ^{2} ` x- sin ` x<1$
$2(1- sin ^{2} ` x)- sin ` x-1<0$, $2 sin ^{2} ` x+ sin ` x-1>0$
$(2 sin ` x-1)( sin ` x+1)>0$
$0 le x<2 pi$에서 $sin ` x+1 ge 0$이므로
$2 sin ` x-1>0$, 즉 $sin ` x> {1} over {2}$ ∴ ${pi} over {6} <x< {5} over {6} pi$
따라서 $a= {pi} over {6}$, $b= {5} over {6} pi$이므로 $a+b= pi$""",
    35: """모든 실수 $x$에 대하여 $x^{2} -2x cos ` theta +2 cos ` theta >0$이 성립하므로 이차방정식 $x^{2} -2x cos ` theta +2 cos ` theta =0$은 실근을 갖지 않는다.
이 이차방정식의 판별식을 $D$라 하면
${D} over {4} = cos ^{2} ` theta -2 cos ` theta <0$, $cos ` theta ( cos ` theta -2)<0$
$cos ` theta -2<0$이므로 $cos ` theta >0$
따라서 $0 le theta <2 pi$이므로
$0 le theta < {pi} over {2}$ 또는 ${3} over {2} pi < theta <2 pi$""",
    40: """$t$월의 월평균 기온이 영하이려면
$6+12 cos ` {pi} over {6} (t-1)<0$에서 $cos ` {pi} over {6} (t-1)< it- {1} over {2}$
이 부등식의 해는 함수 $y= cos ` {pi} over {6} (t-1)$의 그래프가 직선 $y= it- {1} over {2}$보다 아래쪽에 있는 $t$의 값의 범위와 같다.
함수 $y= cos ` {pi} over {6} (t-1)$의 그래프는 함수 $y= cos ` {pi} over {6} t$의 그래프를 $t$축의 방향으로 $1$만큼 평행이동한 것이고, 주기는 ${2 pi} over {{pi} over {6}} =12$이므로 그림과 같다.
{fig image39 15246 8557}
즉, $1 le t le 12$에서 부등식의 해는 $5<t<9$이므로 월평균 기온이 영하인 달은 $6$월부터 $8$월까지이다.
따라서 $m=6$, $M=8$이므로 $m+M=14$""",
}
T = {
    36: [("그래프는 다음과 같으므로 주기는 $pi$이다.\n$b=1$\n{fig image34 12713 6449}", "그래프는 다음과 같으므로 주기는 $pi$이다. 즉, $b=1$\n{fig image34 12713 6449}")],
}
CONCEPT = [("삼각함수의 그래프", """
*주기함수
함수 $f(x)$의 정의역에 속하는 모든 $x$에 대하여 $f(x+p)=f(x)$를 만족시키는 $0$이 아닌 상수 $p$가 존재할 때, 함수 $f(x)$를 주기함수라 하고, 상수 $p$ 중에서 최소인 양수를 그 함수의 주기라 한다.

*함수 $y= sin ` x$, $y= cos ` x$의 그래프와 성질
{figs tf9_c_sin:19000}
{figs tf9_c_cos:19000}
⑴ 정의역은 실수 전체의 집합이고, 치역은 $LEFT { y left| -1 le y le 1 RIGHT }$이다.
⑵ 주기가 $2 pi$인 주기함수이다.
⑶ $y= sin ` x$의 그래프는 원점에 대하여 대칭이고, $y= cos ` x$의 그래프는 $y$축에 대하여 대칭이다.

*함수 $y= tan ` x$의 그래프와 성질
{figs tf9_c_tan:18000}
⑴ 정의역은 $x= {pi} over {2} +n pi$ ($n$은 정수)를 제외한 실수 전체의 집합이고, 치역은 실수 전체의 집합이다.
⑵ 주기가 $pi$인 주기함수이고, 그래프는 원점에 대하여 대칭이다.
"""), ("삼각함수의 주기와 최대·최소", """
*함수 $y=a sin ` (bx+c)+d$, $y=a cos ` (bx+c)+d$
⑴ 두 함수 $y=a sin ` bx$, $y=a cos ` bx$의 그래프를 각각 $x$축의 방향으로 $- {c} over {b}$만큼, $y$축의 방향으로 $d$만큼 평행이동한 것이다.
⑵ 최댓값: $left| a right| +d$, 최솟값: $- left| a right| +d$, 주기: ${2 pi} over {left| b right|}$

*함수 $y=a tan ` (bx+c)+d$
⑴ 함수 $y=a tan ` bx$의 그래프를 $x$축의 방향으로 $- {c} over {b}$만큼, $y$축의 방향으로 $d$만큼 평행이동한 것이다.
⑵ 최댓값과 최솟값은 없고, 주기는 ${pi} over {left| b right|}$이다.

*절댓값 기호를 포함한 삼각함수
⑴ $y= left| a sin ` bx right|$, $y= left| a cos ` bx right|$: 최댓값 $left| a right|$, 최솟값 $0$, 주기 ${pi} over {left| b right|}$
⑵ $y= left| tan ` bx right|$: 최댓값은 없고, 최솟값 $0$, 주기 ${pi} over {left| b right|}$
"""), ("삼각함수의 최대·최소 구하기", """
*주기함수와 대칭인 그래프
⑴ 함수 $f(x)$의 주기가 $p$이면 함수 $f(ax)$의 주기는 ${p} over {left| a right|}$이다.
⑵ 함수 $y=f(x)$의 그래프가 점 $(a,~b)$에 대하여 대칭이면⏎   $f(a+x)+f(a-x)=2b$, 즉 $f(x)+f(2a-x)=2b$
⑶ 함수 $y=f(x)$의 그래프가 직선 $x=k$에 대하여 대칭이면⏎   $f(k+x)=f(k-x)$, 즉 $f(x)=f(2k-x)$
⑷ 두 함수 $y= cos ` x$, $y= cos ` left| x right|$의 그래프는 일치한다.

*삼각함수를 포함한 식의 최대·최소
⑴ 절댓값 기호가 있는 일차식 꼴: $sin ` x$ 또는 $cos ` x$를 $t$로 놓고, 주어진 범위에서 최댓값과 최솟값을 구한다.
⑵ 이차식 꼴: 한 종류의 삼각함수로 통일한 후 그 삼각함수를 $t$로 놓고, $t$의 값의 범위에서 이차함수의 그래프를 이용한다.
⑶ 분수식 꼴: 삼각함수를 $t$로 놓고, $t$의 값의 범위에서 유리함수의 그래프를 이용한다.
"""), ("삼각방정식과 삼각부등식", """
*삼각방정식
삼각함수의 각의 크기를 미지수로 하는 방정식을 삼각방정식이라 하고, 단위원 또는 그래프를 이용하여 푼다. $0 le x<2 pi$일 때
⑴ $sin ` x= {1} over {2}$의 해: $alpha = {pi} over {6}$, $beta = {5} over {6} pi$
{figs tf9_u_s tf9_g_s}
⑵ $cos ` x= {1} over {2}$의 해: $alpha = {pi} over {3}$, $beta = {5} over {3} pi$
{figs tf9_u_c tf9_g_c}
⑶ $tan ` x=1$의 해: $alpha = {pi} over {4}$, $beta = {5} over {4} pi$
{figs tf9_u_t tf9_g_t}

*삼각부등식
삼각함수의 각의 크기를 미지수로 하는 부등식을 삼각부등식이라 하고, 단위원 또는 그래프를 이용하여 알맞은 범위를 구한다.
""")]
TITLE = "9. 삼각함수의 그래프"
NEW = {41: r"""$0 le theta le pi$일 때, 방정식 $log _{sqrt {2}} ` left| sin ` theta right|+1= log _{2} ` ( cos ` theta +1)$을 만족시키는 $theta$의 값을 구하시오.
▶ ${pi} over {3}$
진수의 조건에서 $sin ` theta !=0$, $cos ` theta > it-1$ …… ㉠
$log _{sqrt {2}} ` left| sin ` theta right| +1= log _{2^{{1} over {2}}} ` left| sin ` theta right| + log _{2} ` 2$
$=2 log _{2} ` left| sin ` theta right| + log _{2} ` 2= log _{2} ` 2 sin ^{2} ` theta$
따라서 주어진 방정식은 $log _{2} ` 2 sin ^{2} ` theta = log _{2} ` ( cos ` theta +1)$
$2 sin ^{2} ` theta = cos ` theta +1$, $2(1- cos ^{2} ` theta )= cos ` theta +1$
$2 cos ^{2} ` theta + cos ` theta -1=0$, $(2 cos ` theta -1)( cos ` theta +1)=0$
∴ $cos ` theta = {1} over {2}$ (∵ ㉠)
∴ $theta = {pi} over {3}$ (∵ $0 le theta le pi$)
"""}                                  # 7단원 원본 39번에서 옮겨 옴(사용자 요청)
ORDER = [1, 24, 36, 4, 3, 25, 5, 18, 19, 6, 38, 32, 2, 10, 7, 26, 37, 27, 28, 33, 21, 41, 22, 9, 17, 15, 16, 29, 30, 31, 34, 11, 12, 23, 35, 8, 40, 13, 14, 20, 39]
TYPES = [("삼각함수의 주기", 1, 5),
         ("삼각함수의 최댓값과 최솟값", 6, 9),
         ("삼각함수의 그래프와 미정계수", 10, 12),
         ("삼각함수의 그래프의 활용", 13, 15),
         ("삼각방정식", 16, 22),
         ("삼각방정식의 실근과 그래프", 23, 25),
         ("삼각방정식이 실근을 가질 조건", 26, 27),
         ("삼각부등식", 28, 31),
         ("이차방정식·이차부등식과 삼각함수", 32, 35),
         ("삼각함수의 실생활에의 활용", 36, 37)]
STEP3 = (38, 41)
FIG = {"image12": "tf9_q06", "image14": "tf9_q07", "image16": "tf9_q08", "image18": "tf9_q10", "image23": "tf9_q19", "image33": "tf9_q32", "image37": "tf9_q38", "image38": "tf9_q39"}
