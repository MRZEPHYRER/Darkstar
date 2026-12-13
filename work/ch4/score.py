from pathlib import Path
import numpy as np
from scipy import ndimage as nd
root=Path(__file__).resolve().parent
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
exec(code.replace('arange(0,115','arange(0,344').replace('print(f1,f2','if False: print(f1,f2'))
start=.424+544/2.3
B=(t-start)*2.3
def norm(q,blur,low=8,high=97):
 z=q[(B>0)&(B<224)]
 lo,hi=np.percentile(z,[low,high])
 return nd.gaussian_filter1d(scale(q,lo,hi),blur)
voice=norm(channel(302,586),3.6)
stack=norm(channel(710,1550),4.1)
air=norm(channel(2100,5900),4.)
boom=norm(channel(42,127),2.)
# Measured per-beat weight, subdivisions, formants. Temporal integration in the renderer.
bass=channel(35,87)
tick=channel(6500,10400)
mid=channel(810,2230)
wave=channel(255,362)
kickmass=np.zeros(len(t))
for index in range(225):
 pos=int(round((start+index/2.3)*60))
 db=np.max(bass[pos:pos+8])
 kickmass[pos:pos+28]=10**(db/20)
kickmass/=np.median(kickmass[(B>1)&(B<223)])
kickmass=np.minimum(kickmass,1.13)
kickmass[B<0]=0
def swipe(y,lo,hi,tau):
 delta=y-nd.minimum_filter1d(y,7,origin=3)
 return nd.gaussian_filter1d(hold(scale(delta,lo,hi)*norm(y,.56,4,90),tau),.61)
metal=swipe(tick,2,11,.076)
vowel=swipe(mid,2,8,.086)
chor=norm(wave,4.2)
kick=norm(bass,.86)
def avg(q,n):
 return nd.gaussian_filter1d(q,n)
smooth=np.column_stack((voice,stack,air,boom,metal,avg(voice,12),avg(stack,9),avg(air,13)))
# The shared III prefix reserves 40 floats for plucks. In IV they carry measured dynamics.
extras=np.zeros((len(t),40))
extras[:,0:12]=np.column_stack([kickmass,kick,vowel,metal,chor,norm(channel(381,490),4),norm(channel(500,706),3),norm(tick,3),avg(air,22),avg(chor,14),avg(metal,3),avg(vowel,4)])
data=np.column_stack([a,smooth,extras])
old=np.load(root.parent/'ch3/curves.npy')
keep=np.clip((B-0.05)/4,0,1)[:len(old),None]
data[:len(old),:28]=data[:len(old),:28]*keep+old[:,:28]*(1-keep)
np.save(root/'curves.npy',data.astype('f'))
print('starts',np.round(start+np.arange(8)*32/2.3,4))
for index in range(7):
 hit=data[(B>=32*index)&(B<32*(index+1)),28:36]
 print(index,np.percentile(hit,[20,85],axis=0).round(2).tolist())
