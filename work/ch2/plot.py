import numpy as np
from pathlib import Path
from scipy.signal import find_peaks
x=np.fromfile("music.f32","<f4")
from scipy import ndimage as ndi
start=.424+256/2.3; beat=1/2.3
sr=22050
out=[]
for i in range(192*4+8):
 t=start+i*beat/4
 k=int(sr*t)
 ft=np.abs(np.fft.rfft(np.hanning(2205)*x[k:k+2205],8192))
 f=np.arange(len(ft))*sr/8192
 b=[ft[(f>=u)&(f<v)] for u,v in [(23,85),(85,190),(190,400),(400,880),(880,1860),(1860,4200),(4200,9400)]]
 data=[np.linalg.norm(z) for z in b]
 pts=find_peaks(ft,distance=8)[0]
 pts=pts[np.argsort(-ft[pts])]
 pk=[round(f[j]) for j in pts if f[j]>260][:4]
 out.append((t,data,pk))
P=np.log10(np.array([v[1] for v in out])+1e-3)
p=np.percentile(P,8,axis=0);q=np.percentile(P,99,axis=0)
for i,(t,vals,notes) in enumerate(out):
 if i%2:continue
 a="".join('  .-=+oO#@'[int(k)] for k in ((P[i]-p)/(q-p)*9).clip(0,9))
 print(f'{i/4:5.1f} {t:7.3f} {a} ',*notes[:3])
