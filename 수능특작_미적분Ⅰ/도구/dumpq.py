import re,html,sys
sys.path.insert(0,'.')
import hwpxedit as H
x=H.load(sys.argv[1])
def t(spans, part):
    out=[]
    for a,b in spans:
        s=x[a:b]
        if part=='q': s=re.sub(r'<hp:endNote\b.*?</hp:endNote>','',s,flags=re.S)
        eqs=[]
        def keep(m):
            sc=re.search(r'<hp:script\b(?![^>]*/>)[^>]*>(.*?)</hp:script>',m.group(0),re.S)
            eqs.append(html.unescape(sc.group(1)).strip() if sc else ''); return '\x01%d\x01'%(len(eqs)-1)
        s=re.sub(r'<hp:equation\b.*?</hp:equation>',keep,s,flags=re.S)
        s=re.sub(r'<hp:pic\b.*?</hp:pic>','[그림]',s,flags=re.S)
        s=re.sub(r'<hp:lineBreak/>','⏎',s); s=re.sub(r'<hp:tab[^>]*/>','⇥',s)
        s=re.sub(r'</hp:p>','¶',s)
        s=re.sub(r'<[^>]+>','',s)
        s=html.unescape(s)
        s=re.sub(r'\x01(\d+)\x01',lambda m:'⟦'+eqs[int(m.group(1))]+'⟧',s)
        out.append(s)
    r=' '.join(out); r=re.sub(r'¶(\s*¶)+','¶',r); return r.strip()
ns=[int(a) for a in sys.argv[2:]] or range(1,len(H.endnotes(x))+1)
for n in ns:
    print('#### %d 문제: %s'%(n, t(H.region(x,n,'q'),'q')[:1500]))
    print('#### %d 해설: %s'%(n, t(H.region(x,n,'sol'),'sol')))
    print()
