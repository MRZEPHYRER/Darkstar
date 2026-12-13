import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
start=.424+1280/2.3
def time(b):return start+np.asarray(b)/2.3
def beat(t):return (np.asarray(t)-start)*2.3
def db(p):return 10*np.log10(p+1e-12)
x=np.fromfile('ch8.f32','<f4').reshape(-1,2)
sr=44100
def extract(t,d=.108695652174):return x[round((t-554)*sr):round((t+d-554)*sr)]
def spec(t,d=.108695652174,N=8192,mode='st'):
 seg=extract(t,d)
 if mode=='mid':seg=seg.mean(1)[:,None]
 elif mode=='side':seg=np.diff(seg,axis=1)*.5
 w=np.hanning(len(seg))[:,None]
 z=np.fft.rfft(seg*w,N,axis=0)/w.sum()
 f=np.fft.rfftfreq(N,1/sr)
 p=(np.abs(z)**2).mean(1)
 return f,p
def chord(t,d=.32,n=6,minf=15,maxf=300,mode='st'):
 f,p=spec(t,d,24576,mode)
 j=find_peaks(db(p),distance=4)[0]
 j=j[(f[j]>minf)&(f[j]<maxf)]
 j=j[np.argsort(p[j])[-n:][::-1]]
 notes=lambda f:['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'][int(round(69+12*np.log2(f/440)))%12]
 return ' '.join('%3d%2s%2d'%(round(f[i]),notes(f[i]),round(-db(p[i]))) for i in j)
if __name__=='__main__':
 for b in range(0,193,2):
  lo=chord(time(b)+.122,.296,3,18,180)
  hi=chord(time(b)+.043,.221,2,195,620,'mid')
  q=extract(time(b),.42)
  vals=np.round(db((q[:18000].reshape(5,-1,2)**2).mean((1,2)))).astype(int)
  print('%3d %.3f'%(b,time(b)), ('%-24s | %-16s'%(lo,hi)),vals)
