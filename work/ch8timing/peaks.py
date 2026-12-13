from sound import *
def stft(n=1024,hop=63):
 w=np.lib.stride_tricks.sliding_window_view(x,window_shape=n,axis=0)[::hop]
 f=np.fft.rfftfreq(n,d=1/sr)
 t=554+(np.arange(len(w))*hop+n/2)/sr
 raw=[]
 for a in range(0,len(w),1800):
  y=np.fft.rfft(w[a:a+1800]*np.hanning(n).astype('f'),axis=-1)
  m=abs(.5*(y[:,0]+y[:,1]))
  s=abs(.5*(y[:,0]-y[:,1]))
  raw.append(np.stack([m,s],axis=1).astype('f'))
 mag=np.concatenate(raw)
 return t,f,mag
if __name__=='__main__':
 t,f,m=stft(n=512)
 y=[]
 for l,h in [(100,450),(450,1400),(1400,2400),(2400,4000),(4000,7500),(7500,14600)]:
  z=m[:,:,(f>=l)&(f<h)]
  flux=gaussian_filter1d(np.maximum(z[4:]-z[:-4],0).sum(axis=2),2.5,axis=0)
  vol=db(gaussian_filter1d((z*z).sum(axis=2),4,axis=0))
  y.append(np.column_stack([flux,vol[2:-2]]))
 np.savez('transients.npz',t=t[2:-2],q=np.stack(y,axis=1))
