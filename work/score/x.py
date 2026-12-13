import numpy as np
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
x=np.fromfile('x.raw',np.float32)
r=22050
print(x.size/r)
def fft(x,n=2048,hop=110):
    rows=np.lib.stride_tricks.sliding_window_view(np.pad(x,n//2),n)[::hop]
    return np.abs(np.fft.rfft(rows*np.hanning(n).astype(np.float32),axis=1))/n*2, np.arange(len(rows))*hop/r,np.fft.rfftfreq(n,1/r)
def db(y):return 20*np.log10(1e-6+y)
Y,t,f=fft(x[:r*123])
def energy(F):
    return np.stack([np.sum(Y[:,(f>=a)&(f<b)]**2,axis=1)**.5 for a,b in zip(F,F[1:])],axis=1)
E=energy([0,86,180,350,800,2000,5000,1e4])
s=np.diff(gaussian_filter1d(E,1.5,axis=0),axis=0)
z=(s/np.array([.4,.4,.5,.4,.3,.25,.25])).max(axis=1)
p=find_peaks(z,distance=16,prominence=.003)[0]
for i in p:print('%7.3f'%t[i],'%4d'%(z[i]*1000),*(str(int(k)).rjust(3) for k in db(E[i:i+12].max(axis=0))))
