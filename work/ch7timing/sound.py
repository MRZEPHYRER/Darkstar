import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
start=.424+1088/2.3
def time(b):return start+np.asarray(b)/2.3
def beat(t):return (np.asarray(t)-start)*2.3
def db(p):return 10*np.log10(p+1e-12)
def amp(p):return db(abs(p)**2)
x=np.fromfile('ch7.f32','<f4').reshape(-1,2)
sr=44100
def extract(t,d=.108695652174):return x[round((t-469)*sr):round((t+d-469)*sr)]
def spec(t,d=.108695652174,N=8192):
 seg=extract(t,d)
 w=np.hanning(len(seg))[:,None]
 z=np.fft.rfft(seg*w,N,axis=0)/w.sum()
 f=np.fft.rfftfreq(N,1/sr)
 p=(np.abs(z)**2).mean(1)
 return f,p
def chord(t,d=.32,n=6,minf=15,maxf=300):
 f,p=spec(t,d,32768)
 j=find_peaks(db(p),distance=5)[0]
 j=j[(f[j]>minf)&(f[j]<maxf)]
 j=j[np.argsort(p[j])[-n:][::-1]]
 notes=lambda f:['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'][int(round(69+12*np.log2(f/440)))%12]
 return ' '.join('%3d%2s%2d'%(round(f[i]),notes(f[i]),round(-db(p[i]))) for i in j)
if __name__=='__main__':
 for b in range(0,129,2):
  print('%3d %.3f'%(b,time(b)),chord(time(b)+.06,.36,6,15,380))
