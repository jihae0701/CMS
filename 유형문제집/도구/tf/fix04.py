# -*- coding: utf-8 -*-
"""TF 대수 실전 4단원 '지수' 고침표 (2026-12-24)."""
V = 3
BOGIPIC = "image2"
FIX = {}


def move(it):
    pass


ANS = {3: "ㄱ, ㄷ", 4: "ㄴ", 6: "ㄱ, ㄴ, ㄹ, ㅁ", 24: "$C<A<B$", 25: "$sqrt {3 sqrt {2}}$", 44: "$2^{{2} over {3}}$배"}
_same = lambda t: t
ASK = {n: _same for n in (3, 4, 6, 24, 25, 44)}
R3 = lambda x: "root {3} of {%s}" % x

STEMF = {
    2: "세 집합 $A= LEFT { x left| x RIGHT .$는 $9$의 제곱근$rbrace$, X",
    3: """다음 거듭제곱근에 대한 설명 중 옳은 것만을 [보기]에서 있는 대로 고르시오. (단, $n$은 $2$ 이상의 자연수)
[[bogi
ㄱ. $n$이 홀수일 때, 실수 $a$의 $n$제곱근 중 실수인 것은 $1$개이다.
ㄴ. $n$이 짝수일 때, 실수 $a$의 $n$제곱근 중 실수인 것은 $root {n} of {a}$, $- root {n} of {a}$이다.
ㄷ. $n$이 홀수일 때, $-6$의 $n$제곱근 중 실수인 것은 $root {n} of {-6}$이다.
ㄹ. $n$이 짝수일 때, $-4$의 $n$제곱근 중 실수인 것은 $2$개이다.
]]""",
    12: "$a>0$, $a!=1$일 때, ${root {4} of {a}} over {sqrt {root {3} of {a sqrt {a}}}} =a^{k}$을 만족시키는 실수 $k$의 값을 구하시오.",
    4: """[보기]에서 옳은 것만을 있는 대로 고르시오.
[[bogi
ㄱ. $root {3} of {5} times root {4} of {5} = root {7} of {5}$
ㄴ. $root {3} of {- sqrt {64}} = it-2$
ㄷ. $root {3} of {root {5} of {8}} = root {15} of {2}$
ㄹ. ${root {3} of {-25}} over {root {3} of {-2}} = sqrt {-{25} over {2}}$
ㅁ. $LEFT ( root {3} of {7} times {1} over {sqrt {7}} RIGHT )^{6} =7$
]]""",
    6: """[보기]에서 옳은 것만을 있는 대로 고르시오.
[[bogi
ㄱ. $root {3} of {2} times root {3} of {4} =2$
ㄴ. $root {3} of {2 ` root {3} of {64}} =2$
ㄷ. $LEFT ( root {3} of {5} times {1} over {sqrt {5}} RIGHT )^{6} =5$
ㄹ. $sqrt {2 ` root {3} of {4}} div root {3} of {4 sqrt {2}} =1$
ㅁ. ${root {6} of {27} times root {12} of {9}} over {root {6} of {81}} =1$
]]""",
    10: """$x>0$일 때, 다음 식을 간단히 하시오.
=$root {3} of {{root {4} of {x}} over {sqrt {x}}} times root {4} of {{sqrt {x}} over {root {3} of {x}}} times sqrt {{root {3} of {x}} over {root {4} of {x}}}$""",
    24: "세 수 $A= root {4} of {sqrt {5}}$, $B= root {3} of {2}$, $C= sqrt {root {3} of {3}}$의 대소 관계를 부등호를 사용하여 나타내시오.",
    25: "다섯 개의 수 $sqrt {3 sqrt {2}}$, $sqrt {3 ` root {3} of {2}}$, $sqrt {2 ` root {3} of {3}}$, $root {3} of {2 sqrt {3}}$, $root {3} of {3 sqrt {2}}$ 중에서 가장 큰 수를 구하시오.",
    39: "세 양수 $a$, $b$, $c$에 대하여\n=$a^{x} =5$, $(ab)^{y} =5^{2}$, $(abc)^{z} =5^{3}$\n일 때, $5^{{3} over {z} - {2} over {y} - {1} over {x}}$의 값을 $a$, $b$, $c$로 나타내시오.",
    44: """다음은 어느 인터넷 사이트의 지도 상단에 있는 버튼의 기능을 설명한 것이다.
[[cond
(가) 확대 버튼을 한 번 클릭할 때마다 지도가 $a$배로 확대되고, $3$번 클릭하면 클릭 전의 $2$배로 확대된다.
(나) 축소 버튼을 한 번 클릭할 때마다 지도가 ${1} over {b}$배로 축소되고, $3$번 클릭하면 클릭 전의 ${1} over {2}$배로 축소된다.
]]
이때 확대 버튼을 $4$번, 축소 버튼을 $2$번 클릭하면 클릭 전의 지도의 몇 배가 되는지 구하시오.""",
    45: """그림과 같이 한 변의 길이가 $90$인 정사각형을 네 개의 직사각형으로 나누고 각각의 넓이를 $A$, $B$, $C$, $D$라 하면
=$A=2^{a} times 3^{b}$, $B=2^{a-1} times 3^{b+1}$
=$C=2^{2a-1} times 3^{b}$, $D=2^{a+1} times 3^{b+1}$
이다. 이때 $A$의 값을 구하시오. (단, $a$, $b$는 정수)
{fig image5 9163 8587}""",
}
STEMF[2] = "$9$의 제곱근의 집합을 $A$, $8$의 세제곱근 중 실수인 것의 집합을 $B$, $16$의 네제곱근의 집합을 $C$라 할 때, $n(A)+n(B cap C)$의 값을 구하시오."
SOLF = {
    4: """ㄱ. $root {3} of {5} times root {4} of {5} =5^{{1} over {3} + {1} over {4}} =5^{{7} over {12}}$ (거짓)
ㄴ. $root {3} of {- sqrt {64}} = root {3} of {-8} = root {3} of {(-2)^{3}} = it-2$ (참)
ㄷ. $root {3} of {root {5} of {8}} =8^{{1} over {15}} =(2^{3} )^{{1} over {15}} =2^{{1} over {5}} = root {5} of {2}$ (거짓)
ㄹ. (좌변)$= root {3} of {{-25} over {-2}} = LEFT ( {25} over {2} RIGHT )^{{1} over {3}}$은 실수이고, (우변)$= {5} over {sqrt {2}} i$는 허수이므로
${root {3} of {-25}} over {root {3} of {-2}} != sqrt {-{25} over {2}}$ (거짓)
ㅁ. $LEFT ( root {3} of {7} times {1} over {sqrt {7}} RIGHT )^{6} =7^{2} times {1} over {7^{3}} = {1} over {7}$ (거짓)
따라서 옳은 것은 ㄴ이다.""",
    6: """ㄱ. $root {3} of {2} times root {3} of {4} = root {3} of {8} =2$ (참)
ㄴ. $root {3} of {2 ` root {3} of {64}} = root {3} of {2 times 4} = root {3} of {8} =2$ (참)
ㄷ. $LEFT ( root {3} of {5} times {1} over {sqrt {5}} RIGHT )^{6} =( root {3} of {5} )^{6} times LEFT ( {1} over {sqrt {5}} RIGHT )^{6}$
$=5^{2} times {1} over {5^{3}} = {1} over {5}$ (거짓)
ㄹ. $sqrt {2 ` root {3} of {4}} =(2^{{5} over {3}} )^{{1} over {2}} =2^{{5} over {6}}$, $root {3} of {4 sqrt {2}} =(2^{{5} over {2}} )^{{1} over {3}} =2^{{5} over {6}}$이므로
$sqrt {2 ` root {3} of {4}} div root {3} of {4 sqrt {2}} =1$ (참)
ㅁ. ${root {6} of {27} times root {12} of {9}} over {root {6} of {81}} = {3^{{1} over {2}} times 3^{{1} over {6}}} over {3^{{2} over {3}}} =1$ (참)
따라서 옳은 것은 ㄱ, ㄴ, ㄹ, ㅁ이다.""",
    9: """$a^{3} = LEFT ( root {3} of {2} - {1} over {root {3} of {2}} RIGHT )^{3}$
$=( root {3} of {2} )^{3} - LEFT ( {1} over {root {3} of {2}} RIGHT )^{3} -3 times root {3} of {2} times {1} over {root {3} of {2}} times LEFT ( root {3} of {2} - {1} over {root {3} of {2}} RIGHT )$
$=2- {1} over {2} -3a$
∴ $a^{3} +3a= {3} over {2}$""",
    10: """(주어진 식)
$= {root {3} of {root {4} of {x}}} over {root {3} of {sqrt {x}}} times {root {4} of {sqrt {x}}} over {root {4} of {root {3} of {x}}} times {sqrt {root {3} of {x}}} over {sqrt {root {4} of {x}}}$
$= {root {12} of {x}} over {root {6} of {x}} times {root {8} of {x}} over {root {12} of {x}} times {root {6} of {x}} over {root {8} of {x}} =1$""",
    12: """$sqrt {root {3} of {a sqrt {a}}} = LEFT { (a times a^{{1} over {2}} )^{{1} over {3}} RIGHT }^{{1} over {2}} =a^{{3} over {2} times {1} over {3} times {1} over {2}} =a^{{1} over {4}}$이므로
${root {4} of {a}} over {sqrt {root {3} of {a sqrt {a}}}} = {a^{{1} over {4}}} over {a^{{1} over {4}}} =1=a^{k}$
∴ $k=0$""",
    25: """$sqrt {3 sqrt {2}} =3^{{1} over {2}} times 2^{{1} over {4}} =(3^{6} times 2^{3} )^{{1} over {12}}$
$sqrt {3 ` root {3} of {2}} =3^{{1} over {2}} times 2^{{1} over {6}} =(3^{6} times 2^{2} )^{{1} over {12}}$
$sqrt {2 ` root {3} of {3}} =2^{{1} over {2}} times 3^{{1} over {6}} =(2^{6} times 3^{2} )^{{1} over {12}}$
$root {3} of {2 sqrt {3}} =2^{{1} over {3}} times 3^{{1} over {6}} =(2^{4} times 3^{2} )^{{1} over {12}}$
$root {3} of {3 sqrt {2}} =3^{{1} over {3}} times 2^{{1} over {6}} =(3^{4} times 2^{2} )^{{1} over {12}}$
이때 $3^{6} times 2^{3} >3^{6} times 2^{2} >2^{6} times 3^{2} >3^{4} times 2^{2} >2^{4} times 3^{2}$이므로 가장 큰 수는 $sqrt {3 sqrt {2}}$이다.""",
    43: """$a=6^{l}$ ($l$은 자연수), $b= root {m} of {12}$ ($m$은 $2$ 이상의 자연수)라 하면
$ab^{6} =6^{l} times ( root {m} of {12} )^{6} =(2 times 3)^{l} times (2^{2} times 3)^{{6} over {m}}$
$=2^{l+ {12} over {m}} times 3^{l+ {6} over {m}}$
$81c=2^{n} times 3^{4}$이므로 $l+ {6} over {m} =4$, $n=l+ {12} over {m}$
$l+ {6} over {m} =4$를 만족시키는 순서쌍 $(l,~m)$은 $(1,~2)$, $(2,~3)$, $(3,~6)$이고, 이때 $n$의 값은 각각 $7$, $6$, $5$이다.
따라서 자연수 $n$의 최솟값은 $5$이다.""",
    44: """클릭 전의 지도의 크기를 $A$라 하면
(가)에서 $A times a^{3} =2A$, $a^{3} =2$ ∴ $a=2^{{1} over {3}}$
(나)에서 $A times LEFT ( {1} over {b} RIGHT )^{3} = {1} over {2} A$, $b^{3} =2$ ∴ $b=2^{{1} over {3}}$
∴ $A times a^{4} times LEFT ( {1} over {b} RIGHT )^{2} =A times (2^{{1} over {3}} )^{4} times (2^{- {1} over {3}} )^{2}$
$=A times 2^{{4} over {3} - {2} over {3}} =2^{{2} over {3}} A$
따라서 확대 버튼을 $4$번, 축소 버튼을 $2$번 클릭한 지도는 클릭 전의 지도의 $2^{{2} over {3}}$배이다.""",
}
T = {
    2: [("$A= LEFT { 3,~-3 RIGHT }$", "$A= LEFT { it-3,~3 RIGHT }$"), ("$C= LEFT { 2,~-2,~2i,~-2i RIGHT }$", "$C= LEFT { it-2,~2,~-2i,~2i RIGHT }$")],
    3: [("$n$일 짝수일 때", "$n$이 짝수일 때"), ("$-4$, 의", "$-4$의")],
    5: [("에서 $x^{n}=a$", "일 때, 방정식 $x^{n}=a$"), ("의 $n$제곱근", "의 $n$제곱근")],
    13: [("DIV IDE", "div "), ("3^{{1} over {21}}", "3^{{1} over {12}}")],
    27: [("따라서 주어진 식을 간단히 하면${", "따라서 주어진 식을 간단히 하면 ${"), ("-1} over {2}$\n", "-1} over {2}$\n")][:1],
    32: [("$3x^{4} +3x^{3} +9x^{2} +x =x(3x^{2} +9x -8)+3x^{3} +9x =8$", "$3x^{4} +3x^{3} +9x^{2} +x=x(3x^{3} +9x-8)+3x^{3} +9x=8$")],
    33: [("$= {1} over {4} ( a^{{2} over {3}} +2 + a^{- {2} over {3}} )= {1} over {3} (", "$= {1} over {4} ( a^{{2} over {3}} +2 + a^{- {2} over {3}} )= {1} over {4} (")],
    41: [("로 나타낸 것을 구하시오. (단, $xyz !=0$)", "로 나타내시오. (단, $xyz!=0$)"), ("{1} over {z}} 9^{", "{1} over {z}} times 9^{")],
    46: [("$2$배 이므로", "$2$배이므로"), ("$ $(a>0)$", "$ ($a>0$)")],
    47: [("요리하는데", "요리하는 데"), ("$T= kS^{x}$($k$와 $x$는 양의 상수) 으로", "$T=kS^{x}$ ($k$와 $x$는 양의 상수)으로")],
}
CONCEPT = [("거듭제곱근", """
*거듭제곱근의 뜻
$n$이 $2$ 이상의 자연수일 때, $n$제곱하여 실수 $a$가 되는 수, 즉 방정식 $x^{n} =a$를 만족시키는 $x$를 $a$의 $n$제곱근이라 한다.

*실수 $a$의 $n$제곱근 중 실수인 것
⑴ $n$이 홀수일 때, $a$의 값에 관계없이 $root {n} of {a}$의 $1$개이다.
⑵ $n$이 짝수일 때⏎   $a>0$이면 $root {n} of {a}$, $- root {n} of {a}$의 $2$개이다.⏎   $a=0$이면 $0$의 $1$개이다.⏎   $a<0$이면 없다.

*거듭제곱근의 성질
$a>0$, $b>0$이고 $m$, $n$이 $2$ 이상의 자연수일 때
⑴ $( root {n} of {a} )^{n} =a$
⑵ $root {n} of {a} ` root {n} of {b} = root {n} of {ab}$
⑶ ${root {n} of {a}} over {root {n} of {b}} = root {n} of {{a} over {b}}$
⑷ $( root {n} of {a} )^{m} = root {n} of {a^{m}}$
⑸ $root {m} of {root {n} of {a}} = root {mn} of {a}$
⑹ $root {nk} of {a^{mk}} = root {n} of {a^{m}}$ (단, $k$는 자연수)
"""), ("지수의 확장과 지수법칙", """
*$0$ 또는 음의 정수인 지수
$a!=0$이고 $n$이 양의 정수일 때
⑴ $a^{0} =1$
⑵ $a^{-n} = {1} over {a^{n}}$

*유리수인 지수
$a>0$이고 $m$, $n$ ($n ge 2$)이 정수일 때
⑴ $a^{{1} over {n}} = root {n} of {a}$
⑵ $a^{{m} over {n}} = root {n} of {a^{m}}$

*지수법칙
$a>0$, $b>0$이고 $m$, $n$이 실수일 때
⑴ $a^{m} times a^{n} =a^{m+n}$
⑵ $a^{m} div a^{n} =a^{m-n}$
⑶ $(a^{m} )^{n} =a^{mn}$
⑷ $(ab)^{n} =a^{n} b^{n}$
⑸ $LEFT ( {a} over {b} RIGHT )^{n} = {a^{n}} over {b^{n}}$
""")]

TITLE = "4. 지수"
TYPES = [("거듭제곱근의 뜻과 성질", 1, 6), ("거듭제곱근의 계산", 7, 11), ("지수의 확장과 지수법칙", 12, 17), ("주어진 문자로 나타내기", 18, 23), ("거듭제곱근의 대소 비교", 24, 25),
         ("곱셈 공식을 이용한 식의 계산", 26, 28), ("거듭제곱의 합을 이용한 식의 값", 29, 37), ("밑이 다른 거듭제곱의 조건", 38, 42)]
STEP3 = (43, 47)
FIG = {"image5": "tf4_q45"}
