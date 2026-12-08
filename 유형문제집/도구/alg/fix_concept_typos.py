# -*- coding: utf-8 -*-
"""CLIMATH(c)·(m) 대수 개념 상자 오타·수식 고침 (2026-12-08).
python fix_concept_typos.py            (CLIMATH_c/대수, CLIMATH_m/대수 의 해당 단원을 제자리에서 고침)
- 사용자: '대수(C) 다른 단원도 개념 상자 오타 확인해줘' → 확인 목록 → '10단원 02 계차수열의 점화식만 그냥 두고 다른 건 고쳐'.
- 고칠 곳마다 바뀌는 개수를 맞춰 보고(다르면 멈춤), 바꾼 수식은 eqstyle.sizes()로 폭·높이·기준선을 다시 잼.
"""
import re, sys, os, zipfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import eqstyle

ROOT = os.path.join(HERE, "..", "..")
MARK = "\u2063@@"
SC = re.compile(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", re.S)
EQ = re.compile(r"<hp:equation\b[^>]*>.*?</hp:equation>", re.S)


def T(old, new, n=1):            # 글자(XML 그대로) 바꾸기
    return ("t", old, new, n)


def R(pat, rep, n=1):            # 정규식 바꾸기
    return ("re", pat, rep, n)


def E(old, new, n=1):            # 수식 script 바꾸기
    return ("eq", old, new, n)


def NUM(old, new, follow, n=1):  # 상자 번호 글자: 바로 다음 글이 follow인 것만
    return ("re", r"<hp:t>%s</hp:t>(?=(?:(?!<hp:t>).)*?<hp:t>%s)" % (old, re.escape(follow)), "<hp:t>%s</hp:t>" % new, n)


SIN = [E("sin LEFT ( {3} over {2} pi + theta RIGHT ) = cos` theta", "sin LEFT ( {3} over {2} pi + theta RIGHT ) =-cos` theta"),
       E("cos LEFT ( {3} over {2} pi + theta  RIGHT ) =it- sin` theta", "cos LEFT ( {3} over {2} pi + theta  RIGHT ) = sin` theta")]
U1 = [R(r"<hp:t>와 </hp:t>((?:(?!</hp:p>).)*?제곱근 중 실수인 것은 다음과 같다)", r"<hp:t>의 </hp:t>\1"),
      T("<hp:script>p</hp:script></hp:equation><hp:t>이 양의 정수일 때</hp:t>", "<hp:script>p</hp:script></hp:equation><hp:t>가 양의 정수일 때</hp:t>")]
U2 = [R(r"<hp:t>을 </hp:t>(<hp:equation\b(?:(?!</hp:equation>).)*?<hp:script>a</hp:script></hp:equation><hp:t>를 밑으로 하는)", r"<hp:t>를 </hp:t>\1")]
U5 = [T("삼각힘수", "삼각함수"), T("<hp:t>호도법과, 호의 길이와 부채꼴의 넓이</hp:t>", "<hp:t>호도법과 호의 길이와 부채꼴의 넓이</hp:t>")] + SIN
U6 = [E("left{ y`left |  `-  left |a right| le y le   left |a right| right", "left{ y`left |  `-  left |a right| le y le   left |a right| right}", 2),
      E("left{ y`left |  `-  left |a right| +d le y le  left |a right| +d right", "left{ y`left |  `-  left |a right| +d le y le  left |a right| +d right}", 2)]
# 원래 수식이 깨져 있던 것: 높이·기준선을 빌려 올 같은 상자의 수식
REF = {"bold{{1} over {AB} = {1} over {B-A} left( {1} over {A} - {1} over {B} right)}": "{1} over {k (k+1 )(k+2)}",
       "= {1} over {2} left{ {1} over {k(k+1 )} - {1} over {(k+1)(k+2)} right}": "{1} over {k+1} times {1} over {k (k+2)}"}
# 닫는 괄호만 더한 수식: 측정 비율 대신 원래 폭 + 괄호 한 개 폭(11pt 수식에서 약 550)
DELTA = {"left{ y`left |  `-  left |a right| le y le   left |a right| right}": 550,
         "left{ y`left |  `-  left |a right| +d le y le  left |a right| +d right}": 550,
         "left{a_n right}": 550}
JOBS = {
    "CLIMATH_c/대수/1. 지수.hwpx": U1,
    "CLIMATH_c/대수/2. 로그.hwpx": U2,
    "CLIMATH_c/대수/3. 지수함수.hwpx": [NUM("06", "07", "실생활에의 활용"), T("평행이동 하거나", "평행이동하거나")],
    "CLIMATH_c/대수/5. 삼각함수.hwpx": U5,
    "CLIMATH_c/대수/6. 삼각함수의 그래프.hwpx": U6,
    "CLIMATH_c/대수/8. 등차수열과 등비수열.hwpx": [
        T("<hp:script>a_1</hp:script></hp:equation><hp:t>를 첫째항(제</hp:t>", "<hp:script>a_1</hp:script></hp:equation><hp:t>을 첫째항(제</hp:t>"),
        E("left{a_n right", "left{a_n right}")],
    "CLIMATH_c/대수/9. 수열의 합.hwpx": [
        E(" {sum _{k=1} ^{n} k  ^{2} =1  ^{2} +2  ^{2} +3  ^{3} + it CDOTS it +n  ^{2} = {n(n+1)(2n+1)} over {6} }``",
          " {sum _{k=1} ^{n} k  ^{2} =1  ^{2} +2  ^{2} +3  ^{2} + it CDOTS it +n  ^{2} = {n(n+1)(2n+1)} over {6} }``"),
        E("bold{{1} over {AB} = {{1} over {{B-A }left(} {1} over {A} - {1} over {B} right)}}",
          "bold{{1} over {AB} = {1} over {B-A} left( {1} over {A} - {1} over {B} right)}"),
        E("= {1} over {2} left{ {1} over {k(k+1 )} - {1} over {(k+1)(k+2 right)} right}",
          "= {1} over {2} left{ {1} over {k(k+1 )} - {1} over {(k+1)(k+2)} right}"),
        R(r"(<hp:script>r`</hp:script></hp:equation>)<hp:t>를 곱하여 </hp:t>", r"\1<hp:t>을 곱하여 </hp:t>"),
        R(r"(<hp:script>rS</hp:script></hp:equation>)<hp:t> 쓴 후, </hp:t>", r"\1<hp:t>를 쓴 후, </hp:t>")],
    "CLIMATH_c/대수/10. 수학적 귀납법.hwpx": [
        T("<hp:t>개념 확인하기</hp:t>", "<hp:t>개념 익히기</hp:t>"),
        NUM("03", "04", "수학적 귀납법 증명"),
        NUM("02", "03", "그밖의 점화식"),
        T("<hp:t>그밖의 점화식</hp:t>", "<hp:t>그 밖의 점화식</hp:t>"),
        T("<hp:t>는 첫째항인 </hp:t>", "<hp:t>는 첫째항이 </hp:t>")],
    "CLIMATH_m/대수/1. 지수.hwpx": U1,
    "CLIMATH_m/대수/2. 로그.hwpx": U2,
    "CLIMATH_m/대수/5. 삼각함수.hwpx": U5,
    "CLIMATH_m/대수/6. 삼각함수의 그래프.hwpx": U6,
}


def run(path, ops):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    files = {n: z.read(n) for n in names}
    infos = {n: z.getinfo(n) for n in names}
    z.close()
    s = files["Contents/section0.xml"].decode("utf-8")
    news = set()
    log = []
    for kind, old, new, n in ops:
        if kind == "t":
            k = s.count(old)
            s = s.replace(old, new)
        elif kind == "re":
            s, k = re.subn(old, new, s, flags=re.S)
        else:
            k = [0]

            def f(m, old=old, new=new, k=k):
                if html.unescape(m.group(2)) == old:
                    k[0] += 1
                    return m.group(1) + MARK + html.escape(new, quote=False) + m.group(3)   # 이번에 바꾼 수식 표시(크기 고친 뒤 지움)
                return m.group(0)
            s = SC.sub(f, s)
            k = k[0]
            news.add(new)
        if k != n:
            raise SystemExit("%s: %r 바뀐 개수 %d (예상 %d)" % (path, old[:50], k, n))
        log.append((kind, old[:40], k))
    if news:
        # 높이·기준선은 원래 수식(한글이 정한 값) 그대로, 폭만 새로 잰 폭 비율로(측정 높이는 한글보다 작게 나옴).
        # 원래 수식 괄호가 깨져 크기가 틀린 것(REF)은 같은 상자의 비슷한 수식 높이·기준선을 씀.
        pairs = {new: old for kind, old, new, n in ops if kind == "eq"}
        S = eqstyle.sizes(sorted(set(pairs) | set(pairs.values()) | set(REF.values())))
        ref = {}
        for new, rsc in REF.items():
            if new in pairs:
                m = next(e for e in EQ.findall(s) if html.unescape(SC.search(e).group(2)) == rsc)
                ref[new] = (int(re.search(r'<hp:sz width="(\d+)"', m).group(1)) * S[new][0] / S[rsc][0],
                            int(re.search(r'widthRelTo="ABSOLUTE" height="(\d+)"', m).group(1)), int(re.search(r'baseLine="(\d+)"', m).group(1)))

        def g(m):
            e = m.group(0)
            raw = SC.search(e).group(2)
            if not raw.startswith(MARK):          # 원래 있던 같은 모양 수식은 그대로
                return e
            e = e.replace(MARK, "", 1)
            sc = html.unescape(raw[len(MARK):])
            W0 = int(re.search(r'<hp:sz width="(\d+)"', e).group(1))
            H0 = int(re.search(r'widthRelTo="ABSOLUTE" height="(\d+)"', e).group(1))
            B0 = int(re.search(r'baseLine="(\d+)"', e).group(1))
            if sc in DELTA:
                W, H, BL = W0 + DELTA[sc], H0, B0
            elif sc in ref:
                W, H, BL = int(ref[sc][0]), ref[sc][1], ref[sc][2]
            else:
                W, H, BL = int(W0 * S[sc][0] / S[pairs[sc]][0]), H0, B0
            e = re.sub(r'(<hp:sz width=")\d+(" widthRelTo="ABSOLUTE" height=")\d+', lambda q: q.group(1) + str(W) + q.group(2) + str(H), e, count=1)
            return re.sub(r'baseLine="\d+"', 'baseLine="%d"' % BL, e, count=1)
        s = EQ.sub(g, s)
    assert MARK not in s
    files["Contents/section0.xml"] = s.encode("utf-8")
    with zipfile.ZipFile(path, "w") as w:
        for n in names:
            zi = zipfile.ZipInfo(n, date_time=infos[n].date_time)
            zi.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
            w.writestr(zi, files[n])
    print(path, " / ".join("%s %s×%d" % (a, b, c) for a, b, c in log))


if __name__ == "__main__":
    for rel, ops in JOBS.items():
        run(os.path.join(ROOT, rel), ops)
