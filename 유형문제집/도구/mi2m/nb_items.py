# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 추가 39문항(목록 NB, 2026-12-31): 사용자가 올린 미적분Ⅱ 문제집에서 Level 2·3만 고름(교육청·평가원·수능 표시 문항 뺌).
번호는 그 책의 문항 번호. 책에는 짧은 답만 있어 해설은 새로 씀(답은 도구/mi2m/nb_check.py로 검산). 객관식은 단답형, 문제 그림은 draw_mi2m_nb.py.
python3 도구/mi2m/nb_items.py <나갈 NB.json>
"""
import sys, json

ITEMS = {}


def segs(h):
    return [["e" if i % 2 else "t", p] for i, p in enumerate(h.split("$")) if p]


def N(no, stem, ans, sol, box=None, bogi=None, pic=False):
    st = [{"segs": segs(p)} for p in stem]
    if box:
        st.append({"segs": [["box", [{"segs": segs(p)} for p in box]]]})
    if bogi:
        st.append({"segs": [["box", [{"segs": [["t", "보 기"]]}] + [{"segs": segs(p)} for p in bogi]]]})
    if pic:
        st.append({"segs": [["pic", "nb%d" % no, 12000, 9000]]})
    ITEMS[no] = dict(id="nb-%d" % no, no=no, group=None, stem=st, choices=None, ans=segs(ans), sol=[{"segs": segs(p)} for p in sol])


L = "lim _{n rarrow inf}"
SG = "sum _{n=1} ^{inf}"

# ================================================================ 1단원 수열의 극한
N(118, ["두 수열 $LEFT { a _{n} RIGHT }$, $LEFT { b _{n} RIGHT }$이 모든 자연수 $n$에 대하여 다음 조건을 만족시킬 때, $%s {a _{n}}$의 값을 구하시오." % L],
  "$3$",
  ["조건 (가)에서 $2+4+6+ cdots +2n=2 TIMES {n(n+1)} over {2} =n ^{2} +n$이므로",
   "$3n ^{2} +1< LEFT ( n ^{2} +n RIGHT ) a _{n}$, 즉 $a _{n} > {3n ^{2} +1} over {n ^{2} +n}$",
   "조건 (나)에서 $2a _{n} <6-b _{n}$이므로 $a _{n} < {6-b _{n}} over {2}$",
   "$therefore {3n ^{2} +1} over {n ^{2} +n} <a _{n} < {6-b _{n}} over {2}$",
   "이때 $%s {{3n ^{2} +1} over {n ^{2} +n}} =3$이고, 조건 (다)에서 $%s {{6-b _{n}} over {2}} = {6-0} over {2} =3$이므로" % (L, L),
   "수열의 극한의 대소 관계에 의하여 $%s {a _{n}} =3$" % L],
  box=["(가) $3n ^{2} +1< LEFT ( 2+4+6+ cdots +2n RIGHT ) a _{n}$", "(나) $b _{n} <6-2a _{n}$", "(다) $%s {b _{n}} =0$" % L])

N(167, ["함수 $f(x)= %s {{x ^{2n} -2} over {x ^{2n} +2}}$의 그래프와 직선 $mx-6y+m-2=0$이 서로 다른 두 점에서 만나도록 하는 정수 $m$의 개수를 구하시오. (단, $n$은 자연수이다.)" % L],
  "$6$",
  ["$left| x right| >1$일 때, $%s {x ^{2n}} = inf$이므로 $f(x)=1$" % L,
   "$left| x right| =1$일 때, $x ^{2n} =1$이므로 $f(x)= {1-2} over {1+2} = it - {1} over {3}$",
   "$left| x right| <1$일 때, $%s {x ^{2n}} =0$이므로 $f(x)= it -1$" % L,
   "직선 $mx-6y+m-2=0$에서 $y= {m} over {6} (x+1)- {1} over {3}$이므로 이 직선은 $m$의 값에 관계없이 점 $LEFT ( -1,~- {1} over {3} RIGHT )$을 지난다.",
   "이 점은 함수 $y=f(x)$의 그래프 위의 점이므로 이 점이 아닌 교점이 $1$개이어야 한다.",
   "(ⅰ) $m=0$일 때, 직선 $y= it - {1} over {3}$은 점 $LEFT ( 1,~- {1} over {3} RIGHT )$에서 한 번 더 만나므로 조건을 만족시킨다.",
   "(ⅱ) $m>0$일 때, 직선은 $x>-1$에서 $y>- {1} over {3}$, $x<-1$에서 $y<- {1} over {3}$이므로 $x>1$에서 $f(x)=1$인 부분과 만나야 한다.",
   "${m} over {6} (x+1)- {1} over {3} =1$에서 $x+1= {8} over {m}$이고, $x>1$이어야 하므로 ${8} over {m} >2$",
   "$therefore 0<m<4$",
   "(ⅲ) $m<0$일 때, ${m} over {6} (x+1)- {1} over {3} =1$에서 $x= {8} over {m} -1<-1$이므로 직선은 $x<-1$에서 $f(x)=1$인 부분과 항상 한 점에서 만난다.",
   "따라서 $-1<x<1$에서 $f(x)= it -1$인 부분과는 만나지 않아야 한다.",
   "${m} over {6} (x+1)- {1} over {3} = it -1$에서 $x+1= it - {4} over {m}$이고, $x<1$이면 만나므로 $- {4} over {m} geq 2$이어야 한다.",
   "$therefore -2 leq m<0$",
   "(ⅰ), (ⅱ), (ⅲ)에서 $-2 leq m<4$이므로 정수 $m$은 $-2,~-1,~0,~1,~2,~3$의 $6$개이다."])

N(185, ["한 변의 길이가 $2$인 정사각형이 주어졌을 때, [$1$단계]에서는 정사각형을 $9$등분하여 $9$개의 정사각형을 만들고, 그중 그림과 같이 색칠한 $4$개의 정사각형만 남기고 $5$개의 정사각형을 제거한다. [$2$단계]에서는 [$1$단계]에서 남은 정사각형을 각각 $9$등분하여 $9$개의 정사각형을 만들고, 그중 [$1$단계]와 같은 형태로 각각 $5$개의 정사각형을 제거한다. 이와 같은 과정을 한없이 반복할 때, [$n$단계]에서 남은 정사각형의 둘레의 길이의 합을 $a _{n}$, 넓이의 합을 $b _{n}$이라 하자. 이때 $%s {{a _{n+1}} over {a _{n} +b _{n}}}$의 값을 구하시오." % L],
  "${4} over {3}$",
  ["각 단계에서 남은 정사각형 하나마다 $4$개의 정사각형이 남고, 한 변의 길이는 ${1} over {3}$배가 되므로",
   "[$n$단계]에서 남은 정사각형은 $4 ^{n}$개이고, 한 변의 길이는 $2 TIMES LEFT ( {1} over {3} RIGHT ) ^{n}$이다.",
   "$therefore a _{n} =4 ^{n} TIMES 4 TIMES 2 TIMES LEFT ( {1} over {3} RIGHT ) ^{n} =8 LEFT ( {4} over {3} RIGHT ) ^{n}$, $b _{n} =4 ^{n} TIMES LEFT { 2 TIMES LEFT ( {1} over {3} RIGHT ) ^{n} RIGHT } ^{2} =4 LEFT ( {4} over {9} RIGHT ) ^{n}$",
   "$therefore %s {{a _{n+1}} over {a _{n} +b _{n}}} = %s {{8 LEFT ( {4} over {3} RIGHT ) ^{n+1}} over {8 LEFT ( {4} over {3} RIGHT ) ^{n} +4 LEFT ( {4} over {9} RIGHT ) ^{n}}}$" % (L, L),
   "$= %s {{8 TIMES {4} over {3}} over {8+4 LEFT ( {1} over {3} RIGHT ) ^{n}}} = {4} over {3}$" % L], pic=True)

# ================================================================ 2단원 급수
N(281, ["수열 $LEFT { a _{n} RIGHT }$에 대하여 [보기]에서 급수 $a _{1} -a _{2} +a _{2} -a _{3} +a _{3} -a _{4} + cdots$가 수렴하도록 하는 수열인 것만을 있는 대로 고르시오."],
  "ㄱ, ㄷ, ㄹ",
  ["주어진 급수의 제$n$항까지의 부분합을 $S _{n}$이라 하면",
   "$S _{1} =a _{1}$, $S _{2} =a _{1} -a _{2}$, $S _{3} =a _{1}$, $S _{4} =a _{1} -a _{3}$, $S _{5} =a _{1}$, $cdots$",
   "이므로 $S _{2n-1} =a _{1}$, $S _{2n} =a _{1} -a _{n+1}$",
   "이 급수가 수렴하려면 $%s {S _{2n-1}} = %s {S _{2n}}$이어야 하므로" % (L, L),
   "$a _{1} =a _{1} - %s {a _{n+1}}$, 즉 $%s {a _{n}} =0$이어야 한다." % (L, L),
   "ㄱ. $%s {{1} over {n+1}} =0$이므로 주어진 급수는 수렴한다." % L,
   "ㄴ. $%s {(n+2)} = inf$이므로 주어진 급수는 발산한다." % L,
   "ㄷ. $%s {LEFT ( sqrt {n+2} - sqrt {n} RIGHT )} = %s {{2} over {sqrt {n+2} + sqrt {n}}} =0$이므로 주어진 급수는 수렴한다." % (L, L),
   "ㄹ. $%s log {{2n} over {2n+1}} = log 1=0$이므로 주어진 급수는 수렴한다." % L,
   "따라서 급수가 수렴하도록 하는 수열은 ㄱ, ㄷ, ㄹ이다."],
  bogi=["ㄱ. $a _{n} = {1} over {n+1}$", "ㄴ. $a _{n} =n+2$", "ㄷ. $a _{n} = sqrt {n+2} - sqrt {n}$", "ㄹ. $a _{n} = log {{2n} over {2n+1}}$"])

N(303, ["두 급수 $%s log _{2} a _{n}$, $%s log _{2} b _{n}$이 모두 수렴하고" % (SG, SG),
        "$%s log _{2} LEFT ( a _{n} b _{n} ^{3} RIGHT ) =3$, $%s log _{2} {{a _{n} ^{3}} over {b _{n}}} =4$" % (SG, SG),
        "일 때, 급수 $%s log _{2} {{a _{n}} over {b _{n}}}$의 합을 구하시오." % SG],
  "$1$",
  ["$%s log _{2} a _{n} = alpha$, $%s log _{2} b _{n} = beta$라 하면" % (SG, SG),
   "$%s log _{2} LEFT ( a _{n} b _{n} ^{3} RIGHT ) = %s LEFT ( log _{2} a _{n} +3 log _{2} b _{n} RIGHT ) = alpha +3 beta =3$ …… ㉠" % (SG, SG),
   "$%s log _{2} {{a _{n} ^{3}} over {b _{n}}} = %s LEFT ( 3 log _{2} a _{n} - log _{2} b _{n} RIGHT ) =3 alpha - beta =4$ …… ㉡" % (SG, SG),
   "㉠, ㉡을 연립하여 풀면 $alpha = {3} over {2}$, $beta = {1} over {2}$",
   "$therefore %s log _{2} {{a _{n}} over {b _{n}}} = %s LEFT ( log _{2} a _{n} - log _{2} b _{n} RIGHT ) = alpha - beta = {3} over {2} - {1} over {2} =1$" % (SG, SG)])

N(321, ["자연수 $n$에 대하여 $x$에 대한 이차방정식 $x ^{2} + LEFT ( 3 ^{n} -2 ^{n} RIGHT ) x-4 ^{n} =0$의 서로 다른 두 실근을 $alpha _{n}$, $beta _{n}$이라 할 때, 급수 $%s LEFT ( {1} over {alpha _{n}} + {1} over {beta _{n}} RIGHT )$의 합을 구하시오." % SG],
  "$2$",
  ["이차방정식의 근과 계수의 관계에 의하여",
   "$alpha _{n} + beta _{n} = it - LEFT ( 3 ^{n} -2 ^{n} RIGHT )$, $alpha _{n} beta _{n} = it -4 ^{n}$",
   "$therefore {1} over {alpha _{n}} + {1} over {beta _{n}} = {alpha _{n} + beta _{n}} over {alpha _{n} beta _{n}} = {3 ^{n} -2 ^{n}} over {4 ^{n}} = LEFT ( {3} over {4} RIGHT ) ^{n} - LEFT ( {1} over {2} RIGHT ) ^{n}$",
   "$therefore %s LEFT ( {1} over {alpha _{n}} + {1} over {beta _{n}} RIGHT ) = %s LEFT ( {3} over {4} RIGHT ) ^{n} - %s LEFT ( {1} over {2} RIGHT ) ^{n}$" % (SG, SG, SG),
   "$= {{3} over {4}} over {1- {3} over {4}} - {{1} over {2}} over {1- {1} over {2}} =3-1=2$"])

N(322, ["$1$보다 큰 자연수 $n$에 대하여 $(-3) ^{n-1}$의 $n$제곱근 중 실수인 것의 개수를 $a _{n}$이라 할 때, 급수 $sum _{n=2} ^{inf} {a _{n}} over {2 ^{n}}$의 합을 구하시오."],
  "${1} over {6}$",
  ["(ⅰ) $n$이 짝수일 때, $n-1$은 홀수이므로 $(-3) ^{n-1} <0$",
   "음수의 짝수 제곱근 중 실수인 것은 없으므로 $a _{n} =0$",
   "(ⅱ) $n$이 $3$ 이상의 홀수일 때, 실수의 홀수 제곱근 중 실수인 것은 $1$개이므로 $a _{n} =1$",
   "(ⅰ), (ⅱ)에서 $sum _{n=2} ^{inf} {a _{n}} over {2 ^{n}} = {1} over {2 ^{3}} + {1} over {2 ^{5}} + {1} over {2 ^{7}} + cdots$",
   "$= {{1} over {8}} over {1- {1} over {4}} = {1} over {6}$"])

N(323, ["첫째항이 $5$인 수열 $LEFT { a _{n} RIGHT }$이",
        "$a _{n+1} =$($a _{n} ^{2}$을 $7$로 나눈 나머지) ($n=1,~2,~3,~cdots$)",
        "를 만족시킬 때, 급수 $%s {a _{n}} over {3 ^{n}}$의 합을 구하시오." % SG],
  "${9} over {4}$",
  ["$a _{1} =5$이고",
   "$5 ^{2} =25=7 TIMES 3+4$이므로 $a _{2} =4$",
   "$4 ^{2} =16=7 TIMES 2+2$이므로 $a _{3} =2$",
   "$2 ^{2} =4$이므로 $a _{4} =4$",
   "따라서 수열 $LEFT { a _{n} RIGHT }$은 $5,~4,~2,~4,~2,~cdots$이므로 둘째항부터 $4$, $2$가 이 순서로 반복된다.",
   "$therefore %s {a _{n}} over {3 ^{n}} = {5} over {3} + LEFT ( {4} over {3 ^{2}} + {4} over {3 ^{4}} + cdots RIGHT ) + LEFT ( {2} over {3 ^{3}} + {2} over {3 ^{5}} + cdots RIGHT )$" % SG,
   "$= {5} over {3} + {{4} over {9}} over {1- {1} over {9}} + {{2} over {27}} over {1- {1} over {9}} = {5} over {3} + {1} over {2} + {1} over {12} = {9} over {4}$"])

N(331, ["첫째항이 $1$인 두 등비수열 $LEFT { a _{n} RIGHT }$, $LEFT { b _{n} RIGHT }$에 대하여 두 급수 $%s a _{n}$, $%s b _{n}$이 각각 수렴하고, $%s LEFT ( a _{n} +b _{n} RIGHT ) = {25} over {8}$, $%s a _{n} b _{n} = {25} over {34}$일 때, 급수 $%s LEFT ( a _{n} ^{2} +b _{n} ^{2} RIGHT )$의 합을 구하시오." % (SG, SG, SG, SG, SG)],
  "${25} over {8}$",
  ["두 등비수열 $LEFT { a _{n} RIGHT }$, $LEFT { b _{n} RIGHT }$의 공비를 각각 $p$, $q$ $(-1<p<1,~-1<q<1)$라 하자.",
   "$%s a _{n} b _{n} = {1} over {1-pq} = {25} over {34}$에서 $1-pq= {34} over {25}$이므로 $pq= it - {9} over {25}$" % SG,
   "$%s LEFT ( a _{n} +b _{n} RIGHT ) = {1} over {1-p} + {1} over {1-q} = {2-(p+q)} over {1-(p+q)+pq} = {25} over {8}$에서" % SG,
   "$8 LEFT { 2-(p+q) RIGHT } =25 LEFT { {16} over {25} -(p+q) RIGHT }$, $17(p+q)=0$",
   "$therefore p+q=0$",
   "즉, $q= it -p$이므로 $pq= it -p ^{2} = it - {9} over {25}$에서 $p ^{2} =q ^{2} = {9} over {25}$",
   "$therefore %s LEFT ( a _{n} ^{2} +b _{n} ^{2} RIGHT ) = {1} over {1-p ^{2}} + {1} over {1-q ^{2}} = {25} over {16} + {25} over {16} = {25} over {8}$" % SG])

N(366, ["그림과 같이 원점 $rm O$와 점 $rm A _{0} (10,~0)$에 대하여 제$1$사분면에 $overline {rm OA _{0}}$을 한 변으로 하는 정삼각형 $rm OA _{0} A _{1}$을 만들고 $overline {rm A _{0} A _{1}}$을 $1:2$로 내분하는 점을 $rm B _{1}$이라 하자. 또, $overline {rm A _{1} B _{1}}$을 한 변으로 하는 정삼각형 $rm A _{1} B _{1} A _{2}$를 만들고 $overline {rm A _{1} A _{2}}$를 $1:2$로 내분하는 점을 $rm B _{2}$라 하자. 이와 같은 과정을 한없이 반복할 때, 점 $rm A _{it n}$이 한없이 가까워지는 점의 $x$좌표를 구하시오."],
  "$13$",
  ["점 $rm B _{it n}$은 $overline {rm A _{it n-1} A _{it n}}$을 $1:2$로 내분하므로",
   "$overline {rm A _{it n} A _{it n+1}} = overline {rm A _{it n} B _{it n}} = {2} over {3} overline {rm A _{it n-1} A _{it n}}$",
   "이때 $overline {rm A _{0} A _{1}} =10$이므로 $overline {rm A _{it n-1} A _{it n}} =10 TIMES LEFT ( {2} over {3} RIGHT ) ^{n-1}$",
   "두 선분 $rm A _{0} A _{1}$, $rm A _{2} A _{3}$, $cdots$은 $x$축의 양의 방향과 이루는 각의 크기가 $120°$이고, 두 선분 $rm A _{1} A _{2}$, $rm A _{3} A _{4}$, $cdots$는 $x$축에 평행하므로",
   "점 $rm A _{it n}$이 한없이 가까워지는 점의 $x$좌표는",
   "$10+10 cos 120°+10 TIMES {2} over {3} +10 TIMES LEFT ( {2} over {3} RIGHT ) ^{2} cos 120°+10 TIMES LEFT ( {2} over {3} RIGHT ) ^{3} + cdots$",
   "$=10- LEFT { 5+5 TIMES LEFT ( {2} over {3} RIGHT ) ^{2} +5 TIMES LEFT ( {2} over {3} RIGHT ) ^{4} + cdots RIGHT } + LEFT { {20} over {3} + {20} over {3} TIMES LEFT ( {2} over {3} RIGHT ) ^{2} + cdots RIGHT }$",
   "$=10- {5} over {1- {4} over {9}} + {{20} over {3}} over {1- {4} over {9}} =10-9+12=13$"], pic=True)

N(373, ["그림과 같이 한 변의 길이가 $3$인 정사각형 $rm ABCD$에서 두 선분 $rm AB$, $rm AD$를 $2:1$로 내분하는 점을 각각 $rm P _{1}$, $rm Q _{1}$이라 하자. 선분 $rm P _{1} Q _{1}$의 중점 $rm A _{1}$에 대하여 선분 $rm A _{1} C$를 대각선으로 하는 정사각형 $rm A _{1} B _{1} CD _{1}$을 그리고 두 선분 $rm A _{1} B _{1}$, $rm A _{1} D _{1}$을 $2:1$로 내분하는 점을 각각 $rm P _{2}$, $rm Q _{2}$라 하자. 또, 선분 $rm P _{2} Q _{2}$의 중점 $rm A _{2}$에 대하여 선분 $rm A _{2} C$를 대각선으로 하는 정사각형 $rm A _{2} B _{2} CD _{2}$를 그리고 두 선분 $rm A _{2} B _{2}$, $rm A _{2} D _{2}$를 $2:1$로 내분하는 점을 각각 $rm P _{3}$, $rm Q _{3}$이라 하자. 이와 같은 과정을 한없이 반복할 때, 선분 $rm P _{it n} Q _{it n}$의 길이를 $l _{n}$이라 하자. 급수 $%s l _{n}$의 합을 구하시오." % SG],
  "$6 sqrt {2}$",
  ["$overline {rm AP _{1}} = overline {rm AQ _{1}} =3 TIMES {2} over {3} =2$이므로 직각이등변삼각형 $rm AP _{1} Q _{1}$에서",
   "$l _{1} = overline {rm P _{1} Q _{1}} =2 sqrt {2}$",
   "점 $rm A _{1}$은 선분 $rm P _{1} Q _{1}$의 중점이므로 점 $rm A _{1}$에서 두 변 $rm AB$, $rm AD$까지의 거리는 모두 $1$이다.",
   "즉, 정사각형 $rm A _{1} B _{1} CD _{1}$의 한 변의 길이는 $3-1=2$이므로 두 정사각형 $rm ABCD$, $rm A _{1} B _{1} CD _{1}$의 닮음비는 $3:2$이다.",
   "따라서 수열 $LEFT { l _{n} RIGHT }$은 첫째항이 $2 sqrt {2}$, 공비가 ${2} over {3}$인 등비수열이므로",
   "$%s l _{n} = {2 sqrt {2}} over {1- {2} over {3}} =6 sqrt {2}$" % SG], pic=True)

N(382, ["그림과 같이 한 변의 길이가 $4$인 정사각형 $rm A _{1} B _{1} C _{1} D _{1}$이 있다. 정사각형 $rm A _{1} B _{1} C _{1} D _{1}$의 내부에 선분 $rm B _{1} C _{1}$을 한 변으로 하는 정삼각형 $rm P _{1} B _{1} C _{1}$을 만든다. 또, 선분 $rm B _{1} C _{1}$ 위에 한 변이 있고 정삼각형 $rm P _{1} B _{1} C _{1}$에 내접하는 정사각형 $rm A _{2} B _{2} C _{2} D _{2}$를 만든다. 이와 같은 과정을 한없이 반복할 때, 정사각형 $rm A _{it n} B _{it n} C _{it n} D _{it n}$의 넓이를 $S _{n}$이라 하자. 급수 $%s S _{n}$의 합을 구하시오." % SG],
  "$10+6 sqrt {3}$",
  ["정사각형 $rm A _{it n} B _{it n} C _{it n} D _{it n}$의 한 변의 길이를 $a _{n}$이라 하면 $a _{1} =4$",
   "직각삼각형 $rm A _{it n+1} B _{it n} B _{it n+1}$에서 $angle {rm A _{it n+1} B _{it n} B _{it n+1}} =60°$, $overline {rm A _{it n+1} B _{it n+1}} =a _{n+1}$이므로",
   "$overline {rm B _{it n} B _{it n+1}} = {a _{n+1}} over {tan 60°} = {a _{n+1}} over {sqrt {3}}$",
   "$overline {rm B _{it n} C _{it n}} = overline {rm B _{it n} B _{it n+1}} + overline {rm B _{it n+1} C _{it n+1}} + overline {rm C _{it n+1} C _{it n}}$에서",
   "$a _{n} = {2} over {sqrt {3}} a _{n+1} +a _{n+1} = {2+ sqrt {3}} over {sqrt {3}} a _{n+1}$",
   "$therefore a _{n+1} = {sqrt {3}} over {2+ sqrt {3}} a _{n} = LEFT ( 2 sqrt {3} -3 RIGHT ) a _{n}$",
   "따라서 수열 $LEFT { S _{n} RIGHT }$은 첫째항이 $4 ^{2} =16$, 공비가 $LEFT ( 2 sqrt {3} -3 RIGHT ) ^{2} =21-12 sqrt {3}$인 등비수열이므로",
   "$%s S _{n} = {16} over {1- LEFT ( 21-12 sqrt {3} RIGHT )} = {16} over {12 sqrt {3} -20} = {4} over {3 sqrt {3} -5} =10+6 sqrt {3}$" % SG], pic=True)

# ================================================================ 3단원 지수함수와 로그함수의 미분
N(475, ["두 함수 $f(x)= log _{2} {{4} over {x}}$, $g(x)= log _{2} LEFT ( {6} over {x} +1 RIGHT )$에 대하여 $lim _{x rarrow 0+} {{f(x)} over {g(x)}}$의 값을 구하시오."],
  "$1$",
  ["$f(x)= log _{2} 4- log _{2} x=2- log _{2} x$",
   "$g(x)= log _{2} {{6+x} over {x}} = log _{2} (6+x)- log _{2} x$",
   "$x rarrow 0+$일 때 $log _{2} x rarrow it - inf$이므로 분모, 분자를 각각 $- log _{2} x$로 나누면",
   "$lim _{x rarrow 0+} {{f(x)} over {g(x)}} = lim _{x rarrow 0+} {{2- log _{2} x} over {log _{2} (6+x)- log _{2} x}} = lim _{x rarrow 0+} {{1- {2} over {log _{2} x}} over {1- {log _{2} (6+x)} over {log _{2} x}}} = {1-0} over {1-0} =1$"])

N(476, ["$lim _{x rarrow inf} {{log LEFT ( x ^{5} +3x ^{3} RIGHT )} over {log LEFT ( x ^{3} +2x ^{2} RIGHT )}}$의 값을 구하시오."],
  "${5} over {3}$",
  ["$log LEFT ( x ^{5} +3x ^{3} RIGHT ) = log LEFT { x ^{5} LEFT ( 1+ {3} over {x ^{2}} RIGHT ) RIGHT } =5 log x+ log LEFT ( 1+ {3} over {x ^{2}} RIGHT )$",
   "$log LEFT ( x ^{3} +2x ^{2} RIGHT ) = log LEFT { x ^{3} LEFT ( 1+ {2} over {x} RIGHT ) RIGHT } =3 log x+ log LEFT ( 1+ {2} over {x} RIGHT )$",
   "분모, 분자를 각각 $log x$로 나누면",
   "$lim _{x rarrow inf} {{log LEFT ( x ^{5} +3x ^{3} RIGHT )} over {log LEFT ( x ^{3} +2x ^{2} RIGHT )}} = lim _{x rarrow inf} {{5+ {log LEFT ( 1+ {3} over {x ^{2}} RIGHT )} over {log x}} over {3+ {log LEFT ( 1+ {2} over {x} RIGHT )} over {log x}}} = {5+0} over {3+0} = {5} over {3}$"])

N(477, ["함수 $f(x)= {3+ log _{a} x} over {1+ log _{b} x}$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오."],
  "ㄱ, ㄴ",
  ["ㄱ. $1<a<b$, $x>1$이면 $log _{a} x> log _{b} x>0$이므로 $3+ log _{a} x>1+ log _{b} x>0$",
   "$therefore f(x)= {3+ log _{a} x} over {1+ log _{b} x} >1$ (참)",
   "ㄴ. $1<a<b$일 때, $x rarrow inf$이면 $log _{b} x rarrow inf$이고, ${log _{a} x} over {log _{b} x} = {log _{x} b} over {log _{x} a} = log _{a} b$이므로",
   "$lim _{x rarrow inf} {f(x)} = lim _{x rarrow inf} {{{3} over {log _{b} x} + log _{a} b} over {{1} over {log _{b} x} +1}} = {0+ log _{a} b} over {0+1} = log _{a} b$ (참)",
   "ㄷ. $0<b<1<a$일 때, $x rarrow 0+$이면 $log _{b} x rarrow inf$이므로",
   "$lim _{x rarrow 0+} {f(x)} = lim _{x rarrow 0+} {{{3} over {log _{b} x} + log _{a} b} over {{1} over {log _{b} x} +1}} = log _{a} b$",
   "이때 $a != {1} over {b}$이면 $log _{a} b != log _{b} a$이다. (거짓)",
   "따라서 옳은 것은 ㄱ, ㄴ이다."],
  bogi=["ㄱ. $1<a<b$일 때, $x>1$이면 $f(x)>1$이다.", "ㄴ. $1<a<b$일 때, $lim _{x rarrow inf} {f(x)} = log _{a} b$이다.", "ㄷ. $0<b<1<a$일 때, $lim _{x rarrow 0+} {f(x)} = log _{b} a$이다."])

N(497, ["함수 $f(x)= LEFT ( {x} over {x+1} RIGHT ) ^{x}$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오."],
  "ㄱ, ㄹ",
  ["ㄱ. $lim _{x rarrow inf} {f(x)} = lim _{x rarrow inf} {LEFT ( {x+1} over {x} RIGHT ) ^{-x}} = lim _{x rarrow inf} {{1} over {LEFT ( 1+ {1} over {x} RIGHT ) ^{x}}} = {1} over {e}$ (참)",
   "ㄴ. $x-1=t$로 놓으면 $x rarrow inf$일 때 $t rarrow inf$이므로",
   "$lim _{x rarrow inf} {f(x-1)} = lim _{t rarrow inf} {f(t)} = {1} over {e}$ (거짓)",
   "ㄷ. $x+k=t$로 놓으면 $x rarrow inf$일 때 $t rarrow inf$이므로",
   "$lim _{x rarrow inf} {f(x+k)} = lim _{t rarrow inf} {f(t)} = {1} over {e}$ (거짓)",
   "ㄹ. $k>0$이므로 $kx=t$로 놓으면 $x rarrow inf$일 때 $t rarrow inf$이다.",
   "$therefore lim _{x rarrow inf} {f(kx)} = lim _{t rarrow inf} {f(t)} = {1} over {e}$ (참)",
   "따라서 옳은 것은 ㄱ, ㄹ이다."],
  bogi=["ㄱ. $lim _{x rarrow inf} {f(x)} = {1} over {e}$", "ㄴ. $lim _{x rarrow inf} {f(x-1)} = {1} over {e-1}$", "ㄷ. $lim _{x rarrow inf} {f(x+k)} = {1} over {e+k}$ (단, $k$는 상수)", "ㄹ. $k>0$일 때, $lim _{x rarrow inf} {f(kx)} = {1} over {e}$"])

N(537, ["$lim _{x rarrow 0} {f(x) LEFT ( 2 ^{x} -1 RIGHT )} =2$일 때, $lim _{x rarrow 0} {f(x) ln (1+3x)}$의 값을 구하시오."],
  "${6} over {ln 2}$",
  ["$lim _{x rarrow 0} {f(x) ln (1+3x)} = lim _{x rarrow 0} {LEFT { f(x) LEFT ( 2 ^{x} -1 RIGHT ) TIMES {x} over {2 ^{x} -1} TIMES {ln (1+3x)} over {3x} TIMES 3 RIGHT }}$",
   "이때 $lim _{x rarrow 0} {{2 ^{x} -1} over {x}} = ln 2$, $lim _{x rarrow 0} {{ln (1+3x)} over {3x}} =1$이므로",
   "$lim _{x rarrow 0} {f(x) ln (1+3x)} =2 TIMES {1} over {ln 2} TIMES 1 TIMES 3= {6} over {ln 2}$"])

N(548, ["다항함수 $f(x)$가", "$lim _{x rarrow 0} {{e ^{ax ^{2}} -1} over {f(x)}} =4$, $lim _{x rarrow 0} {{8 ^{x ^{2}} -1} over {f(x)}} =b$",
        "를 만족시킬 때, 상수 $a$, $b$에 대하여 $ab=k ln 2$이다. 이때 정수 $k$의 값을 구하시오. (단, $a != 0$)"],
  "$12$",
  ["$lim _{x rarrow 0} {{e ^{ax ^{2}} -1} over {f(x)}} = lim _{x rarrow 0} {LEFT { {e ^{ax ^{2}} -1} over {ax ^{2}} TIMES {ax ^{2}} over {f(x)} RIGHT }} =4$에서",
   "$lim _{x rarrow 0} {{e ^{ax ^{2}} -1} over {ax ^{2}}} =1$이므로 $lim _{x rarrow 0} {{ax ^{2}} over {f(x)}} =4$",
   "$therefore lim _{x rarrow 0} {{x ^{2}} over {f(x)}} = {4} over {a}$",
   "$b= lim _{x rarrow 0} {{8 ^{x ^{2}} -1} over {f(x)}} = lim _{x rarrow 0} {LEFT { {8 ^{x ^{2}} -1} over {x ^{2}} TIMES {x ^{2}} over {f(x)} RIGHT }} = ln 8 TIMES {4} over {a} = {12 ln 2} over {a}$",
   "따라서 $ab=12 ln 2$이므로 $k=12$"])

N(554, ["그림과 같이 양의 실수 $t$에 대하여 두 곡선 $y=3 ^{x-t}$, $y= LEFT ( {1} over {3} RIGHT ) ^{x-t}$이 $y$축과 만나는 점을 각각 $rm A$, $rm B$라 하고, 두 곡선의 교점을 $rm C$라 하자. 선분 $rm AB$의 길이를 $f(t)$, 점 $rm C$의 $x$좌표를 $g(t)$라 할 때, $lim _{t rarrow 0+} {{f(t)} over {g(t)}}$의 값을 구하시오."],
  "$2 ln 3$",
  ["두 곡선 $y=3 ^{x-t}$, $y= LEFT ( {1} over {3} RIGHT ) ^{x-t}$이 $y$축과 만나는 점은 각각 $rm A it LEFT ( 0,~3 ^{-t} RIGHT )$, $rm B it LEFT ( 0,~3 ^{t} RIGHT )$",
   "$t>0$이므로 $f(t)=3 ^{t} -3 ^{-t}$",
   "두 곡선의 교점 $rm C$의 $x$좌표는 $3 ^{x-t} =3 ^{-(x-t)}$에서 $x-t= it -(x-t)$, 즉 $x=t$이므로 $g(t)=t$",
   "$therefore lim _{t rarrow 0+} {{f(t)} over {g(t)}} = lim _{t rarrow 0+} {{3 ^{t} -3 ^{-t}} over {t}} = lim _{t rarrow 0+} {LEFT ( {3 ^{t} -1} over {t} + {3 ^{-t} -1} over {-t} RIGHT )}$",
   "$= ln 3+ ln 3=2 ln 3$"], pic=True)

N(568, ["함수 $f(x)= {cases{{{ln (x+a)-3} over {x-2}} & (x>2) # x ^{2} -x+b & (x leq 2)}}$가 실수 전체의 집합에서 연속일 때, 상수 $a$, $b$에 대하여 $a-b$의 값을 구하시오."],
  "$e ^{3} - {1} over {e ^{3}}$",
  ["함수 $f(x)$가 실수 전체의 집합에서 연속이면 $x=2$에서도 연속이므로",
   "$lim _{x rarrow 2+} {{ln (x+a)-3} over {x-2}} =f(2)=2+b$ …… ㉠",
   "㉠에서 $x rarrow 2+$일 때, (분모)$` rarrow `0$이고 극한값이 존재하므로 (분자)$` rarrow `0$이어야 한다.",
   "즉, $ln (2+a)-3=0$이므로 $2+a=e ^{3}$ $therefore a=e ^{3} -2$",
   "$x-2=t$로 놓으면 $x rarrow 2+$일 때 $t rarrow 0+$이므로",
   "$lim _{x rarrow 2+} {{ln (x+a)-3} over {x-2}} = lim _{t rarrow 0+} {{ln LEFT ( t+e ^{3} RIGHT ) - ln e ^{3}} over {t}}$",
   "$= lim _{t rarrow 0+} {{ln LEFT ( 1+ {t} over {e ^{3}} RIGHT )} over {{t} over {e ^{3}}} TIMES {1} over {e ^{3}}} = {1} over {e ^{3}}$",
   "㉠에서 $2+b= {1} over {e ^{3}}$이므로 $b= {1} over {e ^{3}} -2$",
   "$therefore a-b= LEFT ( e ^{3} -2 RIGHT ) - LEFT ( {1} over {e ^{3}} -2 RIGHT ) =e ^{3} - {1} over {e ^{3}}$"])

N(586, ["미분가능한 함수 $f(x)$에 대하여 함수 $g(x)$를 $g(x)=f(x) ln x$라 하자. $lim _{x rarrow e} {{f(x)+4} over {x-e}} = {1} over {e}$일 때, $g prime (e)$의 값을 구하시오."],
  "$- {3} over {e}$",
  ["$lim _{x rarrow e} {{f(x)+4} over {x-e}} = {1} over {e}$에서 $x rarrow e$일 때, (분모)$` rarrow `0$이고 극한값이 존재하므로 (분자)$` rarrow `0$이어야 한다.",
   "즉, $lim _{x rarrow e} {LEFT { f(x)+4 RIGHT }} =f(e)+4=0$이므로 $f(e)= it -4$",
   "$therefore lim _{x rarrow e} {{f(x)+4} over {x-e}} = lim _{x rarrow e} {{f(x)-f(e)} over {x-e}} =f prime (e)= {1} over {e}$",
   "$g(x)=f(x) ln x$에서 $g prime (x)=f prime (x) ln x+ {f(x)} over {x}$",
   "$therefore g prime (e)=f prime (e)+ {f(e)} over {e} = {1} over {e} - {4} over {e} = it - {3} over {e}$"])

# ================================================================ 4단원 삼각함수의 미분
N(690, ["$0 leq x< {pi} over {2}$일 때, 함수 $y=2k tan x-3+ {1} over {cos ^{2} x}$의 최솟값이 $-5$가 되도록 하는 실수 $k$의 값을 구하시오."],
  "$- sqrt {3}$",
  ["${1} over {cos ^{2} x} = sec ^{2} x=1+ tan ^{2} x$이므로",
   "$y=2k tan x-3+1+ tan ^{2} x= tan ^{2} x+2k tan x-2$",
   "$tan x=t$로 놓으면 $0 leq x< {pi} over {2}$에서 $t geq 0$이고",
   "$y=t ^{2} +2kt-2=(t+k) ^{2} -k ^{2} -2$",
   "(ⅰ) $k geq 0$일 때, $- it k leq 0$이므로 $t=0$에서 최솟값 $-2$를 갖는다. 이는 조건을 만족시키지 않는다.",
   "(ⅱ) $k<0$일 때, $- it k>0$이므로 $t= it -k$에서 최솟값 $-k ^{2} -2$를 갖는다.",
   "즉, $-k ^{2} -2= it -5$에서 $k ^{2} =3$ $therefore k= it - sqrt {3}$ ($because k<0$)",
   "(ⅰ), (ⅱ)에서 $k= it - sqrt {3}$"])

N(697, ["$2$ 이상의 자연수 $n$에 대하여 $tan alpha =3$, $tan ( alpha + beta )=n$일 때, $tan beta$의 값을 $f(n)$이라 하자. $sum _{n=2} ^{inf} LEFT { f(n+1)-f(n) RIGHT } =m$이라 할 때, $21m$의 값을 구하시오."],
  "$10$",
  ["$tan beta = tan LEFT { ( alpha + beta )- alpha RIGHT } = {tan ( alpha + beta )- tan alpha} over {1+ tan ( alpha + beta ) tan alpha} = {n-3} over {1+3n}$",
   "이므로 $f(n)= {n-3} over {3n+1}$",
   "$m= sum _{n=2} ^{inf} LEFT { f(n+1)-f(n) RIGHT }$",
   "$= lim _{n rarrow inf} sum _{k=2} ^{n} LEFT { f(k+1)-f(k) RIGHT } = lim _{n rarrow inf} {LEFT { f(n+1)-f(2) RIGHT }}$",
   "$= lim _{n rarrow inf} {{n-2} over {3n+4}} - {2-3} over {3 TIMES 2+1} = {1} over {3} + {1} over {7} = {10} over {21}$",
   "$therefore 21m=10$"])

N(718, ["그림과 같이 $x$축 위의 두 점 $rm A it (10,~0)$, $rm B it (40,~0)$과 $y$축 위의 점 $rm P it (0,~k)$에 대하여 $angle {rm APB} = theta$라 할 때, $tan theta$의 값이 최대가 되는 $k$의 값을 구하시오. (단, $k>0$)"],
  "$20$",
  ["$angle {rm OPA} = alpha$, $angle {rm OPB} = beta$라 하면 $theta = beta - alpha$이고",
   "$tan alpha = {10} over {k}$, $tan beta = {40} over {k}$",
   "$therefore tan theta = tan ( beta - alpha )= {{40} over {k} - {10} over {k}} over {1+ {40} over {k} TIMES {10} over {k}} = {30k} over {k ^{2} +400} = {30} over {k+ {400} over {k}}$",
   "$k>0$이므로 산술평균과 기하평균의 관계에 의하여",
   "$k+ {400} over {k} geq 2 sqrt {k TIMES {400} over {k}} =40$ (단, 등호는 $k= {400} over {k}$일 때 성립한다.)",
   "따라서 $tan theta$의 값은 $k+ {400} over {k}$의 값이 최소일 때, 즉 $k ^{2} =400$일 때 최대이므로 $k=20$ ($because k>0$)"], pic=True)

N(773, ["$0< theta < pi$인 실수 $theta$에 대하여 $f( theta )= %s sin theta cos ^{n} theta$라 할 때, $lim _{theta rarrow 0+} {LEFT { theta TIMES f( theta ) RIGHT }}$의 값을 구하시오." % SG],
  "$2$",
  ["$0< theta < pi$에서 $-1< cos theta <1$이므로",
   "$f( theta )= {sin theta cos theta} over {1- cos theta}$",
   "$therefore lim _{theta rarrow 0+} {LEFT { theta TIMES f( theta ) RIGHT }} = lim _{theta rarrow 0+} {{theta sin theta cos theta} over {1- cos theta}}$",
   "$= lim _{theta rarrow 0+} {{theta sin theta cos theta (1+ cos theta )} over {1- cos ^{2} theta}} = lim _{theta rarrow 0+} {{theta sin theta cos theta (1+ cos theta )} over {sin ^{2} theta}}$",
   "$= lim _{theta rarrow 0+} {LEFT { {theta} over {sin theta} TIMES cos theta (1+ cos theta ) RIGHT }} =1 TIMES 1 TIMES 2=2$"])

N(801, ["$lim _{x rarrow {pi} over {2}} {{a(2x- pi ) cos x+b} over {sin x-1}} =1$일 때, 상수 $a$, $b$에 대하여 $4a+b$의 값을 구하시오."],
  "$1$",
  ["$x rarrow {pi} over {2}$일 때, (분모)$` rarrow `0$이고 극한값이 존재하므로 (분자)$` rarrow `0$이어야 한다.",
   "즉, $lim _{x rarrow {pi} over {2}} {LEFT { a(2x- pi ) cos x+b RIGHT }} =b=0$",
   "$x- {pi} over {2} =t$로 놓으면 $x rarrow {pi} over {2}$일 때 $t rarrow 0$이고",
   "$2x- pi =2t$, $cos x= cos LEFT ( {pi} over {2} +t RIGHT ) = it - sin t$, $sin x= sin LEFT ( {pi} over {2} +t RIGHT ) = cos t$이므로",
   "$lim _{x rarrow {pi} over {2}} {{a(2x- pi ) cos x} over {sin x-1}} = lim _{t rarrow 0} {{-2at sin t} over {cos t-1}} = lim _{t rarrow 0} {{2at sin t} over {1- cos t}}$",
   "$= lim _{t rarrow 0} {{2at sin t(1+ cos t)} over {sin ^{2} t}} = lim _{t rarrow 0} {LEFT { 2a TIMES {t} over {sin t} TIMES (1+ cos t) RIGHT }} =4a$",
   "따라서 $4a=1$이므로 $4a+b=1+0=1$"])

N(845, ["상수 $a$, $b$, $c$에 대하여 함수", "$f(x)= {cases{c(x- pi ) ln x & (x> pi ) # sin `x+bx & (0 leq x leq pi ) # e ^{x} +a & (x<0)}}$",
        "가 실수 전체의 집합에서 미분가능할 때, ${a-b} over {c}$의 값을 구하시오."],
  "$ln pi$",
  ["함수 $f(x)$가 $x=0$에서 미분가능하면 $x=0$에서 연속이므로",
   "$lim _{x rarrow 0-} {LEFT ( e ^{x} +a RIGHT )} =f(0)$에서 $1+a=0$ $therefore a= it -1$",
   "$f prime (x)= {cases{c LEFT ( ln x+ {x- pi} over {x} RIGHT ) & (x> pi ) # cos `x+b & (0<x< pi ) # e ^{x} & (x<0)}}$이고, $x=0$에서 미분가능하므로",
   "$lim _{x rarrow 0+} {( cos x+b)} = lim _{x rarrow 0-} {e ^{x}}$에서 $1+b=1$ $therefore b=0$",
   "이때 $f( pi )= sin pi =0$, $lim _{x rarrow pi +} {c(x- pi ) ln x} =0$이므로 함수 $f(x)$는 $x= pi$에서 연속이다.",
   "또, $x= pi$에서 미분가능하므로",
   "$lim _{x rarrow pi +} {c LEFT ( ln x+ {x- pi} over {x} RIGHT )} = lim _{x rarrow pi -} {cos x}$에서 $c ln pi = it -1$ $therefore c= it - {1} over {ln pi}$",
   "$therefore {a-b} over {c} = {-1-0} over {- {1} over {ln pi}} = ln pi$"])

# ================================================================ 5단원 여러 가지 미분법
N(929, ["최고차항의 계수가 $1$인 이차함수 $f(x)$에 대하여 함수 $g(x)$를 $g(x)= {1} over {f(x)}$이라 하자. $g(0)= {1} over {3}$, $g prime (0)= {2} over {9}$일 때, $f(3)$의 값을 구하시오. (단, $f(x) != 0$)"],
  "$6$",
  ["$g(0)= {1} over {f(0)} = {1} over {3}$에서 $f(0)=3$",
   "$g prime (x)= it - {f prime (x)} over {LEFT { f(x) RIGHT } ^{2}}$이므로 $g prime (0)= it - {f prime (0)} over {9} = {2} over {9}$에서 $f prime (0)= it -2$",
   "$f(x)=x ^{2} +ax+b$ ($a$, $b$는 상수)라 하면 $f prime (x)=2x+a$이므로",
   "$f(0)=b=3$, $f prime (0)=a= it -2$",
   "따라서 $f(x)=x ^{2} -2x+3$이므로 $f(3)=9-6+3=6$"])

N(945, ["함수 $f(x)= {(x-1)(x+1) LEFT ( x ^{4} +x ^{2} +1 RIGHT )} over {x ^{2}}$ $(x>0)$에 대하여 $f prime (x)$의 최솟값을 구하시오."],
  "$4 sqrt {2}$",
  ["$(x-1)(x+1) LEFT ( x ^{4} +x ^{2} +1 RIGHT ) = LEFT ( x ^{2} -1 RIGHT ) LEFT ( x ^{4} +x ^{2} +1 RIGHT ) =x ^{6} -1$이므로",
   "$f(x)= {x ^{6} -1} over {x ^{2}} =x ^{4} -x ^{-2}$",
   "$therefore f prime (x)=4x ^{3} +2x ^{-3} =4x ^{3} + {2} over {x ^{3}}$",
   "$x>0$에서 $4x ^{3} >0$, ${2} over {x ^{3}} >0$이므로 산술평균과 기하평균의 관계에 의하여",
   "$f prime (x)=4x ^{3} + {2} over {x ^{3}} geq 2 sqrt {4x ^{3} TIMES {2} over {x ^{3}}} =4 sqrt {2}$ (단, 등호는 $x ^{6} = {1} over {2}$일 때 성립한다.)",
   "따라서 $f prime (x)$의 최솟값은 $4 sqrt {2}$이다."])

N(961, ["실수 전체의 집합에서 미분가능한 두 함수 $f(x)$, $g(x)$에 대하여 함수 $h(x)$를 $h(x)=f(g(x))$라 하자. $g(1)=1$, $h prime (1)= it -4$일 때, 곡선 $y=f LEFT ( {1} over {g(x)} RIGHT )$ $(g(x) != 0)$ 위의 점 $(1,~f(1))$에서의 접선의 기울기를 구하시오."],
  "$4$",
  ["$h(x)=f(g(x))$에서 $h prime (x)=f prime (g(x))g prime (x)$이므로",
   "$h prime (1)=f prime (g(1))g prime (1)=f prime (1)g prime (1)= it -4$",
   "$y=f LEFT ( {1} over {g(x)} RIGHT )$에서 $y prime =f prime LEFT ( {1} over {g(x)} RIGHT ) TIMES LEFT [ - {g prime (x)} over {LEFT { g(x) RIGHT } ^{2}} RIGHT ]$",
   "따라서 점 $(1,~f(1))$에서의 접선의 기울기는",
   "$f prime LEFT ( {1} over {g(1)} RIGHT ) TIMES LEFT [ - {g prime (1)} over {LEFT { g(1) RIGHT } ^{2}} RIGHT ] = it -f prime (1)g prime (1)=4$"])

N(975, ["함수 $f(x)= {1} over {(3x-2) ^{2}}$과 실수 전체의 집합에서 미분가능한 함수 $g(x)$가 있다. 함수 $h(x)$가 $x> {2} over {3}$인 모든 실수 $x$에 대하여 $h(2x-1)=g(f(x))$를 만족시킨다. $g prime (1)= it -8$일 때, $h prime (1)$의 값을 구하시오."],
  "$24$",
  ["$h(2x-1)=g(f(x))$의 양변을 $x$에 대하여 미분하면",
   "$2h prime (2x-1)=g prime (f(x))f prime (x)$",
   "양변에 $x=1$을 대입하면 $2h prime (1)=g prime (f(1))f prime (1)$",
   "$f(x)=(3x-2) ^{-2}$에서 $f prime (x)= it -2(3x-2) ^{-3} TIMES 3= it - {6} over {(3x-2) ^{3}}$이므로",
   "$f(1)=1$, $f prime (1)= it -6$",
   "따라서 $2h prime (1)=g prime (1) TIMES (-6)=(-8) TIMES (-6)=48$이므로 $h prime (1)=24$"])

N(998, ["함수 $f(x)= ln LEFT ( x ^{2} +2x RIGHT )$에 대하여 $%s {f prime (n)} over {2n+2}$의 값을 구하시오." % SG],
  "${3} over {4}$",
  ["$f prime (x)= {2x+2} over {x ^{2} +2x}$이므로 ${f prime (n)} over {2n+2} = {1} over {n ^{2} +2n} = {1} over {n(n+2)} = {1} over {2} LEFT ( {1} over {n} - {1} over {n+2} RIGHT )$",
   "$therefore %s {f prime (n)} over {2n+2} = lim _{n rarrow inf} sum _{k=1} ^{n} {1} over {2} LEFT ( {1} over {k} - {1} over {k+2} RIGHT )$" % SG,
   "$= lim _{n rarrow inf} {{1} over {2} LEFT ( 1+ {1} over {2} - {1} over {n+1} - {1} over {n+2} RIGHT )} = {1} over {2} TIMES {3} over {2} = {3} over {4}$"])

N(1019, ["함수 $f(x)= {1} over {sqrt {cos x+ {7} over {4}}}$에 대하여 함수 $g(x)$가 ${f prime (x)} over {f(x)} =3 ^{g(x)}$을 만족시킬 때, $g LEFT ( {pi} over {3} RIGHT )$의 값을 구하시오."],
  "$- {3} over {2}$",
  ["$f(x)>0$이므로 $f(x)= LEFT ( cos x+ {7} over {4} RIGHT ) ^{- {1} over {2}}$의 양변에 자연로그를 취하면",
   "$ln f(x)= it - {1} over {2} ln LEFT ( cos x+ {7} over {4} RIGHT )$",
   "양변을 $x$에 대하여 미분하면",
   "${f prime (x)} over {f(x)} = it - {1} over {2} TIMES {- sin x} over {cos x+ {7} over {4}} = {sin x} over {2 LEFT ( cos x+ {7} over {4} RIGHT )}$",
   "$x= {pi} over {3}$을 대입하면 $3 ^{g LEFT ( {pi} over {3} RIGHT )} = {{sqrt {3}} over {2}} over {2 LEFT ( {1} over {2} + {7} over {4} RIGHT )} = {sqrt {3}} over {9} =3 ^{- {3} over {2}}$",
   "$therefore g LEFT ( {pi} over {3} RIGHT ) = it - {3} over {2}$"])

# ================================================================ 6단원 도함수의 활용 (1)
N(1209, ["매개변수 $theta$로 나타낸 곡선 $x= cos ^{3} theta$, $y= sin ^{3} theta$에 대하여 $theta = {3} over {4} pi$에 대응하는 점에서의 접선이 $x$축, $y$축에 의하여 잘려지는 부분의 길이를 구하시오."],
  "$1$",
  ["${dx} over {d theta} = it -3 cos ^{2} theta sin theta$, ${dy} over {d theta} =3 sin ^{2} theta cos theta$이므로",
   "${dy} over {dx} = {3 sin ^{2} theta cos theta} over {-3 cos ^{2} theta sin theta} = it - tan theta$ (단, $cos theta sin theta != 0$)",
   "$theta = {3} over {4} pi$일 때, $x= LEFT ( - {sqrt {2}} over {2} RIGHT ) ^{3} = it - {sqrt {2}} over {4}$, $y= LEFT ( {sqrt {2}} over {2} RIGHT ) ^{3} = {sqrt {2}} over {4}$, ${dy} over {dx} = it - tan {3} over {4} pi =1$",
   "이므로 접선의 방정식은 $y- {sqrt {2}} over {4} =x+ {sqrt {2}} over {4}$, 즉 $y=x+ {sqrt {2}} over {2}$",
   "이 접선이 $x$축, $y$축과 만나는 점의 좌표는 각각 $LEFT ( - {sqrt {2}} over {2} ,~0 RIGHT )$, $LEFT ( 0,~ {sqrt {2}} over {2} RIGHT )$이므로",
   "구하는 길이는 $sqrt {LEFT ( {sqrt {2}} over {2} RIGHT ) ^{2} + LEFT ( {sqrt {2}} over {2} RIGHT ) ^{2}} =1$"])

N(1254, ["두 함수 $f(x)=e ^{x} +ke ^{-x}$, $g(x)=ke ^{x} +e ^{-x}$에 대하여 [보기]에서 옳은 것만을 있는 대로 고르시오. (단, $k>1$)"],
  "ㄴ, ㄷ",
  ["$f prime (x)=e ^{x} -ke ^{-x} = {e ^{2x} -k} over {e ^{x}}$이므로 $f prime (x)=0$에서 $e ^{2x} =k$, 즉 $x= {1} over {2} ln k$",
   "$x< {1} over {2} ln k$일 때 $f prime (x)<0$, $x> {1} over {2} ln k$일 때 $f prime (x)>0$이므로 함수 $f(x)$는 $x= {1} over {2} ln k$에서 극소이고 극솟값은",
   "$f LEFT ( {1} over {2} ln k RIGHT ) = sqrt {k} +k TIMES {1} over {sqrt {k}} =2 sqrt {k}$",
   "$g prime (x)=ke ^{x} -e ^{-x} = {ke ^{2x} -1} over {e ^{x}}$이므로 $g prime (x)=0$에서 $e ^{2x} = {1} over {k}$, 즉 $x= it - {1} over {2} ln k$",
   "같은 방법으로 함수 $g(x)$는 $x= it - {1} over {2} ln k$에서 극소이고 극솟값은",
   "$g LEFT ( - {1} over {2} ln k RIGHT ) =k TIMES {1} over {sqrt {k}} + sqrt {k} =2 sqrt {k}$",
   "ㄱ. 두 함수 $f(x)$, $g(x)$는 극솟값만 갖고 극댓값은 갖지 않는다. (거짓)",
   "ㄴ. 두 함수 $f(x)$, $g(x)$의 극솟값은 $2 sqrt {k}$로 서로 같다. (참)",
   "ㄷ. $alpha = {1} over {2} ln k$, $beta = it - {1} over {2} ln k$이므로 $alpha + beta =0$ (참)",
   "따라서 옳은 것은 ㄴ, ㄷ이다."],
  bogi=["ㄱ. 두 함수 $f(x)$, $g(x)$는 극댓값과 극솟값을 모두 갖는다.", "ㄴ. 두 함수 $f(x)$, $g(x)$의 극솟값은 서로 같다.",
        "ㄷ. 함수 $f(x)$는 $x= alpha$에서 극소이고, 함수 $g(x)$는 $x= beta$에서 극소이면 $alpha + beta =0$이다."])

# ================================================================ 7단원 도함수의 활용 (2)
N(1438, ["$0 leq x leq 2$에서 정의된 두 함수", "$f(x)= {x-1} over {x ^{2} +3}$, $g(x)=2x ^{2} e ^{-x+2}$",
         "에 대하여 합성함수 $(f circ g)(x)$의 최댓값을 $M$, 최솟값을 $m$이라 할 때, $M-m$의 값을 구하시오."],
  "${1} over {2}$",
  ["$g prime (x)=4xe ^{-x+2} -2x ^{2} e ^{-x+2} =2x(2-x)e ^{-x+2}$",
   "$0<x<2$에서 $g prime (x)>0$이므로 함수 $g(x)$는 $0 leq x leq 2$에서 증가하고, $g(0)=0$, $g(2)=8$이므로 $0 leq g(x) leq 8$",
   "$g(x)=t$로 놓으면 $0 leq t leq 8$이고 $(f circ g)(x)=f(t)= {t-1} over {t ^{2} +3}$",
   "$f prime (t)= {LEFT ( t ^{2} +3 RIGHT ) -(t-1) TIMES 2t} over {LEFT ( t ^{2} +3 RIGHT ) ^{2}} = {-(t+1)(t-3)} over {LEFT ( t ^{2} +3 RIGHT ) ^{2}}$",
   "$0<t<8$일 때, $f prime (t)=0$에서 $t=3$",
   "$0<t<3$에서 $f prime (t)>0$, $3<t<8$에서 $f prime (t)<0$이므로 $f(t)$는 $t=3$에서 극대이면서 최대이다.",
   "$f(0)= it - {1} over {3}$, $f(3)= {1} over {6}$, $f(8)= {7} over {67}$이므로 $M= {1} over {6}$, $m= it - {1} over {3}$",
   "$therefore M-m= {1} over {6} - LEFT ( - {1} over {3} RIGHT ) = {1} over {2}$"])

N(1442, ["그림과 같이 가로, 세로의 길이가 각각 $10$, $4$인 직사각형 모양의 종이를 꼭짓점 $rm B$가 변 $rm AD$ 위의 점 $rm P$에 놓이도록 $overline {rm QR}$를 접는 선으로 하여 접었다. 선분 $rm QR$의 길이가 최소일 때의 선분 $rm PQ$의 길이를 구하시오."],
  "$3$",
  ["$overline {rm PQ} =x$라 하면 $overline {rm BQ} =x$, $overline {rm AQ} =4-x$이므로 직각삼각형 $rm AQP$에서",
   "$overline {rm AP} = sqrt {x ^{2} -(4-x) ^{2}} = sqrt {8x-16}$ $(2<x leq 4)$",
   "$overline {rm PR} = overline {rm BR} =y$라 하고 점 $rm P$에서 변 $rm BC$에 내린 수선의 발을 $rm H$라 하면 직각삼각형 $rm PHR$에서",
   "$overline {rm PH} =4$, $overline {rm HR} = left| y- sqrt {8x-16} right|$이므로",
   "$y ^{2} =4 ^{2} + LEFT ( y- sqrt {8x-16} RIGHT ) ^{2}$, $2y sqrt {8x-16} =8x$",
   "$therefore y= {4x} over {sqrt {8x-16}}$",
   "직각삼각형 $rm PQR$에서 $overline {rm QR} ^{2} =x ^{2} +y ^{2} =x ^{2} + {16x ^{2}} over {8x-16} = {x ^{3}} over {x-2}$",
   "$f(x)= {x ^{3}} over {x-2}$이라 하면 $f prime (x)= {3x ^{2} (x-2)-x ^{3}} over {(x-2) ^{2}} = {2x ^{2} (x-3)} over {(x-2) ^{2}}$",
   "$2<x<3$에서 $f prime (x)<0$, $3<x<4$에서 $f prime (x)>0$이므로 $f(x)$는 $x=3$에서 극소이면서 최소이다.",
   "따라서 선분 $rm QR$의 길이가 최소일 때의 선분 $rm PQ$의 길이는 $3$이다."], pic=True)

# ================================================================ 8단원 부정적분
N(1644, ["실수 전체의 집합에서 연속인 함수 $f(x)$에 대하여", "$f prime (x)=a sin 2x$, $lim _{x rarrow {pi} over {12}} {{f(x)} over {x- {pi} over {12}}} =a+1$",
         "일 때, $af LEFT ( {pi} over {4} RIGHT )$의 값을 구하시오. (단, $a$는 상수이다.)"],
  "$sqrt {3}$",
  ["$lim _{x rarrow {pi} over {12}} {{f(x)} over {x- {pi} over {12}}} =a+1$에서 $x rarrow {pi} over {12}$일 때, (분모)$` rarrow `0$이고 극한값이 존재하므로 (분자)$` rarrow `0$이어야 한다.",
   "$therefore f LEFT ( {pi} over {12} RIGHT ) =0$ …… ㉠",
   "즉, $lim _{x rarrow {pi} over {12}} {{f(x)-f LEFT ( {pi} over {12} RIGHT )} over {x- {pi} over {12}}} =f prime LEFT ( {pi} over {12} RIGHT ) =a+1$이므로",
   "$a sin {pi} over {6} = {a} over {2} =a+1$ $therefore a= it -2$",
   "$f prime (x)= it -2 sin 2x$이므로 $f(x)= int (-2 sin 2x)dx= cos 2x+C$",
   "㉠에서 $f LEFT ( {pi} over {12} RIGHT ) = cos {pi} over {6} +C=0$이므로 $C= it - {sqrt {3}} over {2}$",
   "따라서 $f(x)= cos 2x- {sqrt {3}} over {2}$이므로",
   "$af LEFT ( {pi} over {4} RIGHT ) = it -2 TIMES LEFT ( cos {pi} over {2} - {sqrt {3}} over {2} RIGHT ) = sqrt {3}$"])

N(1658, ["실수 전체의 집합에서 미분가능한 함수 $f(x)$의 역함수를 $g(x)$라 하자. 두 함수 $f(x)$, $g(x)$에 대하여 $f(x)g prime (f(x))= {3 ^{x} +1} over {3 ^{x} ln 3}$이고 $f(0)=2$일 때, $f(2)$의 값을 구하시오."],
  "$10$",
  ["$g(x)$는 $f(x)$의 역함수이므로 $g(f(x))=x$",
   "양변을 $x$에 대하여 미분하면 $g prime (f(x))f prime (x)=1$이므로 $g prime (f(x))= {1} over {f prime (x)}$",
   "$f(x)g prime (f(x))= {f(x)} over {f prime (x)} = {3 ^{x} +1} over {3 ^{x} ln 3}$에서 ${f prime (x)} over {f(x)} = {3 ^{x} ln 3} over {3 ^{x} +1}$",
   "이때 $LEFT ( 3 ^{x} +1 RIGHT ) prime =3 ^{x} ln 3$이므로 양변을 $x$에 대하여 적분하면",
   "$int {f prime (x)} over {f(x)} dx= int {3 ^{x} ln 3} over {3 ^{x} +1} dx$",
   "$ln left| f(x) right| = ln LEFT ( 3 ^{x} +1 RIGHT ) +C$",
   "$f(0)=2$이므로 $ln 2= ln 2+C$ $therefore C=0$",
   "$left| f(x) right| =3 ^{x} +1>0$이고 함수 $f(x)$는 연속이며 $f(0)=2>0$이므로 $f(x)=3 ^{x} +1$",
   "$therefore f(2)=9+1=10$"])

if __name__ == "__main__":
    out = dict(src="NB", kind="nb", pics={}, items=[ITEMS[k] for k in sorted(ITEMS)])
    json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False)
    print("NB", len(ITEMS))
