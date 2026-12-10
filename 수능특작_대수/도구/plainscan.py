import re,html,sys
sys.path.insert(0,'.')
import hwpxedit as H
x=H.load(sys.argv[1])
N=len(H.endnotes(x))
for n in range(1,N+1):
    for part in ('q','sol'):
        hits=[]
        for a,b in H.region(x,n,part):
            s=x[a:b]
            if part=='q': s=re.sub(r'<hp:endNote\b.*?</hp:endNote>','',s,flags=re.S)
            s=re.sub(r'<hp:equation\b.*?</hp:equation>','',s,flags=re.S)
            for m in re.finditer(r'<hp:t>((?:[^<]|<hp:tab[^>]*/>|<hp:lineBreak/>)*)</hp:t>',s):
                t=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1)))
                for w in re.finditer(r'(?<![가-힣A-Za-z])[-+]?[0-9][0-9.,+\-=<>×÷ ]*|(?<![가-힣])\b[A-Za-z]{1,4}\b',t):
                    v=w.group(0).strip()
                    if v and v not in ('Clickhere','set','wstring','Direction','HelpState','Step','Warming','Up','Main','Training','Perfect','Exercise'):
                        hits.append(v)
        hits=[h for h in hits if not re.fullmatch(r'20\d\d',h)]
        if hits: print(n,part,hits[:30])
