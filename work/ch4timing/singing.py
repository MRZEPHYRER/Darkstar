from pitch import *
for j in range(64):
 ti=bt(128+j*.5)
 ix=round((ti-235)*44100)
 vals=s[ix:ix+9500].mean(1)
 iy=round((bt(192+j*.5)-235)*44100)
 vals2=s[iy:iy+9500].mean(1)
 def shared(x1,x2):
  f=np.fft.rfftfreq(32768,1/44100)
  M=np.minimum(abs(np.fft.rfft(x1*np.hanning(len(x1)),n=32768)), abs(np.fft.rfft(x2*np.hanning(len(x2)),n=32768)))/len(x1)
  peaks=signal.find_peaks(M,distance=11)[0]
  ind=np.argsort(-M[peaks]);out=[]
  for lo,hi in [(180,400),(400,1380)]:
   s0=[k for k in peaks[ind] if lo<f[k]<hi][:2]
   out.append(' '.join('%d(%d)'%(f[k],20*np.log10(M[k])) for k in s0))
  return ' | '.join(out)
 r=signal.correlate(vals,vals2,mode='same')
 i=np.argmax(r)
 print(j/2,'%.3f'%ti,shared(vals,vals2),' %d | %.3f'%(i-4750,r[i]/np.sqrt((vals**2).sum()*(vals2**2).sum())))
