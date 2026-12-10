import sys,re; sys.path.insert(0,'.')
from su_fix import Fix
import hwpxedit as H, eqstyle
eqstyle.DEFER=True
f=Fix('u/su4_c.hwpx')
D={
"2 over { overline {rm O _{1} U}}":"{2} over {overline {rm O _{1} U}}",
"sin ( angle {rm O _{1} O _{2} V} )= sin ( angle {rm O _{1} UA} ) = {overline {rm O _{1} A} over { overline {rm O _{1} U} } = 3 over { overline {rm O _{1} U}}}":"sin ( angle {rm O _{1} O _{2} V} )= sin ( angle {rm O _{1} UA} ) = {overline {rm O _{1} A}} over {overline {rm O _{1} U}} = {3} over {overline {rm O _{1} U}}",
"= 3 over {overline {rm O _{1} U}}":"= {3} over {overline {rm O _{1} U}}",
"= LEFT ( - { overline {rm AU} over {overline {rm O _{1} U}} RIGHT ) ^{2} + LEFT ( overline {rm O _{1} A} over overline {rm O _{1} U} RIGHT ) ^{2}}":"= LEFT ( - {overline {rm AU}} over {overline {rm O _{1} U}} RIGHT ) ^{2} + LEFT ( {overline {rm O _{1} A}} over {overline {rm O _{1} U}} RIGHT ) ^{2}",
"= {{overline {rm O _{1} U}} ^{2} over { {{overline {rm O _{1} U}} ^{2}}}}":"= {{overline {rm O _{1} U}} ^{2}} over {{overline {rm O _{1} U}} ^{2}}",
"rm {overline {rm O _{2} T}} ^{2}":"{overline {rm O _{2} T}} ^{2}",
"rm O _{1}, ~O _{2}":"rm O _{1} ,~O _{2}",
"C _{1}, ~C _{2}":"C _{1} ,~C _{2}","C _{1}, ~ C _{2}":"C _{1} ,~C _{2}",
}
f.eq_map(lambda s: D.get(s.strip(), s), spans=H.region(f.x,43,'q')+H.region(f.x,43,'sol'), tag='43')
# 이등변삼각형 O2AR에서 AP → AR
sp=H.region(f.x,43,'sol')[0]; seg=f.x[sp[0]:sp[1]]
i=seg.find('AR</hp:script>'); j=seg.find('<hp:script>overline {rm AP} = 2 TIMES overline {rm O _{2} A}', i)
assert i>0 and j>0
seg=seg[:j]+seg[j:].replace('<hp:script>overline {rm AP} = 2','<hp:script>overline {rm AR} = 2',1)
seg=seg.replace(' 참)',' (참)',1)
seg=re.sub(r'<hp:t> \[정답\]  </hp:t>(<hp:pic\b.*?</hp:pic>)<hp:t>④</hp:t>', r'<hp:t> [정답] ④<hp:lineBreak/></hp:t>\1', seg, count=1, flags=re.S)
f.x=f.x[:sp[0]]+seg+f.x[sp[1]:]; H._PCACHE.clear()
f.text_all('반지름의 길이과 같다','반지름의 길이와 같다')
f.x=eqstyle.flush(f.x); f.save('u/su4_c.hwpx'); print(f.log)
