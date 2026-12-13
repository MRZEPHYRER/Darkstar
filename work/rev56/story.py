"""Check colour, motion and visual registration in the actual continuous prints."""
import numpy as np, subprocess as sp
from pathlib import Path
HERE=Path(__file__).resolve().parent
outputs=HERE.parents[1]/'outputs'
def path(n):return (outputs/n if (outputs/n).exists() else HERE.parent/'revPack'/n)
old=path('Darkstar-I-IX.mp4')
new=path('Darkstar-I-IX-v2.mp4')
def film(p,start,n,w,h):
 v=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-threads','5','-ss','%.9f'%(start/60),'-i',str(p),'-an','-frames:v',str(n),'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'])
 return np.frombuffer(v,'u1').reshape(n,h,w)
def check(p):
 n=23399
 f=film(p,n-180,420,960,402)
 z=np.mean(abs(np.diff(f.astype('i2'),axis=0)),axis=(1,2))
 peak=z.argmax()
 print(p.name,'f23399 delta',round(z[179],4),'2s before & after median, max',np.round(np.percentile(z[59:299],[50,99,100]),3),'local maximum',round(z[peak],4),'at',n+peak-179)
 print('motion',np.round(z[170:191],2))
 # Approximate the centre with the closest local peak of the core of the gold pin.
 px=[]
 for i in range(153,201):
  y=f[i,196:208,418:471].astype('f')
  y=y[:,:28]
  v=y[1:-1,1:-1]+.58*(y[1:-1,:-2]+y[1:-1,2:]+y[2:,1:-1]+y[:-2,1:-1])
  px.append(np.argmax(np.max(v,axis=0))+419)
 print('peg x (960x402)',px[::4])
 if p==new:assert z[179]<np.percentile(z[59:299],98) and z[179]<4.5
check(old)
check(new)
for k in [9300,17675,18547,19283,23432,30217,39445]:
 a=film(old,k,4,768,322).astype('i2')
 b=film(new,k,4,768,322)
 print('Delta original vs v2 at',round(k/60,2),'s',np.round(np.mean(abs(a-b)),4),'peak',np.max(abs(a-b)))
end=film(new,39288,334,800,334)
assert end[-3:].max()<4 and np.mean(end[147,105:171,197:603])>20
print('Full-size credit region, hold and black tail OK')

