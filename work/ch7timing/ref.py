from sound import *
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.ndimage import gaussian_filter1d
refbase=x[:,0]*.5+x[:,1]*.5
y=sosfilt(butter(3,(660,2800),btype='bandpass',fs=44100,output='sos'),refbase)
for b in [176,177,184,185,186,186.5,187,188,180,161,169,172]:
 t0=time(b)+.022
 i=round((t0-469)*sr)
 r=y[i:i+round(.108*sr)]
 cut=round((time(128)-469)*sr);z=y[cut:]
 energy=np.sqrt(fftconvolve(z*z,np.ones_like(r),'valid').clip(1.e-9,None)*(r*r).sum())
 cc=fftconvolve(z,r[::-1],'valid')/energy
 k=find_peaks(cc,height=.18,distance=sr*.18)[0]
 print(b,[('%.3f'%beat(469+(u+cut)/sr-.022),'%.2f'%cc[u]) for u in k])
