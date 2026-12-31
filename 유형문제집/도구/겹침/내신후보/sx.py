import zipfile,re,json
import xml.etree.ElementTree as ET
S='/tmp/claude-0/s/143653487657/scratchpad/ebs/'
r=ET.fromstring(zipfile.ZipFile(S+'in/선덕고.hwp').read('Contents/section0.xml')); L=lambda e:e.tag.split('}')[1]
out=[]
def walk(e,buf,sol):
    t=L(e)
    if t=='endNote':
        out.append(dict(n=len(out)+1,q=[],sol=[],im=[])); x=[''] ; walkc(e,x,True); out[-1]['sol']=[s for s in ''.join(x).split('\n') if s.strip()]; buf[0]=buf[0]+'\x01'; return
    if t=='script': buf[0]+='$'+re.sub(r'\s+',' ',e.text or '')+'$'; return
    if t=='t': buf[0]+=''.join(e.itertext()); return
    if t=='pic': buf[0]+='[그림]'
    if t in('shapeComment','secPr','masterPage','header','footer'): return
    walkc(e,buf,sol)
    if t=='p': buf[0]+='\n'
def walkc(e,buf,sol):
    for c in e: walk(c,buf,sol)
b=['']; walkc(r,b,False); P=b[0].split('\x01'); print(len(out),len(P)-1)
# 문항 번호가 든 문단의 앞글도 살린다
for k,x in enumerate(out):
    s=P[k+1]; x['q']=[l.strip() for l in s.split('\n') if l.strip()]
json.dump(out,open(S+'선덕고.json','w'),ensure_ascii=False)
with open(S+'선덕고_q.txt','w') as f:
    for x in out: f.write(f"#{x['n']} [{x['sol'][:1]}]\n"+'\n'.join(x['q'])+'\n\n')
