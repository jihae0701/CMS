# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 9단원 정적분 — 문항 고르기 (2026-12-31)
STEP 1·2: 2018 내신고쟁이 미적분 3-2 정적분(G32) — STEP 1은 고쟁이 STEP 1(960~1009), STEP 2는 고쟁이 STEP 2(1010~1077)
  (고쟁이 STEP 3은 쓰지 않음)
STEP 3: 수능특강 미적분 06강(SN) Level 2·3·대표 기출 중 정적분 문항(169~172·174~179 모두),
  기출의 미래 03강(GM) 정적분 문항(출처는 기출_출처표에서 찾아 적음).
"""
# 개념·유형: 1 정적분의 성질 / 2 치환적분법을 이용한 정적분 / 3 부분적분법을 이용한 정적분 / 4 정적분으로 정의된 함수
# 고쟁이 유형 01 → 1, 02·03 → 2, 04 → 3, 05·06·07 → 4
SUBHEAD = True        # '$LEFT ( 1 RIGHT ) …$' 머리를 글자 '(1)'로
PIC_TEXT = {"G32:image6": "(*)", "G32:image8": "", "G32:image9": "다른 풀이", "G32:image19": " …… (*)", "G32:image20": "(*)", "G32:image21": "다른 풀이"}


def g(n, **k):
    return dict(k, id="G32:%d" % n)


STEP1 = [
    [g(962), g(965), g(967), g(968), g(969), g(972)],
    [g(975), g(976), g(977), g(978), g(979),
     g(980, stem="$1$보다 큰 실수 $a$에서 정의된 함수 $f(a)= int _{1} ^{a} {{sqrt {ln x}} over {x} `dx}$에 대하여 $f(a ^{4} )=kf(a)$일 때, 상수 $k$의 값을 구하시오.", ans=[["e", "8"]],
       srep=[("RIGHT } =8f LEFT ( a RIGHT )", "RIGHT } =8f LEFT ( a RIGHT )$이므로 $k=8")]),
     g(983, rep=[("tan ^{3} x", "tan ^{2} x")]), g(984),
     g(986, join=True, srep=[("int _{0} ^{{pi } over {3}}", "int _{0} ^{{pi } over {4}}")]), g(988)],
    [g(989, srep=[(" (3) ", "(3) ")], sol_split=["(3) "]), g(992), g(993), g(996), g(997), g(999)],
    [g(1001, srep=[("k= {1} over {e-2}", "k= {1} over {2-e}")],
       sol_box=["(*) ${d} over {dt} (t`ln `t-t)=ln `t$이므로 $int _{1} ^{e} {ln `t`dt} = LEFT [ t`ln `t-t RIGHT ] _{1} ^{e}$로 계산할 수도 있다."]),
     g(1002, srep=[("int _{1} ^{2} {f(t)`dt=k`}", "int _{0} ^{2} {f(t)`dt=k`}")]), g(1004), g(1005),
     g(1007, rep=[("{f(x)`dx=e", "{f(t)`dt=e")], srep=[("{f(x)`dx=e", "{f(t)`dt=e")]),
     g(1008, srep=[("lim _{x -> 0} {{1} over {x ^{2} -1} int _{0} ^{x}", "lim _{x -> 1} {{1} over {x ^{2} -1} int _{1} ^{x}"),
                   ("lim _{x -> 0} {{F(x)-F(1)} over {x ^{2} -1}}", "lim _{x -> 1} {{F(x)-F(1)} over {x ^{2} -1}}"),
                   ("lim _{x -> 0} {LEFT { {F(x)-F(1)}", "lim _{x -> 1} {LEFT { {F(x)-F(1)}")]), g(1009)],
]
BM = dict(box_mid=True)
STEP2 = [
    [g(1010, stem="비어 있는 물통에 $t$분 동안 물을 넣었을 때의 수면의 높이를 $h$ cm라 하면 ${dh} over {dt} = {5} over {t+2}$인 관계가 성립한다. 이 물통에 $6$분 동안 물을 넣었을 때 수면의 높이를 구하시오. (단, $ln `2=0.7$로 계산한다.)",
       ans=[["e", "7"], ["t", " cm"]], srep=[("=7(rmcm)", "=7")]),
     g(1011, srep=[("`-cos RIGHT |", "`-cos`x RIGHT |")] + [("(*)", ""), ("이므로 ……", "이므로")], sol_box=[]),
     g(1012, rep=[("상수", "상수 "), ("의 값?", "의 값을 구하시오.")]),
     g(1013, srep=[("I _{n} = int _{2(n+1) pi } ^{2(n+1) pi + {pi } over {6}}", "I _{n} = int _{2n pi + {pi } over {6}} ^{2(n+1) pi + {pi } over {6}}"),
                   ("{f(x)} `dx`= int _{2n pi } ^{2n pi + {pi } over {6}} {f(x)}", "{LEFT | cos``x RIGHT |} `dx`= int _{2n pi } ^{2n pi + {pi } over {6}} {LEFT | cos``x RIGHT |}")]),
     g(1014, srep=[("=4 int _{0} ^{ln``12}", "=4 int _{0} ^{ln``2}")])],
    [g(1016, ans="ㄱ, ㄴ, ㄷ", rep=[("8(4- sqrt {2)}", "8(4- sqrt {2} )")], srep=[("{4(8-2 sqrt {2)}} over {3} = {8(4- sqrt {2)}}", "{4(8-2 sqrt {2} )} over {3} = {8(4- sqrt {2} )}")]),
     g(1017, srep=[("LEFT [ x RIGHT ] _{0} ^{pi} ` int", "LEFT [ x RIGHT ] _{0} ^{pi} - int"),
                   ],
       sol_box=["(*) $int _{0} ^{pi } {sin ^{2} `x`dx}$는 다음과 같이 계산할 수도 있다.",
                "$cos `(2x)=cos `(x+x)=cos ^{2} `x-sin ^{2} `x=1-2`sin ^{2} `x$에서 $sin ^{2} `x= {1-cos `(2x)} over {2}$이므로",
                "$int _{0} ^{pi } {sin ^{2} `x`dx} = int _{0} ^{pi } {{1-cos `(2x)} over {2} `dx} = {1} over {2} LEFT [ x- {1} over {2} sin `(2x) RIGHT ] _{0} ^{pi } = {pi } over {2}$"]),
     g(1020, srep=[("(cos`x+sin`x)dx`=dt", "(cos`x-sin`x)dx`=dt")]), g(1022),
     g(1023, srep=[("lim _{x-> INF } {x ^{n} `=0}", "lim _{n-> INF } {x ^{n} `=0}"), ("lim _{x-> INF } {{1} over {x ^{n}} =0}", "lim _{n-> INF } {{1} over {x ^{n}} =0}")]),
     g(1024),
     g(1026, sol_drop_has=["f(4x+1)= {cases"], sol_ins=[(17, "$f(4x+1)= {cases{1&LEFT ( - {1} over {4} LEQ x<0 RIGHT )#8x+1&LEFT ( 0 LEQ x< {1} over {4} RIGHT )#3&LEFT ( {1} over {4} LEQ x LEQ {3} over {4} RIGHT )}}$이므로")], stem="닫힌구간 $[0,~4]$에서 정의된 함수 $f(x)$가\n$f(x)= {cases{1&(0 LEQ x<1)#2x-1&(1 LEQ x<2)#3&(2 LEQ x LEQ 4)}}$\n일 때, $int _{0} ^{{1} over {2}} {8 sqrt {x} f(4x+1)`dx=p+q sqrt {2}}$이다. $30(p+q)$의 값을 구하시오. (단, $p$, $q$는 유리수이다.)",
       ans=[["e", "104"]],
       srep=[("+ int _{1} ^{3} {3 sqrt {k} `dk}", "+ int _{1} ^{2} {3 sqrt {k} `dk}"), ("int _{0} ^{{1} over {4}} {8 sqrt {x} (8x+1)", "= int _{0} ^{{1} over {4}} {8 sqrt {x} (8x+1)")]),
     g(1027, ans="ㄱ, ㄷ", rep=[("에 대하여 항상 성립하는 것만을 ", "에 대하여 "), ("에서 있는 대로 고르시오.", "에서 항상 성립하는 것만을 있는 대로 고르시오.")]),
     g(1029, sol_box=["(*) 연속함수 $f(x)$에 대하여 $int _{-a} ^{a} {f(x)`dx} = int _{0} ^{a} {LEFT { f(x)+f(-x) RIGHT } `dx}$가 성립함을 이용하였다."]),
     g(1030, join=True, srep=[("=2 int _{0} ^{1} {f(x)dx`=8````( BECAUSE ``조건``(가)``)}", "=2 int _{0} ^{1} {f(x)`dx} =8$ (∵ 조건 (가))$")]), g(1031), g(1032, box_mid=True, srep=[("-1= {dk} over {dx}", "-1= {dk} over {dt}"), ("그패프", "그래프"), ("(가)에서  ", "(가)에서 "), ("a-t RIGHT ) dx", "a-t RIGHT ) dt")]),
     g(1033, box_mid=True, srep=[("하면", "라 하면")]), g(1034, box_mid=True,
       sol_box=["(*) 함수 $f(x)$의 주기가 $2$이므로 구간 $[1,~12]$에서의 정적분은 구간 $[1,~2]$에서의 정적분 $6$개와 구간 $[2,~3]$에서의 정적분 $5$개의 합과 같다."], srep=[("{f(2x)=7}", "{f(2x)`dx=7}")]), g(1035),
     g(1039, sol_box=["(*) $cos ^{2} theta = {1+cos `(2 theta )} over {2}$를 이용하여 다음과 같이 계산할 수도 있다.",
       "$int _{- {pi } over {4}} ^{{pi } over {4}} {cos ^{2} theta `d theta } = int _{- {pi } over {4}} ^{{pi } over {4}} {{1+cos `(2 theta )} over {2} `d theta } = {1} over {2} LEFT [ theta + {1} over {2} sin `(2 theta ) RIGHT ] _{- {pi } over {4}} ^{{pi } over {4}} = {pi } over {4} + {1} over {2}$"]),
     g(1040, rep=[("4x^4 +4x ^2 +5", "4x^2 +4x +5")], srep=[("4x^4 +4x^2 +5", "4x^2 +4x +5")]), g(1041),
     g(1042, srep=[("int _{ -1} ^{1 } { } LEFT ( { x^4} over {1+x^2 }+1 RIGHT )`dx= { pi } over { 4}+ { 1} over { 3}", "int _{ 0} ^{1 } LEFT ( { x^4} over {1+x^2 }+1 RIGHT )`dx= { pi } over { 4}+ { 1} over { 3}")])],
    [g(1043), g(1044, srep=[("lim _{ x->1 } { } } LEFT { { f(x)-3RIGHT } =0", "lim _{ x->1 } LEFT { f(x)-3 RIGHT } =0"), ("lim _{ x->1 } { } } LEFT { { f(x)+4RIGHT } =0", "lim _{ x->3 } LEFT { f(x)+4 RIGHT } =0")]), g(1046), g(1047, srep=[("f(x) = t^2 int", "f(t) = t^2 int")]), g(1048, ans=[["e", "ln {4} over {sqrt {e}}"]]), g(1049, rep=[("LEFT { x vert x> -1 RIGHT }", "LEFT { x left| x> it -1 RIGHT }")]), g(1050),
     g(1051, stem="$n GEQ 3$인 자연수 $n$에 대하여 수열 $LEFT { a_n RIGHT }$의 일반항이\n$a_n = int _{0} ^{{pi } over {2}} {cos ^n x`dx}$\n일 때, $a_n$을 $n$과 $a_{n-2}$를 사용하여 나타내시오.", ans=[["e", "a_n = {n-1} over {n} a_{n-2}"]],
       srep=[("+ int _{ 0} ^{ { pi } over {2 } } { }cos^n x`dx `RIGHT }", "- int _{ 0} ^{ { pi } over {2 } } { }cos^n x`dx `RIGHT }")])],
    [g(1053), g(1054), g(1056), g(1057), g(1058), g(1059), g(1060, ans=[["e", "f(x)=3e^x"]]), g(1061), g(1063, join=True, srep=[("={ 2} over { pi }f(1)+ { 2} over { pi } int _{ 0} ^{1 }", "={ 2} over { pi }f(1)- { 2} over { pi } int _{ 0} ^{1 }")]), g(1064), g(1065), g(1067, srep=[("- x int _1 ^x-1", "- x int _0 ^x-1")]), g(1070), g(1071, srep=[("1= e^C+1", "1=e^{C+1}")]), g(1072, ans="ㄱ, ㄷ", srep=[("ㄱ.", "$ㄱ. $"), ("ㄴ.", "$ㄴ. $"), ("ㄷ.", "$ㄷ. $"), ("ㄱ,~ㄷ", "$ㄱ, ㄷ$")], rep=[("int _-1 ^2", "int _{-1} ^{x}")]), g(1073), g(1074), g(1076)],
]


def gm(n, src=None, **k):
    return dict(k, id="GM:%d" % n, **({"tag": src} if src else {}))


STEP3 = [gm(349, "2024학년도 수능 미적분 25번 [3점]"), "SN:169", {"id": "SN:170", "srep": [("int_0^1 `theta`d theta=", "int_0^1 `theta`dt=")]}, "SN:174",
         gm(365, "2021년 10월 고3 미적분 27번 [3점]", box_mid=True, rep=[("[-1, 3]", "$LEFT [ -1,~3 RIGHT ]$"), ("은 1이", "은 $1$이"), ("은 -2이", "은 $-2$이")]), "SN:171", "SN:175", "SN:176",
         gm(355, "2020년 9월 고3 18번 [4점]", ans="ㄱ, ㄴ"), "SN:172", {"id": "SN:177", "srep": [("1over2 int_k^1-k", "1over2 int_-k^1-k")]},
         gm(353, "2020년 9월 고3 20번 [4점]"), "SN:178", gm(416, "2023학년도 수능 미적분 29번 [4점]", box_mid=True),
         gm(367, "2021년 9월 고3 미적분 28번 [4점]",
            stem="좌표평면에서 원점을 중심으로 하고 반지름의 길이가 $2$인 원 $C$와 두 점 $rm A (2,~0)$, $rm B (0,~-2)$가 있다. 원 $C$ 위에 있고 $x$좌표가 음수인 점 $rm P$에 대하여 $angle {rm PAB} = theta $라 하자.\n점 $rm Q (0,~2`cos `theta )$에서 직선 $rm BP$에 내린 수선의 발을 $rm R$라 하고, 두 점 $rm P$와 $rm R$ 사이의 거리를 $f( theta )$라 할 때, $int _{{pi } over {6}} ^{{pi } over {3}} {f( theta )`d theta }$의 값을 구하시오.",
            ans=[["e", "{2 sqrt {3} -3} over {2}"]],
            srep=[("∠RQB=", "$angle {rm RQB} =$"), ("∠QBR=", "$angle {rm QBR} =$"), ("직각삼각형 QRB", "직각삼각형 $rm QRB$"), ("삼각형 APB", "삼각형 $rm APB$")]), gm(420, "2021년 10월 고3 미적분 29번 [4점]",
            srep=[("{cases{-2t~~~~~(-1 LEQ `sin(ax)<`-t)&#eqalign{‌2`sin(ax)~(-t LEQ `sin(ax)<t)# 2t~~~~~~~(t LEQ `sin(ax) LEQ 1)}&}}",
                   "{cases{-2t&(-1 LEQ sin `(ax)< it-t)#2`sin `(ax)&(-t LEQ sin `(ax)<t)#2t&(t LEQ sin `(ax) LEQ 1)}}")]),
         gm(373, "2022년 10월 고3 미적분 28번 [4점]", ans=[["e", "6 pi "]], rep=[("6이다", "$6$이다"), ("0", ""), (", ", ""), ("4 pi", ""), ("]", ""), ("[", "$LEFT [ 0,~4 pi RIGHT ]$")]), {"id": "SN:179", "tag": "2024년 9월 고3 미적분 28번 [4점]"},
         gm(430, "2022학년도 수능 미적분 30번 [4점]", box_mid=True), gm(433, "2024학년도 수능 미적분 30번 [4점]", rep=[("위의 점", " 위의 점")])]

# 2026-12-31 뺌(90문제 이하로, 사용자 승인): 비슷한 문항이 남는 STEP 2 문항. 옛 번호 — 목록 번호
del STEP2[3][17]      # 79번 G32:1076
del STEP2[3][12]      # 74번 G32:1070
del STEP2[3][1]      # 63번 G32:1054
del STEP2[3][0]      # 62번 G32:1053
del STEP2[2][2]      # 56번 G32:1046
del STEP2[1][16]      # 51번 G32:1040
del STEP2[1][13]      # 48번 G32:1034
del STEP2[1][8]      # 43번 G32:1029
del STEP2[0][1]      # 31번 G32:1011
