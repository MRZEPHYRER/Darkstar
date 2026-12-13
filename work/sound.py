from pathlib import Path
import numpy as np
from scipy import signal as sig,ndimage as ndi
home=Path(__file__).resolve().parent
x=np.fromfile(home/'music.f32','<f4')
sr=22050
t=np.arange(0,115,1/60)
def scale(a,lo,hi):return np.clip((a-lo)/(hi-lo),0,1)
def channel(f1,f2):
 y=sig.sosfilt(sig.butter(4,(f1,f2),fs=sr,output='sos',btype='bandpass'),x)
 r=np.sqrt((y[:(len(y)//98)*98].reshape(-1,98)**2).mean(1)+1e-14)
 r=ndi.maximum_filter1d(r,4)
 a=np.interp(t+.008,np.arange(len(r))*98/sr,r)
 db=20*np.log10(np.maximum(a,1e-7))
 print(f1,f2,np.round([np.percentile(db,[10,50,90,99.5]) for db in (db[:3340],db[3340:])],1))
 return db
b,m,l,h,sh,top=[channel(*f) for f in [(25,92),(110,255),(270,900),(1000,3000),(3600,7250),(7400,10700)]]
def hold(a,tau):
 w=np.exp(-1/(tau*60)); a=a.copy()
 for i in range(1,len(a)):a[i]=max(a[i],a[i-1]*w)
 return a
def peak(x,a,b):return scale(x-ndi.minimum_filter1d(x,7,origin=3),a,b)
def onset(x,a,b,lo):return np.maximum(peak(x,a,b)*scale(x,lo,lo+12),scale(x,lo+10,lo+24)*.22)
kick=onset(b,5,25,-31)
tap=onset(l,4,18,-42)
scratch=onset(sh,7,28,-50)
click=onset(top,7,32,-58)
def body(x,a,b):return ndi.gaussian_filter1d(scale(x,a,b),2)
def slow(x,a,b):return ndi.gaussian_filter1d(scale(x,a,b),17)
a=np.column_stack([body(b,-39,-12),body(l,-40,-20),body(sh,-50,-22),body(top,-60,-24),
 hold(kick,.12),hold(tap,.09),hold(scratch,.075),hold(click,.058),hold(kick,.56),hold(tap,.35),hold(scratch,.26),hold(click,.23),
 slow(m,-42,-15),slow(l,-39,-24),slow(h,-50,-19),slow(sh,-56,-26),
 np.cumsum(kick)*.004,np.cumsum(tap)*.004,np.cumsum(scratch)*.004,np.cumsum(click)*.004])
np.save(home/'envelopes.npy',a.astype('f'))
for j in range(8):
 i=int((.424+32*j*60/138)*60)
 print(j, 'peak measures',np.round(a[i:i+830,:16].mean(0),2))
 for ch in [4,5,6,7]:
  v=a[i:i+830,ch]
  print(ch, ' '.join(['%.2f'%((k+i)/60) for k in sig.find_peaks(v,distance=6,height=.52)[0][:24]]))
