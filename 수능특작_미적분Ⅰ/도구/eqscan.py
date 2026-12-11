import sys,re,zipfile,html
pats={
 'over_unbraced_den': r'\bover\s+(?!\{)\S',
 'over_unbraced_num': r'(?<![}\s])\s*\bover\b|(?<=[0-9A-Za-z)])\s+over\b',
 'PI_point': r'\bPI\b',
 'cmd_digit': r'\b(rarrow|RARROW|INF|TIMES|LEQ|GEQ|leq|geq|alpha|beta|theta|pi)\d',
 'caret_unbraced': r'\^(?!\{)\s*[0-9A-Za-z]',
 'sub_unbraced': r'_(?!\{)\s*[0-9A-Za-z]',
 'latex': r'\\[a-zA-Z]|\\\(|\\\[|\$',
 'lr_lower': r'(?<![A-Za-z])left\s*[(\[]|right\s*[)\]]',
 'tick_script': r'[`~]\s*[\^_]',
 'korean': r'[가-힣]',
 'times_glued': r'TIMES[0-9A-Za-z{]|[0-9A-Za-z}]TIMES',
}
for f in sys.argv[1:]:
    s=zipfile.ZipFile(f).read('Contents/section0.xml').decode()
    eqs=[html.unescape(e) for e in re.findall(r'<hp:script>([^<]*)</hp:script>',s)]
    print('##',f,len(eqs))
    for k,p in pats.items():
        hits=[e for e in eqs if re.search(p,e)]
        if hits:
            print(' ',k,len(hits))
            for e in hits[:6]: print('     ',e[:140])
