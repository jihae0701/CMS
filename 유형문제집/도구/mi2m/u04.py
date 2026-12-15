# -*- coding: utf-8 -*-
# CLIMATH(m) 미적분Ⅱ 4단원 — 개념 상자(CLIMATH(c) 4단원 개념을 옮기고, 내신고쟁이 유형 설명에서 보탬)·유형
UNIT = (4, "삼각함수의 미분")
BRAND = "ⓜ"

def L(v, t):
    return "lim _{%s `rarrow `%s} " % (v, t)

X0, XA, XI, T0, T0P = L("x", "0"), L("x", "a"), L("x", "inf"), L("t", "0"), L("t", "0+")
R = "sqrt {a^{2} +b^{2}}"

CONCEPTS = [
    ("삼각함수의 덧셈정리", [
        "⑴ $sin `(alpha + beta )= sin `alpha cos `beta + cos `alpha sin `beta$",
        "\t$sin `(alpha - beta )= sin `alpha cos `beta - cos `alpha sin `beta$",
        "⑵ $cos `(alpha + beta )= cos `alpha cos `beta - sin `alpha sin `beta$",
        "\t$cos `(alpha - beta )= cos `alpha cos `beta + sin `alpha sin `beta$",
        "⑶ $tan `(alpha + beta )= {tan `alpha + tan `beta} over {1- tan `alpha tan `beta}$",
        "\t$tan `(alpha - beta )= {tan `alpha - tan `beta} over {1+ tan `alpha tan `beta}$",
        "[참고] 여러 가지 삼각함수: $csc `theta = {1} over {sin `theta}$, $sec `theta = {1} over {cos `theta}$, $cot `theta = {1} over {tan `theta}$",
        "\t$1+ tan ^{2} theta = sec ^{2} theta$, \t$1+ cot ^{2} theta = csc ^{2} theta$",
        "[tip] 두 직선 $y=mx+n$, $y=m prime x+n prime$이 $x$축의 양의 부분과 이루는 각의 크기를 각각 $alpha$, $beta$라 하고, 두 직선이 이루는 예각의 크기를 $theta$라 하면",
        "\t$tan `theta = left| tan `(alpha - beta ) right| = left| {tan `alpha - tan `beta} over {1+ tan `alpha tan `beta} right| = left| {m-m prime} over {1+mm prime} right|$",
    ]),
    ("삼각함수의 합성", [
        "⑴ $a sin `theta +b cos `theta = " + R + " sin `(theta + alpha )$",
        "\t(단, $sin `alpha = {b} over {" + R + "}$, $cos `alpha = {a} over {" + R + "}$)",
        "⑵ $a sin `theta +b cos `theta = " + R + " cos `(theta - beta )$",
        "\t(단, $sin `beta = {a} over {" + R + "}$, $cos `beta = {b} over {" + R + "}$)",
        "[tip] 함수 $y=a sin `x+b cos `x+c ``(a != 0,~b != 0)$의 주기, 최댓값, 최솟값은",
        "\t$y=a sin `x+b cos `x+c= " + R + " sin `(x+ alpha )+c$",
        "\t(단, $sin `alpha = {b} over {" + R + "}$, $cos `alpha = {a} over {" + R + "}$)",
        "   에서 다음과 같다.",
        "   ① 주기: $2 pi$ \t② 최댓값: $" + R + " +c$ \t③ 최솟값: $- " + R + " +c$",
    ]),
    ("배각·반각의 공식", [
        "⑴ 배각의 공식",
        "   ① $sin `2 alpha =2 sin `alpha cos `alpha$",
        "   ② $cos `2 alpha = cos ^{2} alpha - sin ^{2} alpha =2 cos ^{2} alpha -1=1-2 sin ^{2} alpha$",
        "   ③ $tan `2 alpha = {2 tan `alpha} over {1- tan ^{2} alpha}$",
        "   ➡ 덧셈정리 중 $sin `(alpha + beta )$, $cos `(alpha + beta )$, $tan `(alpha + beta )$에 $beta$ 대신 $alpha$를 대입하면 유도할 수 있다.",
        "⑵ 반각의 공식",
        "   ① $sin ^{2} {alpha} over {2} = {1- cos `alpha} over {2}$",
        "   ② $cos ^{2} {alpha} over {2} = {1+ cos `alpha} over {2}$",
        "   ③ $tan ^{2} {alpha} over {2} = {1- cos `alpha} over {1+ cos `alpha}$",
        "   ➡ 배각의 공식 중 $cos `2 alpha =2 cos ^{2} alpha -1=1-2 sin ^{2} alpha$에 $alpha$ 대신 ${alpha} over {2}$를 대입하면 유도할 수 있다.",
        "[참고] 삼배각의 공식",
        "   ① $sin `3 alpha =3 sin `alpha -4 sin ^{3} alpha$",
        "   ② $cos `3 alpha =4 cos ^{3} alpha -3 cos `alpha$",
        "   ③ $tan `3 alpha = {3 tan `alpha - tan ^{3} alpha} over {1-3 tan ^{2} alpha}$",
    ]),
    ("삼각함수의 극한", [
        "⑴ 삼각함수의 극한",
        "   실수 $a$에 대하여",
        "\t$" + XA + "sin `x= sin `a$, $" + XA + "cos `x= cos `a$,",
        "\t$" + XA + "tan `x= tan `a$ (단, $a != n pi + {pi} over {2}$, $n$은 정수)",
        "⑵ 함수 ${sin `x} over {x}$의 극한",
        "   $x$의 단위가 라디안일 때,",
        "\t$" + X0 + "{sin `x} over {x} =1$ \t➡ $" + X0 + "{x} over {sin `x} = " + X0 + "{1} over {{sin `x} over {x}} =1$",
        "[참고] ① $" + X0 + "{tan `x} over {x} =1$ \t➡ $" + X0 + "{tan `x} over {x} = " + X0 + "{1} over {cos `x} CDOT {sin `x} over {x} =1$",
        "   ② $" + X0 + "{sin `ax} over {bx} = {a} over {b}$ (단, $a$, $b$는 $0$이 아닌 상수)",
        "   ③ $" + X0 + "{tan `ax} over {bx} = {a} over {b}$ (단, $a$, $b$는 $0$이 아닌 상수)",
        "   ④ $" + X0 + "{1- cos `x} over {x^{2}} = " + X0 + "{sin ^{2} x} over {x^{2} (1+ cos `x)} = {1} over {2}$",
        "[tip] $" + X0 + "f(x)=0$, $" + X0 + "g(x)=0$일 때",
        "\t$" + X0 + "{sin `g(x)} over {f(x)} = " + X0 + "{sin `g(x)} over {g(x)} CDOT {g(x)} over {f(x)} = " + X0 + "{g(x)} over {f(x)}$",
    ]),
    ("치환을 이용한 삼각함수의 극한", [
        "상수 $a$에 대하여 $x `rarrow `a ``(a != 0)$일 때 삼각함수의 극한은 $x-a=t$로 치환하여 식을 변형한 후 극한값을 구한다. ($x `rarrow `a$이면 $t `rarrow `0$)",
        "① $" + XA + "{sin `(x-a)} over {x-a} = " + T0 + "{sin `t} over {t} =1$",
        "② $" + XA + "{tan `(x-a)} over {x-a} = " + T0 + "{tan `t} over {t} =1$",
        "[참고] ${1} over {x} =t$로 놓으면 ($x `rarrow ` INF$이면 $t `rarrow `0+$)",
        "   ① $" + XI + "x sin {1} over {x} = " + T0P + "{sin `t} over {t} =1$",
        "   ② $" + XI + "x tan {1} over {x} = " + T0P + "{tan `t} over {t} =1$",
        "[tip] $" + X0 + "{1- cos `x} over {x}$ 꼴로 주어진 극한값을 구할 때에는 분자, 분모에 각각 $1+ cos `x$를 곱하여 분자를 $sin ^{2} x$로 변형한다.",
    ]),
    ("삼각함수의 도함수", [
        "⑴ $y= sin `x$이면 \t$y prime = cos `x$",
        "⑵ $y= cos `x$이면 \t$y prime = it- sin `x$",
        "[참고] $y= sin `x$, $y= cos `x$는 모든 실수에서 미분가능하다.",
        "[tip] 도함수의 정의를 이용하여 극한값을 구할 수 있다.",
        "\t$" + L("h", "0") + "{sin `(a+h)- sin `a} over {h} = cos `a$, \t$" + XA + "{cos `x- cos `a} over {x-a} = it- sin `a$",
    ]),
]

TYPES = [t for t, _ in CONCEPTS]
