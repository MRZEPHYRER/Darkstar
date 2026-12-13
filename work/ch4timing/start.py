import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d
s=np.fromfile('s.raw','<f4').reshape(-1,2)
x=s.mean(1)
sr=44100
b=60/138
o=.424+544*b
def bt(k):return o+k*b
def band(flo,fhi):
    y=signal.sosfilt(signal.butter(3,[flo,fhi],fs=sr,output='sos',btype='bandpass'),x)
    return np.sqrt((y.reshape(-1,147)**2).mean(axis=1))
if __name__=='__main__':
 v=np.array([band(lo,hi) for lo,hi in zip((24,85,180,360,850,1900,4200,8150),(75,165,360,820,1800,4200,8150,15700))])
 t=np.arange(v.shape[1])/300+235
 db=20*np.log10(v+1e-8)
 np.savez('ch4.npz',v=v,db=db,t=t)
 for i in range(0,248,8): print(i,bt(i),bt(i)*60)
 for i in range(424,468):
  start=bt(i*.5)
  m=(t>=start)&(t<start+b*.5)
  print(i*.5,'%.3f'%start,' '.join('%3d'%z for z in np.mean(db[:,m],1)),'|',' '.join('%3d'%z for z in np.max(db[:,m],1)))
 for i in np.where((t>334.292)&(t<334.406))[0]:print('%.4f'%t[i],' '.join('%3d'%z for z in db[:,i]))
