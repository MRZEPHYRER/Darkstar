from pitch import *
for k in (0,32,64,96,128,160,192):
 print('START',k)
 for j in range(0,32):
  m=[]
  for d in (0,.5):
   st=bt(k+j+d);subs=(t>=st)&(t<st+.2173)
   m.append(' '.join('%2d'%i for i in -np.mean(db[3:7,subs],axis=1)))
  print('%02d %7.3f'%(j,bt(k+j)),m[0],m[1],peaks(bt(k+j)+.05,11500,x,2,230,950))
