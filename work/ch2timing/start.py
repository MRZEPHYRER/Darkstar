import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d
sr=44100
x=np.fromfile('m.raw','<f4')
def band(flo,fhi):
    y=signal.sosfilt(signal.butter(3,[flo,fhi],fs=sr,output='sos',btype='bandpass'),x)
    return np.sqrt((y.reshape(-1,147)**2).mean(axis=1))
v=np.array([band(lo,hi) for lo,hi in zip((24,85,180,360,850,1900,4200,8150),(75,165,360,820,1800,4200,8150,15700))])
t=np.arange(v.shape[1])/300+109
db=20*np.log10(v+1e-8)
np.savez('ch2.npz',x=x,v=v,db=db,t=t)
for k in np.where((t>195.10)&(t<195.64))[0]:
    print('%.4f'%t[k], ' '.join('%3d'%a for a in db[:,k]))
print('beats',np.arange(.424+256*60/138,200,32*60/138))
