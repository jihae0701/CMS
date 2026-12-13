import sys
sys.path.insert(0, '/tmp/claude-0/s/369925512117/scratchpad/w')
from su_fix import Fix
import eqstyle
eqstyle.DEFER = True
M = {'a_n =sum_k=1^n+1 _n rm C it_k-1': 'a _{n} = sum _{k=1} ^{n+1} {it}_{n} rm C _{it k-1}',
     'b=sum_k=1^7 _13 rm C it_2k-1': 'b= sum _{k=1} ^{7} {it}_{13} rm C _{it 2k-1}'}
f = Fix(sys.argv[1]); print(f.eq_map(lambda s: M.get(s.strip(), s), tag='u2ex4')); f.save(sys.argv[2]); print(f.log)
