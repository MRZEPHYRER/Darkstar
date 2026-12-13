import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
a=np.load('ch2.npz')
t,v,db,x=[a[k] for k in ('t','v','db','x')]
b=60/138
def fft(t0,n=5800):
 idx=int((t0-109)*44100)
 x0=x[idx:idx+n]
 p=np.abs(np.fft.rfft(x0*np.hanning(n),n=32768))/n
 f=np.fft.rfftfreq(32768,1/44100)
 return f,p
def note(f):
 m=round(69+12*np.log2(f/440))
 return 'C C# D D# E F F# G G# A A# B'.split()[m%12]+str(m//12-1)
def peaks(t0,n=5800):
 f,p=fft(t0,n)
 pk=signal.find_peaks(p,distance=12)[0]
 pk=pk[np.argsort(p[pk])[::-1]]
 def arr(a,c):
  return ' '.join('%4d%s(%d)'%(f[k],note(f[k]),20*np.log10(p[k])) for k in pk[(f[pk]>=a)&(f[pk]<c)][:3])
 return arr(173,900)+' / '+arr(900,3500)
for i in range(128):
 t0=.424+(256+i*.5)*b+.065
 print('%.2f'%t0,peaks(t0,6800))
