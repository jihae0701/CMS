# p75 Ⅱ-1 집합 중단원 학습 점검 05~11, p92 Ⅱ-2 명제 05~11
P = []
def add(src, items, ans, sol): P.append({'src': src, 'items': items, 'ans': ans, 'sol': sol})
CH = lambda *a: ('ch', list(a))

add('75쪽 05', [('p', "두 집합 $A$, $B$에 대하여"), ('center', "$A= LEFT { 5,~6,~7,~8,~9,~10 RIGHT }$"),
    ('center', "$A cup B= LEFT { 3,~5,~6,~7,~8,~9,~10 RIGHT }$"), ('center', "$A cap B= LEFT { 6,~9 RIGHT }$"), ('c', "일 때, 집합 $B$를 구하시오.")],
    "$B= LEFT { 3,~6,~9 RIGHT }$",
    ["$B-A=(A cup B)-A= LEFT { 3 RIGHT }$이고 $A cap B= LEFT { 6,~9 RIGHT }$이므로",
     "$B=(B-A) cup (A cap B)= LEFT { 3,~6,~9 RIGHT }$"])

add('75쪽 06', [('p', "전체집합 $U$의 세 부분집합"), ('center', "$A= LEFT { 0,~1,~2 RIGHT }$"),
    ('center', "$B= LEFT { b left| b=x+1,~x in A RIGHT }$"), ('center', "$C= LEFT { c left| c=x-y,~x in A,~y in A RIGHT }$"),
    ('c', "에 대하여 집합 $(C cap A^{∁} ) cup B$를 구하시오.")],
    "$LEFT { -2,~-1,~1,~2,~3 RIGHT }$",
    ["$B= LEFT { 1,~2,~3 RIGHT }$, $C= LEFT { -2,~-1,~0,~1,~2 RIGHT }$",
     "$C cap A^{∁} =C-A= LEFT { -2,~-1 RIGHT }$이므로",
     "$(C cap A^{∁} ) cup B= LEFT { -2,~-1,~1,~2,~3 RIGHT }$"])

add('75쪽 07', [('p', "세 집합 $A$, $B$, $C$에 대하여 다음이 성립함을 벤 다이어그램을 이용하여 보이시오."),
    ('center', "$C-(A cap B)=(C-A) cup (C-B)$")],
    "풀이 참조",
    ["좌변 $C-(A cap B)$는 집합 $C$에서 $A cap B$의 부분을 뺀 것이므로 $C$ 중에서 $A$와 $B$에 동시에 속하는 부분을 제외한 영역이다.",
     "우변에서 $C-A$는 $C$ 중 $A$ 밖의 영역, $C-B$는 $C$ 중 $B$ 밖의 영역이므로 $(C-A) cup (C-B)$는 $C$ 중에서 $A$ 밖이거나 $B$ 밖인 영역, 즉 $A$와 $B$에 동시에 속하는 부분을 제외한 영역이다.",
     "벤 다이어그램에서 두 영역이 일치하므로 $C-(A cap B)=(C-A) cup (C-B)$",
     "(참고) $C-(A cap B)=C cap (A cap B)^{∁} =C cap (A^{∁} cup B^{∁} )=(C cap A^{∁} ) cup (C cap B^{∁} )=(C-A) cup (C-B)$"])

add('75쪽 08', [('p', "전체집합 $U$의 두 부분집합 $A$, $B$에 대하여"), ('center', "$n(U)=120$, $n(A)=83$"),
    ('center', "$n(B)=70$, $n(A^{∁} cap B^{∁} )=7$"), ('c', "일 때, $n(A cap B)$를 구하시오.")],
    "$40$",
    ["$n(A^{∁} cap B^{∁} )=n((A cup B)^{∁} )=7$이므로 $n(A cup B)=120-7=113$",
     "$n(A cap B)=n(A)+n(B)-n(A cup B)=83+70-113=40$"])

add('75쪽 09', [('p', "전체집합 $U$의 두 부분집합 $A$, $B$에 대하여 $A cap B=A$일 때, 다음 보기 중 항상 옳은 것을 모두 고르시오."),
    ('box', ["ㄱ. $A subset B$　　　ㄴ. $A^{∁} subset B^{∁}$", "ㄷ. $A cup B=U$　　ㄹ. $(A^{∁} cup B)^{∁} = emptyset$"])],
    "ㄱ, ㄹ",
    ["$A cap B=A$이므로 $A subset B$ … ㄱ (참)",
     "ㄴ. $A subset B$이면 $B^{∁} subset A^{∁}$이므로 $A^{∁} subset B^{∁}$은 항상 옳지는 않다. (거짓)",
     "ㄷ. $A cup B=B$이므로 $B != U$이면 성립하지 않는다. (거짓)",
     "ㄹ. $(A^{∁} cup B)^{∁} =A cap B^{∁} =A-B= emptyset$ (참)",
     "따라서 항상 옳은 것은 ㄱ, ㄹ이다."])

add('75쪽 10', [('p', "두 집합"), ('center', "$A= LEFT { 1,~5 RIGHT }$, $B= LEFT { 1,~2,~4,~5,~10,~20 RIGHT }$"),
    ('c', "에 대하여 $A cap X=A$, $B cup X=B$를 만족시키는 집합 $X$의 개수를 구하시오.")],
    "$16$",
    ["$A cap X=A$에서 $A subset X$, $B cup X=B$에서 $X subset B$이므로 $A subset X subset B$",
     "$X$는 $1$, $5$를 반드시 원소로 갖는 $B$의 부분집합이므로 그 개수는 $2^{6-2} =16$"])

add('75쪽 11', [('p', "수지네 반 학생 $30$명을 대상으로 두 선택 과목 A, B에 대한 선호도를 조사한 결과 과목 A를 선호하는 학생이 $14$명, 과목 B를 선호하는 학생이 $19$명이었다. 두 과목을 모두 선호하는 학생이 $x$명일 때, $x$의 최댓값과 최솟값을 구하시오.")],
    "최댓값 $14$, 최솟값 $3$",
    ["과목 A, B를 선호하는 학생의 집합을 각각 $A$, $B$라 하면 $x=n(A cap B)=14+19-n(A cup B)=33-n(A cup B)$",
     "$n(A cup B)$는 $A subset B$일 때 최소 $19$, $A cup B$가 전체일 때 최대 $30$이므로",
     "$x$의 최댓값은 $33-19=14$, 최솟값은 $33-30=3$"])

add('92쪽 05', [('p', "전체집합 $U$에 대하여 세 조건 $p$, $q$, $r$의 진리집합을 각각 $P$, $Q$, $R$라고 하자. $P$, $Q$, $R$ 사이의 포함 관계가 다음 벤 다이어그램과 같을 때, 보기 중 참인 것을 고르시오."),
    ('fig', 'f_p92_05'), ('box', ["ㄱ. $p`` rarrow ``q$", "ㄴ. $sim q`` rarrow ``sim r$", "ㄷ. $sim r`` rarrow ``p$"])],
    "ㄴ",
    ["벤 다이어그램에서 $R subset (P cap Q)$이고, $P$와 $Q$ 사이에는 포함 관계가 없다.",
     "ㄱ. $P subset Q$가 아니므로 거짓",
     "ㄴ. $R subset Q$이므로 $Q^{∁} subset R^{∁}$, 즉 $sim q`` rarrow ``sim r$는 참",
     "ㄷ. $R^{∁} subset P$가 아니므로 거짓",
     "따라서 참인 것은 ㄴ이다."])

add('92쪽 06', [('p', "다음 명제의 부정을 말하고, 그 참, 거짓을 판별하시오."),
    ('c', "(1) 모든 실수 $x$에 대하여 $x^{2} -4x+6>0$이다."), ('c', "(2) 어떤 실수 $x$에 대하여 $(x-3)^{2} <0$이다.")],
    "풀이 참조",
    ["(1) 부정: 어떤 실수 $x$에 대하여 $x^{2} -4x+6 leq 0$이다.",
     "$x^{2} -4x+6=(x-2)^{2} +2>0$이므로 부정은 거짓이다.",
     "(2) 부정: 모든 실수 $x$에 대하여 $(x-3)^{2} geq 0$이다.",
     "실수의 제곱은 $0$ 이상이므로 부정은 참이다."])

add('92쪽 07', [('p', "다음 명제가 참이 되도록 하는 실수 $k$의 값의 범위를 구하시오."),
    ('box', ["$x leq 2k$이면 $2x+7>5x-17$이다."])],
    "$k<4$",
    ["$2x+7>5x-17$에서 $x<8$",
     "$P= LEFT { x left| x leq 2k RIGHT }$, $Q= LEFT { x left| x<8 RIGHT }$라 하면 명제가 참이려면 $P subset Q$",
     "$2k<8$이므로 $k<4$"])

add('92쪽 08', [('p', "두 조건"), ('center', "$p$:$x<a$, $q$:$-5<x<6$"),
    ('c', "에 대하여 $p$는 $q$이기 위한 필요조건일 때, 실수 $a$의 최솟값을 구하시오.")],
    "$6$",
    ["$p$가 $q$이기 위한 필요조건이므로 $q`` rarrow ``p$가 참, 즉 $Q subset P$",
     "$LEFT { x left| -5<x<6 RIGHT } subset LEFT { x left| x<a RIGHT }$이므로 $a geq 6$",
     "따라서 $a$의 최솟값은 $6$"])

add('92쪽 09', [('p', "세 조건"), ('center', "$p$:$x^{2} +y^{2} =0$"), ('center', "$q$:$x=0$ 또는 $y=0$"), ('center', "$r$:$x^{2} +y^{2} geq 0$"),
    ('c', "에 대하여 다음 보기 중 옳은 것을 모두 고르시오."),
    ('box', ["ㄱ. $q$는 $p$이기 위한 필요조건이다.", "ㄴ. $p$는 $r$이기 위한 충분조건이다.", "ㄷ. $q$는 $r$이기 위한 필요조건이다."])],
    "ㄱ, ㄴ",
    ["$p$:$x=0$이고 $y=0$, $r$:모든 실수 $x$, $y$에 대하여 성립한다.",
     "ㄱ. $p`` rarrow ``q$가 참이므로 $q$는 $p$이기 위한 필요조건이다. (참)",
     "ㄴ. $p`` rarrow ``r$가 참이므로 $p$는 $r$이기 위한 충분조건이다. (참)",
     "ㄷ. $x=1$, $y=1$이면 $r$는 참이지만 $q$는 거짓이므로 $r`` rarrow ``q$는 거짓이다. (거짓)",
     "따라서 옳은 것은 ㄱ, ㄴ이다."])

add('92쪽 10', [('p', "$a$, $b$가 실수일 때, 부등식 $LEFT | a RIGHT | + LEFT | b RIGHT | geq LEFT | a+b RIGHT |$가 성립함을 증명하시오.")],
    "풀이 참조",
    ["$( LEFT | a RIGHT | + LEFT | b RIGHT | )^{2} - LEFT | a+b RIGHT | ^{2} =a^{2} +2 LEFT | ab RIGHT | +b^{2} -(a^{2} +2ab+b^{2} )=2( LEFT | ab RIGHT | -ab)$",
     "$LEFT | ab RIGHT | geq ab$이므로 $( LEFT | a RIGHT | + LEFT | b RIGHT | )^{2} geq LEFT | a+b RIGHT | ^{2}$",
     "$LEFT | a RIGHT | + LEFT | b RIGHT | geq 0$, $LEFT | a+b RIGHT | geq 0$이므로 $LEFT | a RIGHT | + LEFT | b RIGHT | geq LEFT | a+b RIGHT |$",
     "(등호는 $LEFT | ab RIGHT | =ab$, 즉 $ab geq 0$일 때 성립한다.)"])

add('92쪽 11', [('p', "다음 그림과 같이 지름의 길이가 $5 sqrt {2}$인 원에 가로의 길이가 $x$, 세로의 길이가 $y$인 직사각형이 내접할 때, 직사각형의 넓이 $xy$의 최댓값을 구하시오."),
    ('fig', 'f_p92_11')],
    "$25$",
    ["직사각형의 대각선은 원의 지름이므로 $x^{2} +y^{2} =(5 sqrt {2} )^{2} =50$",
     "$x>0$, $y>0$이므로 산술평균과 기하평균의 관계에 의하여 $x^{2} +y^{2} geq 2xy$",
     "$50 geq 2xy$, $xy leq 25$ (등호는 $x=y=5$일 때)",
     "따라서 $xy$의 최댓값은 $25$"])
