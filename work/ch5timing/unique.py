from vox import *
from scipy.ndimage import gaussian_filter1d, median_filter
t0,t1=334.,391.
segs=np.stack([y[round(t0*sr):round(t1*sr)] for y in (mid,side)])
for lo,hi in ((6500,10100),(2500,6000),(25,120),(900,1800)):
 a=signal.sosfilt(signal.butter(5,[lo,hi],btype='bandpass',fs=sr,output='sos'),segs)
 env=gaussian_filter1d((a.reshape(2,-1,147)**2).mean(-1),1.45,axis=-1)
 for ch in range(2):
   db=10*np.log10(env[ch]+1e-10)
   diff=db-median_filter(db,140)
   peaks=signal.find_peaks(diff,distance=120)[0]
   ind=sorted(sorted(peaks,key=lambda i:-diff[i])[:10])
   print(lo,hi,ch,' | '.join(('%.3ft%.2fb%ddB'%(i/150+t0,(i/150+t0-bt(0))*2.3,diff[i])) for i in ind))
   avg=[]
   for i in range(0,128,4):
    v=db[round((bt(i)-t0)*150):round((bt(i+4)-t0)*150)]
    avg.append(round(-v.mean()))
   print('   ',' '.join(str(k) for k in avg))
