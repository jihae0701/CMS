# -*- coding: utf-8 -*-
"""TF 대수 실전 8단원 '삼각함수' 고침표 (2026-12-24). 번호는 모두 원본 번호, ORDER에서 새 차례로 바꾼다."""
V = 4
BOGIPIC = "image24"
ANS = {1: "${sqrt {2}} over {2}$", 2: "$280$", 4: "제$2$사분면, 제$3$사분면, 제$4$사분면", 6: "${20} over {3}$", 7: "$-sqrt {3}$", 8: "$-8k$", 9: "$tan ` theta =2 theta$", 13: "$2 sqrt {3}$", 16: "$- {2 sqrt {3}} over {3}$", 17: "${44} over {9}$",
       18: "$- {4+ sqrt {7}} over {3}$", 19: "$1$", 20: "$1$", 21: "ㄴ, ㄷ", 22: "$sqrt {3} -2$", 23: "$1$", 24: "${sqrt {10}} over {10}$", 25: "$2 sin ` {theta} over {4}$", 26: "$2.88$", 27: "${1-k} over {sqrt {2+2k^{2}}}$", 28: "${16 sqrt {3}} over {3}$",
       29: "${2(4 sqrt {3} -3)} over {13}$", 30: "$173$", 31: "$10$", 32: "$sin ^{2} ` theta$"}
_same = lambda t: t
ASK = {n: _same for n in range(1, 41) if n not in (10, 35, 36, 37, 39)}
KEEP = ()
STEMF = {
    1: "$150 °$보다 작은 양의 각 $theta$에 대하여 각 $theta$를 나타내는 동경과 각 $11 theta$를 나타내는 동경이 일치한다. $theta$의 값 중 최댓값을 $alpha$라 할 때, $cos LEFT ( alpha - {11} over {20} pi RIGHT )$의 값을 구하시오.",
    2: """다음 각을 $360 ° times n+ alpha °$ ($n$은 정수, $0 ° le alpha ° <360 °$)의 꼴로 나타낼 때, $alpha$의 값 중 가장 큰 값을 구하시오.
[[cond
$-1000 °$, $-500 °$, $500 °$, $1000 °$, $2000 °$
]]""",
    3: """[보기]에서 각 $-460 °$와 같은 사분면에 속하는 각만을 있는 대로 고르시오.
[[bogi
ㄱ. ${4} over {3} pi$
ㄴ. ${7} over {4} pi$
ㄷ. $- {9} over {5} pi$
ㄹ. $- {29} over {6} pi$
]]""",
    4: "$theta$가 제$4$사분면의 각일 때, 각 ${theta} over {3}$를 나타내는 동경이 존재할 수 있는 사분면을 모두 구하시오.",
    5: "$0< theta < pi$일 때, 각 $theta$를 나타내는 동경과 각 $3 theta$를 나타내는 동경이 $y$축에 대하여 대칭이 되도록 하는 모든 $theta$의 값의 합을 구하시오.",
    6: "그림과 같은 직원뿔 모양의 물체가 있다. 점 $rm A$에서 점 $rm C$를 거쳐 다시 점 $rm A$에 오도록 실을 팽팽하게 감았더니 점 $rm C$는 모선 $rm OB$의 중점이 되었다. 모선의 길이가 $20$일 때, 밑면인 원의 반지름의 길이를 구하시오.\n{fig image25 10536 11472}",
    7: "원 $(x-2)^{2} +y^{2} =4$가 직선 $y=ax$에 의해 잘린 두 호의 길이의 비가 $1:5$일 때, 원의 중심을 $rm A$, 원과 직선이 제$1$사분면에서 만나는 점을 $rm B$라 하자. 직선 $rm AB$의 기울기를 구하시오. (단, $a>0$)",
    8: "넓이가 $4k^{2}$인 부채꼴의 둘레의 길이의 최솟값을 $k$로 나타내시오. (단, $k<0$)",
    9: "그림에서 점 $rm C$는 원의 중심이고 $overline {rm AB}$는 점 $rm A$에서 원에 접한다. $angle {rm AEF} = {theta} over {2}$이고 색칠한 두 부분의 넓이가 같을 때, $tan ` theta$를 $theta$로 나타내시오.\n&(단, $0< theta < {pi} over {2}$)\n{fig image28 16320 10992}",
    11: "둘레의 길이가 $20$인 부채꼴 중에서 그 넓이가 최대인 부채꼴의 반지름의 길이를 구하시오.",
    12: "그림과 같이 중심이 $rm O$이고 반지름의 길이가 $4$인 부채꼴 $rm OAB$에 대하여 현 $rm AB$의 길이가 $4 sqrt {3}$일 때, 호 $rm AB$와 현 $rm AB$로 둘러싸인 부분의 넓이를 구하시오.\n{fig image31 12043 8829}",
    13: "놀이공원에 간 보경이는 그림과 같이 원 모양으로 도는 놀이기구를 탔다. 길이가 $20 rm m$인 줄이 회전축과 $60 °$의 각을 이루고, 놀이기구가 원의 둘레를 따라 매초 $10 pi `rm m$의 속력으로 움직일 때, 출발해서 한 바퀴를 돌고 다시 제자리로 오는 데 걸리는 시간은 $t$초이다. $t$의 값을 구하시오. (단, 놀이기구의 크기는 무시한다.)\n{fig image32 11184 7800}",
    15: "그림과 같이 중심각의 크기가 ${pi} over {3}$인 부채꼴 $rm OAB$의 점 $rm B$에서 선분 $rm OA$에 내린 수선의 발을 $rm H$라 하자. $overline {rm BH} = sqrt {6}$일 때, 두 선분 $rm BH$, $rm AH$와 호 $rm AB$로 둘러싸인 부분의 둘레의 길이는 $sqrt {6} + sqrt {a} + {2 sqrt {b}} over {3} pi$이다. 두 자연수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.\n{fig image35 11584 11770}",
    16: "$theta$가 제$3$사분면의 각이고 ${1- tan ` theta} over {1+ tan ` theta} =2- sqrt {3}$일 때, ${1} over {cos ` theta}$의 값을 구하시오.",
    17: "$sin ` theta + cos ` theta = {1} over {2}$일 때, $tan ` theta LEFT ( {1} over {cos ` theta} + {1} over {sin ` theta tan ^{2} ` theta} RIGHT )$의 값을 구하시오.",
    18: "${pi} over {2} < theta < pi$일 때, $x$에 대한 이차방정식 $2x^{2} -x+k=0$의 두 근이 $sin ` theta$, $cos ` theta$이다. 이때 $tan ` theta$의 값을 구하시오. (단, $k$는 상수이다.)",
    19: """다음 식의 값을 구하시오.
=${cos ` ( pi + theta )} over {cos ^{2} ` ( pi + theta ) sin LEFT ( {3} over {2} pi - theta RIGHT )} + {cos LEFT ( {3} over {2} pi - theta RIGHT ) tan ^{2} ` ( pi + theta )} over {sin ` ( pi - theta )}$""",
    20: """$theta$가 제$3$사분면의 각일 때, 다음 식의 값을 구하시오.
=$left| 1- sin ` ( pi - theta ) right| + sqrt {cos ^{2} ` (5 pi + theta )} - sqrt {( sin ` theta + cos ` theta )^{2}}$""",
    21: """직각삼각형이 아닌 삼각형 $rm ABC$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오.
[[bogi
ㄱ. $sin ` {A} over {2} = sin ` {B+C} over {2}$
ㄴ. $sin ` A- sin ` (B+C)=0$
ㄷ. $tan ^{2} ` A- {1} over {cos ^{2} ` (B+C)} = it-1$
]]""",
    22: "삼각형 $rm ABC$에서 $sin ^{2} ` {A} over {2} +4 cos ` {A} over {2} =2$가 성립할 때, $sin ` {B+C-2 pi} over {2}$의 값을 구하시오.",
    23: "이차방정식 $x^{2} -2 sqrt {2} x+k+ {1} over {k} =0$의 두 근이 ${1} over {sin ` theta}$, ${1} over {cos ` theta}$일 때, 상수 $k$의 값을 구하시오. (단, $0< theta < {pi} over {2}$)",
    24: "그림과 같이 정사각형 $rm ABCD$에서 두 변 $rm BC$, $rm CD$의 중점을 각각 $rm P$, $rm Q$라 하고 $angle {rm PAQ} =2 theta$라 할 때, $cos LEFT ( {pi} over {2} - theta RIGHT )$의 값을 구하시오.\n{fig image37 11712 11064}",
    25: """그림과 같이 반지름의 길이가 $r$인 원에 내접하는 삼각형 $rm ABC$가 다음 조건을 만족시킬 때, ${overline {rm BC}} over {overline {rm AB}}$의 값을 $theta$로 나타내시오. (단, $0< theta < pi$)
[[cond
(가) $overline {rm AB} = overline {rm AC}$
(나) 점 $rm A$를 포함하지 않는 호 $rm BC$의 길이는 $r theta$이다.
]]
{fig image40 11256 9792}""",
    26: "그림과 같이 반지름의 길이가 $2$인 원 주위에 반지름의 길이가 $r$인 $5$개의 원이 외접하고 있다. 이때 $r$의 값을 소수 셋째 자리에서 반올림하여 소수 둘째 자리까지 구하시오. (단, $sin ` 36 ° =0.59$)\n{fig image42 17560 17560}",
    27: "그림과 같이 $overline {rm AC} =2$, $overline {rm BC} =2$인 직각이등변삼각형 $rm ABC$에서 $tan ` alpha =k$라 할 때, $sin LEFT ( {pi} over {4} - alpha RIGHT )$를 $k$로 나타내시오. (단, $0< alpha < {pi} over {4}$)\n{fig image43 10416 10296}",
    28: "그림과 같이 $angle {rm B} = angle {rm D} =90 °$인 두 직각삼각형 $rm ABC$, $rm ADE$가 겹쳐져 있다. $angle {rm ACB} =60 °$, $angle {rm AED} =45 °$, $overline {rm AC} = overline {rm AE} =8$일 때, 색칠한 삼각형 $rm ADF$의 넓이를 구하시오.\n{fig image45 9816 13056}",
    29: "그림과 같이 $angle {rm A} =90 °$, $angle {rm C} =30 °$이고 빗변의 길이가 $2$인 직각삼각형 $rm ABC$가 있다. 변 $rm BC$ 위에 한 변이 있고, 두 변 $rm AB$, $rm AC$ 위에 각각 한 꼭짓점이 있는 정사각형의 한 변의 길이를 구하시오.\n{fig image47 10416 6504}",
    30: "어떤 사람이 산 정상을 올려다본 각의 크기가 $30 °$이고, 산을 향해 $200 rm m$ 이동한 지점에서 산 정상을 올려다본 각의 크기가 $60 °$이었다. 이 산의 높이를 $h`rm m$라 할 때, $h$의 값을 구하시오. (단, 사람의 키는 무시하고, $sqrt {3} =1.73$으로 계산한다.)",
    31: """$alpha = {pi} over {42}$일 때, 다음 식의 값을 구하시오.
=$sin ` alpha cos ` 20 alpha + sin ` 2 alpha cos ` 19 alpha + sin ` 3 alpha cos ` 18 alpha + it CDOTS it + sin ` 20 alpha cos ` alpha$""",
    32: "$x!=0$, $x!=1$인 실수 $x$에 대하여 $f LEFT ( {x} over {x-1} RIGHT ) = {1} over {x}$일 때, $f LEFT ( {1} over {cos ^{2} ` theta} RIGHT )$을 $sin ` theta$로 나타내시오. (단, $sin ` theta !=0$, $cos ` theta !=0$)",
    33: """그림과 같이 중심이 $rm O$인 단위원과 $x$축이 만나는 점 중 한 점을 $rm A(1,~0)$이라 하고, 제$1$사분면에 있는 단위원 위의 점 $rm P_{1}$을 원점에 대하여 대칭이동한 점을 $rm P_{2}$, 점 $rm P_{1}$을 원점을 중심으로 양의 방향으로 $90 °$만큼 회전이동한 점을 $rm P_{3}$, 점 $rm P_{3}$을 $x$축에 대하여 대칭이동한 점을 $rm P_{4}$라 하자. 동경 $rm OP_{1}$, $rm OP_{2}$, $rm OP_{3}$, $rm OP_{4}$가 시초선 $rm OA$와 이루는 각의 크기를 각각 $theta _{1}$, $theta _{2}$, $theta _{3}$, $theta _{4}$라 할 때, $12 sin ` theta _{1} +14 sin ` theta _{2} -16 cos ` theta _{3} -26 cos ` theta _{4} =8$이다. 다음 표를 이용하여 부채꼴 $rm OP_{2} rm P_{4}$의 넓이를 $a$, $b$, $c$, $d$, $e$ 중 알맞은 것으로 나타내시오.
{fig image50 12836 10812}
[[grid 2
$theta$(라디안)
$sin ` theta$
$a$
$0.12$
$b$
$0.15$
$c$
$0.16$
$d$
$0.20$
$e$
$0.21$
]]""",
    34: "원점 $rm O$와 점 $rm P(-12,~5)$에 대하여 동경 $rm OP$가 나타내는 각의 크기를 $theta$라 할 때, $sin ` theta + cos ` theta$의 값을 구하시오.",
    38: """$sin ` theta tan ` theta <0$, $cos ` theta tan ` theta >0$을 동시에 만족시키는 각 $theta$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오.
[[bogi
ㄱ. $sin ` theta + cos ` theta >0$
ㄴ. $sin ` theta - tan ` theta >0$
ㄷ. $cos ` theta + tan ` theta <0$
]]""",
    40: """다음 두 상수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.
=$a=( sin ` theta + cos ` theta )^{2} +( sin ` theta - cos ` theta )^{2}$
=$b= cos ^{2} ` theta (1+ tan ` theta )^{2} -2 sin ` theta cos ` theta$""",
}
SOLF = {
    1: """각 $theta$를 나타내는 동경과 각 $11 theta$를 나타내는 동경이 일치하므로
$11 theta - theta =2n pi$ ($n$은 정수), $10 theta =2n pi$ ∴ $theta = {n} over {5} pi$
$150 ° = {5} over {6} pi$이므로 $0< theta < {5} over {6} pi$에서 $0< {n} over {5} pi < {5} over {6} pi$
$0<n< {25} over {6}$ ∴ $n=1$, $2$, $3$, $4$
따라서 $n=4$일 때 $alpha = {4} over {5} pi$이므로
$cos LEFT ( alpha - {11} over {20} pi RIGHT ) = cos LEFT ( {4} over {5} pi - {11} over {20} pi RIGHT ) = cos ` {pi} over {4} = {sqrt {2}} over {2}$""",
    2: """$-1000 ° =360 ° times (-3)+80 °$
$-500 ° =360 ° times (-2)+220 °$
$500 ° =360 ° times 1+140 °$
$1000 ° =360 ° times 2+280 °$
$2000 ° =360 ° times 5+200 °$
따라서 $alpha$의 값 중 가장 큰 값은 $280$이다.""",
    5: """각 $theta$를 나타내는 동경과 각 $3 theta$를 나타내는 동경이 $y$축에 대하여 대칭이므로
$theta +3 theta =2n pi + pi$ ($n$은 정수) ∴ $theta = {2n+1} over {4} pi$
$0< theta < pi$이므로
$n=0$일 때 $theta = {pi} over {4}$, $n=1$일 때 $theta = {3} over {4} pi$
따라서 모든 $theta$의 값의 합은
${pi} over {4} + {3} over {4} pi = pi$""",
    6: """직원뿔의 옆면의 전개도는 그림과 같다.
{fig image26 13896 10464}
점 $rm C$는 선분 $rm OB$의 중점이므로 $overline {rm OC} =10$
$overline {rm OA} =20$이고 $angle {rm OCA} =90 °$이므로 $cos ` ( angle {rm AOC} )= {10} over {20} = {1} over {2}$ ∴ $angle {rm AOC} = {pi} over {3}$
따라서 부채꼴의 중심각의 크기는 ${2} over {3} pi$이므로 호의 길이는
$20 times {2} over {3} pi = {40} over {3} pi$
밑면인 원의 반지름의 길이를 $r$라 하면 $2 pi r= {40} over {3} pi$ ∴ $r= {20} over {3}$""",
    7: """$a>0$이므로 원 $(x-2)^{2} +y^{2} =4$와 직선 $y=ax$는 그림과 같다.
{fig image27 10704 10296}
원의 둘레의 길이가 $4 pi$이고 잘린 두 호의 길이의 비가 $1:5$이므로 호 $rm OB$의 길이 $l$은
$l= {1} over {6} times 4 pi = {2} over {3} pi$
$angle {rm OAB} = theta$라 하면 $2 theta = {2} over {3} pi$ ∴ $theta = {pi} over {3}$
따라서 직선 $rm AB$의 기울기는 $tan LEFT ( pi - {pi} over {3} RIGHT ) = it-tan ` {pi} over {3} = it-sqrt {3}$""",
    8: """부채꼴의 반지름의 길이를 $r$, 호의 길이를 $l$이라 하면
${1} over {2} rl=4k^{2}$에서 $l= {8k^{2}} over {r}$
부채꼴의 둘레의 길이는 $2r+l=2r+ {8k^{2}} over {r}$
이때 $2r>0$, ${8k^{2}} over {r} >0$이므로 산술평균과 기하평균의 관계에 의하여
$2r+ {8k^{2}} over {r} ge 2 sqrt {2r times {8k^{2}} over {r}} =8 left| k right| = it-8k$ (∵ $k<0$)
(단, 등호는 $2r= {8k^{2}} over {r}$, 즉 $r= it-2k$일 때 성립)
따라서 부채꼴의 둘레의 길이의 최솟값은 $-8k$이다.""",
    9: """호 $rm AF$에 대한 원주각의 크기가 ${theta} over {2}$이므로 중심각의 크기는 $theta$, 즉 $angle {rm ACF} = theta$
또, $angle {rm DCE} = angle {rm ACF} = theta$이므로 부채꼴 $rm CDE$와 부채꼴 $rm CAF$의 넓이는 같다.
{fig image29 16272 10584}
원의 반지름의 길이를 $r$라 하면 부채꼴 $rm CDE$의 넓이는 ${1} over {2} r^{2} theta$이고, 색칠한 두 부분의 넓이가 같으므로 삼각형 $rm ABC$의 넓이는
${1} over {2} r^{2} theta + {1} over {2} r^{2} theta =r^{2} theta$
이때 $overline {rm AB}$가 원의 접선이므로 $angle {rm BAC} =90 °$이고 $overline {rm AB} =r tan ` theta$이다.
삼각형 $rm ABC$의 넓이는 ${1} over {2} times r times r tan ` theta =r^{2} theta$
∴ $tan ` theta =2 theta$""",
    11: """부채꼴의 반지름의 길이를 $r$, 호의 길이를 $l$, 넓이를 $S$라 하면
$2r+l=20$에서 $l=20-2r$ ($0<r<10$)
$S= {1} over {2} rl= {1} over {2} r(20-2r)= it-r^{2} +10r= it-(r-5)^{2} +25$
따라서 넓이가 최대일 때 반지름의 길이는 $5$이다.""",
    12: """{fig image30 8215 6396}
삼각형 $rm OAB$는 이등변삼각형이므로 선분 $rm AB$의 중점을 $rm M$이라 하면
$overline {rm OM} bot overline {rm AB}$, $overline {rm AM} = overline {rm BM} =2 sqrt {3}$
$angle {rm AOM} = theta$라 하면
$sin ` theta = {overline {rm AM}} over {overline {rm OA}} = {2 sqrt {3}} over {4} = {sqrt {3}} over {2}$이고, $0< theta < {pi} over {2}$이므로 $theta = {pi} over {3}$
부채꼴 $rm OAB$의 넓이를 $S_{1}$이라 하면
$S_{1} = {1} over {2} times 4^{2} times {2} over {3} pi = {16} over {3} pi$
삼각형 $rm OAB$의 넓이를 $S_{2}$라 하면
$S_{2} = {1} over {2} times 4 sqrt {3} times 4 cos ` {pi} over {3} =4 sqrt {3}$
따라서 구하는 넓이는
$S_{1} -S_{2} = {16} over {3} pi -4 sqrt {3} = {16 pi -12 sqrt {3}} over {3}$""",
    13: """그림과 같이 원의 둘레를 따라 회전하는 원 $rm O$의 반지름의 길이를 $r$라 하면
{fig image33 10896 7800}
$sin ` 60 ° = {r} over {20}$, $r=20 times {sqrt {3}} over {2} =10 sqrt {3}$
이때 원의 둘레의 길이 $l$은
$l=2 pi r=2 pi times 10 sqrt {3} =20 sqrt {3} pi$
따라서 한 바퀴를 도는 데 걸리는 시간은
$t= {20 sqrt {3} pi} over {10 pi} =2 sqrt {3}$""",
    16: """${1- tan ` theta} over {1+ tan ` theta} =2- sqrt {3}$에서 $1- tan ` theta =(2- sqrt {3} )(1+ tan ` theta )$
$(3- sqrt {3} ) tan ` theta = sqrt {3} -1$
$tan ` theta = {sqrt {3} -1} over {sqrt {3} ( sqrt {3} -1)} = {1} over {sqrt {3}}$
$tan ` theta = {1} over {sqrt {3}}$을 만족시키는 예각을 직각삼각형으로 나타내면 그림과 같으므로 $left| cos ` theta right| = {sqrt {3}} over {2}$
{fig image36 10416 7416}
그런데 $theta$가 제$3$사분면의 각이므로 $cos ` theta <0$에서 $cos ` theta = it- {sqrt {3}} over {2}$
∴ ${1} over {cos ` theta} = it- {2} over {sqrt {3}} = it- {2 sqrt {3}} over {3}$""",
    17: """$sin ` theta + cos ` theta = {1} over {2}$의 양변을 제곱하면
$1+2 sin ` theta cos ` theta = {1} over {4}$ ∴ $sin ` theta cos ` theta = it- {3} over {8}$
$tan ` theta = {sin ` theta} over {cos ` theta}$이므로
$tan ` theta LEFT ( {1} over {cos ` theta} + {1} over {sin ` theta tan ^{2} ` theta} RIGHT ) = {tan ` theta} over {cos ` theta} + {1} over {sin ` theta tan ` theta}$
$= {sin ` theta} over {cos ^{2} ` theta} + {cos ` theta} over {sin ^{2} ` theta} = {sin ^{3} ` theta + cos ^{3} ` theta} over {sin ^{2} ` theta cos ^{2} ` theta}$
$= {( sin ` theta + cos ` theta )(1- sin ` theta cos ` theta )} over {( sin ` theta cos ` theta )^{2}}$
$= {{1} over {2} times LEFT ( 1+ {3} over {8} RIGHT )} over {LEFT ( - {3} over {8} RIGHT )^{2}} = {44} over {9}$""",
    18: """이차방정식 $2x^{2} -x+k=0$의 두 근이 $sin ` theta$, $cos ` theta$이므로 근과 계수의 관계에 의하여
$sin ` theta + cos ` theta = {1} over {2}$ …… ㉠
$sin ` theta cos ` theta = {k} over {2}$ …… ㉡
㉠의 양변을 제곱하면 $1+2 sin ` theta cos ` theta = {1} over {4}$ ∴ $sin ` theta cos ` theta = it- {3} over {8}$
㉡에서 ${k} over {2} = it- {3} over {8}$ ∴ $k= it- {3} over {4}$
따라서 이차방정식은 $2x^{2} -x- {3} over {4} =0$, 즉 $8x^{2} -4x-3=0$
∴ $x= {1 +- sqrt {7}} over {4}$
그런데 $theta$가 제$2$사분면의 각이므로 $sin ` theta >0$, $cos ` theta <0$에서
$sin ` theta = {1+ sqrt {7}} over {4}$, $cos ` theta = {1- sqrt {7}} over {4}$
∴ $tan ` theta = {sin ` theta} over {cos ` theta} = {1+ sqrt {7}} over {1- sqrt {7}} = it- {4+ sqrt {7}} over {3}$""",
    19: """$cos ` ( pi + theta )= it-cos ` theta$, $sin LEFT ( {3} over {2} pi - theta RIGHT ) = it-cos ` theta$, $cos LEFT ( {3} over {2} pi - theta RIGHT ) = it-sin ` theta$, $tan ` ( pi + theta )= tan ` theta$, $sin ` ( pi - theta )= sin ` theta$이므로
(주어진 식)$= {- cos ` theta} over {cos ^{2} ` theta times (- cos ` theta )} + {- sin ` theta tan ^{2} ` theta} over {sin ` theta}$
$= {1} over {cos ^{2} ` theta} - tan ^{2} ` theta = {1- sin ^{2} ` theta} over {cos ^{2} ` theta} = {cos ^{2} ` theta} over {cos ^{2} ` theta} =1$""",
    20: """$theta$가 제$3$사분면의 각이므로 $sin ` theta <0$, $cos ` theta <0$
또, $sin ` ( pi - theta )= sin ` theta$, $cos ` (5 pi + theta )= cos ` ( pi + theta )= it-cos ` theta$이므로
(주어진 식)$= left| 1- sin ` theta right| + left| - cos ` theta right| - left| sin ` theta + cos ` theta right|$
$=(1- sin ` theta )- cos ` theta +( sin ` theta + cos ` theta )=1$""",
    21: """삼각형 $rm ABC$에서 $A+B+C= pi$이므로 $B+C= pi -A$이다.
ㄱ. $sin ` {B+C} over {2} = sin LEFT ( {pi} over {2} - {A} over {2} RIGHT ) = cos ` {A} over {2}$ (거짓)
ㄴ. $sin ` (B+C)= sin ` ( pi -A)= sin ` A$이므로 $sin ` A- sin ` (B+C)=0$ (참)
ㄷ. $cos ` (B+C)= cos ` ( pi -A)= it-cos ` A$이므로
$tan ^{2} ` A- {1} over {cos ^{2} ` (B+C)} = {sin ^{2} ` A} over {cos ^{2} ` A} - {1} over {cos ^{2} ` A} = {- cos ^{2} ` A} over {cos ^{2} ` A} = it-1$ (참)
따라서 옳은 것은 ㄴ, ㄷ이다.""",
    22: """$sin ^{2} ` {A} over {2} =1- cos ^{2} ` {A} over {2}$이므로 $sin ^{2} ` {A} over {2} +4 cos ` {A} over {2} =2$에서
$1- cos ^{2} ` {A} over {2} +4 cos ` {A} over {2} =2$, $cos ^{2} ` {A} over {2} -4 cos ` {A} over {2} +1=0$
∴ $cos ` {A} over {2} =2 +- sqrt {3}$
그런데 $cos ` {A} over {2} le 1$이므로 $cos ` {A} over {2} =2- sqrt {3}$
이때 $B+C= pi -A$이므로
$sin ` {B+C-2 pi} over {2} = sin ` {- pi -A} over {2} = sin LEFT ( - {pi} over {2} - {A} over {2} RIGHT ) = it-cos ` {A} over {2} = sqrt {3} -2$""",
    24: """정사각형의 한 변의 길이를 $2a$라 하면 삼각형 $rm ADQ$에서
$overline {rm AQ} = sqrt {(2a)^{2} +a^{2}} = sqrt {5} a$
같은 방법으로 $overline {rm AP} = sqrt {5} a$, $overline {rm PQ} = sqrt {2} a$
따라서 삼각형 $rm APQ$는 이등변삼각형이다. 그림과 같이 점 $rm A$에서 $overline {rm PQ}$에 내린 수선의 발을 $rm R$라 하면 점 $rm R$는 $overline {rm PQ}$의 중점이므로 $overline {rm PR} = {sqrt {2}} over {2} a$
{fig image38 8160 12336}
또, $angle {rm PAQ} =2 theta$이므로 $angle {rm APR} = {pi -2 theta} over {2} = {pi} over {2} - theta$
∴ $cos LEFT ( {pi} over {2} - theta RIGHT ) = {overline {rm PR}} over {overline {rm AP}} = {{sqrt {2}} over {2} a} over {sqrt {5} a} = {sqrt {10}} over {10}$""",
    25: """그림과 같이 원의 중심을 $rm O$라 하면 호 $rm BC$의 길이가 $r theta$이므로 $angle {rm BOC} = theta$
{fig image39 11112 9936}
따라서 $angle {rm BAC} = {1} over {2} theta$이고 $angle {rm BAD} = {1} over {4} theta$이다.
또, 이등변삼각형의 성질에 의하여 $angle {rm ADB} =90 °$이므로
${overline {rm BC}} over {overline {rm AB}} = {2 overline {rm BD}} over {overline {rm AB}} =2 sin ` ( angle {rm BAD} )=2 sin ` {theta} over {4}$""",
    26: """그림과 같이 외접하는 $5$개의 원의 중심을 연결하면 정오각형이므로 $angle {rm AOB} = {360 °} over {5} =72 °$
{fig image41 16152 16200}
외접하는 두 원의 중심을 각각 $rm A$, $rm B$라 하고 $overline {rm AB}$의 중점을 $rm M$이라 하면 $triangle {rm AOM}$과 $triangle {rm BOM}$이 서로 합동이므로 $angle {rm AOM} = {72 °} over {2} =36 °$
따라서 직각삼각형 $rm OAM$에서
$sin ` 36 ° = {overline {rm AM}} over {overline {rm OA}} = {r} over {r+2}$
$0.59= {r} over {r+2}$, $0.59r+1.18=r$
∴ $r= {1.18} over {0.41} =2.878 cdots$
따라서 소수 둘째 자리까지 구하면 $2.88$이다.""",
    27: """그림과 같이 점 $rm D$에서 $overline {rm AB}$에 내린 수선의 발을 $rm E$라 하자.
{fig image44 11952 10272}
$tan ` alpha = {overline {rm CD}} over {overline {rm BC}} = {overline {rm CD}} over {2} =k$이므로 $overline {rm CD} =2k$, $overline {rm AD} =2-2k$
직각삼각형 $rm BCD$에서 $overline {rm BD} = sqrt {2^{2} +(2k)^{2}} =2 sqrt {1+k^{2}}$
$angle {rm A} = {pi} over {4}$이므로 $triangle {rm ADE}$는 직각이등변삼각형이다.
∴ $overline {rm DE} = {overline {rm AD}} over {sqrt {2}} = sqrt {2} (1-k)$
따라서 직각삼각형 $rm BDE$에서
$sin LEFT ( {pi} over {4} - alpha RIGHT ) = {overline {rm DE}} over {overline {rm BD}} = {sqrt {2} (1-k)} over {2 sqrt {1+k^{2}}} = {1-k} over {sqrt {2+2k^{2}}}$""",
    28: """{fig image46 10104 13392}
$triangle {rm ADE}$에서 $sin ` 45 ° = {overline {rm AD}} over {overline {rm AE}}$ ∴ $overline {rm AD} =8 times {sqrt {2}} over {2} =4 sqrt {2}$
$triangle {rm ADF}$에서 $angle {rm DAF} =30 °$이므로
$tan ` 30 ° = {overline {rm DF}} over {overline {rm AD}}$ ∴ $overline {rm DF} =4 sqrt {2} times {sqrt {3}} over {3} = {4 sqrt {6}} over {3}$
따라서 삼각형 $rm ADF$의 넓이는
${1} over {2} times overline {rm AD} times overline {rm DF} = {1} over {2} times 4 sqrt {2} times {4 sqrt {6}} over {3} = {16 sqrt {3}} over {3}$""",
    29: """그림과 같이 정사각형의 꼭짓점을 $rm D$, $rm E$, $rm F$, $rm G$라 하고 한 변의 길이를 $x$라 하자.
{fig image48 10584 7104}
$triangle {rm CEF}$에서 $tan ` 30 ° = {x} over {overline {rm EC}}$ ∴ $overline {rm EC} = sqrt {3} x$
$triangle {rm BDG}$에서 $tan ` 60 ° = {x} over {overline {rm BD}}$ ∴ $overline {rm BD} = {sqrt {3}} over {3} x$
이때 $overline {rm BD} + overline {rm DE} + overline {rm EC} =2$이므로
${sqrt {3}} over {3} x+x+ sqrt {3} x=2$ ∴ $x= {6} over {4 sqrt {3} +3} = {2(4 sqrt {3} -3)} over {13}$""",
    30: """처음 사람의 위치를 $rm A$, 산을 향해 $200 rm m$ 이동한 후의 사람의 위치를 $rm B$, 산 정상을 $rm P$, 점 $rm P$에서 $overline {rm AB}$의 연장선에 내린 수선의 발을 $rm C$라 하고, $overline {rm BC} =x`rm m$라 하자.
{fig image49 13440 9312}
$tan ` 30 ° = {h} over {200+x}$이므로 ${1} over {sqrt {3}} = {h} over {200+x}$ ∴ $h= {200+x} over {sqrt {3}}$ …… ㉠
$tan ` 60 ° = {h} over {x}$이므로 $sqrt {3} = {h} over {x}$ ∴ $x= {h} over {sqrt {3}}$ …… ㉡
㉡을 ㉠에 대입하면 $sqrt {3} h=200+ {h} over {sqrt {3}}$, $3h=200 sqrt {3} +h$
∴ $h=100 sqrt {3} =100 times 1.73=173$""",
    31: """$alpha = {pi} over {42}$에서 $21 alpha = {pi} over {2}$이므로
$20 alpha = {pi} over {2} - alpha$, $19 alpha = {pi} over {2} -2 alpha$, $cdots$, $11 alpha = {pi} over {2} -10 alpha$
$sin ` alpha cos ` 20 alpha = sin ` alpha cos LEFT ( {pi} over {2} - alpha RIGHT ) = sin ^{2} ` alpha$
$sin ` 2 alpha cos ` 19 alpha = sin ` 2 alpha cos LEFT ( {pi} over {2} -2 alpha RIGHT ) = sin ^{2} ` 2 alpha$
$vdots$
$sin ` 10 alpha cos ` 11 alpha = sin ` 10 alpha cos LEFT ( {pi} over {2} -10 alpha RIGHT ) = sin ^{2} ` 10 alpha$
$sin ` 11 alpha cos ` 10 alpha = sin LEFT ( {pi} over {2} -10 alpha RIGHT ) cos ` 10 alpha = cos ^{2} ` 10 alpha$
$vdots$
$sin ` 20 alpha cos ` alpha = sin LEFT ( {pi} over {2} - alpha RIGHT ) cos ` alpha = cos ^{2} ` alpha$
∴ (주어진 식)
$= sin ^{2} ` alpha + it CDOTS it + sin ^{2} ` 10 alpha + cos ^{2} ` 10 alpha + it CDOTS it + cos ^{2} ` alpha$
$=( sin ^{2} ` alpha + cos ^{2} ` alpha )+ it CDOTS it +( sin ^{2} ` 10 alpha + cos ^{2} ` 10 alpha )=10$""",
    32: """${x} over {x-1} =t$로 놓으면 $x= {t} over {t-1}$이므로 $f(t)= {t-1} over {t} =1- {1} over {t}$
∴ $f LEFT ( {1} over {cos ^{2} ` theta} RIGHT ) =1- cos ^{2} ` theta = sin ^{2} ` theta$""",
    33: """$12 sin ` theta _{1} +14 sin ` theta _{2} -16 cos ` theta _{3} -26 cos ` theta _{4}$
$=12 sin ` theta _{1} +14 sin ` ( pi + theta _{1} )-16 cos LEFT ( {pi} over {2} + theta _{1} RIGHT ) -26 cos LEFT ( {3} over {2} pi - theta _{1} RIGHT )$
$=12 sin ` theta _{1} -14 sin ` theta _{1} +16 sin ` theta _{1} +26 sin ` theta _{1}$
$=40 sin ` theta _{1} =8$
에서 $sin ` theta _{1} = {1} over {5} =0.2$이므로 $theta _{1} =d$
한편, $angle {rm P_{2} rm OP_{4}} = LEFT ( {3} over {2} pi -d RIGHT ) -( pi +d)= {pi} over {2} -2d$이므로 부채꼴 $rm OP_{2} rm P_{4}$의 넓이는
${1} over {2} times 1^{2} times LEFT ( {pi} over {2} -2d RIGHT ) = {pi} over {4} -d$
[참고] $cos LEFT ( {3} over {2} pi - theta _{1} RIGHT ) = cos LEFT { pi + LEFT ( {pi} over {2} - theta _{1} RIGHT ) RIGHT } = it-cos LEFT ( {pi} over {2} - theta _{1} RIGHT ) = it-sin ` theta _{1}$""",
}
T = {
    15: [("부채꼴 $OAB$의", "부채꼴 $rm OAB$의")],
    35: [("점을 $P$ $(a", "점을 $rm P it (a")],
    3: [("ㄴ. ${7} over {3} pi = {7} over {3} pi times", "ㄴ. ${7} over {4} pi = {7} over {4} pi times"), ("$-460 ° =360 ° times (-2) +260 °$\n이므로", "$-460 ° =360 ° times (-2) +260 °$이므로")],
    4: [("${theta} over {3}$의 동경이 존재하는", "각 ${theta} over {3}$를 나타내는 동경이 존재하는"), ("${theta} over {3}$의 동경이 존재할", "각 ${theta} over {3}$를 나타내는 동경이 존재할"), ("사분면은 제$2$, $3$, $4$사분면이다", "사분면은 제$2$사분면, 제$3$사분면, 제$4$사분면이다")],
    38: [("$sin ` theta + cos ` theta >0$ 또는 $sin ` theta + cos ` theta <0$이다. (거짓)", "$sin ` theta + cos ` theta$의 값의 부호는 알 수 없다. (거짓)")],
}
CONCEPT = [("일반각과 호도법", """
*일반각
시초선 $rm OX$와 동경 $rm OP$가 나타내는 한 각의 크기를 $alpha °$라 할 때, 동경 $rm OP$가 나타내는 일반각 $theta$는⏎   $theta =360 ° times n+ alpha °$ (단, $n$은 정수)
{figs tf8_c1}

*사분면의 각 ($n$은 정수)
⑴ 제$1$사분면의 각: $2n pi < theta <2n pi + {pi} over {2}$
⑵ 제$2$사분면의 각: $2n pi + {pi} over {2} < theta <2n pi + pi$
⑶ 제$3$사분면의 각: $2n pi + pi < theta <2n pi + {3} over {2} pi$
⑷ 제$4$사분면의 각: $2n pi + {3} over {2} pi < theta <2n pi +2 pi$

*호도법
반지름의 길이와 호의 길이가 같은 부채꼴의 중심각의 크기를 $1$라디안이라 하고, 이것을 단위로 각의 크기를 나타내는 방법을 호도법이라 한다.⏎   $1$라디안$= {180 °} over {pi}$, $1 ° = {pi} over {180}$라디안
"""), ("부채꼴과 두 동경의 위치 관계", """
*부채꼴의 호의 길이와 넓이
반지름의 길이가 $r$, 중심각의 크기가 $theta$(라디안)인 부채꼴의 호의 길이를 $l$, 넓이를 $S$라 하면⏎   $l=r theta$, $S= {1} over {2} r^{2} theta = {1} over {2} rl$
{figs tf8_c2}

*두 동경의 위치 관계
두 각 $alpha$, $beta$를 나타내는 두 동경의 위치에 따라 (단, $n$은 정수)
⑴ 일치한다: $alpha - beta =2n pi$
⑵ 일직선 위에 있고 방향이 반대이다: $alpha - beta =2n pi + pi$
⑶ $x$축에 대하여 대칭이다: $alpha + beta =2n pi$
⑷ $y$축에 대하여 대칭이다: $alpha + beta =2n pi + pi$
⑸ 직선 $y=x$에 대하여 대칭이다: $alpha + beta =2n pi + {pi} over {2}$
⑹ 직선 $y= it-x$에 대하여 대칭이다: $alpha + beta =2n pi + {3} over {2} pi$
"""), ("삼각함수의 정의", """
*삼각함수의 정의
중심이 원점 $rm O$이고 반지름의 길이가 $r$인 원 위의 점 $rm P it (x,~y)$에 대하여 동경 $rm OP$가 나타내는 각의 크기를 $theta$라 하면⏎   $sin ` theta = {y} over {r}$, $cos ` theta = {x} over {r}$, $tan ` theta = {y} over {x}$ ($x!=0$)
{figs tf8_c3 tf8_c4}

*삼각함수 사이의 관계
⑴ $tan ` theta = {sin ` theta} over {cos ` theta}$
⑵ $sin ^{2} ` theta + cos ^{2} ` theta =1$
⑶ $1+ tan ^{2} ` theta = {1} over {cos ^{2} ` theta}$

*[참고] 삼각함수의 역수
$csc ` theta = {1} over {sin ` theta}$, $sec ` theta = {1} over {cos ` theta}$, $cot ` theta = {1} over {tan ` theta}$
"""), ("삼각함수의 성질", """
*$2n pi + theta$, $- theta$의 삼각함수 (단, $n$은 정수)
⑴ $sin ` (2n pi + theta )= sin ` theta$, $cos ` (2n pi + theta )= cos ` theta$,⏎   $tan ` (2n pi + theta )= tan ` theta$
⑵ $sin ` (- theta )= it-sin ` theta$, $cos ` (- theta )= cos ` theta$, $tan ` (- theta )= it-tan ` theta$

*$pi +- theta$의 삼각함수
⑴ $sin ` ( pi + theta )= it-sin ` theta$, $cos ` ( pi + theta )= it-cos ` theta$,⏎   $tan ` ( pi + theta )= tan ` theta$
⑵ $sin ` ( pi - theta )= sin ` theta$, $cos ` ( pi - theta )= it-cos ` theta$,⏎   $tan ` ( pi - theta )= it-tan ` theta$

*${pi} over {2} +- theta$의 삼각함수
⑴ $sin LEFT ( {pi} over {2} + theta RIGHT ) = cos ` theta$, $cos LEFT ( {pi} over {2} + theta RIGHT ) = it-sin ` theta$,⏎   $tan LEFT ( {pi} over {2} + theta RIGHT ) = it- {1} over {tan ` theta}$
⑵ $sin LEFT ( {pi} over {2} - theta RIGHT ) = cos ` theta$, $cos LEFT ( {pi} over {2} - theta RIGHT ) = sin ` theta$,⏎   $tan LEFT ( {pi} over {2} - theta RIGHT ) = {1} over {tan ` theta}$
""")]
TITLE = "8. 삼각함수"
ORDER = [2, 3, 4, 1, 5, 10, 11, 8, 7, 9, 12, 15, 14, 6, 13, 34, 35, 38, 16, 17, 39, 40, 32, 18, 23, 19, 20, 36, 21, 22, 37, 24, 28, 29, 30, 25, 26, 27, 31, 33]
TYPES = [("일반각과 사분면의 각", 1, 3), ("두 동경의 위치 관계", 4, 5), ("부채꼴의 호의 길이와 넓이", 6, 8), ("부채꼴의 호의 길이와 넓이의 활용", 9, 12), ("원뿔과 부채꼴", 13, 15), ("삼각함수의 정의와 값의 부호", 16, 18),
         ("삼각함수 사이의 관계", 19, 23), ("삼각함수와 이차방정식", 24, 25), ("삼각함수의 성질", 26, 31), ("삼각비의 도형에의 활용", 32, 35)]
STEP3 = (36, 40)
FIG = {"image25": "tf8_q06", "image28": "tf8_q09", "image31": "tf8_q12", "image32": "tf8_q13", "image34": "tf8_q14", "image35": "tf8_q15", "image37": "tf8_q24", "image40": "tf8_q25", "image42": "tf8_q26", "image43": "tf8_q27",
       "image45": "tf8_q28", "image47": "tf8_q29", "image50": "tf8_q33"}
