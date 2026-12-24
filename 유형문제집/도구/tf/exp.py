# 단원 hwpx → 문항별 글(수식은 $…$, 중괄호로 정리) : python3 -I exp.py u/01.hwpx out.txt
import zipfile,sys,re
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))
import hwpcanon
from lxml import etree
HP='{http://www.hancom.co.kr/hwpml/2011/paragraph}'; HC='{http://www.hancom.co.kr/hwpml/2011/core}'
def tg(e): return e.tag.split('}')[1]
def eqn(s):
    s=s.replace('\n',' ').strip()
    s=s.replace('＞','>').replace('＜','<').replace('≧','>=').replace('≦','<=')
    s=re.sub(r'(?i)\\([A-Z])',r' rm \1',s)
    def par(t):
        d=0
        for c in t:
            d+=(c=='{')-(c=='}')
            if d<0: return False
        return d==0
    flag='' if par(re.sub(r'(?i)\b(left|right)\s*[{}]','',s)) else '‼'
    try: c=hwpcanon.canon(s)
    except Exception as x: return '⁇'+s
    c=re.sub(r'\s+([_^])',r'\1',c); c=re.sub(r'\s+',' ',c); c=re.sub(r'`+','`',c); c=re.sub(r'\s*`\s*(?=[=+\-<>,)}]|$)','',c)
    c=re.sub(r'([=+\-(,<>{])\s*`\s*',r'\1',c)
    c=re.sub(r'(?i)\bldots\b','cdots',c)
    c=re.sub(r'(\bsum|\blog|\blim)\s+_',r'\1_',c)
    return flag+c.strip()
def paras(e,depth=0):
    """문단 하나 → 줄 목록"""
    lines=['']; blocks=[]; notes=[]
    def w(x):
        for c in x:
            t=tg(c)
            if t=='endNote': notes.append(c)
            elif t=='equation':
                s=c.find(HP+'script').text or ''
                if s.strip(): lines[-1]+='$'+eqn(s)+'$'
            elif t=='t':
                lines[-1]+=c.text or ''
                for d in c:
                    k=tg(d)
                    if k=='lineBreak': lines.append('')
                    elif k in('tab','nbSpace','fwSpace'): lines[-1]+=' '
                    lines[-1]+=d.tail or ''
            elif t=='pic':
                m=c.find('.//'+HC+'img'); sz=c.find(HP+'curSz') if c.find(HP+'curSz') is not None else c.find(HP+'sz')
                blocks.append('{{pic %s %s %s}}'%(m.get('binaryItemIDRef'),sz.get('width'),sz.get('height')))
            elif t in('tbl','rect','container'):
                sub=[]
                for q in c.iter(HP+'p'):
                    if any(True for a in q.iterancestors() if a is c):
                        L,B,N=paras(q); sub+=[l for l in L if l.strip()]+B
                blocks.append('[[%s'%t); blocks.extend('  '+s for s in sub); blocks.append(']]')
            elif t in('shapeComment','linesegarray','secPr','colPr','caption'): pass
            else: w(c)
    w(e); return lines,blocks,notes
if __name__=='__main__':
    r=etree.fromstring(zipfile.ZipFile(sys.argv[1]).read('Contents/section0.xml')); out=[]
    for i,p in enumerate(r.findall(HP+'p')):
        L,B,N=paras(p)
        for n in N: out.append('\n#%s'%n.get('number'))
        out+=[l.strip() for l in L if l.strip()]+B
        for n in N:
            out.append('▶')
            for q in n.find(HP+'subList').findall(HP+'p'):
                L2,B2,_=paras(q); out+=[ '  '+l.strip() for l in L2 if l.strip()]+['  '+b for b in B2]
            out.append('◀')
    open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
