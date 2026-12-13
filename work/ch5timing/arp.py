from pathlib import Path
import numpy as np
from scipy import signal, ndimage
root=Path(__file__).resolve().parent
fs=22050
s=np.fromfile(root.parent/'ch5/music.f32','<f4')
bpm=138
bt=lambda b:.424+(768+b)/2.3
beats=lambda seconds:(seconds-bt(0))*2.3
def spec(start,stop,y=s,n=512,hop=32):
 i0=round(fs*start); i1=round(fs*stop)
 w=np.lib.stride_tricks.sliding_window_view(y[i0-n//2:i1+n//2],n)[::hop]
 f=np.fft.rfftfreq(n,1/fs)
 m=abs(np.fft.rfft(w*np.hanning(n).astype(np.float32),axis=1))/n
 t=(i0+hop*np.arange(len(m)))/fs
 return t,f,m
def novelty(start,stop,y=s,lo=1500,hi=10000,n=512):
 t,f,m=spec(start,stop,y,n)
 z=m[:,(f>=lo)&(f<=hi)]
 z=np.maximum(0,z-np.roll(z,4,axis=0))
 z=ndimage.gaussian_filter1d(z.sum(axis=1),2.4)
 return t,z
if __name__=='__main__':
 for i in range(0,128,16):
  t,z=novelty(bt(i)-.05,bt(i+16)+.05)
  k=signal.find_peaks(z,distance=36,prominence=.013)[0]
  print(i,len(k),' '.join('%.2f'%beats(q) for q in t[k][:25]))
  for subdiv in (3,4,6,8,12):
   ph=np.average(np.exp(2j*np.pi*beats(t)*subdiv),weights=z)
   print(subdiv, '%.4f metric, %.2fms'%(abs(ph),np.angle(ph)/2/np.pi/subdiv/2.3*1000),end=' | ')
  print()
