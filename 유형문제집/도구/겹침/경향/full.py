from pr import *
for i in sys.argv[1:]:
    z=next(z for z in JJ if z[0]==i); print('@@',i,z[1],z[2],'| 답',z[5]); print(re.sub(r'\s+',' ',z[4])[:900])
