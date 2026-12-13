import numpy as np
from scipy.signal import find_peaks, butter,sosfiltfilt
x=np.fromfile('x.raw',np.float32)
r=22050
x=x[:r*116]
def filt(a,b):
    if a==0:return sosfiltfilt(butter(3,b,fs=r,btype='lowpass',output='sos'),x)
    return sosfiltfilt(butter(3,(a,b),fs=r,btype='bandpass',output='sos'),x)
def env(y):return np.sqrt(np.mean(y[:len(y)//110*110].reshape(-1,110)**2,axis=1))
def db(y):return 20*np.log10(y+1e-8)
def e(a,b):return env(filt(a,b))
P=np.stack([e(a,b) for a,b in [(0,70),(70,140),(140,270),(270,500),(500,2000),(2000,5000),(5000,1e4)]],axis=1)
t=(np.arange(len(P))+.5)*110/r
np.savez('p.npz',P=P,t=t)
for s in [.46,56.07,56.92,111.751]:
 for i in np.where((t>s-.055)&(t<s+.085))[0]:print('%.4f'%t[i], ''.join('%4d'%x for x in db(P[i])))
 print()
print('very first time above .001',np.where(abs(x)>.001)[0][0]/r)
