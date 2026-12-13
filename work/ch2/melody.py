import numpy as np,scipy.signal as sig
x=np.fromfile('music.f32','<f4')
sr=22050
step=.434782608696
for i in range(0,4):
 t0=139.554+i*8*step
 print('>>',i)
 for s in np.arange(0,8,.25):
  t=t0+s*step;k=int(t*sr)
  fft=np.abs(np.fft.rfft(x[k:k+1900]*np.hanning(1900),8192))
  f=np.arange(len(fft))*sr/8192
  v=sig.find_peaks(fft,distance=10)[0]
  v=v[f[v]>385];v=v[np.argsort(-fft[v])][:5]
  print(('%6.2f %7.3f '%(s,t))+' '.join(('%4d:%2d'%(f[j],round(fft[j]))) for j in v))
