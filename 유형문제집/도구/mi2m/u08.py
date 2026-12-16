# -*- coding: utf-8 -*-
# CLIMATH(m) 미적분Ⅱ 8단원 — 개념 상자(CLIMATH(c) 8단원 개념을 옮기고, 내신고쟁이 유형 설명에서 보탬)·유형
UNIT = (8, "부정적분")
BRAND = "ⓜ"

CONCEPTS = [
    ("함수 $y=x^{n}$ ($n$은 실수)의 부정적분", [
        "실수 $n$에 대하여",
        "⑴ $n != it-1$일 때,",
        "\t$int x^{n} `dx= {1} over {n+1} x^{n+1} +C$ \t➡ $LEFT ( {1} over {n+1} x^{n+1} RIGHT ) prime =x^{n}$",
        "⑵ $n= it-1$일 때,",
        "\t$int x^{-1} `dx= int {1} over {x} `dx=ln `left| x right| +C$ \t➡ $(ln `left| x right| ) prime = {1} over {x}$",
        "[참고] 부정적분의 성질",
        "   ① $int kf(x) `dx=k int f(x) `dx$ (단, $k$는 0이 아닌 상수)",
        "   ② $int LEFT { f(x) +- g(x) RIGHT } `dx= int f(x) `dx +- int g(x) `dx$ (복부호 같은 순서)",
        "   ③ ${d} over {dx} int f(x) `dx=f(x)$, $int LEFT { {d} over {dx} f(x) RIGHT } `dx=f(x)+C$",
        "[tip] 분수 꼴은 분자를 분모로 나누어 $x^{n}$의 합으로, 근호는 $sqrt {x} =x^{{1} over {2}}$처럼 지수로 고쳐서 적분한다.",
    ]),
    ("지수함수와 삼각함수의 부정적분", [
        "⑴ 지수함수의 부정적분",
        "   ① $int e^{x} `dx=e^{x} +C$",
        "   ② $int a^{x} `dx= {a^{x}} over {ln `a} +C$ (단, $a>0$, $a != 1$)",
        "⑵ 삼각함수의 부정적분",
        "   ① $int sin `x `dx= it- cos `x+C$",
        "   ② $int cos `x `dx= sin `x+C$",
        "   ③ $int sec ^{2} x `dx= tan `x+C$",
        "   ④ $int csc ^{2} x `dx= it- cot `x+C$",
        "   ⑤ $int sec `x tan `x `dx= sec `x+C$",
        "   ⑥ $int csc `x cot `x `dx= it- csc `x+C$",
        "[tip] ① $int e^{x+a} `dx=e^{x+a} +C$",
        "   ② $int sin `(x+a) `dx= it- cos `(x+a)+C$",
        "[참고] 삼각함수의 부정적분은 다음 관계를 이용하여 적분할 수 있는 꼴로 고친다.",
        "   ① $tan ^{2} x=sec ^{2} x-1$, $cot ^{2} x=csc ^{2} x-1$",
        "   ② $sin ^{2} x= {1-cos `2x} over {2}$, $cos ^{2} x= {1+cos `2x} over {2}$",
        "   ③ 분모가 $1 +- sin `x$, $1 +- cos `x$이면 분모·분자에 $1 -+ sin `x$, $1 -+ cos `x$를 곱한다.",
    ]),
    ("치환적분법", [
        "⑴ 치환적분법: 미분가능한 함수 $g(t)$에 대하여 $x=g(t)$로 놓으면 $LEFT ( {dx} over {dt} =g prime (t) RIGHT )$",
        "\t$int f(x) `dx= int f(g(t))g prime (t) `dt$",
        "⑵ $int {f prime (x)} over {f(x)} `dx$ 꼴의 부정적분",
        "\t$int {f prime (x)} over {f(x)} `dx=ln `left| f(x) right| +C$",
        "⑶ 유리함수의 부정적분",
        "   ① (분자의 차수) $geq$ (분모의 차수)인 경우",
        "   ➡ 분자를 분모로 나누어 몫과 나머지의 꼴로 나타내어 부정적분을 구한다.",
        "   ② (분자의 차수) $<$ (분모의 차수)이고 분모가 인수분해되는 경우",
        "   ➡ 부분분수로 변형하여 부정적분을 구한다.",
        "[tip] ① $int f(ax+b) `dx= {1} over {a} F(ax+b)+C$ (단, $F prime (x)=f(x)$, $a != 0$)",
        "   ② $int LEFT { f(x) RIGHT } ^{n} f prime (x) `dx= {1} over {n+1} LEFT { f(x) RIGHT } ^{n+1} +C$ (단, $n != it-1$)",
        "   ③ ${1} over {(x+a)(x+b)} = {1} over {b-a} LEFT ( {1} over {x+a} - {1} over {x+b} RIGHT )$ (단, $a != b$)",
    ]),
    ("부분적분법", [
        "두 함수 $f(x)$, $g(x)$가 미분가능할 때,",
        "\t$int f(x)g prime (x) `dx=f(x)g(x)- int f prime (x)g(x) `dx$",
        "   ➡ $int LEFT { f(x)g(x) RIGHT } prime `dx= int f prime (x)g(x) `dx+ int f(x)g prime (x) `dx$",
        "[tip] 로그함수, 다항함수와 같이 미분했을 때 간단해지는 함수를 $f(x)$, 삼각함수, 지수함수와 같이 적분하기 쉬운 함수를 $g prime (x)$로 놓는다.",
        "[참고] $int e^{x} sin `x `dx$처럼 부분적분법을 두 번 써서 처음의 적분이 다시 나오면, 그 적분을 한쪽으로 모아 구한다.",
    ]),
]

TYPES = [t for t, _ in CONCEPTS]
