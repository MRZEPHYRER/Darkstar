from inspect_audio import *
def time(b): return .424+(1472+b)/2.3
vocal=[(4,233),(5,350),(6,260),(6.5,278),(7.5,417),(12,233),(13,350),(14,417),(14.5,393),(15,350),(16,312),(20,233),(21,350),(22,260),(22.5,278),(23.5,417),(28,236),(29,345),(30,417),(30.5,466),(31,417),(32,311)]
synth=[(0,471),(1,700),(2,527),(2.5,560),(3.5,834),(8,471),(9,700),(10,834),(10.5,787),(11,700),(12,624),(16,471),(17,700),(18,528),(18.5,558),(19.5,834),(24,470),(25,700),(26,834),(26.5,936),(27,834),(28,624)]
def db(u):return 20*np.log10(1.e-7+np.abs(u))
def track(b,hz):
 t0=time(b)
 i=round((t0-start)*fs)
 tt=np.arange(-120,371,5)
 n=1180
 sl=x[i-5292-n:i+17000+n]
 p=(tt*fs/1000.).round().astype(int)+5292
 mid=np.array([sl[k:k+2*n] for k in p])
 coeff=np.hanning(2*n)*np.exp(1j*2*np.pi*hz*np.arange(2*n)/fs)*2/n
 amplitude=db(mid@coeff)
 rms=db(np.sqrt(np.mean(mid[:,n-200:n+200]**2,axis=1)))
 return tt,amplitude,rms
if __name__=='__main__':
 for cues in [vocal,synth]:
  print('time/hz    -90 -75 -60 -45 -30 -15 0 +15 +30 +45 +60 +75 +90 +105 +120 +135 f0 | rms')
  for b,hz in cues:
   tt,h,r=track(b,hz)
   print(f'{b:4.1f}/{hz}', ''.join(f'{a:4.0f}' for a in h[6:53:3]),' | ',''.join(f'{a:4.0f}' for a in r[6:53:3]))

