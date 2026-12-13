import numpy as np, subprocess as sp,sys
from scipy.signal import find_peaks
p=sys.argv[1]
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-vf','scale=224:94:flags=area','-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(-1,94*224)
diff = np.mean(np.abs(x[1:].astype('i2')-x[:-1]),axis=1)
jumps=np.argsort(diff)
print('largest changes',[(round((i+1)/60,3),round(float(diff[i]),1)) for i in jumps[-28:]])
print('near-still counts',len(np.where(diff<.01)[0]))
for j in range(8):
 i=round((.424+32*j/2.3)*60)
 de=diff[i+1:i+833];li=x[i+1:i+833].mean(axis=1)
 print(j+1,'mean change per frame by second',np.round([k.mean() for k in np.array_split(de,14)],1),'brightness',np.round([k.mean() for k in np.array_split(li,14)]))
 kk=find_peaks(de,prominence=np.median(de)*.4,distance=10)[0]
 print(sorted((round((k+i+2)/60,2),round(float(de[k]),1)) for k in kk[np.argsort(de[kk])[-14:]]))
