# -*- coding: utf-8 -*-
"""(m) 공통수학2: 앞표지 왼쪽 띠(종류 더)를 책등·뒤표지 띠까지 이어 그림. python climath_cover_gong2_spread.py → 시안/CLIMATH_공통수학2_{책등,뒤표지}_시안띠이음.png. 앞표지는 안 바뀜. 뒤표지 띠는 책등과 높이가 같게 5px 내림."""
import sys, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','')
f=D+'도구/cover/climath_cover_gong2_ribbon.py'; s=open(f).read().split("band = cv2.resize")[0]; EX=540
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('0:W * K].astype(float)','0:%d * K].astype(float)'%(EX+520)); r('im = pf + sx','im = pf; _ = sx')
r('im = follow(im, R, 335, -.13, first=False, edge=1.15)','pass')
r('** .75)]; t = np.linspace(0, k[-1], 24001)','** .75)]; k = k - k[NX]; t = np.linspace(k[0], k[-1], int(24001 * (k[-1] - k[0]) / k[-1]))')
# 띠가 표지 왼쪽 밖으로 더 이어져도 앞표지 쪽 빛줄기·색은 그대로: 기준점은 원래 시작점(t=0), 왼쪽에는 접힘 없음
r('half = (uu[-1] - uu[0]) / 2; f = np.sqrt(np.clip(1 - ((U - (uu[0] + uu[-1]) / 2) / half) ** 2, 0, 1)); q = (U - uu[0])','u0_ = np.interp(0, t, u) if i == 0 else uu[0]; half = (uu[-1] - u0_) / 2; f = np.sqrt(np.clip(1 - ((U - (u0_ + uu[-1]) / 2) / half) ** 2, 0, 1)); f = np.where((U < (u0_ + uu[-1]) / 2) & (i == 0), 1., f); q = (U - u0_)')
r('if HEAD and i == 0: hw = (1 - st((T - t[a]) / (t[b - 1] - t[a])','if HEAD and i == 0: hw = (1 - st(T / t[b - 1]')
r('tk = [t[a_] + (t[b_ - 1] - t[a_])','tk = [max(t[a_], 0) + (t[b_ - 1] - max(t[a_], 0))')
r('    im = follow(im, Lf, 165,','''    Lf = [(-820, 742, 2.5), (-680, 784, 2.43), (-540, 832, 2.33), (-400, 892, 2.23)] + Lf; NX = 4; Lf = [(x + %d, y, w_) for x, y, w_ in Lf]; im0 = im.copy()
    im = follow(im, Lf, 165,'''%EX)
sys.argv=['x',D+'표지','더']; g={'__file__':f,'__name__':'m'}; exec(s,g)
import numpy as np,cv2
from PIL import Image
K=3; Y0=264; rs=lambda v:cv2.resize(v.astype(np.float32),(EX+520,v.shape[0]//K),interpolation=cv2.INTER_AREA).astype(float)
d=rs(g['im'])-rs(g['im0']); pass
rd=lambda n:np.asarray(Image.open(D+'표지/'+n+'.png').convert('RGB')).astype(float); bk,sp,fr=rd('CLIMATH_공통수학2_뒤표지'),rd('CLIMATH_공통수학2_책등'),rd('CLIMATH_공통수학2_앞표지')
b2=bk.copy(); b2[254:1672,1172:]=bk[249:1667,1172:]                       # 뒤표지 띠를 책등과 같은 높이로(5px 아래)
print('뒤-책등 색 차이(맞춘 뒤)',abs(b2[270:1655,1465]-sp[270:1655,1185]).mean(0).round(1))
s2=sp.copy(); n=1666-Y0; dd=d[:n]
s2[Y0:1666,1178:1414]+=dd[:,EX-236:EX]; b2[Y0:1666,1474-(EX-236):]+=dd[:,:EX-236]*(np.arange(1474-(EX-236),1474)>=1172)[None,:,None]
print('책등 글자 구간 변화',abs(s2-sp)[:900].max(),'앞표지 이음매 차이', abs(s2[270:1655,1413]-fr[270:1655,0]).mean(0).round(1), abs(s2[270:1655,1413]-fr[270:1655,0]).max())
sv=lambda a,p:Image.fromarray(a.round().clip(0,255).astype(np.uint8)).save(p)
sv(s2,D+'표지/시안/CLIMATH_공통수학2_책등_시안띠이음.png'); sv(b2,D+'표지/시안/CLIMATH_공통수학2_뒤표지_시안띠이음.png')
