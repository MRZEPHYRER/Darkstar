import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
a=np.load('ch2.npz')
t,v,db,x=[a[k] for k in ('t','v','db','x')]
b=60/138
for n in range(6):
    print('round',n)
    r=.424+(256+n*32)*b
    for w in range(32):
        time=r+w*b
        m=np.where((t>=time)&(t<time+b))[0]
        mag=20*np.log10(np.sqrt((v[:,m]**2).mean(1))+1e-7)
        peak=v[:,m].max(1)
        print('%02d %.3f'%(w,time),' '.join('%3d'%z for z in mag),' ',' '.join('%3d'%z for z in 20*np.log10(peak)))
