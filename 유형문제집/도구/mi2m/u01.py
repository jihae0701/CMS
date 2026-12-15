# -*- coding: utf-8 -*-
# CLIMATH(m) 미적분Ⅱ 1단원 — 개념 상자(CLIMATH(c) 1단원 개념을 옮기고, 내신고쟁이 유형 설명에서 보탬)·유형
UNIT = (1, "수열의 극한")
BRAND = "ⓜ"

L = "lim _{n `rarrow `inf} "

CONCEPTS = [
    ("수열의 수렴과 발산", [
        "⑴ 수열의 수렴",
        "   수열 $LEFT { a _{n} RIGHT }$에서 $n$의 값이 한없이 커질 때 $a _{n}$의 값이 일정한 값 $alpha$에 한없이 가까워지면 수열 $LEFT { a _{n} RIGHT }$은 $alpha$에 수렴한다고 한다.",
        "\t$" + L + "a _{n} =alpha$ 또는 $n `rarrow `inf$일 때 $a _{n} `rarrow `alpha$",
        "⑵ 수열의 발산",
        "   수열 $LEFT { a _{n} RIGHT }$이 수렴하지 않을 때, 수열 $LEFT { a _{n} RIGHT }$은 발산한다고 한다.",
        "   ① 양의 무한대로 발산 : $" + L + "a _{n} = INF$",
        "   ② 음의 무한대로 발산 : $" + L + "a _{n} = it- INF$",
        "   ③ 진동",
        "[tip] 상수 $k$에 대하여",
        "① $" + L + "a _{n} = INF$ 또는 $" + L + "a _{n} = it- INF$이면 $" + L + "{k} over {a _{n}} =0$",
        "② $" + L + "a _{n} =0$이면 $" + L + "{k} over {a _{n}}$ ➡ 발산 (단, $k != 0$, $a _{n} != 0$)",
    ]),
    ("수열의 극한에 대한 기본 성질", [
        "두 수열 $LEFT { a _{n} RIGHT } ,~ LEFT { b _{n} RIGHT }$이 수렴하고 $" + L + "a _{n} =alpha ,~ " + L + "b _{n} =beta$ ($alpha ,~beta$는 실수)일 때,",
        "① $" + L + "LEFT ( a _{n} +- b _{n} RIGHT ) = " + L + "a _{n} +- " + L + "b _{n} =alpha +- beta$ (복호동순)",
        "② $" + L + "ka _{n} =k " + L + "a _{n} =k alpha$ (단, $k$는 상수)",
        "③ $" + L + "a _{n} b _{n} = " + L + "a _{n} TIMES " + L + "b _{n} =alpha beta$",
        "④ $" + L + "{a _{n}} over {b _{n}} = {" + L + "a _{n}} over {" + L + "b _{n}} = {alpha} over {beta}$ (단, $b _{n} != 0,~beta != 0$)",
        "[tip] $" + L + "a _{n} =alpha$이면 $" + L + "a _{n+1} = " + L + "a _{2n} = " + L + "a _{2n-1} =alpha$",
        "[참고] 수열 $LEFT { a _{n} RIGHT }$의 첫째항부터 제$n$항까지의 합 $S _{n}$이 주어지면 $a _{1} =S _{1}$, $a _{n} =S _{n} -S _{n-1}$ ($n geq 2$)을 이용하여 $a _{n}$을 구한 뒤 극한값을 구한다.",
    ]),
    ("${INF} over {INF}$ 꼴의 극한", [
        "분모의 최고차항으로 분자, 분모를 각각 나눈다.",
        "[예] $" + L + "{2n-1} over {n+1} = " + L + "{2- {1} over {n}} over {1+ {1} over {n}} =2$",
        "[tip] ① (분자의 차수)$=$(분모의 차수) ➡ 극한값은 최고차항의 계수의 비이다.",
        "② (분자의 차수)$<$(분모의 차수) ➡ 극한값은 $0$이다.",
        "③ (분자의 차수)$>$(분모의 차수) ➡ $INF$ 또는 $- INF$로 발산한다. 즉, 극한값은 없다.",
        "[참고] 미정계수가 있는 ${INF} over {INF}$ 꼴은 분모의 최고차항으로 분자, 분모를 나눈 뒤 $" + L + "{1} over {n} =0$을 이용하여 극한값을 식으로 나타내고, 주어진 극한값과 비교한다.",
    ]),
    ("$INF - INF$ 꼴의 극한", [
        "① 무리식은 근호를 포함한 쪽을 유리화한다.",
        "② 다항식은 최고차항으로 묶는다.",
        "[예] $" + L + "LEFT ( sqrt {n ^{2} +n} -n RIGHT ) = " + L + "{n} over {sqrt {n ^{2} +n} +n} = " + L + "{1} over {sqrt {1+ {1} over {n}} +1} = {1} over {2}$",
        "[참고] $INF$는 수가 아니라 한없이 커지는 상태를 나타내므로 ${INF} over {INF} != 1,~ INF TIMES INF != INF ^{2} ,~ INF - INF != 0$임에 주의한다.",
        "[tip] 유리화하여 ${INF} over {INF}$ 꼴로 바꾼 뒤에는 ${INF} over {INF}$ 꼴의 극한과 같이 계산한다.",
    ]),
    ("수열의 극한의 대소 관계", [
        "두 수열 $LEFT { a _{n} RIGHT } ,~ LEFT { b _{n} RIGHT }$이 수렴하고 $" + L + "a _{n} =alpha ,~ " + L + "b _{n} =beta$ ($alpha ,~beta$는 실수)일 때,",
        "① 모든 자연수 $n$에 대하여 $a _{n} leq b _{n}$이면 $alpha leq beta$",
        "② 수열 $LEFT { c _{n} RIGHT }$이 모든 자연수 $n$에 대하여 $a _{n} leq c _{n} leq b _{n}$이고 $alpha =beta$이면 $" + L + "c _{n} =alpha$",
        "[tip] $a _{n} <b _{n}$이라고 해서 반드시 $" + L + "a _{n} < " + L + "b _{n}$이 성립하는 것은 아니다.",
        "예를 들어 $a _{n} = {1} over {n} ,~b _{n} = {2} over {n}$이면 $a _{n} <b _{n}$이지만 $" + L + "a _{n} = " + L + "b _{n} =0$",
        "[참고] 모든 자연수 $n$에 대하여 $a _{n} leq b _{n}$일 때",
        "   $" + L + "a _{n} = INF$이면 $" + L + "b _{n} = INF$, $" + L + "b _{n} = it- INF$이면 $" + L + "a _{n} = it- INF$",
        "[tip] 부등식의 각 변에 식을 곱하거나 식으로 나눌 때에는 그 식의 부호에 주의한다.",
    ]),
    ("등비수열의 수렴과 발산", [
        "등비수열 $LEFT { r ^{n} RIGHT }$은",
        "① $r>1$\t\t$" + L + "r ^{n} = INF$ (발산)",
        "② $r=1$\t\t$" + L + "r ^{n} =1$ (수렴)",
        "③ $-1<r<1$\t$" + L + "r ^{n} =0$ (수렴)",
        "④ $r leq it-1$\t진동 (발산)",
        "[tip] ① 등비수열 $LEFT { r ^{n} RIGHT }$이 수렴하기 위한 조건 ➡ $-1<r leq 1$",
        "② 등비수열 $LEFT { ar ^{n-1} RIGHT }$이 수렴하기 위한 조건 ➡ $a=0$ 또는 $-1<r leq 1$",
        "[참고] $a _{n+1} =pa _{n} +q$ 꼴로 정의된 수열은 $a _{n+1} - alpha =p LEFT ( a _{n} - alpha RIGHT )$ 꼴로 바꾸면 수열 $LEFT { a _{n} - alpha RIGHT }$이 공비가 $p$인 등비수열이다.",
    ]),
    ("$r ^{n}$을 포함한 식의 극한", [
        "⑴ $r ^{n}$을 포함한 분수 꼴의 극한은 분모에서 밑의 절댓값이 가장 큰 항으로 분자, 분모를 각각 나눈 뒤 $LEFT | r RIGHT | <1$이면 $" + L + "r ^{n} =0$임을 이용한다.",
        "[예] $" + L + "{3 ^{n+1} +2 ^{n}} over {3 ^{n} -1} = " + L + "{3+ LEFT ( {2} over {3} RIGHT ) ^{n}} over {1- LEFT ( {1} over {3} RIGHT ) ^{n}} =3$",
        "⑵ $x ^{n}$을 포함한 극한으로 정의된 함수는 $x$의 값의 범위를 다음 네 가지로 나누어 함수식을 구한다.",
        "\t$LEFT | x RIGHT | <1$, $x=1$, $x= it-1$, $LEFT | x RIGHT | >1$",
        "[참고] $LEFT | x RIGHT | >1$이면 $" + L + "LEFT ( {1} over {x} RIGHT ) ^{n} =0$이므로 분자, 분모를 $x ^{n}$으로 나눈다.",
    ]),
]
TYPES = [
    "수열의 극한에 대한 기본 성질",
    "${INF} over {INF}$ 꼴의 극한",
    "$INF - INF$ 꼴의 극한",
    "수열의 극한의 대소 관계",
    "등비수열의 극한",
    "$r ^{n}$을 포함한 식의 극한",
    "그래프를 이용한 수열의 극한",
]
