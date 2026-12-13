from sound import *
from scipy.signal import fftconvolve,butter,sosfilt
def corr(startb,endb,target):
 obs=sosfilt(butter(2,[1200,15500],fs=sr,btype='bandpass',output='sos'),x.mean(1))
 pat=obs[round((time(startb)-554)*sr):round((time(endb)-554)*sr)]
 t0=round((time(target[0])-554)*sr)
 t1=round((time(target[1])-554)*sr)
 obs=obs[t0:t1]
 t=(np.arange(len(obs)-len(pat)+1)+t0)/sr+554
 c=fftconvolve(obs,pat[::-1],'valid') / np.sqrt((fftconvolve(obs**2,np.ones(len(pat)),'valid')+1e-12)*np.sum(pat**2))
 peaks=find_peaks(c,distance=.23*sr)[0];peaks=peaks[np.argsort(-c[peaks])[:7]]
 print('%6.2f'%startb,' '.join('%6.3f:%.2f'%(beat(t[j]),c[j]) for j in peaks))
if __name__=='__main__':
 for b in [196,197,198,198.5,199.5,204,205,206,206.5,207.5,212,213,214,214.5,215.5,220,221,222,222.5,223.5]:
  corr(b-.075,b+.35,(31,64))
 a=np.array([db((extract(time(z),.004)**2).mean()) for z in 30.9+np.arange(110)*.01])
 print(np.round(a.reshape(-1,10),0).astype(int))
