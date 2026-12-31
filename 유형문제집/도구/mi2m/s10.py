# -*- coding: utf-8 -*-
"""CLIMATH(m) 미적분Ⅱ 10단원 정적분의 활용 — 문항 고르기 (2026-12-31)
STEP 1·2: 2018 내신고쟁이 미적분 3-3 정적분의 활용(G33) — STEP 1은 고쟁이 STEP 1(1093~1166), STEP 2는 고쟁이 STEP 2(1171~1251)
  (고쟁이 STEP 3은 쓰지 않음. 유형 01 구분구적법은 뺌)
  CLIMATH(c) 10단원과 같거나 거의 같아 뺀 것: 1105(2)=c 64(1), 1119=c 31, 1120=c 8(1), 1124=c 36, 1125=c 12(2), 1131=c 37, 1132·1134=c 39, 1136=c 47,
  1156·1160=c 60, 1157·1165=c 21(2), 1163=c 63, 1243=c 57
STEP 3: 수능특강 미적분 07강(SN) Level 2·3·대표 기출 202~212 모두, 기출의 미래 03강(GM) 374·399·400·405·408·413·415
  (GM 377은 1107(1)과 같은 계산이라 뺌)
"""
# 개념·유형: 1 정적분과 급수 / 2 곡선과 좌표축 사이의 넓이 / 3 두 곡선 사이의 넓이 / 4 넓이의 활용 / 5 입체도형의 부피 / 6 직선 위 / 7 평면 위·곡선의 길이
SUBHEAD = True
PIC_TEXT = {"G33:image5": "(*)", "G33:image45": "(*)", "G33:image60": "(*)", "G33:image114": "(*)", "G33:image10": "다른 풀이", "G33:image20": "",
            "G33:image83": "", "G33:image84": "", "G33:image39": "", "G33:image36": " …… (*)", "G33:image37": "(*)"}


def g(n, **k):
    return dict(k, id="G33:%d" % n)


E = lambda s: [["e", s]]
COS2 = "int _{0} ^{pi } {cos ^{2} `x`dx} = int _{0} ^{pi } {{1+cos `(2x)} over {2} `dx} = {1} over {2} LEFT [ x+ {1} over {2} sin `(2x) RIGHT ] _{0} ^{pi } = {pi } over {2}"

STEP1 = [
    [g(1093), g(1097, rep=[("{n  ^{2} +n  ^{2}  ^{`}}", "{n  ^{2} +n  ^{2}}")], srep=[("{n  ^{2} +n  ^{2}  ^{`}}", "{n  ^{2} +n  ^{2}}")], sol_set=[(5, "$int _{0} ^{1} {{x} over {1+x ^{2}} dx} = {1} over {2} int _{1} ^{2} {{1} over {t} dt} = {1} over {2} LEFT [ ln `t RIGHT ] _{1} ^{2} = {ln `2} over {2}$")]), g(1100),
     g(1105, stem="$lim _{n -> INF } {{6} over {n} ln LEFT ( {n+3} over {n} TIMES {n+6} over {n} TIMES {n+9} over {n} TIMES CDOTS TIMES {4n} over {n} RIGHT )}$의 값을 구하시오.",
       ans=E("16`ln `2-6"), sol_drop=[8, 9, 10, 11, 12, 13], srep=[("{3k} over {3} RIGHT )", "{3k} over {n} RIGHT )"), ("(1) ", "")]),
     g(1107, sol_box=["(*) 다음과 같이 계산할 수도 있다.", "$" + COS2 + "$"])],
    [g(1114, stem="곡선 $y=xe ^{x}$과 $x$축 및 두 직선 $x= it-1$, $x=1$로 둘러싸인 도형의 넓이를 구하시오.", ans=E("2- {2} over {e}")),
     g(1115, stem="곡선 $y= {1} over {x ^{2} +3x+2}$과 $x$축 및 두 직선 $x=1$, $x=3$으로 둘러싸인 도형의 넓이를 구하시오.", ans=E("ln {6} over {5}")),
     g(1116, stem="곡선 $y=2x sqrt {x ^{2} +3}$과 $x$축 및 두 직선 $x= it-1$, $x=1$로 둘러싸인 도형의 넓이를 구하시오.", ans=E("{32} over {3} -4 sqrt {3}")),
     g(1121, srep=[("int _{1} ^{x} {y ^{{2} over {3}} dy}", "int _{1} ^{k} {y ^{{2} over {3}} dy}")])],
    [g(1123), g(1126, rep=[("및 ", " 및 ")]),
     g(1127, srep=[("int _{{pi } over {4}} ^{{5} over {4} pi } {LEFT | `sinx-cosx RIGHT | dx}", "int _{{pi } over {4}} ^{{9} over {4} pi } {LEFT | `sinx-cosx RIGHT | dx}")]),
     g(1128, sol_set=[(4, "$THEREFORE x=0$ 또는 $x= {pi } over {2}$")])],
    [g(1130, sol_box=["(*) $int _{-3} ^{15} {LEFT ( {1} over {2} x+ {3} over {2} RIGHT ) `dx}$의 값은 밑변의 길이가 $18$, 높이가 $9$인 직각삼각형의 넓이와 같다."]),
     g(1133, srep=[("{2exdx}", "{2ex`dx}"), ("_{0} ^{{} ^{{1} over {2}}}", "_{0} ^{{1} over {2}}")]), g(1137), g(1138)],
    [g(1140, stem="그림과 같은 모양의 빈 그릇에 물을 채우려고 한다. 바닥으로부터 물의 높이가 $x rm cm$일 때 수면의 넓이는 $4x sqrt {x ^{2} +9} rm cm ^{2}$라 한다. 물의 높이가 $4 rm cm$가 될 때까지 물을 채울 때, 채운 물의 부피를 구하시오.",
       ans=E("{392} over {3} rm cm ^{3}"), srep=[("LEFT ( cm ^{3} RIGHT )", "LEFT ( rm cm ^{3} RIGHT )")]),
     g(1141, stem="어떤 그릇에 물을 부었더니 물의 깊이가 $x rm cm$일 때, 수면의 넓이는 $(e ^{4x} -e ^{2x} ) rm cm ^{2}$라 한다. 이 그릇에 담긴 물의 부피가 ${(e ^{12} -1) ^{2}} over {4} rm cm ^{3}$일 때, 이 그릇에 담긴 물의 깊이를 구하시오.",
       ans=E("6 rm cm"), srep=[("int _{0} ^{4k} {", "int _{0} ^{k} {"), ("LEFT ( cm RIGHT )", "LEFT ( rm cm RIGHT )")],
       sol_box=["(*) $f(x)= {(e ^{2x} -1) ^{2}} over {4}$이라 하면 $x>0$에서 $f prime (x)=e ^{2x} (e ^{2x} -1)>0$이므로 함수 $f(x)$는 증가한다. 따라서 $f(k)=f(6)$을 만족시키는 양수 $k$의 값은 $6$뿐이다."]),
     g(1146, srep=[("{x`sinxdx}", "{x`sinx`dx}"), ("{cosxdx}", "{cosx`dx}")]),
     g(1150, drop_box=True, stem="두 곡선 $y=e ^{x}$, $y= it-e ^{-x}$과 두 직선 $x= it-1$, $x=1$로 둘러싸인 도형을 밑면으로 하는 입체도형이 있다. 이 입체도형을 $x$축과 수직인 평면으로 자른 단면이 정사각형일 때, 이 입체도형의 부피를 구하시오.",
       ans=E("e ^{2} - {1} over {e ^{2}} +4"))],
    [g(1151), g(1152)],
    [g(1155), g(1158), g(1159), g(1164), g(1166, srep=[("{-2x} over {1-x} RIGHT )", "{-2x} over {1-x ^{2}} RIGHT )"), ("{x ^{2} +1} over {1-x} RIGHT )", "{x ^{2} +1} over {1-x ^{2}} RIGHT )")])],
]
STEP2 = [
    [g(1171, ans="ㄱ, ㄴ, ㄹ, ㅁ"), g(1172), g(1173), g(1177), g(1178), g(1180),
     g(1182, stem="그림과 같이 길이가 $2a$인 선분 $rm AB$를 지름으로 하는 반원의 호 $rm AB$를 $n$등분하여 양 끝점과 각 등분점을 차례로 $rm P _{0} (=A)$, $rm P _{1}$, $rm P _{2}$, $cdots$, $rm P _{it n} (=B)$라 할 때, $lim _{n -> INF } {{bar{rm AP _{1} it} + bar{rm AP _{2} it} + CDOTS + bar{rm AP _{it n} it}} over {n}}$의 값을 구하시오. (단, $a$는 양수이다.)", ans=E("{4a} over {pi }"),
       srep=[("left[-cos`x{right]", "LEFT [ -cos`x RIGHT ]")]),
     g(1184, rep=[("rm P _{it n rm -1}", "rm P _{it n-1}")], sol_drop=[11], sol_set=[(10, "[참고] $cos {{pi } over {2}} =0$이므로 다음이 성립한다.")], srep=[("c", ""), ("t ^{2} {right]", "t ^{2} RIGHT ]")])],
    [g(1187, sol_set=[(5, "$=2 LEFT { int _{0} ^{1} {f(t)`dt} + int _{1} ^{3} {f(t)`dt} RIGHT }$"), (6, "$=2 TIMES (2-5)= it-6$")], srep=[("x{le}1", "x LEQ 1")]),
     g(1189, srep=[("닫힌 구간", "닫힌구간"), ("닫힌 구간", "닫힌구간")]),
     g(1190, rep=[(">{-1}", "> it -1")], srep=[(">{-1", "> it -1"), ("LEFT ( t{ge1 RIGHT )", "LEFT ( t GEQ 1 RIGHT )")],
       sol_set=[(5, "$= LEFT [ ln LEFT { 1+f(x) RIGHT } RIGHT ] _{1} ^{t}$"), (6, "$=ln LEFT { 1+f(t) RIGHT } -ln LEFT { 1+f(1) RIGHT } =4`ln `t$"), (8, "$ln LEFT { 1+f(t) RIGHT } =4`ln `t+ln `2=ln `2t ^{4}$")]),
     g(1191, rep=[("이등 분할", "이등분할")]),
     g(1193, rep=[("0{le}x{le}2", "0 LEQ x LEQ 2")], srep=[("0{le}x{le}2", "0 LEQ x LEQ 2"), ("{right]", "RIGHT ]"), ("dx=left[", "dx= LEFT [ ")]),
     g(1194, box_mid=True, srep=[("f`' LEFT ( x RIGHT ) {le0", "f`' LEFT ( x RIGHT ) LEQ 0"), ("2x`f`' LEFT ( x RIGHT ) {ge0", "2x`f`' LEFT ( x RIGHT ) GEQ 0"), ("2x`f`' LEFT ( x RIGHT ) {le0", "2x`f`' LEFT ( x RIGHT ) LEQ 0")]),
     g(1195, srep=[("닫힌 구간", "닫힌구간"), ("n`left[`sin", "n LEFT [ sin"), ("{right]", "RIGHT ]")]),
     g(1196, srep=[("{ge0", "GEQ 0"), ("{le0", "LEQ 0")])],
    [g(1197), g(1200), g(1201), g(1202, rep=[("닫힌 구간", "닫힌구간"), ("left[0,~pi{right]", "LEFT [ 0,~ pi RIGHT ]")]),
     g(1204, sol_set=[(7, "$= LEFT [ (x-1)e ^{x} RIGHT ] _{0} ^{2} - int _{0} ^{2} {e ^{x} `dx}$"), (8, "$=e ^{2} +1- LEFT [ e ^{x} RIGHT ] _{0} ^{2} =2$")])],
    [g(1199, rep=[("이등 분할", "이등분할")], srep=[("ln`xdx=", "ln`x`dx=")]),
     g(1205, stem="그림과 같이 곡선 $y=e ^{-2x}$과 $y$축 및 직선 $y= sqrt {e}$로 둘러싸인 도형을 $A$, 곡선 $y=e ^{-2x}$과 $x$축, $y$축 및 직선 $x=k$로 둘러싸인 도형을 $B$라 하자. $A$의 넓이와 $B$의 넓이가 서로 같을 때, $e ^{4k+1}$의 값을 구하시오. (단, $k$는 양수이다.)", ans=E("4")),
     g(1207, rep=[("S_1 , ```0 le x le pi", "S_1 $, $0 le x le pi")]),
     g(1208, sol_set=[(0, "두 곡선 $y=sin `x$, $y=a cos `x$의 교점의 $x$좌표를"), (1, "$theta LEFT ( 0 LEQ theta LEQ {pi } over {2} RIGHT )$라 하자.")]),
     g(1211, srep=[("y-e^nx = n e^", "y-e^nt = n e^"), ("이 직선의 원점을", "이 직선이 원점을")]),
     g(1212, rep=[("및 ", " 및 ")], srep=[("및 ", " 및 ")]),
     g(1213, stem="곡선 $f(x)=sin LEFT ( {pi } over {2} -x RIGHT ) LEFT ( 0 LEQ x LEQ {pi } over {2} RIGHT )$와 이 곡선 위의 점 $(t,~f(t))$에서의 접선 및 $x$축으로 둘러싸인 도형의 넓이가 ${3} over {2}$일 때, $sin `t$의 값을 구하시오.",
       ans=E("{5- sqrt {21}} over {2}"), srep=[("={cos^2 t} over{2sint}  +sint-1 = 3 over2 ,", "{cos^2 t} over{2sint}  +sint-1 = 3 over2 ,"), ("2sin^2 t -5sin t+1=0", "sin^2 t -5sin t+1=0")]),
     g(1215), g(1217), g(1218, srep=[("e^x ge 0", "e^x > 0")]),
     g(1219, rep=[("S_n overn", "S_n over {n^2}")])],
    [g(1222, srep=[("{rm sin }", "sin "), ("{rm sin }", "sin "), ("{rm sin }", "sin "), ("{rm sin }", "sin ")]), g(1225, srep=[("root{5-x^2 }", "root{25-x^2 }"), ("작은 부분의 부피는 ", "작은 부분의 부피 ")]), g(1226, srep=[("( root1-x^2 )^2 pi", "( root {1-x^2} )^2 pi")]), g(1228, srep=[("ROOT3 OVER4\t", "root3 over4 "), ("{rm cos }", "cos ")]),
     g(1230, rep=[("밑면으로 하는 입체도형이다", "밑면으로 하는 입체도형이 있다")], srep=[("2root2  {rm sin }x", "2root2 sin x"), ("2root2 {rm sin } x", "2root2 sin x"), ("2root2 {rm sin }x", "2root2 sin x"), ("{ rm bar PR}  = 4 sin x", "{ rm bar PQ}  = 4 sin x")],
       sol_box=["$therefore int _{0} ^{pi } {sin ^{2} `x`dx} = {pi } over {2}$", "㉠에서 구하는 값은 $V=(8-2 pi ) times {pi } over {2} =4 pi - pi ^{2}$", "(*) 다음과 같이 계산할 수도 있다.", "$int _{0} ^{pi } {sin ^{2} `x`dx} = int _{0} ^{pi } {{1-cos `(2x)} over {2} `dx} = {1} over {2} LEFT [ x- {1} over {2} sin `(2x) RIGHT ] _{0} ^{pi } = {pi } over {2}$"]),
     g(1232, srep=[("+ int _0 ^1 cos (pi x )dx", "+ 1over2pi int _0 ^1 cos (pi x )dx"), ("1over2pi + 1over2pi left[ sin", "1over2pi + 1over{2pi^2} left[ sin"), ("구하는 입체도형의 부피", "구하는 입체도형의 부피 ")]),
     g(1235, srep=[("선부", "선분"), ("위를 움직이는 점 ", " 위를 움직이는 점 ")]), g(1236, srep=[("root36-y^2", "root {36-y^2}")]), g(1237)],
    [g(1241, rep=[("v_{rmp}", "v_{rm P}")], srep=[("- 1over x `cos `(pi t)", "- 1over pi `cos `(pi t)")]),
     g(1242, ans="ㄴ, ㄷ", rep=[("rm 2pi", "2 pi")], srep=[("따라서 선지 중 옳은 것은 ㄴ, ㄷ 이다.", "따라서 옳은 것은 ㄴ, ㄷ이다.")])],
    [g(1239), g(1240), g(1245, sol_set=[(9, "$t=1$일 때 점 $rm P$의 속력이 최소이므로")]),
     g(1246, srep=[("y = 3 `sin `t + sin `(3t)", "y = 3 `sin `t - sin `(3t)"), ("-3 left{ sin `t -sin` (3t) right}", "-3 left{ sin `t +sin` (3t) right}"),
                   ("cos ^2 `t + 2` cos `t ` cos ` (3t)", "cos ^2 `t - 2` cos `t ` cos ` (3t)")]),
     g(1248, rep=[("위의 점 ", " 위의 점 "), ("위에 있을 때", " 위에 있을 때")], srep=[("위에 있으므로", " 위에 있으므로"), ("dx over dy = 1", "dx over dt = 1")]), g(1250), g(1251)],
]


def gm(n, src=None, **k):
    return dict(k, id="GM:%d" % n, **({"tag": src} if src else {}))


def sn(n, **k):
    return dict(k, id="SN:%d" % n)


PT = [("점 P의", "점 $rm P$의"), ("점 P가", "점 $rm P$가")]
STEP3 = [
    gm(374, "2022학년도 수능 미적분 26번 [3점]"), sn(202), sn(204, srep=[("int_0^a f(x)", "int_0^alpha f(x)"), ("f`'(0)=0", "f`'(x)=0"), ("x=sqrt3 of2", "x= root {3} of {2}"), ("sqrt3 of2", "root {3} of {2}"), ("alpha=sqrt3 of2", "alpha = root {3} of {2}")]), sn(205, srep=[("over sqrt x `dx", "over {sqrt {x}} `dx"), ("over sqrt x `dx", "over {sqrt {x}} `dx")]),
    sn(208, srep=[("+3cost", "+3cos^2 t")]),
    gm(405, "2023학년도 수능 미적분 26번 [3점]", srep=[("sec ^{2 ^{t}} +tant", "sec ^{2} t+tant"), ("sec ^{2} x+ {sinx} over {cosx}", "sec ^{2} t+ {sint} over {cost}"), ("RIGHT ) dx", "RIGHT ) dt"),
        ("sec ^{2} x- {(cosx) prime } over {cosx}", "sec ^{2} t- {(cost) prime } over {cost}"), ("RIGHT } dx", "RIGHT } dt"), ("[tanx-ln vert cosx vert ]", "[tant-ln vert cost vert ]")]),
    gm(400, "2024년 10월 고3 미적분 26번 [3점]"),
    gm(399, "2024학년도 수능 미적분 26번 [3점]", srep=[("S(t)tdt", "S(t)dt")]),
    gm(408, "2022학년도 수능 미적분 27번 [3점]", rep=PT, srep=PT),
    sn(206), sn(203, rep=[("rmO", "rm O#"), ("rmO", "rm OP"), ("rm O#", "rm O")]), sn(207, srep=[("자은", "자른")]), sn(209, srep=[("sqrt1+4x^2", "sqrt {1+4x^2}"), ("sqrt1+16t^2", "sqrt {1+16t^2}")]), sn(210, sol_drop=list(range(16, 46))), sn(211),
    gm(413, "2024년 10월 고3 미적분 28번 [4점]"), sn(212, tag="2025학년도 수능 미적분 28번 [4점]"),
    gm(415, "2024학년도 수능 미적분 28번 [4점]", box_mid=True),
]

# 2026-12-31 뺌(90문제 이하로, 사용자 승인): 비슷한 문항이 남는 STEP 2 문항. 옛 번호 — 목록 번호
del STEP2[6][1]      # 73번 G33:1240
del STEP2[2][1]      # 46번 G33:1200
del STEP2[1][6]      # 43번 G33:1195
del STEP2[1][3]      # 40번 G33:1191
del STEP2[0][7]      # 36번 G33:1184
del STEP2[0][2]      # 31번 G33:1173
