from inspect_audio import *
def time(b): return .424+(1472+b)/2.3
side=(a[:,0]-a[:,1])*.5
def rms(x):return 10*np.log10(1e-12+(x**2).mean())
for j in range(4):
 print('segment',j)
 for k in range(34 if j<3 else 40):
  b=8*j+.25*k
  sel=(t>time(b))&(t<time(b+.25))
  sig=x[sel]
  s0=rms(sig)
  s1=rms(side[sel])
  z=np.abs(np.fft.rfft(np.hanning(len(sig))*sig,n=16384))*4/len(sig)
  f=np.arange(len(z))*fs/16384
  peaks=np.where((z[1:-1]>z[:-2])&(z[1:-1]>z[2:]))[0]+1
  peaks=peaks[(f[peaks]>80)&(f[peaks]<2800)]
  tops=peaks[np.argsort(z[peaks])[-4:][::-1]]
  print(f'{b:5.2f} {time(b):8.4f} {s0:4.0f} {s1:4.0f}', ' '.join(f'{f[m]:4.0f}/{20*np.log10(1e-9+z[m]):3.0f}' for m in tops))

