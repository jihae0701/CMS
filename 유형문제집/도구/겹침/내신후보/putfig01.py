# 올려 주신 1단원 파일의 문제 그림 8개를 새 그림으로(다른 것은 그대로): python3 putfig.py 입력 출력
import sys,re,copy,json,struct,zipfile
sys.path[:0]=['/home/user/CMS/유형문제집/도구']
from lxml import etree
from swappic import resize_pic
H='{http://www.hancom.co.kr/hwpml/2011/paragraph}'; G_='/home/user/CMS/유형문제집/도구/그림/'
MAP={34:'skc1_34',35:'skc1_35',36:'skc1_36',37:'skc1_37b',60:'skc1_60',61:'skc1_61',62:'skc1_62',69:'skc1_69'}
z=zipfile.ZipFile(sys.argv[1]); INF=z.infolist(); F={i.filename:z.read(i.filename) for i in INF}
raw=F['Contents/section0.xml']; root=etree.fromstring(raw); TW=json.load(open(G_+'sky_widths.json'))
hp=F['Contents/content.hpf'].decode(); base=960; assert f'image{base}' not in hp; NEW=[]
ids=[int(x.get('id')) for x in root.iter() if (x.get('id') or '').isdigit() and int(x.get('id'))<2147483000]; nid=max(ids)+50
PICT=next(x for x in root.iter(H+'pic') if x.find(H+'pos').get('treatAsChar')=='1'); cur=0; done={}
for p in root.findall(H+'p'):
    e=p.find('.//'+H+'endNote')
    if e is not None: cur=int(e.find('.//'+H+'autoNum').get('num'))
    if cur not in MAP: continue
    for c in list(p.iter(H+'pic',H+'container')):
        if c.find(H+'pos') is None or any(a.tag==H+'endNote' for a in c.iterancestors()) or int(c.find(H+'sz').get('height'))<3000: continue   # 해설 그림·제목 띠는 그대로
        assert cur not in done,cur; n=MAP[cur]; b=open(G_+n+'.png','rb').read(); w,h=struct.unpack('>II',b[16:24]); W=TW[n+'.png']; HH=round(h*W/w); i=f'image{base+len(NEW)}'; NEW.append((i,b))
        x=copy.deepcopy(PICT); x.tail=None
        for q in x.findall(H+'shapeComment'): x.remove(q)
        s=re.sub(r'binaryItemIDRef="[^"]*"',f'binaryItemIDRef="{i}"',resize_pic(etree.tostring(x,encoding='unicode'),W,HH)); x=etree.fromstring(s); nid+=1; x.set('id',str(nid)); x.set('instid',str(nid))
        for k in('textWrap','textFlow','zOrder'): x.set(k,c.get(k))
        for t in('pos','outMargin'):   # 자리·바깥 여백은 원래 그림대로
            o=x.find(H+t); o.getparent().replace(o,copy.deepcopy(c.find(H+t)))
        old=(c.find(H+'sz').get('width'),c.find(H+'sz').get('height')); x.tail=c.tail; q=c.getparent(); q.replace(c,x)
        a=x
        while a is not None:      # 고친 문단의 줄 정보만 지움(한글이 다시 셈)
            if a.tag==H+'p':
                for g in a.findall(H+'linesegarray'): a.remove(g)
            a=a.getparent()
        done[cur]=(n,old,(W,HH),x.get('textWrap'),x.find(H+'pos').get('horzAlign'))
assert set(done)==set(MAP); [print(k,*v) for k,v in done.items()]
F['Contents/section0.xml']=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
F['Contents/content.hpf']=hp.replace('</opf:manifest>',''.join(f'<opf:item id="{i}" href="BinData/{i}.png" media-type="image/png" isEmbeded="1"/>' for i,_ in NEW)+'</opf:manifest>').encode()
o=zipfile.ZipFile(sys.argv[2],'w')
for i in INF: o.writestr(i,F[i.filename],compress_type=i.compress_type)
for i,b in NEW: o.writestr(f'BinData/{i}.png',b,compress_type=zipfile.ZIP_DEFLATED)
o.close()
