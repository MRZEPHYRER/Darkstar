"""V. Timbral weights and accumulated length for the etched courses."""
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
root=Path(__file__).resolve().parent
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
exec(code.replace('arange(0,115','arange(0,402').replace('print(f1,f2','if False: print(f1,f2'))
start=.424+768/2.3
B=(t-start)*2.3
def norm(q,blur):
 lo,hi=np.percentile(q[(B>0)&(B<127.9)],[8,95])
 return nd.gaussian_filter1d(scale(q,lo,hi),blur)
voice=norm(channel(270,583),12)
choir=norm(channel(730,1312),18)
over=norm(channel(1960,6800),16)
low=norm(channel(45,117),13)
# Detect individual picked attacks. Each adds length of ink, never a flash or a displacement.
pick=channel(1850,5650)
slope=np.maximum(0.,pick-nd.minimum_filter1d(pick,5,origin=2))
spring=nd.gaussian_filter1d(np.minimum(1,slope*.15)*norm(pick,.55),1.7)
def wind(q):
 z=np.cumsum(q)
 return (z-np.interp(0,B,z))/(np.interp(128,B,z)-np.interp(0,B,z))
length=wind(.043+spring)
breath=norm(channel(6600,10400),13)
smooth=np.column_stack([voice,choir,over,low,spring,voice,choir,breath])
extra=np.zeros((len(t),40))
extra[:,7]=over
extra[:,12:16]=np.column_stack([length,wind(voice+.03),wind(choir+.09),wind(breath+.1)])
data=np.column_stack([a,smooth,extra])
old=np.load(root.parent/'ch4/curves.npy')
mix=np.clip((B-.01)/3,0,1)[:len(old),None]
data[:len(old),:40]=old[:,:40]*(1-mix)+data[:len(old),:40]*mix
np.save(root/'curves.npy',data.astype('f'))
print('clock',np.round(start+np.arange(5)*32/2.3,4))
for i in range(0,129,8):
 print(i, np.round(extra[round((start+i/2.3)*60),12:]*128,2))
