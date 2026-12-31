import sys,struct,zlib,re,json
sys.path.insert(0,'/home/user/CMS/유형문제집/도구'); from hwp5text import *
def run(k):
    ole=olefile.OleFileIO(f'/tmp/claude-0/s/143653487657/scratchpad/ebs/in/{k}.hwp')
    h=ole.openstream('FileHeader').read(); cp=struct.unpack_from('<I',h,36)[0]&1; d=b''
    for x in sorted((x for x in ole.listdir() if x[0]=='BodyText'),key=lambda x:int(x[1][7:])):
        r=ole.openstream(x).read(); d+=zlib.decompress(r,-15) if cp else r
    P=[]; cur=0; en=None; Q=0
    for tag,lvl,b in records(d):
        if en is not None and lvl<=en: en=None
        if tag==71 and b[:4][::-1]==b'en  ': en=lvl; Q+=1
        if tag==66: cur=lvl
        elif tag==67: P.append([cur,para_text(b),Q,en is not None,[]])
        elif tag==85 and P: P[-1][4].append(struct.unpack_from('<H',b,71)[0])
        elif tag==88:
            ln=struct.unpack_from('<H',b,4)[0]; s=b[6:6+2*ln].decode('utf-16-le','replace')
            for p in reversed(P):
                if p[0]==lvl-2 and ('C','eqed') in p[1]:
                    p[1][p[1].index(('C','eqed'))]=('T','$'+re.sub(r'\s+',' ',s)+'$'); break
    I=[]
    for lv,parts,q,e,im in P:
        t=''.join(v if a=='T' else {'gso ':'[그림]','tbl ':'[표]','en  ':'\x01'}.get(v,'') for a,v in parts).strip()
        if t and t not in('수식',): I.append((q,e,t,im))
    out=[]
    for q in range(1,Q+1):
        # 문제 문단에 미주가 있음: \x01 든 문단이 q의 첫 문단
        body=[]; sol=[]; 
        for a,e,t,im in I:
            if e and a==q: sol.append((t,im))
        out.append(dict(n=q,sol=[s for s,_ in sol]))
    # 본문은 차례대로, \x01을 만나면 새 문항
    n=0
    for x in out: x['q']=[]; x['im']=[]
    for a,e,t,im in I:
        if e: continue
        if '\x01' in t: n+=t.count('\x01')
        if n: out[n-1]['q'].append(t.replace('\x01','')); out[n-1]['im']+=im
    return out
if __name__=='__main__':
    for k in sys.argv[1:]:
        try: o=run(k)
        except Exception as e: print('못읽음',k,repr(e)[:80]); continue
        json.dump(o,open(f'/tmp/claude-0/s/143653487657/scratchpad/ebs/{k}.json','w'),ensure_ascii=False,indent=0)
        with open(f'/tmp/claude-0/s/143653487657/scratchpad/ebs/{k}_q.txt','w') as f:
            for x in o:
                an=next((s for s in x['sol'] if '정답' in s),x['sol'][0] if x['sol'] else '')
                f.write(f"#{x['n']} {x['im'] or ''} [{an}]\n"+'\n'.join(x['q'])+'\n\n')
        print(k,len(o))
