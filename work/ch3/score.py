"""Chapter III • the same piece of paper. All frame numbers are absolute."""
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
root=Path(__file__).resolve().parent
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
code=code.replace('arange(0,115','arange(0,241').replace('print(f1,f2','if False: print(f1,f2')
exec(code)
start=.424+448/2.3
B=(t-start)*2.3
def curve(db,tau):
 z=db[(B>=0)&(B<96)]
 lo,hi=np.percentile(z,[6,97])
 print('range',lo.round(2),hi.round(2))
 return nd.gaussian_filter1d(scale(db,lo,hi),tau)
voice=curve(channel(399,585),3.3)
stack=curve(channel(710,1550),5.5)
air=curve(channel(2100,5900),4.7)
boom=curve(channel(42,127),2.8)
# Sharp, dry accents slightly anticipatory of the leading string.
dry=np.zeros_like(t)
for offs in [0,32]:
 for pb,delta in [(2,-22),(3.5,-12),(5,-54),(5.5,-32),(13.5,-52),(15.5,-36),(16,-31),(22,-31)]:
  df=t+.006-start-(pb+offs)/2.3-delta/1e3
  dry+=np.where(df>0,np.exp(-np.maximum(0,df)*10.),0)
# Absolute pitch, metrical positions and overtone strengths of each pluck.
notes=np.array([58,70,77,80,73,75,72,68, 58,72,73,80,82,77,75,73,
                75,70,77,80,73,75,77,80, 73,72,73,80,82,77,80,75])
tones=np.zeros((len(t),10,4))
tones[:,:,0]=-15
for i in range(128):
 when=start+i/4.6
 note=notes[i%32]
 f=440*2**((note-69)/12)
 def formant(st):
  x0=x[round(st*sr):round(st*sr)+2400]*np.hanning(2400)
  return sum(abs(np.dot(x0,np.exp(-2j*np.pi*f*n*np.arange(len(x0))/sr)))/n for n in range(1,5))
 power=np.clip((formant(when)-.25*formant(when-.117))/115,.22,1.)
 on=max(11713,int(np.round(when*60)))
 vv=slice(on,on+138)
 tones[vv,i%10,0]=t[vv]-on/60
 tones[vv,i%10,1]=(note-58)/24.
 tones[vv,i%10,2]=i
 tones[vv,i%10,3]=power
# Cut the mark on the nearest frame. Leave its oscillation to the subframe integration.
data=np.column_stack([a,voice,stack,air,boom,nd.gaussian_filter1d(dry,1.00),nd.gaussian_filter1d(voice,13),nd.gaussian_filter1d(stack,12),nd.gaussian_filter1d(air,19),tones.reshape(len(t),-1)])
np.save(root/'curves.npy',data.astype('f'))
for x0 in range(0,96,8):
 seg=data[(B>=x0)&(B<x0+8),20:28]
 print(x0,seg.mean(0).round(2))
