# -*- coding: utf-8 -*-
# CLIMATH(m) 미적분Ⅱ 9단원 — 개념 상자(CLIMATH(c) 9단원 개념을 옮기고, 내신고쟁이 유형 설명에서 보탬)·유형
UNIT = (9, "정적분")
BRAND = "ⓜ"

I = lambda a, b: "int _{%s} ^{%s} " % (a, b)
LN = "lim _{n `rarrow `inf} sum _{k=1} ^{n} "

CONCEPTS = [
    ("정적분의 성질", [
        "⑴ 정적분의 성질",
        "   두 함수 $f(x)$, $g(x)$가 세 실수 $a$, $b$, $c$를 포함하는 닫힌구간에서 연속일 때",
        "   ① $" + I("a", "b") + "kf(x) `dx=k " + I("a", "b") + "f(x) `dx$ (단, $k$는 실수)",
        "   ② $" + I("a", "b") + "LEFT { f(x) +- g(x) RIGHT } `dx= " + I("a", "b") + "f(x) `dx +- " + I("a", "b") + "g(x) `dx$ (복호동순)",
        "   ③ $" + I("a", "c") + "f(x) `dx+ " + I("c", "b") + "f(x) `dx= " + I("a", "b") + "f(x) `dx$",
        "⑵ 우함수와 기함수의 정적분",
        "   함수 $f(x)$가 닫힌구간 $[-a,~a]$에서 연속일 때, 이 구간의 모든 $x$에 대하여",
        "   ① $f(-x)=f(x)$이면 \t$" + I("-a", "a") + "f(x) `dx=2 " + I("0", "a") + "f(x) `dx$ ($f(x)$가 우함수)",
        "   ② $f(-x)= it-f(x)$이면 \t$" + I("-a", "a") + "f(x) `dx=0$ ($f(x)$가 기함수)",
        "[tip] 절댓값 기호를 포함한 함수는 절댓값 기호 안의 식의 값을 $0$으로 하는 $x$의 값을 경계로 구간을 나누어 정적분의 값을 구한다.",
        "[참고] 그래프의 대칭과 주기를 이용한 정적분 (단, $f(x)$는 연속함수)",
        "   ① 모든 실수 $x$에 대하여 $f(a-x)=f(a+x)$이면 $y=f(x)$의 그래프는 직선 $x=a$에 대하여 대칭이고",
        "\t$" + I("a-p", "a+p") + "f(x) `dx=2 " + I("a", "a+p") + "f(x) `dx$",
        "   ② 모든 실수 $x$에 대하여 $f(x+p)=f(x)$이면",
        "\t$" + I("a", "b") + "f(x) `dx= " + I("a+np", "b+np") + "f(x) `dx$ (단, $n$은 정수)",
    ]),
    ("치환적분법을 이용한 정적분", [
        "⑴ 치환적분법을 이용한 정적분",
        "   구간 $[a,~b]$에서 연속인 함수 $f(x)$에 대하여 미분가능한 함수 $x=g(t)$의 도함수 $g prime (t)$가 구간 $[alpha ,~beta ]$에서 연속이고 $a=g(alpha )$, $b=g(beta )$이면",
        "\t$" + I("a", "b") + "f(x) `dx= " + I("alpha", "beta") + "f(g(t))g prime (t) `dt$",
        "⑵ 삼각치환법을 이용한 정적분",
        "   ① 피적분함수가 $sqrt {a^{2} -x^{2}} ``(a>0)$ 꼴",
        "   ➡ $x=a sin `theta ``LEFT ( - {pi} over {2} leq theta leq {pi} over {2} RIGHT )$로 치환",
        "   ($" + I("0", "a") + "sqrt {a^{2} -x^{2}} `dx$는 반지름의 길이가 $a$인 원의 넓이의 ${1} over {4}$과 같다.)",
        "   ② 피적분함수가 ${1} over {a^{2} +x^{2}} ``(a>0)$ 꼴",
        "   ➡ $x=a tan `theta ``LEFT ( - {pi} over {2} < theta < {pi} over {2} RIGHT )$로 치환",
        "[tip] ① $" + I("a", "b") + "f prime (x) sqrt {f(x)} `dx$ ➡ $sqrt {f(x)} =t$로 치환",
        "   ② $" + I("a", "b") + "f(sin `x) cos `x `dx$ ➡ $sin `x=t$로 치환",
        "   ③ $" + I("a", "b") + "{f(ln `x)} over {x} `dx$ ➡ $ln `x=t$로 치환",
        "[참고] 치환적분법으로 얻는 관계 (단, $f(x)$는 연속함수)",
        "   ① $" + I("0", "a") + "f(x) `dx= " + I("0", "a") + "f(a-x) `dx$",
        "   ② $" + I("-a", "a") + "f(x) `dx= " + I("0", "a") + "LEFT { f(x)+f(-x) RIGHT } `dx$",
    ]),
    ("부분적분법을 이용한 정적분", [
        "두 함수 $f(x)$, $g(x)$가 미분가능하고 $f prime (x)$, $g prime (x)$가 연속일 때,",
        "\t$" + I("a", "b") + "f(x)g prime (x) `dx= LEFT [ f(x)g(x) RIGHT ] _{a} ^{b} - " + I("a", "b") + "f prime (x)g(x) `dx$",
        "[tip] $f(x)$는 로그함수, 다항함수, 삼각함수, 지수함수의 순서로 먼저 나오는 함수로 놓으면 계산하기 쉽다.",
        "[참고] 역함수가 있는 함수 $f(x)$에 대하여 $f(a)=c$, $f(b)=d$이고 $f prime (x)$가 연속이면",
        "\t$" + I("c", "d") + "f ^{-1} (x) `dx= " + I("a", "b") + "xf prime (x) `dx=bd-ac- " + I("a", "b") + "f(x) `dx$",
    ]),
    ("정적분으로 정의된 함수", [
        "⑴ 정적분으로 정의된 함수의 미분",
        "   ① ${d} over {dx} " + I("a", "x") + "f(t) `dt=f(x)$ (단, $a$는 실수)",
        "   ② ${d} over {dx} " + I("x", "x+a") + "f(t) `dt=f(x+a)-f(x)$ (단, $a$는 실수)",
        "⑵ 정적분으로 정의된 함수의 극한",
        "\t$lim _{x `rarrow `a} {1} over {x-a} " + I("a", "x") + "f(t) `dt=f(a)$",
        "\t$lim _{h `rarrow `0} {1} over {h} " + I("a", "a+h") + "f(t) `dt=f(a)$",
        "⑶ 정적분과 급수의 관계",
        "   ① $" + LN + "f LEFT ( a+ {b-a} over {n} k RIGHT ) CDOT {b-a} over {n} = " + I("a", "b") + "f(x) `dx$ (정적분의 정의)",
        "   ② $" + LN + "f LEFT ( a+ {p} over {n} k RIGHT ) CDOT {p} over {n} = " + I("a", "a+p") + "f(x) `dx= " + I("0", "p") + "f(a+x) `dx$",
        "[tip] ① 적분 구간이 상수인 정적분을 포함한 등식 $f(x)=g(x)+ " + I("a", "b") + "f(t) `dt$는 $" + I("a", "b") + "f(t) `dt=k$ ($k$는 상수)로 놓고 $f(x)=g(x)+k$를 대입하여 $k$의 값을 구한다.",
        "   ② 적분 구간에 $x$가 있는 등식은 양변에 $x=a$를 대입하고($" + I("a", "a") + "f(t) `dt=0$), 양변을 $x$에 대하여 미분한다.",
        "   ③ $" + I("a", "x") + "(x-t)f(t) `dt=x " + I("a", "x") + "f(t) `dt- " + I("a", "x") + "tf(t) `dt$로 고친 후 미분한다.",
    ]),
]

TYPES = [t for t, _ in CONCEPTS]
