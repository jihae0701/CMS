import sys,re,html; sys.path.insert(0,'.')
from su_fix import Fix
import hwpxedit as H, eqstyle, autofix2 as A
eqstyle.DEFER=True
f=Fix('u/su4_c.hwpx')
def latexish(s):
    t=s
    t=re.sub(r'([A-Za-z])_(\w)', r'\1 _{\2}', t)
    t=re.sub(r'([A-Za-z])_\{', r'\1 _{', t)
    t=re.sub(r'\^(\d)', r' ^{\1}', t)
    t=re.sub(r'(?<![{\w])(\d+) over (\d+)', r'{\1} over {\2}', t)
    t=t.replace('\\4','4')
    t=re.sub(r'\bbar\s+([A-Z]{2})\b', r'bar{\1}', t)
    t=re.sub(r'rm\s+bar', 'bar', t); t=re.sub(r'\{\s*rm\s+bar', '{bar', t); t=re.sub(r'\{\s*rm\s*\{\s*bar', '{{bar', t)
    t=A.geo2(t); t=re.sub(r'\brm\s+angle', 'angle', t); t=re.sub(r'\(\s*rm\s+angle', '(angle', t); t=re.sub(r'sin\s+rm\s*\(', 'sin (', t)
    t=A.angle2(t)
    t=re.sub(r'\brm ([A-Z]+) _\{(\d)\}', r'rm \1 _{\2}', t)
    t=re.sub(r'\bleft\(', 'LEFT (', t); t=re.sub(r'\bright\)', 'RIGHT )', t)
    t=re.sub(r'\btimes\b', 'TIMES', t)
    t=re.sub(r' {2,}',' ',t).strip()
    return t
spans=H.region(f.x,43,'q')+H.region(f.x,43,'sol')
n=f.eq_map(latexish, spans=spans, tag='43')
f.x=eqstyle.flush(f.x); f.save('u/su4_c.hwpx'); print(n)
