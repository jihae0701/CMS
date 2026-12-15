# -*- coding: utf-8 -*-
# CLIMATH(m) 미적분Ⅱ 5단원 — 개념 상자(CLIMATH(c) 5단원 개념을 옮기고, 내신고쟁이 유형 설명에서 보탬)·유형
UNIT = (5, "여러 가지 미분법")
BRAND = "ⓜ"

DD = "{dy} over {dx}"

CONCEPTS = [
    ("함수의 몫의 미분법", [
        "⑴ 두 함수 $f(x)$, $g(x) ``(g(x) != 0)$가 미분가능할 때,",
        "   ① $y= {f(x)} over {g(x)}$이면 \t$y prime = {f prime (x)g(x)-f(x)g prime (x)} over {LEFT { g(x) RIGHT } ^{2}}$",
        "   ② $y= {1} over {g(x)}$이면 \t$y prime = it- {g prime (x)} over {LEFT { g(x) RIGHT } ^{2}}$",
        "⑵ 함수 $y=x^{n}$ ($n$은 정수)의 도함수",
        "   $n$이 정수일 때, $y=x^{n}$이면 \t$y prime =nx^{n-1}$",
        "⑶ 삼각함수의 도함수",
        "   ① $y= tan `x$이면 \t$y prime = sec ^{2} x$",
        "   ② $y= sec `x$이면 \t$y prime = sec `x tan `x$",
        "   ③ $y= csc `x$이면 \t$y prime = it- csc `x cot `x$",
        "   ④ $y= cot `x$이면 \t$y prime = it- csc ^{2} x$",
        "[참고] $(sin `x) prime = cos `x$, $(cos `x) prime = it- sin `x$",
    ]),
    ("합성함수의 미분법", [
        "⑴ 두 함수 $y=f(u)$, $u=g(x)$에 대하여 합성함수 $y=f(g(x))$의 도함수는",
        "\t$" + DD + " = {dy} over {du} CDOT {du} over {dx}$ 또는 $y prime =f prime (g(x))g prime (x)$",
        "⑵ 로그함수의 도함수",
        "   ① $y=ln `left| x right|$이면 \t$y prime = {1} over {x}$",
        "   ② $y= log _{a} left| x right| ``(a>0,~a != 1)$이면 \t$y prime = {1} over {x ln `a}$",
        "   ③ $y=ln `left| f(x) right|$이면 \t$y prime = {f prime (x)} over {f(x)}$",
        "⑶ 함수 $y=x^{n}$ ($n$은 실수)의 도함수",
        "   $n$이 실수일 때, $y=x^{n}$이면 \t$y prime =nx^{n-1}$",
        "[tip] 합성함수의 미분법에 의하여 다음이 성립한다.",
        "   미분가능한 함수 $f(x)$에 대하여",
        "   ① $y=f(ax+b)$ ($a$, $b$는 상수)이면 \t$y prime =af prime (ax+b)$",
        "   ② $y= LEFT { f(x) RIGHT } ^{n}$ ($n$은 실수)이면 \t$y prime =n LEFT { f(x) RIGHT } ^{n-1} f prime (x)$",
        "   ③ $y=e^{f(x)}$이면 \t$y prime =e^{f(x)} f prime (x)$, \t$y=a^{f(x)}$이면 \t$y prime =a^{f(x)} ln `a CDOT f prime (x)$",
        "[참고] $y=f(x)^{g(x)}$ $(f(x)>0)$ 꼴의 함수는 양변에 자연로그를 취한 다음 미분한다.",
        "\t$ln `y=g(x) ln `f(x)$ \t➡ \t${y prime} over {y} =g prime (x) ln `f(x)+g(x) CDOT {f prime (x)} over {f(x)}$",
    ]),
    ("매개변수로 나타낸 함수의 미분법", [
        "⑴ 매개변수",
        "   두 변수 $x$, $y$ 사이의 관계를 변수 $t$를 매개로 하여",
        "\t$x=f(t)$, $y=g(t)$ \t…… ㉠",
        "   꼴로 나타낼 때 변수 $t$를 매개변수라 하고, ㉠을 매개변수로 나타낸 함수라 한다.",
        "⑵ 매개변수로 나타낸 함수의 미분법",
        "   매개변수로 나타낸 함수 $x=f(t)$, $y=g(t)$가 $t$에 대하여 미분가능하고 $f prime (t) != 0$이면",
        "\t$" + DD + " = {{dy} over {dt}} over {{dx} over {dt}} = {g prime (t)} over {f prime (t)}$",
    ]),
    ("음함수의 미분법", [
        "⑴ 음함수",
        "   방정식 $f(x,~y)=0$에서 $y$를 $x$의 함수로 생각할 때, 이 방정식을 $y$의 $x$에 대한 음함수 표현이라 한다.",
        "⑵ 음함수의 미분법",
        "   음함수 표현 $f(x,~y)=0$에서 $y$를 $x$의 함수로 생각하고 각 항을 $x$에 대하여 미분하여 $" + DD + "$를 구한다.",
        "   ➡ $y$를 $x$에 대하여 나타내기 어려울 때 이용하면 편리하다.",
        "[예] $x^{2} +y^{2} -1=0$의 양변을 $x$에 대하여 미분하면",
        "\t$2x+2y " + DD + " =0$ \t$THEREFORE ~" + DD + " = it- {x} over {y}$ $(y != 0)$",
    ]),
    ("역함수의 미분법", [
        "미분가능한 함수 $f(x)$의 역함수 $y=f^{-1} (x)$가 존재하고 미분가능할 때",
        "\t$" + DD + " = {1} over {{dx} over {dy}}$ 또는 $(f^{-1} ) prime (x)= {1} over {f prime (y)}$",
        "\t(단, ${dx} over {dy} != 0$, $f prime (y) != 0$)",
        "[참고] 미분가능한 함수 $f(x)$의 역함수를 $f^{-1} (x)$라 할 때, $f(a)=b$이면",
        "\t$(f^{-1} ) prime (b)= {1} over {f prime (a)}$ (단, $f prime (a) != 0$)",
        "[tip] 함수 $f(x)$의 역함수가 $g(x)$일 때, $g prime (x)= {1} over {f prime (g(x))}$",
        "   $g prime (b)$의 값은 ➊ $f(a)=b$인 $a$의 값을 찾고 ➋ $f prime (a)$의 값을 구한 다음 ➌ $g prime (b)= {1} over {f prime (a)}$로 구한다.",
    ]),
    ("이계도함수", [
        "함수 $f(x)$의 도함수 $f prime (x)$가 미분가능할 때, $f prime (x)$의 도함수",
        "\t$lim _{DELTA x `rarrow `0} {f prime (x+ DELTA x)-f prime (x)} over {DELTA x}$",
        "를 함수 $f(x)$의 이계도함수라 하고, 기호로",
        "\t$f prime prime (x)$, $y prime prime$, ${d^{2} y} over {dx^{2}}$, ${d^{2}} over {dx^{2}} f(x)$",
        "와 같이 나타낸다.",
        "[예] 함수 $y=5x^{3} -3x^{2}$의 도함수는 $y prime =15x^{2} -6x$이고, 이계도함수는 $y prime prime =30x-6$이다.",
        "[tip] $lim _{h `rarrow `0} {f prime (a+h)-f prime (a)} over {h} = lim _{x `rarrow `a} {f prime (x)-f prime (a)} over {x-a} =f prime prime (a)$",
    ]),
]

TYPES = [t for t, _ in CONCEPTS]
