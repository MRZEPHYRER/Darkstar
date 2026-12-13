from sound import *
from scipy.signal import butter,sosfilt
def refl(l,h,offset,skip):
 y=x.mean(1);a=sosfilt(butter(3,[l,h],fs=sr,btype='bandpass',output='sos'),y)
 i=(time(np.arange(0,140)+offset)-554)*sr
 k=np.floor(i).astype(int)
 seg=a[k[:,None]+np.arange(4300)]
 frz=np.fft.rfftfreq(seg.shape[1])
 seg=np.fft.irfft(np.fft.rfft(seg)*np.exp((i-k)[:,None]*frz*2j*np.pi))[:,skip:]
 ref=seg[33:81:2].mean(0)
 v=seg@ref /np.sum(ref**2)
 return v
sn=refl(2000,6500,0,640)
hat=refl(8600,15000,.5,40)
kick=refl(50,350,0,10)
for b in range(24,140,8): print(b,' '.join('%2d/%2d/%2d'%(round(a*10),round(b*10),round(c*10)) for a,b,c in zip(kick[b:b+8],sn[b:b+8],hat[b:b+8])))
