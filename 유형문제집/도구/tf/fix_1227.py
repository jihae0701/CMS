# -*- coding: utf-8 -*-
"""대수 실전 사용자 완료본 고침(2026-12-27): python3 fix_1227.py <1|4|5|7|8> <들어온.hwpx> <나갈.hwpx>
1단원 66번 외분 → 내분(답 8 → 7), 4단원 1·41·43~46번과 유형 번호,
5단원 1번 답·풀이와 새로 넣은 43·46·48·49·50번(수식 표기, 정답 표시, 해설, 49번 그림),
7단원 25번 집합 기호(글로 끊긴 중괄호: LEFT {·RIGHT } → lbrace·rbrace),
8단원 유형 번호 06~10 → 05~09(유형 05가 빠짐, 줄 자리는 그대로 둠). $…$ = 수식, ⏎ = 줄바꿈."""
import sys, os, re, zipfile, copy
from lxml import etree
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from eqmeasure import measure  # noqa: E402
U, SRC, OUT = sys.argv[1:4]
NS = "http://www.hancom.co.kr/hwpml/2011/paragraph"; HP = "{%s}" % NS
z = zipfile.ZipFile(SRC); root = etree.fromstring(z.read("Contents/section0.xml")); PS = root.findall(HP + "p")
ids = [max(int(v) for v in re.findall(r'\b(?:id|instid|instId)="(\d+)"', z.read("Contents/section0.xml").decode()) if int(v) < 2147483648) + 5000]
note = {int(e.get("number")): e for e in root.iter(HP + "endNote")}
host = {n: next(a for a in e.iterancestors() if a.tag == HP + "p") for n, e in note.items()}

PROB = {
 1: "$27$의 세제곱근 중 실수인 것을 $alpha$, 허수인 것을 각각 $beta$, $gamma$라 할 때, ${beta^{2} + gamma^{2}} over {alpha}$의 값을 구하시오.",
 43: "$a^{p} = sqrt {a^{k} times root {3} of {a}}$, $a^{q} = root {4} of {a^{3k}} times root {3} of {a^{4}}$이고 $2^{p+q} =4 sqrt {2}$일 때, ⏎실수 $k$의 값을 구하시오. (단, $a>0$, $a!=1$)",
 44: "두 실수 $x$, $y$에 대하여 $9^{x+y} =8$, $4^{x-y} =27$일 때, ⏎$x^{2} -y^{2}$의 값을 구하시오.",
 45: "양수 $a$와 실수 $x$에 대하여⏎     ${a^{3x} +a^{-3x}} over {a^{x} +a^{-x}} + {a^{3x} -a^{-3x}} over {a^{x} -a^{-x}} =12$⏎일 때, $a^{2x} -a^{-2x}$의 값을 구하시오. (단, $a^{x} >1$)",
 46: "세 양수 $a$, $b$, $c$와 $2$ 이상의 세 자연수 $p$, $q$, $r$에 대하여⏎     $root {p} of {a} = root {q} of {b^{2}} = root {r} of {c^{3}} =8$, $root {3} of {abc} =1024$⏎일 때, $p+q+r$의 최솟값을 구하시오.",
} if U == "4" else {}
SOL = {
 1: """$-3$
$x^{3} =27$에서 $(x-3)(x^{2} +3x+9)=0$이므로 $alpha =3$
이때 $beta$, $gamma$는 이차방정식 $x^{2} +3x+9=0$의 두 근이므로
$beta + gamma = it-3$, $beta gamma =9$
$beta^{2} + gamma^{2} =( beta + gamma )^{2} -2 beta gamma =(-3)^{2} -2 times 9= it-9$
∴ ${beta^{2} + gamma^{2}} over {alpha} = {-9} over {3} = it-3$""",
 43: """${4} over {5}$
$a^{p} = sqrt {a^{k} times root {3} of {a}} =(a^{k} times a^{{1} over {3}} )^{{1} over {2}} =a^{{k} over {2} + {1} over {6}}$
$a^{q} = root {4} of {a^{3k}} times root {3} of {a^{4}} =a^{{3k} over {4}} times a^{{4} over {3}} =a^{{3k} over {4} + {4} over {3}}$
$a>0$, $a!=1$이므로 $p= {k} over {2} + {1} over {6}$, $q= {3k} over {4} + {4} over {3}$
∴ $p+q= {5k} over {4} + {3} over {2}$
한편, $2^{p+q} =4 sqrt {2} =2^{{5} over {2}}$이므로 $p+q= {5} over {2}$
${5k} over {4} + {3} over {2} = {5} over {2}$에서 ${5k} over {4} =1$
따라서 $k= {4} over {5}$""",
 44: """${9} over {4}$
$9^{x+y} =8$에서 $3^{2(x+y)} =2^{3}$ …… ㉠
$4^{x-y} =27$에서 $2^{2(x-y)} =3^{3}$이므로 $2^{{2(x-y)} over {3}} =3$ …… ㉡
㉡을 ㉠에 대입하면
$3^{2(x+y)} = LEFT { 2^{{2(x-y)} over {3}} RIGHT }^{2(x+y)} =2^{{4} over {3} (x-y)(x+y)} =2^{3}$
즉, ${4} over {3} (x^{2} -y^{2} )=3$
따라서 $x^{2} -y^{2} = {9} over {4}$""",
 45: """$4 sqrt {2}$
${a^{3x} +a^{-3x}} over {a^{x} +a^{-x}} + {a^{3x} -a^{-3x}} over {a^{x} -a^{-x}}$
$= {(a^{x} +a^{-x} )(a^{2x} -1+a^{-2x} )} over {a^{x} +a^{-x}} + {(a^{x} -a^{-x} )(a^{2x} +1+a^{-2x} )} over {a^{x} -a^{-x}}$
$=(a^{2x} -1+a^{-2x} )+(a^{2x} +1+a^{-2x} )$
$=2(a^{2x} +a^{-2x} )$
즉, $2(a^{2x} +a^{-2x} )=12$이므로 $a^{2x} +a^{-2x} =6$ …… ㉠
$(a^{x} +a^{-x} )^{2} -2=6$에서 $(a^{x} +a^{-x} )^{2} =8$
$a^{x} +a^{-x} >0$이므로 $a^{x} +a^{-x} =2 sqrt {2}$
또, ㉠에서 $(a^{x} -a^{-x} )^{2} +2=6$이므로 $(a^{x} -a^{-x} )^{2} =4$
$a^{x} >1$, $a^{-x} = {1} over {a^{x}} <1$에서 $a^{x} -a^{-x} >0$이므로 $a^{x} -a^{-x} =2$
∴ $a^{2x} -a^{-2x} =(a^{x} +a^{-x} )(a^{x} -a^{-x} )$
$=2 sqrt {2} times 2=4 sqrt {2}$""",
 46: """$13$
$root {p} of {a} = root {q} of {b^{2}} = root {r} of {c^{3}} =8$에서
$a=8^{p}$, $b=8^{{q} over {2}}$, $c=8^{{r} over {3}}$
$root {3} of {abc} =1024$에서 $abc=1024^{3} =(2^{10} )^{3} =2^{30}$
즉, $8^{p} times 8^{{q} over {2}} times 8^{{r} over {3}} =2^{30}$이므로 $2^{3p+ {3} over {2} q+r} =2^{30}$
∴ $6p+3q+2r=60$
이때 $6p+3q+2r$의 값이 짝수이므로 $3q$는 짝수이어야 한다.
즉, $q$는 $2$의 배수이다.
또, $2r=60-(6p+3q)$에서 $6p$, $3q$가 모두 $6$의 배수이고 $60$도 $6$의 배수이므로 $r$는 $3$의 배수이어야 한다.
따라서 $q=2k$, $r=3l$ ($k$, $l$은 자연수)로 놓으면
$6p+3q+2r=6p+6k+6l=60$
이므로 $p+k+l=10$ ∴ $p=10-k-l$
∴ $p+q+r=(10-k-l)+2k+3l=k+2l+10$
따라서 $k=1$, $l=1$일 때 $p+q+r$의 값이 최소이므로 구하는 최솟값은
$1+2+10=13$""",
} if U == "4" else {}

BOX = {}      # 조건 상자: 문항 → 상자 안 글 줄
if U == "5":
    PROB = {
 43: "$log _{x-3} ` (-x^{2} +8x-12)$의 값이 존재하도록 하는 자연수 $x$에 대하여 $log _{2} ` x$의 정수 부분을 $a$, 소수 부분을 $b$라 할 때, $2^{a-b}$의 값을 구하시오.",
 46: "이차방정식 $2x^{2} -12x+9=0$의 두 근을 $alpha$, $beta$라 할 때, $log _{alpha^{2} + beta^{2}} ` 2 alpha + log _{alpha^{2} + beta^{2}} ` beta$의 값을 구하시오.",
 48: "$1$보다 큰 서로 다른 두 자연수 $m$, $n$이 다음 조건을 모두 만족시킬 때, 순서쌍 $(m,~n)$의 개수를 구하시오.",
 49: "다음 그림과 같이 점 $rm O$로부터 거리가 $log ` x$인 곳에 눈금 $x$를 새긴 자를 로그자라 한다.",
 50: "$log _{2} ` n$이 자연수가 되도록 하는 자연수 $n$에 대하여 다음 조건을 만족시키는 양수 $a$의 개수를 $f(n)$이라 하자.",
    }
    BOX = {48: ["(가) $mn<200$", "(나) $log _{m} ` n$은 유리수이다."],
           50: ["(가) $log _{2} ` a$는 정수이다.", "(나) $log _{a} ` n times log _{n} ` (n times a^{2} )$은 자연수이다."]}
    TAIL = "$f(n)=7$을 만족시키는 자연수 $n$의 최솟값을 $k$라 할 때, $log _{4} ` k$의 값을 구하시오. (단, $a!=1$)"
    SOL = {
 1: """$4$
$x= log _{2} ` (2+ sqrt {3} )$에서 $2^{x} =2+ sqrt {3}$
$2^{-x} = {1} over {2^{x}} = {1} over {2+ sqrt {3}} =2- sqrt {3}$
∴ $2^{x} +2^{-x} =(2+ sqrt {3} )+(2- sqrt {3} )=4$""",
 43: """${16} over {5}$
밑의 조건에서 $x-3>0$, $x-3!=1$이므로 $x>3$, $x!=4$
∴ $3<x<4$ 또는 $x>4$ …… ㉠
진수의 조건에서 $-x^{2} +8x-12>0$
$x^{2} -8x+12<0$, $(x-2)(x-6)<0$
∴ $2<x<6$ …… ㉡
㉠, ㉡의 공통 범위를 구하면 $3<x<4$ 또는 $4<x<6$
이므로 자연수 $x$의 값은 $5$이다.
$log _{2} ` 4=2$, $log _{2} ` 8=3$이므로 $2< log _{2} ` 5<3$
즉, $log _{2} ` 5$의 정수 부분이 $2$이므로 $a=2$, $b= log _{2} ` 5-2$
$a-b=4- log _{2} ` 5= log _{2} ` {16} over {5}$이므로
$2^{a-b} =2^{log _{2} ` {16} over {5}} = {16} over {5}$""",
 46: """${2} over {3}$
이차방정식의 근과 계수의 관계에 의하여 $alpha + beta =6$, $alpha beta = {9} over {2}$
∴ $alpha^{2} + beta^{2} =( alpha + beta )^{2} -2 alpha beta =6^{2} -2 times {9} over {2} =27$
∴ $log _{alpha^{2} + beta^{2}} ` 2 alpha + log _{alpha^{2} + beta^{2}} ` beta = log _{alpha^{2} + beta^{2}} ` 2 alpha beta$
$= log _{27} ` LEFT ( 2 times {9} over {2} RIGHT ) = log _{3^{3}} ` 3^{2} = {2} over {3}$""",
 48: """$24$
조건 (나)에 의하여 $log _{m} ` n= {q} over {p}$ ($p$, $q$는 서로 다른 자연수)라 하면
로그의 정의에 의하여 $n=m^{{q} over {p}}$ ∴ $n^{p} =m^{q}$ …… ㉠
$m$, $n$이 자연수이므로 ㉠을 만족시키는 $m$, $n$은 $m=l^{p}$, $n=l^{q}$ ($l$은 $1$보다 큰 자연수) 꼴이다.
이때 조건 (가)에서 $mn<200$이므로 $l^{p} l^{q} =l^{p+q} <200$
(i) $l=2$일 때, $3 le p+q le 7$
$p+q=3$이면 순서쌍 $(p,~q)$는 $(1,~2)$, $(2,~1)$
$p+q=4$이면 순서쌍 $(p,~q)$는 $(1,~3)$, $(3,~1)$
$p+q=5$이면 순서쌍 $(p,~q)$는 $(1,~4)$, $(2,~3)$, $(3,~2)$, $(4,~1)$
$p+q=6$이면 순서쌍 $(p,~q)$는 $(1,~5)$, $(2,~4)$, $(4,~2)$, $(5,~1)$
$p+q=7$이면 순서쌍 $(p,~q)$는 $(1,~6)$, $(2,~5)$, $(3,~4)$, $(4,~3)$, $(5,~2)$, $(6,~1)$
따라서 순서쌍 $(p,~q)$의 개수는 $2+2+4+4+6=18$
(ii) $l=3$일 때, $3 le p+q le 4$이므로 순서쌍 $(p,~q)$의 개수는 $2+2=4$
(iii) $l=4$일 때, $4=2^{2}$이므로 (i)의 경우에 포함된다.
(iv) $l=5$일 때, $p+q=3$이므로 순서쌍 $(p,~q)$의 개수는 $2$
(v) $l ge 6$일 때, 조건 (가)를 만족시키는 $p$, $q$는 존재하지 않는다.
(i)~(v)에서 구하는 순서쌍 $(m,~n)$의 개수는 $18+4+2=24$""",
 49: """$8$
$log ` 8- log ` 4= log ` 4- log ` y$에서 $log ` {8} over {4} = log ` {4} over {y}$
$2= {4} over {y}$ ∴ $y=2$
$log ` 8- log ` x= log ` 4- log ` 3$에서 $log ` {8} over {x} = log ` {4} over {3}$
${8} over {x} = {4} over {3}$ ∴ $x=6$
∴ $x+y=6+2=8$""",
 50: """$6$
조건 (나)에서
$log _{a} ` n times log _{n} ` (n times a^{2} )= log _{a} ` n times {log _{a} ` (n times a^{2} )} over {log _{a} ` n}$
$= log _{a} ` (n times a^{2} )= log _{a} ` n+ log _{a} ` a^{2}$
$= {log _{2} ` n} over {log _{2} ` a} +2$
이 값이 자연수이므로 ${log _{2} ` n} over {log _{2} ` a}$은 $-1$ 이상인 정수이어야 한다.
한편, $log _{2} ` n$은 자연수이므로 조건 (가)에서 $log _{2} ` a$는 $- log _{2} ` n$이거나 $log _{2} ` n$의 양의 약수이어야 한다.
그러므로 $f(n)=7$이면 $log _{2} ` n$은 양의 약수의 개수가 $6$인 수이다.
이때 양의 약수의 개수가 $6$인 자연수 중에서 가장 작은 자연수는 $2^{2} times 3=12$이므로
$log _{2} ` k=12$ ∴ $k=2^{12}$
따라서 $log _{4} ` k= log _{2^{2}} ` 2^{12} = {12} over {2} =6$""",
    }


def scr(s): return re.findall(r"\$(.*?)\$", s, re.S)


BR = {"A= LEFT { x left| 2^{x+ left| x right|} =1,~x": "A= lbrace x`|`2^{x+ left| x right|} =1,~x",
      "B= LEFT { x left| 3^{x^{2} +1} le 27 times 3^{x} ,~x": "B= lbrace x`|`3^{x^{2} +1} le 27 times 3^{x} ,~x",
      "A= LEFT { x left| x le 0,~x": "A= lbrace x`|`x le 0,~x", "ITRIGHT }": "rbrace", "RIGHT }": "rbrace"}
EQ = {}
def eqs(all_):
    t = sorted(set(all_))
    for s, (w, h, asc, bad) in zip(t, measure(t)[0]):
        assert not bad, (s, bad)
        EQ[s] = (int(68.8 * w + 61), int(max(1125, 57.14 * h + 303)) if h > 20.5 else 1538 if "sqrt" in s else 1350 if "_" in s else 1313 if "^" in s else 1125, int(max(50, min(90, 111.7 * asc / h - 2.6))))


TE = next(e for e in root.iter(HP + "equation"))
def eq(s):
    e = copy.deepcopy(TE); e.tail = None; ids[0] += 1; e.set("id", str(ids[0])); w, h, b = EQ[s]
    e.set("baseLine", str(b)); e.set("baseUnit", "1100"); e.set("textColor", "#000000"); e.find(HP + "sz").set("width", str(w)); e.find(HP + "sz").set("height", str(h))
    c = e.find(HP + "script"); c.text = s; c.attrib.clear(); return e


def fill(run, s):
    """run 뒤에 글·수식을 붙임"""
    for i, a in enumerate(s.split("$")):
        if i % 2: run.append(eq(a)); continue
        if a or i:
            t = etree.SubElement(run, HP + "t"); q = a.split("⏎"); t.text = q[0]
            for x in q[1:]: etree.SubElement(t, HP + "lineBreak").tail = x


def para(s):
    p = etree.Element(HP + "p", id="2147483648", paraPrIDRef="2", styleIDRef="0", pageBreak="0", columnBreak="0", merged="0")
    fill(etree.SubElement(p, HP + "run", charPrIDRef="30"), s); return p


eqs([s for v in list(PROB.values()) + list(SOL.values()) for s in scr(v)] + [s for v in BOX.values() for l in v for s in scr(l)] + (list(BR.values()) if U == "7" else []) + (scr(TAIL) if U == "5" else []) + ["r:1", "rm AD", "rm B", "2:1", "r=2", "7", "p+q+r=3+2+2=7", "rm AB: rm BC=3:1", "rm BC: rm CD=2:1", "rm AB: rm BC: rm CD=6:2:1", "rm AB: rm BD=6:3=2:1"])

def put():
    """PROB·SOL 넣기"""
    for n, s in PROB.items():
        p = host[n]; rs = p.findall(HP + "run"); assert rs[0].find(HP + "ctrl/" + HP + "endNote") is not None and not "".join(t.text or "" for t in rs[0].findall(HP + "t")).strip() and rs[0].find(HP + "equation") is None
        for r in rs[1:]: p.remove(r)
        r = etree.Element(HP + "run", charPrIDRef="17"); rs[0].addnext(r); fill(r, s); p.set("paraPrIDRef", {"4": "35", "5": "34"}[U])
    for n, s in SOL.items():
        L = s.split("\n"); sub = note[n].find(HP + "subList"); ps = sub.findall(HP + "p"); num = copy.deepcopy(ps[0].find(".//" + HP + "ctrl")); num.tail = None
        for p in ps: sub.remove(p)
        a = para(""); r = a.find(HP + "run")
        for c in list(r): r.remove(c)
        r.append(num); fill(r, " \U000f00bc " + L[0]); sub.append(a)
        for l in L[1:]: sub.append(para(l))


if U == "4":
    # 단이 밀리지 않게: 고친 문항 다음 단의 첫 문단에 단 나눔
    def first(p): g = p.find(HP + "linesegarray/" + HP + "lineseg"); return int(g.get("vertpos")) if g is not None else None
    for n in (1, 41, 43, 45):
        k = PS.index(host[n]); v = first(PS[k])
        while first(PS[k + 1]) > v: k += 1; v = first(PS[k])
        q = PS[k + 1]; print("단 고정: %d번 단 다음 문단" % n, k + 1, "이미" if q.get("columnBreak") == "1" or q.get("pageBreak") == "1" else "넣음")
        if q.get("pageBreak") != "1": q.set("columnBreak", "1")
        # 줄 수가 달라질 수 있으므로 단 끝 빈 줄 하나를 덜어 여유를 둠
        assert not "".join(PS[k].itertext()).strip(); root.remove(PS[k]); PS.pop(k)
    put()
    # 41번: 굵은 수식 → 보통, 빈 끝 문단
    k = 0
    for e in host[41].iter(HP + "script"):
        m = re.fullmatch(r"\s*bold\s*\{(.*)\}\s*", e.text or "")
        if m: e.text = re.sub(r"\s*\^\s*\{", "^{", m[1]).replace("LEQ", "le").strip(); k += 1
    for t in host[41].iter(HP + "t"):
        if t.text: t.text = {" 의 ": "의 "}.get(t.text, t.text).replace("(i), (ii), (iii) 에서", "(i), (ii), (iii)에서")
        if (t.text or "").startswith(" 의 "): t.text = t.text[1:]
    host[41].set("paraPrIDRef", "35"); sub = note[41].find(HP + "subList"); q = sub.findall(HP + "p")[-1]
    if not "".join(q.itertext()).strip(): sub.remove(q)
    print("41 굵은 수식", k)
    h = [t for t in root.iter(HP + "t") if (t.text or "").strip() == "08"]; assert len(h) == 1; h[0].text = h[0].text.replace("08", "07")
elif U == "5":
    # 46·49번이 단 첫머리: 단 나눔을 넣고 앞 단 끝 빈 줄 하나를 뺌
    for n in (46, 49):
        k = PS.index(host[n]); assert not "".join(PS[k - 1].itertext()).strip() and PS[k - 1].find(".//" + HP + "secPr") is None
        host[n].set("columnBreak", "1"); root.remove(PS[k - 1]); PS.pop(k - 1)
    put()
    for n, L in BOX.items():
        q = [p for p in PS[PS.index(host[n]) + 1].iter(HP + "p") if re.match(r"\s*\([가나]\)", "".join(p.itertext())) and p.find(".//" + HP + "p") is None]; assert len(q) == 2
        for p, l in zip(q, L):
            rs = p.findall(HP + "run")
            for x in rs[1:]: p.remove(x)
            for c in list(rs[0]): rs[0].remove(c)
            fill(rs[0], l); rs[0].set("charPrIDRef", "14"); p.set("paraPrIDRef", "38")
    p = PS[PS.index(host[50]) + 2]; rs = p.findall(HP + "run"); assert "단," in "".join(p.itertext())
    for x in rs: p.remove(x)
    r = etree.Element(HP + "run", charPrIDRef="17"); p.insert(0, r); fill(r, TAIL)
    # 49번 그림 두 개
    FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "그림"); import json
    W = json.load(open(os.path.join(FIG, "tf5_widths.json"))); NEWPIC = {}
    k = PS.index(host[49])
    for p, name in ((PS[k + 1], "tf5_q49a.png"), (PS[k + 3], "tf5_q49b.png")):
        d = open(os.path.join(FIG, name), "rb").read(); pw, ph = int.from_bytes(d[16:20], "big"), int.from_bytes(d[20:24], "big")
        w = W[name]; h = round(w * ph / pw); g = p.find(".//" + HP + "pic"); HC = "{http://www.hancom.co.kr/hwpml/2011/core}"
        NEWPIC[g.find(HC + "img").get("binaryItemIDRef")] = d
        def st(tag, **kw):
            for a, b in kw.items(): g.find(tag).set(a, str(b))
        st(HP + "orgSz", width=pw * 75, height=ph * 75); st(HP + "curSz", width=w, height=h); st(HP + "sz", width=w, height=h)
        st(HP + "rotationInfo", centerX=w // 2, centerY=h // 2); st(HP + "imgDim", dimwidth=pw * 75, dimheight=ph * 75)
        st(HP + "imgClip", left=0, top=0, right=pw * 75, bottom=ph * 75); st(HP + "renderingInfo/" + HC + "scaMatrix", e1="%.6f" % (w / pw / 75), e5="%.6f" % (h / ph / 75))
        for t, x, y in (("pt0", 0, 0), ("pt1", pw * 75, 0), ("pt2", pw * 75, ph * 75), ("pt3", 0, ph * 75)): st(HP + "imgRect/" + HC + t, x=x, y=y)
        st(HP + "outMargin", left=0); st(HP + "pos", horzAlign="LEFT")
        c = g.find(HP + "shapeComment")
        if c is not None: c.text = "그림입니다."
        for t in p.iter(HP + "t"):
            for x in list(t): assert x.tag == HP + "tab"; t.remove(x)
        p.set("paraPrIDRef", "3")
elif U == "7":
    k = 0
    for e in list(host[25].iter(HP + "equation")):
        t = e.findtext(HP + "script")
        if t in BR: q = eq(BR[t]); q.tail = e.tail; e.getparent().replace(e, q); k += 1
    assert k == 6, k
elif U == "8":
    h = [t for t in root.iter(HP + "t") if re.fullmatch(r"\s*\d\d\s*", t.text or "")]; h = h[-9:]
    assert [t.text.strip() for t in h] == ["01", "02", "03", "04", "06", "07", "08", "09", "10"]
    for t in h[4:]: t.text = t.text.replace(t.text.strip(), "%02d" % (int(t.text) - 1))
else:
    # 66번 문제: 셋째 조건
    k = PS.index(host[66]); h = [p for p in PS[k + 1].iter(HP + "p") if "외분" in "".join(p.itertext()) and p.find(".//" + HP + "p") is None]; assert len(h) == 1
    r = h[0].findall(HP + "run"); cp = [x.get("charPrIDRef") for x in r]; assert len(set(cp)) == 1
    for x in r[1:]: h[0].remove(x)
    for c in list(r[0]): r[0].remove(c)
    fill(r[0], "점 $rm B$는 선분 $rm AD$를 $r:1$로 내분하는 점이다.")
    sub = note[66].find(HP + "subList"); ps = sub.findall(HP + "p"); T = ["".join(t.text or "" for t in p.iter(HP + "t")) for p in ps]
    i = next(i for i, t in enumerate(T) if "외분하는 점이다" in t); j = T.index("[참고]")
    num = ps[0].find(HP + "run"); 
    e = ps[0].find(".//" + HP + "script"); assert e.text == "8"; e.text = "7"
    new = ["㉠, ㉡에서 $rm AB: rm BC=3:1$, $rm BC: rm CD=2:1$이므로 $rm AB: rm BC: rm CD=6:2:1$", "$rm AB: rm BD=6:3=2:1$이므로 점 $rm B$는 선분 $rm AD$를 $2:1$로 내분하는 점이다.", "$r=2$", "따라서 $p+q+r=3+2+2=7$"]
    assert T[j + 1] == "수직선 위의 선분의 내분점, 외분점" and T[j + 3].startswith("(1) 선분") and T[j + 5].startswith("(2) 선분") and len(ps) == j + 10
    for p in ps[i:j]: sub.remove(p)
    for l in new: ps[j].addprevious(para(l))
    next(t for t in ps[j + 1].iter(HP + "t") if t.text).text = "수직선 위의 선분의 내분점"
    t = next(t for t in ps[j + 3].iter(HP + "t") if (t.text or "").startswith("(1) ")); t.text = t.text[4:]
    for p in ps[j + 5:]: sub.remove(p)

if U != "8":
    for a in list(root.iter(HP + "linesegarray")): a.getparent().remove(a)   # 줄 자리는 한글이 열 때 새로 잡음
xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
F = {i.filename: z.read(i.filename) for i in z.infolist()}; F["Contents/section0.xml"] = xml
if U == "5":
    hp5 = F["Contents/content.hpf"].decode()
    for i, d in NEWPIC.items():
        assert '"BinData/%s.bmp" media-type="image/bmp"' % i in hp5
        hp5 = hp5.replace('"BinData/%s.bmp" media-type="image/bmp"' % i, '"BinData/%s.png" media-type="image/png"' % i); F.pop("BinData/%s.bmp" % i); F["BinData/%s.png" % i] = d
    F["Contents/content.hpf"] = hp5.encode()
used = set(re.findall(r'binaryItemIDRef="([^"]+)"', "".join(d.decode("utf8") for n, d in F.items() if n.endswith(".xml")))); hpf = F["Contents/content.hpf"].decode()
for i, h in re.findall(r'<opf:item id="([^"]+)" href="(BinData/[^"]+)"', hpf):
    if i not in used:
        print("쓰지 않는 그림 뺌", h); hpf = re.sub(r'<opf:item id="%s" [^>]*/>' % re.escape(i), "", hpf); F.pop(h)
F["Contents/content.hpf"] = hpf.encode()
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist():
        if i.filename in F: o.writestr(i, F[i.filename], zipfile.ZIP_STORED if i.filename == "mimetype" else zipfile.ZIP_DEFLATED)
    for n in F:
        if n not in z.namelist(): o.writestr(n, F[n])
print("저장", OUT)
