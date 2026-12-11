# -*- coding: utf-8 -*-
"""CLIMATH(m) 대수 7단원 완성본(사용자 수정본) 점검 뒤 고침 (2026-12-11 사용자 '7단원 작업하기').
python fix_m7_review.py   (CLIMATH_m/대수/7. 삼각함수의 활용.hwpx 제자리)
- 47번 해설 '<-'(←로 보임) 4개 → '< it-'
- 23번 문제 수식 속 탭 문자 지움
- 46번 '(단, …)' 앞 괄호 'left( pile{it#it' → 'LEFT (  pile{it#it}'(짝 맞춤, 다른 단원 꼴; 뒤 수식은 이미 'RIGHT )')
- 삼각함수 뒤 `는 fix_trig_tick.py로 따로 넣음.
바꾼 수식은 폭이 같은 고침이라 크기는 그대로.
"""
import re, os, zipfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "..", "CLIMATH_m", "대수", "7. 삼각함수의 활용.hwpx")
SC = re.compile(r"(<hp:script\b[^>]*>)(.*?)(</hp:script>)", re.S)
EXACT = {"left( pile{it#it": ("LEFT (  pile{it#it}", 1)}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


z = zipfile.ZipFile(PATH); infos = z.infolist(); files = {i.filename: z.read(i.filename) for i in infos}; z.close()
s = files["Contents/section0.xml"].decode("utf-8")
cnt = {k: 0 for k in EXACT}
n = {"<-": 0, "tab": 0}


def f(m):
    sc = html.unescape(m.group(2)); new = sc
    if sc.strip() in EXACT:
        cnt[sc.strip()] += 1; new = EXACT[sc.strip()][0]
    new, k = re.subn(r"<\s*-(?!>)", "< it-", new); n["<-"] += k
    if "\t" in new:
        n["tab"] += 1; new = re.sub(r"\s*\t\s*", " ", new)
    return m.group(1) + esc(new) + m.group(3) if new != sc else m.group(0)


s = SC.sub(f, s)
for k, (v, want) in EXACT.items():
    assert cnt[k] == want, (k, cnt[k])
assert n == {"<-": 4, "tab": 1}, n
files["Contents/section0.xml"] = s.encode("utf-8")
tmp = PATH + ".tmp"
with zipfile.ZipFile(tmp, "w") as w:
    for i in infos:
        w.writestr(i, files[i.filename])
os.replace(tmp, PATH)
print("7단원:", n, cnt)
