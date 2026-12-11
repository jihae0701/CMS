import sys, re
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle, hwpxedit as H
eqstyle.DEFER = True
f = Fix(sys.argv[1])
def g(s):
    t = re.sub(r'\bbold\s+', '', s)
    t = t.replace('left{a _{`n}right', 'LEFT { a _{n} RIGHT }')
    return t
n = f.eq_map(g, tag='마무리')
k = f.x.count('</hp:equation><hp:t> 이라 하자')
f.x = f.x.replace('</hp:equation><hp:t> 이라 하자', '</hp:equation><hp:t>이라 하자'); H._PCACHE.clear()
f.x = eqstyle.flush(f.x); f.save(sys.argv[1]); print(sys.argv[1][:22], n, k)
