import glob,pickle,re,os
from ext import go,R
from multiprocessing import Pool
J=[]
for s in('공통수학1','공통수학2'):
    for f in sorted(glob.glob(R+f'스토리라이트/{s}/[01]*.hwpx')): J.append(((s,'스토리 라이트'),int(re.match(r'\d+',os.path.basename(f)).group()),f))
print(len(J))
with Pool() as p: L=[x for I in p.map(go,J) for x in I]
pickle.dump(L,open('lite.pkl','wb')); print(len(L))
