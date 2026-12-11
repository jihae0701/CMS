# python3 setnum.py file.hwpx N  — 첫 newNum(쪽) 번호를 N으로
import sys,zipfile,re,shutil,os
f,n=sys.argv[1],sys.argv[2]
zin=zipfile.ZipFile(f); tmp=f+'.tmp'
zout=zipfile.ZipFile(tmp,'w')
for it in zin.infolist():
    d=zin.read(it.filename)
    if it.filename=='Contents/section0.xml':
        s=d.decode(); s,k=re.subn(r'(<hp:newNum num=")\d+(" numType="PAGE"/>)',r'\g<1>%s\2'%n,s,count=1); assert k==1; d=s.encode()
    zout.writestr(it,d,compress_type=it.compress_type)
zout.close(); zin.close(); os.replace(tmp,f); print(os.path.basename(f),n)
