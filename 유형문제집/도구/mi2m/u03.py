# -*- coding: utf-8 -*-
# CLIMATH(m) 미적분Ⅱ 3단원 — 개념 상자(CLIMATH(c) 3단원 개념을 옮기고, 내신고쟁이 유형 설명에서 보탬)·유형
UNIT = (3, "지수함수와 로그함수의 미분")
BRAND = "ⓜ"

def L(v, t):
    return "lim _{%s `rarrow `%s} " % (v, t)

X0, XI, XM, X0P = L("x", "0"), L("x", "inf"), L("x", "-inf"), L("x", "0+")

CONCEPTS = [
    ("지수함수와 로그함수의 극한", [
        "⑴ 지수함수의 극한",
        "   지수함수 $y=a^{x} ``(a>0,~a != 1)$에서",
        "   ① $a>1$일 때 \t$" + XI + "a^{x} = INF$, $" + XM + "a^{x} =0$",
        "   ② $0<a<1$일 때 \t$" + XI + "a^{x} =0$, $" + XM + "a^{x} = INF$",
        "⑵ 로그함수의 극한",
        "   로그함수 $y= log _{a} x ``(a>0,~a != 1)$에서",
        "   ① $a>1$일 때 \t$" + XI + "log _{a} x = INF$, $" + X0P + "log _{a} x = it- INF$",
        "   ② $0<a<1$일 때 \t$" + XI + "log _{a} x = it- INF$, $" + X0P + "log _{a} x = INF$",
        "[tip] 함수 $f(x)$에 대하여 $" + XI + "f(x)$의 값이 존재하고 $f(x)>0$, $" + XI + "f(x)>0$이면",
        "\t$" + XI + "LEFT { log _{a} f(x) RIGHT } = log _{a} LEFT { " + XI + "f(x) RIGHT }$ (단, $a>0$, $a != 1$)",
        "[tip] 지수함수의 ${INF} over {INF}$ 꼴 극한은 분모에서 밑이 가장 큰 항으로 분모, 분자를 각각 나눈 뒤 $0<r<1$일 때 $" + XI + "r^{x} =0$임을 이용한다.",
        "\t$" + XI + "{3^{x} +2^{x}} over {3^{x} -2^{x}} = " + XI + "{1+ LEFT ( {2} over {3} RIGHT ) ^{x}} over {1- LEFT ( {2} over {3} RIGHT ) ^{x}} =1$",
    ]),
    ("무리수 $e$와 자연로그", [
        "⑴ 무리수 $e$",
        "\t$e= " + X0 + "(1+x) ^{{1} over {x}} = " + XI + "LEFT ( 1+ {1} over {x} RIGHT ) ^{x}$",
        "   이때 $e$는 무리수이고 그 값은 $e=2.7182818284 CDOTS$이다.",
        "   일반적으로 $" + X0 + "(1+ax) ^{{1} over {ax}} = " + XI + "LEFT ( 1+ {1} over {ax} RIGHT ) ^{ax} =e ``(a != 0)$",
        "[참고] $" + X0 + "(1+x) ^{{1} over {x}} =e$에서 ${1} over {x} =t$로 놓으면 $x `rarrow `0+$일 때 $t `rarrow ` INF$이므로 $" + L("t", "inf") + "LEFT ( 1+ {1} over {t} RIGHT ) ^{t} =e$",
        "⑵ 자연로그",
        "   무리수 $e$를 밑으로 하는 로그 $log _{e} x$를 $x$의 자연로그라 하고, $log _{e} x$를 간단히 $ln `x$와 같이 나타낸다.",
        "⑶ 무리수 $e$를 밑으로 하는 지수함수를 $y=e^{x}$으로 나타낸다. 이때 지수함수 $y=e^{x}$과 로그함수 $y=ln `x$는 서로 역함수 관계에 있다.",
        "[tip] $0$이 아닌 상수 $a$, $b$에 대하여",
        "   ① $" + X0 + "(1+ax) ^{{b} over {x}} = " + X0 + "(1+ax) ^{{1} over {ax} CDOT ab} =e^{ab}$",
        "   ② $" + XI + "LEFT ( 1+ {1} over {ax} RIGHT ) ^{bx} = " + XI + "LEFT ( 1+ {1} over {ax} RIGHT ) ^{ax CDOT {b} over {a}} =e^{{b} over {a}}$",
        "[주의] $e$의 정의를 이용할 때는 $" + L("★", "0") + "(1+★) ^{{1} over {★}} =e$와 같이 ★ 부분의 꼴을 똑같이 맞춘다.",
    ]),
    ("$e$의 정의를 이용한 지수함수와 로그함수의 극한", [
        "$a>0$, $a != 1$일 때",
        "① $" + X0 + "{ln (1+x)} over {x} =1$ \t➡ $" + X0 + "{ln (1+ax)} over {ax} =1 ``(a != 0)$",
        "② $" + X0 + "{e^{x} -1} over {x} =1$ \t➡ $" + X0 + "{e^{ax} -1} over {ax} =1 ``(a != 0)$",
        "③ $" + X0 + "{log _{a} (1+x)} over {x} = {1} over {ln `a}$",
        "④ $" + X0 + "{a^{x} -1} over {x} =ln `a$",
        "[tip] $0$이 아닌 상수 $a$, $b$에 대하여",
        "   ① $" + X0 + "{ln (1+ax)} over {bx} = " + X0 + "{ln (1+ax)} over {ax} CDOT {a} over {b} = {a} over {b}$",
        "   ② $" + X0 + "{e^{ax} -1} over {bx} = " + X0 + "{e^{ax} -1} over {ax} CDOT {a} over {b} = {a} over {b}$",
        "[참고] $e^{x} -1=t$로 놓으면 $x=ln (1+t)$이고 $x `rarrow `0$일 때 $t `rarrow `0$이므로 $" + X0 + "{e^{x} -1} over {x} = " + L("t", "0") + "{t} over {ln (1+t)} =1$",
    ]),
    ("지수함수와 로그함수의 도함수", [
        "⑴ 지수함수의 도함수",
        "   ① $y=e^{x}$이면 \t$y prime =e^{x}$",
        "   ② $y=a^{x} ``(a>0,~a != 1)$이면 \t$y prime =a^{x} ln `a$",
        "⑵ 로그함수의 도함수",
        "   ① $y=ln `x$이면 \t$y prime = {1} over {x}$",
        "   ② $y= log _{a} x ``(a>0,~a != 1)$이면 \t$y prime = {1} over {x ln `a}$",
        "[tip] $ln (ax)$, $e^{x+a}$, $e^{ax+b}$은 다음과 같이 바꾼 뒤 미분한다. (단, $a>0$)",
        "   ① $ln (ax) =ln `x+ln `a$이므로 $LEFT { ln (ax) RIGHT } prime = {1} over {x}$",
        "   ② $e^{x+a} =e^{a} CDOT e^{x}$이므로 $LEFT ( e^{x+a} RIGHT ) prime =e^{x+a}$",
        "   ③ $e^{ax+b} = LEFT ( e^{a} RIGHT ) ^{x} CDOT e^{b}$이므로 $LEFT ( e^{ax+b} RIGHT ) prime = LEFT ( e^{a} RIGHT ) ^{x} ln `e^{a} CDOT e^{b} =ae^{ax+b}$",
        "[참고] 도함수의 정의와 $" + L("h", "0") + "{ln (1+h)} over {h} =1$을 이용하면 $" + L("h", "0") + "{ln (x+h) -ln `x} over {h} = " + L("h", "0") + "{ln LEFT ( 1+ {h} over {x} RIGHT )} over {{h} over {x}} CDOT {1} over {x} = {1} over {x}$",
    ]),
]

TYPES = [t for t, _ in CONCEPTS]
