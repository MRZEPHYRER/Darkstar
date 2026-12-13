import numpy as np
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
a=np.load('p.npz')
P,t=a['P'],a['t']
b=60/138
for j in range(8):
 t0=.424+j*32*b
 I=(t>=t0-.025)&(t<t0+32*b-.025)
 Q=P[I]
 v=gaussian_filter1d((Q[:,4:]**2).sum(axis=1)**.5,1)
 z0=gaussian_filter1d(Q[:,1:4],2,axis=0)
 d=(z0[2:]-z0[:-2]).max(axis=1)
 print('bars',j+1,' t0=%.3f'%t0)
 for y in [v,d]:
    i=find_peaks(y,distance=18,prominence=(.018 if y is v else .022))[0]
    print(' '.join(f'{t[I][k]:05.2f}({y[k]*1000:.0f})' for k in i))
