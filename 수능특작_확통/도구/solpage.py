# python3 solpage.py file.hwpx N "1. 단원명"
# 본문 끝(미주 앞)에 해설 시작 쪽을 만든다: 쪽 나누기 + 새 쪽 번호 N + 가운데 단원명 줄 + 빈 줄
# (대수 최종본에서 사용자가 쓴 방식). 이미 있으면 번호만 바꾼다. 끝의 빈 문단은 지운다.
import sys,zipfile,re,os
f,n,title=sys.argv[1],sys.argv[2],sys.argv[3]
MARK='<!--sol-->'
def top_paras(s):
    out=[];depth=0
    for m in re.finditer(r'<(/?)hp:p\b[^>]*?(/?)>',s):
        if m.group(2)=='/': continue
        if m.group(1)=='':
            if depth==0: st=m.start()
            depth+=1
        else:
            depth-=1
            if depth==0: out.append((st,m.end()))
    return out
def pick_ids(h):
    para=None
    for m in re.finditer(r'<hh:paraPr id="(\d+)".*?</hh:paraPr>',h,flags=re.S):
        t=m.group(0)
        if 'horizontal="CENTER"' in t and 'value="160"' in t and 'type="NONE"' in t and not re.search(r'<hc:(left|intent|prev|next) value="[1-9-]',t):
            para=m.group(1);break
    fonts=dict(re.findall(r'<hh:font id="(\d+)" face="([^"]+)"',h.split('lang="HANGUL"')[1].split('</hh:fontface>')[0]))
    char=None
    for m in re.finditer(r'<hh:charPr id="(\d+)" height="1100" textColor="#000000".*?</hh:charPr>',h,flags=re.S):
        t=m.group(0); fid=re.search(r'hangul="(\d+)"',t).group(1)
        if fonts.get(fid)=='하는체 Regular' and not re.search(r'<hh:(bold|italic|underline type="(?!NONE))',t) and 'shadeColor="none"' in t:
            char=m.group(1);break
    assert para and char,(para,char)
    return para,char
zin=zipfile.ZipFile(f); tmp=f+'.tmp'; zout=zipfile.ZipFile(tmp,'w')
h=zin.read('Contents/header.xml').decode(); P,C=pick_ids(h)
for it in zin.infolist():
    d=zin.read(it.filename)
    if it.filename=='Contents/section0.xml':
        s=d.decode()
        nn=re.findall(r'<hp:newNum num="\d+" numType="PAGE"/>',s)
        if len(nn)>=2:   # 이미 있음: 마지막 번호와 단원명만 바꿈
            i=s.rfind('<hp:newNum num="'); s=s[:i]+re.sub(r'num="\d+"','num="%s"'%n,s[i:],count=1)
        else:
            end=s.rfind('</hs:sec>')
            paras=top_paras(s)
            # 끝의 빈 문단 지우기(첫 문단 제외)
            while len(paras)>1:
                a,b=paras[-1]; p=s[a:b]
                body=re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>','',p,flags=re.S)
                txt=''.join(re.findall(r'<hp:t>([^<]*)</hp:t>',body)).strip()
                if txt or re.search(r'<hp:(ctrl|tbl|equation|pic|endNote|container|rect|line|ellipse|polygon|curve|footNote)\b',body): break
                s=s[:a]+s[b:]; paras.pop()
            end=s.rfind('</hs:sec>')
            seg=lambda: '<hp:linesegarray><hp:lineseg textpos="0" vertpos="0" vertsize="1100" textheight="1100" baseline="935" spacing="660" horzpos="0" horzsize="29620" flags="393216"/></hp:linesegarray>'
            add=(f'<hp:p id="0" paraPrIDRef="{P}" styleIDRef="0" pageBreak="1" columnBreak="0" merged="0"><hp:run charPrIDRef="{C}"><hp:ctrl><hp:newNum num="{n}" numType="PAGE"/></hp:ctrl><hp:t/></hp:run>{seg()}</hp:p>'
                 f'<hp:p id="0" paraPrIDRef="{P}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="{C}"><hp:t>{title}</hp:t></hp:run>{seg()}</hp:p>'
                 f'<hp:p id="0" paraPrIDRef="{P}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="{C}"/>{seg()}</hp:p>')
            s=s[:end]+add+s[end:]
        d=s.encode()
    zout.writestr(it,d,compress_type=it.compress_type)
zout.close(); zin.close(); os.replace(tmp,f); print(os.path.basename(f),'해설',n,'paraPr',P,'charPr',C)
