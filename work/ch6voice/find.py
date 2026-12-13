from scan import *
from scipy.signal import correlate,find_peaks
tail=np.fromfile('tail.f32','f').reshape(-1,2).mean(axis=1)
def eq(x,f0=800,f1=10700):
 return signal.sosfilt(signal.butter(5,[f0,f1],btype='bandpass',fs=sr,output='sos'),x)
if __name__=='__main__':
 a=eq(m)
 b=eq(tail)
 c=correlate(b,a,mode='full')
 pk=find_peaks(c,distance=sr//5)[0]
 for i in pk[np.argsort(-c[pk])[:20]]:
  d=(i-len(a)+1)/sr
  print('%9.4f %9.5f %9.3f'%(c[i],d+240,(d+240)*2.3))
 for j in range(0,31):
  y=tail[j*sr:(j+1)*sr]
  print(j+629,round(10*np.log10(np.mean(y*y)+1e-17),1))

