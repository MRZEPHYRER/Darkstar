import numpy as np, subprocess as sp,sys
from scipy.signal import find_peaks
p=sys.argv[1]
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-vf','scale=224:94:flags=area','-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(-1,94*224)
diff=np.mean(np.abs(x[1:].astype('i2')-x[:-1]),axis=1)
tt=(np.arange(len(diff))+6596)/60.
peaks=find_peaks(diff,distance=10)[0]
for j in range(6):
 T=.424+(256+32*j)/2.3
 m=(tt>T)&(tt<T+32/2.3)
 de=diff[m];li=x[1:][m].mean(axis=1)
 print(j+1, 'motion by second',np.round([k.mean() for k in np.array_split(de,14)],1),'light',np.round([k.mean() for k in np.array_split(li,14)]))
 kk=peaks[m[peaks]]
 print(' '.join('%.3f:%.1f'%(tt[idx],diff[idx]) for idx in np.sort(kk[np.argsort(-diff[kk])[:13]])))
print('at cut',diff[106:116].round(3))
