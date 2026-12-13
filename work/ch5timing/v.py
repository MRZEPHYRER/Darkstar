import numpy as np
from scipy import signal
sr=22050
x=np.fromfile('work/ch5timing/music.f32','<f4').reshape(-1,2)
mid=x.mean(axis=1)
side=(x[:,0]-x[:,1])*.5
bt=lambda b:.424+(768+b)/2.3
def spectral(t,sec=.41,y=mid):
 a=y[round(t*sr):][:round(sr*sec)]
 n=32768
 f=np.fft.rfftfreq(n,1/sr)
 M=abs(np.fft.rfft(a*np.hanning(len(a)),n=n))/len(a)
 return f,M
def peaks(f,M,lo=40,hi=1300,num=4):
 peaks=signal.find_peaks(M,distance=11)[0]
 j=sorted((i for i in peaks if lo<f[i]<hi), key=lambda i:-M[i])[:num]
 return ' '.join('%3d'%round(f[i]) for i in j)
def bands(f,M,lohi=(20,95,190,410,930,1800,3800,6500,10000)):
 return ' '.join('%2d'%round(-10*np.log10((M[(f>a)&(f<b)]**2).sum()+1e-10)) for a,b in zip(lohi,lohi[1:]))
if __name__=='__main__':
 for i in range(-2,132):
  f,M=spectral(bt(i)+.012)
  _,S=spectral(bt(i)+.012,y=side)
  print('%3d %.3f'%(i,bt(i)),bands(f,M),peaks(f,M,30,200,2),peaks(f,M,200,980,3),peaks(f,S,180,960,2))
