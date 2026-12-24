# -*- coding: utf-8 -*-
"""TF 대수 실전 10단원 '삼각형과 삼각함수' 고침표 (2026-12-24). 번호는 모두 원본 번호, ORDER에서 새 차례로 바꾼다."""
V = 4
BOGIPIC = "image48"
ANS = {1: "$1: sqrt {3} :2$", 2: "${9 sqrt {3}} over {4}$", 3: "$a=b$인 이등변삼각형", 4: "$sqrt {19}$", 5: "${7} over {2}$", 6: "${4} over {3}$", 7: "$sqrt {2+2 cos ` theta}$", 8: "${2 sqrt {21}} over {3}$", 9: "$100 sqrt {3} `rm m$",
       10: "$sqrt {5} :2 sqrt {2} :3$", 11: "$3$", 12: "$9 sqrt {7}$", 13: "$45$", 14: "$4 sqrt {3} `rm km$", 15: "${sqrt {177}} over {3}$", 16: "$6$", 17: "${sqrt {231}} over {5}$", 18: "${9} over {8}$", 19: "$25 sqrt {3}$", 20: "$50$", 21: "${25} over {3}$", 22: "$10$",
       23: "$36+25 sqrt {3}$", 24: "$21$", 25: "$sqrt {6}$", 35: "${3 sqrt {3}} over {7}$", 39: "${9} over {2}$"}
_same = lambda t: t
KEEP = ()
STEMF = {
    1: "삼각형 $rm ABC$에서 $A:B:C=1:2:3$일 때, $a:b:c$를 구하시오.",
    2: "반지름의 길이가 $sqrt {3}$인 원에 내접하는 삼각형 $rm ABC$가 있다. $overline {rm AB} =3$일 때, 삼각형 $rm ABC$의 넓이의 최댓값을 구하시오.",
    3: "삼각형 $rm ABC$에서 $sin ` C=2 cos ` A sin ` B$가 성립할 때, 삼각형 $rm ABC$는 어떤 삼각형인지 구하시오.",
    4: "삼각형 $rm ABC$에서 $a=2$, $b=3$, $C=120 °$일 때, $c$의 값을 구하시오.",
    5: "그림과 같이 $overline {rm AB} = overline {rm AC}$인 이등변삼각형 $rm ABC$에서 $angle {rm A} =60 °$, $overline {rm BC} =2$이다. 변 $rm AC$ 위를 움직이는 점을 $rm D$라 할 때, $overline {rm BD} ^{2} + overline {rm CD} ^{2}$의 최솟값을 구하시오.\n{fig image15 11016 10296}",
    6: "그림과 같이 한 변의 길이가 $12$인 정사각형 $rm ABCD$의 두 변 $rm BC$, $rm CD$를 각각 삼등분하는 점 중에서 두 점 $rm B$, $rm D$에 가까운 점을 각각 $rm E$, $rm F$라 하자. $angle {rm EAF} = theta$일 때, $tan ` theta$의 값을 구하시오.\n{fig image16 10704 10872}",
    7: "그림과 같이 중심이 $rm O$이고 선분 $rm AB$를 지름으로 하는 반지름의 길이가 $1$인 원 위에 점 $rm P$가 있다. 호 $rm PB$의 길이가 $theta$일 때, 현 $rm AP$의 길이를 $theta$로 나타내시오. (단, $0< theta < pi$)\n{fig image17 10464 9144}",
    8: "그림과 같은 원 모양의 연못의 가장자리에 세 지점 $rm A$, $rm B$, $rm C$가 있다. $overline {rm AB} =6$, $overline {rm AC} =4$, $angle {rm BAC} =60 °$일 때, 이 연못의 반지름의 길이를 구하시오.\n{fig image18 8832 9312}",
    9: "그림과 같이 산 아래를 관통하는 터널 $rm AB$가 있다. 이 터널의 길이를 구하기 위하여 도로 위의 두 지점 $rm C$, $rm D$를 $overline {rm CD} =100 rm m$가 되도록 잡았더니 $angle {rm ACD} =90 °$, $angle {rm ADC} =60 °$, $angle {rm BCD} =30 °$, $angle {rm BDC} =120 °$이었다. 이 터널의 길이를 구하시오.\n{fig image19 11978 10778}",
    10: "삼각형 $rm ABC$에서 $tan ` A: tan ` B: tan ` C=1:2:3$일 때, $sin ` A: sin ` B: sin ` C$를 구하시오.",
    11: "사각형 $rm ABCD$에서 $overline {rm AC} =2 sqrt {3}$이고 $angle {rm CAD} =80 °$, $angle {rm ACD} =10 °$, $angle {rm CAB} =40 °$, $angle {rm ACB} =50 °$일 때, 대각선 $rm BD$의 길이를 구하시오.",
    12: "그림과 같이 평행한 두 도로 사이에 사각형 모양의 땅이 있다. 네 지점 $rm A$, $rm B$, $rm C$, $rm D$ 사이의 거리를 측정하였더니 $overline {rm AB} =4$, $overline {rm BC} =8$, $overline {rm CD} =6$, $overline {rm DA} =4$이었다. 이 땅의 넓이를 구하시오.\n{fig image22 15624 8400}",
    13: "$overline {rm AB} =2$, $overline {rm BC} =5$이고 넓이가 $3$인 예각삼각형 $rm ABC$가 있다. 그림과 같이 두 변 $rm AB$, $rm BC$를 각각 한 변으로 하는 정사각형을 그리고 두 점 $rm D$와 $rm E$를 이을 때, 선분 $rm DE$를 한 변으로 하는 정사각형의 넓이를 구하시오.\n{fig image23 16992 11592}",
    14: "그림과 같이 $60 °$의 각을 이루는 두 반직선 $rm OX$, $rm OY$ 모양의 해안선이 있다. 점 $rm O$로부터 $4 rm km$ 떨어진 섬의 한 지점에서 출발하여 두 해안선 $rm OX$, $rm OY$를 차례로 거쳐 처음 지점으로 돌아오는 삼각형 모양의 여객선 항로를 만들려고 할 때, 최단 항로의 길이를 구하시오.\n{fig image25 14784 12120}",
    15: "사다리꼴 $rm ABCD$에서 두 선분 $rm AD$와 $rm BC$는 서로 평행하고 $overline {rm AB} =3$, $overline {rm BC} =8$, $overline {rm CD} =5$, $overline {rm DA} =2$일 때, 대각선 $rm BD$의 길이를 구하시오.",
    16: "그림과 같이 세 변의 길이가 $3$, $4$, $5$인 직각삼각형 $rm ABC$의 세 변 $rm AB$, $rm BC$, $rm CA$를 각각 한 변으로 하는 정사각형을 그렸을 때, 색칠한 부분의 넓이를 구하시오.\n{fig image28 12912 13992}",
    17: "그림과 같이 삼각형 $rm ABC$에서 $a=10$, $b=8$, $c=4$이고 점 $rm A$에서 변 $rm BC$에 내린 수선의 발을 $rm H$라 할 때, 선분 $rm AH$의 길이를 구하시오.\n{fig image29 15624 7920}",
    18: "그림과 같이 직각삼각형 $rm ABC$에서 빗변 $rm BC$를 $3:2$로 내분하는 점을 $rm D$라 하자. $overline {rm AB} =8$, $overline {rm AC} =6$, $angle {rm BAD} = theta$일 때, $tan ` theta$의 값을 구하시오.\n{fig image30 12360 8592}",
    19: "삼각형 $rm ABC$에서 $A=120 °$, $C=30 °$이고 외접원의 반지름의 길이가 $10$일 때, 삼각형 $rm ABC$의 넓이를 구하시오.",
    20: "사각형 $rm ABCD$의 두 대각선의 길이의 합이 $20$일 때, 사각형 $rm ABCD$의 넓이의 최댓값을 구하시오.",
    21: "그림과 같이 $angle {rm A} =30 °$, $overline {rm AB} =2$, $overline {rm AC} =3$인 삼각형 $rm ABC$에서 변 $rm BC$ 위를 움직이는 점 $rm P$가 있다. 점 $rm P$에서 두 직선 $rm AB$, $rm AC$에 내린 수선의 발을 각각 $rm M$, $rm N$이라 할 때, ${overline {rm AB}} over {overline {rm PM}} + {overline {rm AC}} over {overline {rm PN}}$의 최솟값을 구하시오.\n{fig image31 12600 8400}",
    22: "$overline {rm AB} = overline {rm AC} =10$인 이등변삼각형 $rm ABC$가 있다. 변 $rm BC$ 위의 점 $rm P$에서 두 변 $rm AB$, $rm AC$에 내린 수선의 발을 각각 $rm D$, $rm E$라 하고 $overline {rm PD} =a$, $overline {rm PE} =b$라 하자. 삼각형 $rm ABC$의 넓이가 삼각형 $rm PDE$의 넓이의 $4$배일 때, $a+b$의 최솟값을 구하시오.",
    23: "그림과 같이 정삼각형 $rm ABC$의 내부의 한 점 $rm P$에서 세 꼭짓점 $rm A$, $rm B$, $rm C$에 이르는 거리가 각각 $6$, $8$, $10$일 때, 삼각형 $rm ABC$의 넓이를 구하시오.\n{fig image34 12432 10584}",
    24: "그림과 같이 삼각형 $rm ABC$의 변 $rm BC$의 점 $rm C$ 방향으로의 연장선 위에 $overline {rm BC} = overline {rm CA_{1}}$이 되도록 점 $rm A_{1}$을 잡고, 같은 방법으로 두 점 $rm B_{1}$, $rm C_{1}$을 잡아 삼각형 $rm A_{1} rm B_{1} rm C_{1}$을 만들었다. 삼각형 $rm ABC$의 넓이가 $3$일 때, 삼각형 $rm A_{1} rm B_{1} rm C_{1}$의 넓이를 구하시오.\n{fig image35 14952 10056}",
    25: "$overline {rm AB} = overline {rm AC} =4$, $overline {rm BC} =2$인 삼각형 $rm ABC$가 있다. 변 $rm BC$ 위의 점 $rm D$와 변 $rm AB$ 위의 점 $rm E$를 이은 선분 $rm DE$가 삼각형 $rm ABC$의 넓이를 이등분할 때, 선분 $rm DE$의 길이의 최솟값을 구하시오.",
    26: "삼각형 $rm ABC$에서 $angle {rm A}$와 마주 보는 변의 길이를 $a$라 할 때, $sin ` A= {a} over {6}$가 성립한다. 삼각형 $rm ABC$의 외접원의 반지름의 길이를 구하시오. (단, $0<a le 6$)",
    27: "삼각형 $rm ABC$에서 $B=60 °$, $C=45 °$일 때, $overline {rm AC} : overline {rm AB}$를 구하시오.",
    28: "그림과 같은 삼각형 $rm ABC$에서 $sin ` A= {sqrt {14}} over {4}$, $overline {rm AB} =1$, $overline {rm AC} = sqrt {2}$일 때, 선분 $rm BC$의 길이를 구하시오. (단, $0<A< {pi} over {2}$)\n{fig image37 12707 10370}",
    29: "그림과 같이 한 모서리의 길이가 $2$인 정육면체 $rm ABCD it - rm EFGH$에서 모서리 $rm EF$의 중점을 $rm I$라 할 때, $cos ` ( angle {rm AIG} )$의 값을 구하시오.\n{fig image38 11812 9835}",
    30: "삼각형 $rm ABC$에서 $A=30 °$, $overline {rm AB} times overline {rm BC} =8$, $overline {rm AB} times overline {rm AC} =8 sqrt {3}$일 때, $sin ` B$의 값을 구하시오.",
    31: "삼각형 $rm ABC$에서 $overline {rm AB} =7$, $overline {rm BC} =5$, $overline {rm AC} =6$일 때, 삼각형 $rm ABC$의 넓이를 구하시오.",
    32: "삼각형 $rm ABC$에서 $A= {pi} over {4}$이고 외접원의 넓이가 $50 pi$일 때, $angle {rm A}$와 마주 보는 변의 길이 $a$의 값을 구하시오.",
    33: "그림과 같이 삼각형 $rm ABC$의 꼭짓점 $rm A$에서 변 $rm BC$에 내린 수선의 발을 $rm H$라 하자. $overline {rm AB} =4$, $B= {pi} over {3}$, $sin ` C= {1} over {sqrt {3}}$일 때, 선분 $rm CH$의 길이를 구하시오. (단, $0<C< {pi} over {2}$)\n{fig image39 13013 10160}",
    34: "$1$보다 큰 실수 $m$에 대하여 삼각형의 세 변의 길이가 $m^{2} +m+1$, $m^{2} -1$, $2m+1$일 때, 이 삼각형의 세 각 중 가장 큰 각의 크기를 구하시오.",
    35: """삼각형 $rm ABC$가 다음 조건을 만족시킬 때, $2 sin ` C- sin ` A- sin ` B$의 값을 구하시오.
[[cond
(가) $overline {rm BC} : overline {rm AC} : overline {rm AB} =3:5:7$
(나) $sin ` A+ sin ` B+ sin ` C= {15 sqrt {3}} over {14}$
]]""",
    36: "그림과 같이 삼각형 $rm ODC$에서 $overline {rm OA} : overline {rm AC} =3:1$, $overline {rm OB} : overline {rm BD} =2:1$이다. 사각형 $rm ABDC$의 넓이를 $S_{1}$, 삼각형 $rm ODC$의 넓이를 $S_{2}$라 할 때, $S_{2} =kS_{1}$이 성립한다. 상수 $k$의 값을 구하시오.\n{fig image40 13812 9277}",
    37: "그림과 같이 $overline {rm AB} =3$, $overline {rm AD} =5$, $angle {rm A} =120 °$인 평행사변형 $rm ABCD$에서 두 꼭짓점 $rm B$, $rm D$를 이을 때, 삼각형 $rm BCD$에 내접하는 원의 넓이를 구하시오.\n{fig image41 14647 7755}",
    38: "그림과 같이 지름의 길이가 $overline {rm BC} =6$인 원 밖의 점 $rm A$에 대하여 $angle {rm A} =30 °$이다. 삼각형 $rm ABC$의 꼭짓점 $rm B$에서 변 $rm AC$에 내린 수선의 발을 $rm D$라 하고 원이 선분 $rm AB$와 만나는 점 중 $rm B$가 아닌 점을 $rm E$라 할 때, $overline {rm DE} ^{2}$의 값을 구하시오. (단, $0 ° <B<90 °$, $0 ° <C<90 °$)\n{fig image42 8494 15455}",
    39: "그림과 같이 둘레의 길이가 $12$이고 넓이가 $6$인 삼각형 $rm ABC$에 내접하는 원이 세 변 $rm AB$, $rm BC$, $rm CA$와 접하는 점을 각각 $rm D$, $rm E$, $rm F$라 하자. 삼각형 $rm DEF$에서 세 각 $D$, $E$, $F$와 마주 보는 변의 길이를 각각 $d$, $e$, $f$라 할 때, ${d} over {sin ` D} + {e} over {sin ` E} + {sin ` F} over {f}$의 값을 구하시오.\n{fig image45 16380 10185}",
    40: """그림과 같이 $overline {rm AB} = overline {rm AC}$, $overline {rm BC} =4$, $angle {rm A} =120 °$인 이등변삼각형 $rm ABC$에서 변 $rm AC$ 위를 움직이는 점 $rm P$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오.
{fig image47 13452 6518}
[[bogi
ㄱ. 삼각형 $rm ABC$의 외접원의 지름의 길이는 ${8 sqrt {3}} over {3}$이다.
ㄴ. $overline {rm CP} =1$일 때, $overline {rm BP} ^{2} =17-4 sqrt {3}$이다.
ㄷ. $overline {rm BP} ^{2} + overline {rm CP} ^{2}$의 최솟값은 $10$이다.
]]""",
}
ASK = {n: _same for n in STEMF}
SOLF = {
    1: """삼각형 $rm ABC$에서 $A+B+C=180 °$이므로
$A=180 ° times {1} over {6} =30 °$, $B=180 ° times {2} over {6} =60 °$, $C=180 ° times {3} over {6} =90 °$
사인법칙에 의하여 $a:b:c= sin ` A: sin ` B: sin ` C$이므로
$a:b:c= sin ` 30 ° : sin ` 60 ° : sin ` 90 °$
$= {1} over {2} : {sqrt {3}} over {2} :1=1: sqrt {3} :2$""",
    2: """삼각형 $rm ABC$의 외접원의 반지름의 길이가 $sqrt {3}$이므로 사인법칙에 의하여
{fig image13 9864 10104}
${3} over {sin ` C} =2 sqrt {3}$, $sin ` C= {sqrt {3}} over {2}$
밑변 $rm AB$의 길이는 일정하므로 점 $rm C$에서 변 $rm AB$에 내린 수선의 발을 $rm H$라 할 때, 높이 $rm CH$가 최대이면 삼각형 $rm ABC$의 넓이도 최대이다.
높이 $rm CH$가 최대가 되려면 선분 $rm CH$가 원의 중심을 지나야 하므로 삼각형 $rm ABC$는 $overline {rm AC} = overline {rm BC}$인 이등변삼각형이고, 이때 $C=60 °$이다.
따라서 삼각형 $rm ABC$가 한 변의 길이가 $3$인 정삼각형일 때 넓이가 최대이므로 넓이의 최댓값은
${1} over {2} times 3^{2} times sin ` 60 ° = {9 sqrt {3}} over {4}$""",
    3: """삼각형 $rm ABC$의 외접원의 반지름의 길이를 $R$라 하면 사인법칙과 코사인법칙에 의하여
$sin ` B= {b} over {2R}$, $sin ` C= {c} over {2R}$, $cos ` A= {b^{2} +c^{2} -a^{2}} over {2bc}$
$sin ` C=2 cos ` A sin ` B$에서
${c} over {2R} =2 times {b^{2} +c^{2} -a^{2}} over {2bc} times {b} over {2R}$
$c^{2} =b^{2} +c^{2} -a^{2}$, $a^{2} =b^{2}$ ∴ $a=b$ (∵ $a>0$, $b>0$)
따라서 삼각형 $rm ABC$는 $a=b$인 이등변삼각형이다.""",
    4: """코사인법칙에 의하여
$c^{2} =a^{2} +b^{2} -2ab cos ` C=4+9-2 times 2 times 3 times cos ` 120 ° =19$
∴ $c= sqrt {19}$ (∵ $c>0$)""",
    5: """$overline {rm AB} = overline {rm AC}$이고 $angle {rm A} =60 °$이므로 삼각형 $rm ABC$는 한 변의 길이가 $2$인 정삼각형이다.
{fig image14 10824 10104}
그림과 같이 $overline {rm CD} =x$ ($0 le x le 2$)라 하면 $angle {rm C} =60 °$이므로 코사인법칙에 의하여
$overline {rm BD} ^{2} =2^{2} +x^{2} -2 times 2 times x times cos ` 60 ° =x^{2} -2x+4$
∴ $overline {rm BD} ^{2} + overline {rm CD} ^{2} =2x^{2} -2x+4=2 LEFT ( x- {1} over {2} RIGHT )^{2} + {7} over {2}$
따라서 $overline {rm BD} ^{2} + overline {rm CD} ^{2}$은 $x= {1} over {2}$일 때 최솟값 ${7} over {2}$을 갖는다.""",
    7: """반지름의 길이가 $1$이고 호 $rm PB$의 길이가 $theta$이므로 $angle {rm POB} = theta$
따라서 $angle {rm AOP} = pi - theta$이고 $overline {rm OA} = overline {rm OP} =1$이므로 코사인법칙에 의하여
$overline {rm AP} ^{2} =1^{2} +1^{2} -2 times 1 times 1 times cos ` ( pi - theta )=2+2 cos ` theta$
∴ $overline {rm AP} = sqrt {2+2 cos ` theta}$""",
    9: """직각삼각형 $rm ACD$에서 $angle {rm ADC} =60 °$이므로
$overline {rm AD} = {overline {rm CD}} over {cos ` 60 °} = {100} over {{1} over {2}} =200$
삼각형 $rm BCD$에서 $angle {rm BCD} =30 °$, $angle {rm BDC} =120 °$이므로 $angle {rm DBC} =30 °$
즉, 삼각형 $rm BCD$는 이등변삼각형이므로 $overline {rm BD} = overline {rm CD} =100$
삼각형 $rm ADB$에서 $angle {rm ADB} =120 ° -60 ° =60 °$이므로 $overline {rm AB} =x`rm m$라 하면 코사인법칙에 의하여
$x^{2} =200^{2} +100^{2} -2 times 200 times 100 times cos ` 60 ° =30000$
∴ $x=100 sqrt {3}$
따라서 터널의 길이는 $100 sqrt {3} `rm m$이다.""",
    10: """삼각형 $rm ABC$의 외접원의 반지름의 길이를 $R$라 하면
$tan ` A= {sin ` A} over {cos ` A} = {a} over {2R} times {2bc} over {b^{2} +c^{2} -a^{2}} = {abc} over {R(b^{2} +c^{2} -a^{2} )}$
같은 방법으로
$tan ` B= {abc} over {R(c^{2} +a^{2} -b^{2} )}$, $tan ` C= {abc} over {R(a^{2} +b^{2} -c^{2} )}$
$tan ` A: tan ` B: tan ` C=1:2:3$이므로
$(b^{2} +c^{2} -a^{2} ):(c^{2} +a^{2} -b^{2} ):(a^{2} +b^{2} -c^{2} )$
$=1: {1} over {2} : {1} over {3} =6:3:2$
$b^{2} +c^{2} -a^{2} =6k$, $c^{2} +a^{2} -b^{2} =3k$, $a^{2} +b^{2} -c^{2} =2k$ ($k>0$)라 하고 변끼리 더하면
$a^{2} +b^{2} +c^{2} =11k$이므로 $2a^{2} =5k$, $2b^{2} =8k$, $2c^{2} =9k$
즉, $a^{2} :b^{2} :c^{2} =5:8:9$이므로
$sin ` A: sin ` B: sin ` C=a:b:c= sqrt {5} :2 sqrt {2} :3$""",
    11: """$angle {rm DAB} =80 ° +40 ° =120 °$, $angle {rm BCD} =10 ° +50 ° =60 °$에서
$angle {rm DAB} + angle {rm BCD} =180 °$이므로 그림과 같이 사각형 $rm ABCD$는 원에 내접한다.
{fig image20 12360 11376}
삼각형 $rm ACD$에서 $angle {rm ADC} =180 ° -(80 ° +10 ° )=90 °$이므로 선분 $rm AC$는 이 원의 지름이다.
따라서 삼각형 $rm ABD$에서 사인법칙에 의하여
${overline {rm BD}} over {sin ` 120 °} = overline {rm AC} =2 sqrt {3}$
∴ $overline {rm BD} =2 sqrt {3} times sin ` 120 ° =2 sqrt {3} times {sqrt {3}} over {2} =3$""",
    12: """$overline {rm AC} =s$, $angle {rm DAC} = angle {rm ACB} = theta$라 하자.
{fig image21 15600 8280}
삼각형 $rm ACD$에서 코사인법칙에 의하여
$cos ` theta = {4^{2} +s^{2} -6^{2}} over {2 times 4 times s} = {s^{2} -20} over {8s}$ …… ㉠
삼각형 $rm ABC$에서 코사인법칙에 의하여
$cos ` theta = {8^{2} +s^{2} -4^{2}} over {2 times 8 times s} = {s^{2} +48} over {16s}$ …… ㉡
㉠, ㉡에서 $2(s^{2} -20)=s^{2} +48$, $s^{2} =88$ ∴ $s=2 sqrt {22}$ (∵ $s>0$)
이것을 ㉠에 대입하면 $cos ` theta = {68} over {16 sqrt {22}} = {17} over {4 sqrt {22}}$이므로
$sin ` theta = sqrt {1- cos ^{2} ` theta} = {3 sqrt {7}} over {4 sqrt {22}}$
점 $rm A$에서 직선 $rm BC$에 내린 수선의 발을 $rm H$라 하면
$overline {rm AH} =s sin ` theta =2 sqrt {22} times {3 sqrt {7}} over {4 sqrt {22}} = {3 sqrt {7}} over {2}$
따라서 구하는 땅의 넓이는
${1} over {2} times (4+8) times {3 sqrt {7}} over {2} =9 sqrt {7}$""",
    13: """$angle {rm ABC} = theta$라 하면 삼각형 $rm ABC$의 넓이가 $3$이므로
${1} over {2} times 2 times 5 times sin ` theta =3$ ∴ $sin ` theta = {3} over {5}$
$0< theta < {pi} over {2}$이므로 $cos ` theta = sqrt {1- sin ^{2} ` theta} = {4} over {5}$
$angle {rm ABD} = angle {rm CBE} =90 °$이므로 $angle {rm DBE} =180 ° - theta$
$overline {rm DB} =2$, $overline {rm BE} =5$이므로 코사인법칙에 의하여
$overline {rm DE} ^{2} =2^{2} +5^{2} -2 times 2 times 5 times cos ` (180 ° - theta )$
$=29+20 cos ` theta =29+20 times {4} over {5} =45$
따라서 구하는 정사각형의 넓이는 $45$이다.""",
    14: """섬의 한 지점을 $rm P$라 하고, 점 $rm P$를 두 직선 $rm OX$, $rm OY$에 대하여 대칭이동한 점을 각각 $rm Q$, $rm R$라 하자.
{fig image24 11064 16320}
그림과 같이 항로가 두 해안선 $rm OX$, $rm OY$와 만나는 점을 각각 $rm S$, $rm T$라 하면
$overline {rm PS} = overline {rm QS}$, $overline {rm PT} = overline {rm RT}$이므로
$overline {rm PS} + overline {rm ST} + overline {rm TP} = overline {rm QS} + overline {rm ST} + overline {rm TR} ge overline {rm QR}$
$overline {rm OQ} = overline {rm OR} = overline {rm OP} =4$이고 $angle {rm QOR} =2 times 60 ° =120 °$이므로 삼각형 $rm OQR$에서 코사인법칙에 의하여
$overline {rm QR} ^{2} =4^{2} +4^{2} -2 times 4 times 4 times cos ` 120 ° =48$
따라서 최단 항로의 길이는 $4 sqrt {3} `rm km$이다.""",
    15: """꼭짓점 $rm D$를 지나고 선분 $rm AB$에 평행한 직선이 선분 $rm BC$와 만나는 점을 $rm E$라 하고, $angle {rm DAB} = theta$라 하자.
{fig image26 14256 7152}
사각형 $rm ABED$는 평행사변형이므로 $overline {rm DE} =3$, $overline {rm BE} =2$, $overline {rm EC} =6$이고 $angle {rm BED} = theta$에서 $angle {rm DEC} = pi - theta$
삼각형 $rm DEC$에서 코사인법칙에 의하여
$cos ` ( pi - theta )= {3^{2} +6^{2} -5^{2}} over {2 times 3 times 6} = {5} over {9}$ ∴ $cos ` theta = it- {5} over {9}$
따라서 삼각형 $rm ABD$에서 코사인법칙에 의하여
$overline {rm BD} ^{2} =3^{2} +2^{2} -2 times 3 times 2 times cos ` theta =13+ {20} over {3} = {59} over {3}$
∴ $overline {rm BD} = {sqrt {59}} over {sqrt {3}} = {sqrt {177}} over {3}$""",
    16: """$angle {rm BAC} = theta$라 하면 색칠한 삼각형에서 두 변의 길이가 $3$, $5$이고 그 끼인각의 크기는
$2 pi - LEFT ( {pi} over {2} + {pi} over {2} + theta RIGHT ) = pi - theta$이다.
{fig image27 13656 13896}
직각삼각형 $rm ABC$에서 $sin ` theta = {4} over {5}$이므로 구하는 넓이는
${1} over {2} times 3 times 5 times sin ` ( pi - theta )= {1} over {2} times 3 times 5 times sin ` theta$
$= {1} over {2} times 3 times 5 times {4} over {5} =6$""",
    17: """헤론의 공식에서 $s= {a+b+c} over {2} = {10+8+4} over {2} =11$이므로 삼각형 $rm ABC$의 넓이를 $S$라 하면
$S= sqrt {11 times (11-10) times (11-8) times (11-4)} = sqrt {231}$
또, $S= {1} over {2} times overline {rm BC} times overline {rm AH}$이므로
$sqrt {231} = {1} over {2} times 10 times overline {rm AH}$ ∴ $overline {rm AH} = {sqrt {231}} over {5}$""",
    18: """$angle {rm BAD} = theta$이므로 $angle {rm CAD} = {pi} over {2} - theta$이다.
$overline {rm AD} =x$라 하고 두 삼각형 $rm ACD$, $rm ABD$의 넓이를 각각 $S_{1}$, $S_{2}$라 하면
$S_{1} = {1} over {2} times 6 times x times sin LEFT ( {pi} over {2} - theta RIGHT ) =3x cos ` theta$
$S_{2} = {1} over {2} times 8 times x times sin ` theta =4x sin ` theta$
$overline {rm BD} : overline {rm DC} =3:2$이므로 $S_{2} :S_{1} =3:2$, 즉 $2S_{2} =3S_{1}$에서
$8x sin ` theta =9x cos ` theta$
∴ $tan ` theta = {sin ` theta} over {cos ` theta} = {9} over {8}$""",
    19: """$A=120 °$, $C=30 °$이므로 $B=30 °$
외접원의 반지름의 길이가 $R=10$이므로 사인법칙에 의하여
$b=2R sin ` B=20 times {1} over {2} =10$, $c=2R sin ` C=20 times {1} over {2} =10$
따라서 삼각형 $rm ABC$의 넓이는
${1} over {2} bc sin ` A= {1} over {2} times 10 times 10 times sin ` 120 ° =25 sqrt {3}$""",
    20: """사각형 $rm ABCD$의 두 대각선의 길이를 각각 $p$, $q$라 하면 $p+q=20$
두 대각선이 이루는 각의 크기를 $theta$, 사각형 $rm ABCD$의 넓이를 $S$라 하면
$S= {1} over {2} pq sin ` theta le {1} over {2} pq$ (단, 등호는 $theta =90 °$일 때 성립) …… ㉠
한편, $p>0$, $q>0$이므로 산술평균과 기하평균의 관계에 의하여
$p+q ge 2 sqrt {pq}$에서 $20 ge 2 sqrt {pq}$, $pq le 100$ (단, 등호는 $p=q=10$일 때 성립) …… ㉡
㉠, ㉡에서 $S le {1} over {2} pq le {1} over {2} times 100=50$
따라서 사각형 $rm ABCD$의 넓이의 최댓값은 $50$이다.""",
    21: """$overline {rm PM} =x$, $overline {rm PN} =y$라 하면 삼각형 $rm ABC$의 넓이는 두 삼각형 $rm APB$, $rm APC$의 넓이의 합과 같으므로
${1} over {2} times 2 times x+ {1} over {2} times 3 times y= {1} over {2} times 2 times 3 times sin ` 30 °$ ∴ $2x+3y=3$
$x>0$, $y>0$이므로 산술평균과 기하평균의 관계에 의하여
$LEFT ( {2} over {x} + {3} over {y} RIGHT ) (2x+3y)=13+6 LEFT ( {y} over {x} + {x} over {y} RIGHT ) ge 13+12=25$ (단, 등호는 $x=y$일 때 성립)
이때 $2x+3y=3$이므로 ${2} over {x} + {3} over {y} ge {25} over {3}$
따라서 ${overline {rm AB}} over {overline {rm PM}} + {overline {rm AC}} over {overline {rm PN}}$의 최솟값은 ${25} over {3}$이다.""",
    22: """그림과 같이 사각형 $rm ADPE$에서
{fig image32 9432 10464}
$angle {rm ADP} = angle {rm AEP} =90 °$이므로 $angle {rm DPE} =180 ° -A$
삼각형 $rm ABC$의 넓이를 $S_{1}$, 삼각형 $rm PDE$의 넓이를 $S_{2}$라 하면
$S_{1} = {1} over {2} times 10 times 10 times sin ` A=50 sin ` A$
$S_{2} = {1} over {2} times a times b times sin ` (180 ° -A)= {ab} over {2} sin ` A$
$S_{1} =4S_{2}$이므로 $50 sin ` A=4 times {ab} over {2} sin ` A$ ∴ $ab=25$
$a>0$, $b>0$이므로 산술평균과 기하평균의 관계에 의하여
$a+b ge 2 sqrt {ab} =10$ (단, 등호는 $a=b=5$일 때 성립)
따라서 $a+b$의 최솟값은 $10$이다.""",
    23: """점 $rm P$를 세 선분 $rm AB$, $rm BC$, $rm CA$에 대하여 대칭이동한 점을 각각 $rm D$, $rm E$, $rm F$라 하자.
{fig image33 11016 13920}
$overline {rm AD} = overline {rm AP} = overline {rm AF} =6$, $overline {rm BD} = overline {rm BP} = overline {rm BE} =8$, $overline {rm CE} = overline {rm CP} = overline {rm CF} =10$이고
$angle {rm DAF} = angle {rm DBE} = angle {rm ECF} =120 °$
세 삼각형 $rm DAF$, $rm DBE$, $rm ECF$에서 코사인법칙에 의하여
$overline {rm DF} ^{2} =6^{2} +6^{2} -2 times 6 times 6 times cos ` 120 ° =108$ ∴ $overline {rm DF} =6 sqrt {3}$
$overline {rm DE} ^{2} =8^{2} +8^{2} -2 times 8 times 8 times cos ` 120 ° =192$ ∴ $overline {rm DE} =8 sqrt {3}$
$overline {rm EF} ^{2} =10^{2} +10^{2} -2 times 10 times 10 times cos ` 120 ° =300$ ∴ $overline {rm EF} =10 sqrt {3}$
이때 $overline {rm DF} ^{2} + overline {rm DE} ^{2} = overline {rm EF} ^{2}$이므로 삼각형 $rm DEF$는 $angle {rm D} =90 °$인 직각삼각형이다.
네 삼각형 $rm DEF$, $rm DAF$, $rm DBE$, $rm ECF$의 넓이는 각각
${1} over {2} times 6 sqrt {3} times 8 sqrt {3} =72$, ${1} over {2} times 6^{2} times sin ` 120 ° =9 sqrt {3}$,
${1} over {2} times 8^{2} times sin ` 120 ° =16 sqrt {3}$, ${1} over {2} times 10^{2} times sin ` 120 ° =25 sqrt {3}$
육각형 $rm ADBECF$의 넓이는 삼각형 $rm ABC$의 넓이의 $2$배이므로 삼각형 $rm ABC$의 넓이는
${1} over {2} (72+9 sqrt {3} +16 sqrt {3} +25 sqrt {3} )=36+25 sqrt {3}$""",
    24: """삼각형 $rm A_{1} rm BC_{1}$의 넓이를 $S$라 하면
$S= {1} over {2} times overline {rm BA_{1}} times overline {rm BC_{1}} times sin ` ( angle {rm A_{1} rm BC_{1}} )$
이때 $sin ` ( angle {rm A_{1} rm BC_{1}} )= sin ` ( pi - angle {rm ABC} )= sin ` ( angle {rm ABC} )$이고
$overline {rm BA_{1}} =2 overline {rm BC}$, $overline {rm BC_{1}} = overline {rm AB}$이므로
$S= {1} over {2} times 2 overline {rm BC} times overline {rm AB} times sin ` ( angle {rm ABC} )=2 times 3=6$
같은 방법으로 두 삼각형 $rm AB_{1} rm C_{1}$, $rm A_{1} rm B_{1} rm C$의 넓이도 각각 $6$이다.
따라서 삼각형 $rm A_{1} rm B_{1} rm C_{1}$의 넓이는 $6+6+6+3=21$""",
    25: """$overline {rm BD} =x$, $overline {rm BE} =y$ ($0<x le 2$, $0<y le 4$)라 하자.
{fig image36 7560 12744}
삼각형 $rm ABC$의 넓이가 삼각형 $rm BDE$의 넓이의 $2$배이므로
${1} over {2} times 2 times 4 times sin ` B=2 times {1} over {2} times xy times sin ` B$ ∴ $xy=4$
삼각형 $rm ABC$에서 코사인법칙에 의하여
$cos ` B= {2^{2} +4^{2} -4^{2}} over {2 times 2 times 4} = {1} over {4}$
삼각형 $rm BDE$에서 코사인법칙에 의하여
$overline {rm DE} ^{2} =x^{2} +y^{2} -2xy cos ` B=x^{2} +y^{2} -2$
$x^{2} >0$, $y^{2} >0$이므로 산술평균과 기하평균의 관계에 의하여
$x^{2} +y^{2} ge 2 sqrt {x^{2} y^{2}} =2xy=8$ (단, 등호는 $x=y=2$일 때 성립)
즉, $overline {rm DE} ^{2} ge 8-2=6$이므로 선분 $rm DE$의 길이의 최솟값은 $sqrt {6}$이다.""",
    30: """삼각형 $rm ABC$의 넓이를 $S$라 하면
$S= {1} over {2} times overline {rm AB} times overline {rm AC} times sin ` A= {1} over {2} times 8 sqrt {3} times sin ` 30 ° =2 sqrt {3}$
또, $S= {1} over {2} times overline {rm AB} times overline {rm BC} times sin ` B= {1} over {2} times 8 times sin ` B=4 sin ` B$
따라서 $4 sin ` B=2 sqrt {3}$이므로 $sin ` B= {sqrt {3}} over {2}$""",
    35: """조건 (가)와 사인법칙에 의하여 $sin ` A: sin ` B: sin ` C=3:5:7$이므로
$sin ` A=3k$, $sin ` B=5k$, $sin ` C=7k$ ($k>0$)라 하자.
조건 (나)에서 $15k= {15 sqrt {3}} over {14}$ ∴ $k= {sqrt {3}} over {14}$
∴ $2 sin ` C- sin ` A- sin ` B=14k-3k-5k=6k= {3 sqrt {3}} over {7}$""",
    36: """$overline {rm OA} : overline {rm AC} =3:1$이므로 $overline {rm OA} = {3} over {4} overline {rm OC}$
$overline {rm OB} : overline {rm BD} =2:1$이므로 $overline {rm OB} = {2} over {3} overline {rm OD}$
$angle {rm AOB} = theta$라 하면 삼각형 $rm OBA$의 넓이는
${1} over {2} times overline {rm OA} times overline {rm OB} times sin ` theta = {1} over {2} times {3} over {4} overline {rm OC} times {2} over {3} overline {rm OD} times sin ` theta$
$= {1} over {2} times LEFT ( {1} over {2} times overline {rm OC} times overline {rm OD} times sin ` theta RIGHT ) = {1} over {2} S_{2}$
따라서 사각형 $rm ABDC$의 넓이는 $S_{1} =S_{2} - {1} over {2} S_{2} = {1} over {2} S_{2}$이므로
$S_{2} =2S_{1}$ ∴ $k=2$""",
    37: """삼각형 $rm ABD$에서 코사인법칙에 의하여
$overline {rm BD} ^{2} =3^{2} +5^{2} -2 times 3 times 5 times cos ` 120 ° =9+25+15=49$ ∴ $overline {rm BD} =7$
삼각형 $rm BCD$에서 $overline {rm BC} =5$, $overline {rm CD} =3$, $angle {rm C} =120 °$이므로 내접원의 반지름의 길이를 $r$라 하면 삼각형 $rm BCD$의 넓이는
${1} over {2} times r times (3+5+7)= {1} over {2} times 3 times 5 times sin ` 120 °$
∴ $r= sin ` 120 ° = {sqrt {3}} over {2}$
따라서 구하는 원의 넓이는 $pi times LEFT ( {sqrt {3}} over {2} RIGHT )^{2} = {3} over {4} pi$""",
    38: """$angle {rm BDC} =90 °$이므로 점 $rm D$는 선분 $rm BC$를 지름으로 하는 원 위의 점이다.
{fig image43 7089 13586}
직각삼각형 $rm ABD$에서 $angle {rm A} =30 °$이므로 $angle {rm ABD} =60 °$
지름의 길이가 $6$인 원은 삼각형 $rm BDE$의 외접원이므로 사인법칙에 의하여
${overline {rm DE}} over {sin ` 60 °} =6$ ∴ $overline {rm DE} =6 sin ` 60 ° =3 sqrt {3}$
따라서 $overline {rm DE} ^{2} =27$""",
    39: """삼각형 $rm ABC$의 세 변의 길이를 $a$, $b$, $c$, 내접원의 반지름의 길이를 $r$, 넓이를 $S$라 하자.
{fig image44 10087 7069}
그림에서 $S= {1} over {2} r(a+b+c)$이므로
$6= {1} over {2} times r times 12$ ∴ $r=1$
삼각형 $rm ABC$의 내접원은 삼각형 $rm DEF$의 외접원이므로 삼각형 $rm DEF$의 외접원의 반지름의 길이는 $1$이다.
따라서 사인법칙에 의하여
${d} over {sin ` D} + {e} over {sin ` E} + {sin ` F} over {f} =2r+2r+ {1} over {2r} =2+2+ {1} over {2} = {9} over {2}$""",
    40: """ㄱ. 삼각형 $rm ABC$의 외접원의 반지름의 길이를 $R$라 하면 사인법칙에 의하여
$2R= {4} over {sin ` 120 °} = {4} over {{sqrt {3}} over {2}} = {8 sqrt {3}} over {3}$ (참)
ㄴ. $angle {rm C} =30 °$이므로 $overline {rm CP} =1$일 때, 삼각형 $rm BCP$에서 코사인법칙에 의하여
$overline {rm BP} ^{2} =4^{2} +1^{2} -2 times 4 times 1 times cos ` 30 ° =17-4 sqrt {3}$ (참)
ㄷ. $overline {rm CP} =x$라 하면
{fig image46 11281 5056}
삼각형 $rm BCP$에서 코사인법칙에 의하여
$overline {rm BP} ^{2} + overline {rm CP} ^{2} =(4^{2} +x^{2} -2 times 4 times x times cos ` 30 ° )+x^{2}$
$=2x^{2} -4 sqrt {3} x+16=2(x- sqrt {3} )^{2} +10$
$overline {rm AC} = {4 sqrt {3}} over {3}$에서 $0 le x le {4 sqrt {3}} over {3}$이므로 $x= sqrt {3}$일 때 최솟값은 $10$이다. (참)
따라서 옳은 것은 ㄱ, ㄴ, ㄷ이다.""",
}
T = {
    29: [("(ANGLE AIG)", "( angle {rm AIG} )")],
    6: [("삼각형 $rm AEF$ 에서", "삼각형 $rm AEF$에서"), ("제이코사인법칙에 의하여", "코사인법칙에 의하여")],
    8: [("삼각형 $rm ABC$ 에서", "삼각형 $rm ABC$에서"), ("$R$ 라", "$R$라"), ("제이코사인법칙에 의해", "코사인법칙에 의하여"), ("사인법칙에 의해", "사인법칙에 의하여")],
}
CONCEPT = [("사인법칙", """
*사인법칙
삼각형 $rm ABC$에서 세 각의 크기를 각각 $A$, $B$, $C$, 세 변의 길이를 각각 $a$, $b$, $c$라 하고, 외접원의 반지름의 길이를 $R$라 하면⏎   ${a} over {sin ` A} = {b} over {sin ` B} = {c} over {sin ` C} =2R$
{figs tf10_c1 tf10_c2}

*사인법칙의 변형
⑴ $sin ` A= {a} over {2R}$, $sin ` B= {b} over {2R}$, $sin ` C= {c} over {2R}$
⑵ $a=2R sin ` A$, $b=2R sin ` B$, $c=2R sin ` C$
⑶ $a:b:c= sin ` A: sin ` B: sin ` C$

*[참고] 사인법칙이 성립하는 까닭
$angle {rm A}$가 예각일 때, 점 $rm B$를 지나는 지름의 다른 끝 점을 $rm A prime$이라 하면 $A=A prime$이고 $angle {rm A prime rm CB} =90 °$이므로⏎   $sin ` A= sin ` A prime = {a} over {2R}$, 즉 ${a} over {sin ` A} =2R$
$angle {rm A}$가 직각 또는 둔각일 때도 같은 방법으로 성립한다.
"""), ("코사인법칙", """
*코사인법칙
삼각형 $rm ABC$에서
⑴ $a^{2} =b^{2} +c^{2} -2bc cos ` A$
⑵ $b^{2} =c^{2} +a^{2} -2ca cos ` B$
⑶ $c^{2} =a^{2} +b^{2} -2ab cos ` C$
{figs tf10_c3}

*코사인법칙의 변형
$cos ` A= {b^{2} +c^{2} -a^{2}} over {2bc}$, $cos ` B= {c^{2} +a^{2} -b^{2}} over {2ca}$, $cos ` C= {a^{2} +b^{2} -c^{2}} over {2ab}$

*[참고] 제일코사인법칙
$a=b cos ` C+c cos ` B$, $b=c cos ` A+a cos ` C$, $c=a cos ` B+b cos ` A$
"""), ("삼각형의 결정과 모양", """
*사인법칙과 코사인법칙의 적용
⑴ 한 변의 길이와 두 각의 크기를 알 때: 사인법칙
⑵ 두 변의 길이와 끼인각이 아닌 한 각의 크기를 알 때: 사인법칙
⑶ 두 변의 길이와 그 끼인각의 크기를 알 때: 코사인법칙
⑷ 세 변의 길이 또는 그 비를 알 때: 코사인법칙의 변형

*각의 크기와 변의 길이의 관계
⑴ $A<90 °$이면 $a^{2} <b^{2} +c^{2}$ (∵ $cos ` A>0$)
⑵ $A=90 °$이면 $a^{2} =b^{2} +c^{2}$ (∵ $cos ` A=0$)
⑶ $A>90 °$이면 $a^{2} >b^{2} +c^{2}$ (∵ $cos ` A<0$)

*삼각형의 모양
각에 대한 식은 $sin ` A= {a} over {2R}$, $cos ` A= {b^{2} +c^{2} -a^{2}} over {2bc}$ 등을 대입하여 변에 대한 식으로 고친다.
"""), ("삼각형과 사각형의 넓이", """
*삼각형의 넓이
삼각형 $rm ABC$의 넓이를 $S$라 하면
⑴ $S= {1} over {2} bc sin ` A= {1} over {2} ca sin ` B= {1} over {2} ab sin ` C$
⑵ 외접원의 반지름의 길이가 $R$일 때: $S= {abc} over {4R} =2R^{2} sin ` A sin ` B sin ` C$
⑶ 내접원의 반지름의 길이가 $r$일 때: $S= {1} over {2} r(a+b+c)$
{figs tf10_c4}

*[참고] 헤론의 공식
$S= sqrt {s(s-a)(s-b)(s-c)}$ (단, $s= {a+b+c} over {2}$)

*사각형의 넓이
⑴ 이웃하는 두 변의 길이가 $a$, $b$이고 그 끼인각의 크기가 $theta$인 평행사변형: $S=ab sin ` theta$
⑵ 두 대각선의 길이가 $p$, $q$이고 두 대각선이 이루는 각의 크기가 $theta$인 사각형: $S= {1} over {2} pq sin ` theta$
{figs tf10_c5 tf10_c6}
""")]
TITLE = "10. 삼각형과 삼각함수"
ORDER = [1, 27, 32, 26, 33, 11, 3, 10, 4, 28, 34, 29, 6, 7, 15, 8, 9, 14, 31, 19, 30, 2, 17, 37, 18, 36, 16, 13, 24, 12, 20, 5, 21, 22, 25, 35, 38, 39, 40, 23]
TYPES = [("사인법칙", 1, 4), ("사인법칙의 활용", 5, 6), ("삼각형의 모양과 변의 길이의 비", 7, 8), ("코사인법칙", 9, 11), ("코사인법칙의 활용", 12, 15), ("사인법칙과 코사인법칙의 실생활에의 활용", 16, 18),
         ("삼각형의 넓이", 19, 24), ("삼각형의 넓이의 활용", 25, 29), ("사각형의 넓이", 30, 31), ("도형에서의 최댓값과 최솟값", 32, 35)]
STEP3 = (36, 40)
FIG = {"image15": "tf10_q05", "image16": "tf10_q06", "image17": "tf10_q07", "image18": "tf10_q08", "image19": "tf10_q09", "image22": "tf10_q12", "image23": "tf10_q13", "image25": "tf10_q14", "image28": "tf10_q16", "image29": "tf10_q17",
       "image30": "tf10_q18", "image31": "tf10_q21", "image34": "tf10_q23", "image35": "tf10_q24", "image37": "tf10_q28", "image38": "tf10_q29", "image39": "tf10_q33", "image40": "tf10_q36", "image41": "tf10_q37", "image42": "tf10_q38",
       "image45": "tf10_q39", "image47": "tf10_q40"}
