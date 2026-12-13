from pathlib import Path
import numpy as np
from scipy import signal,ndimage as nd
root=Path(__file__).resolve().parent
# Maintain all the old envelope and lowpass states over the seam.
code=(root.parent/'sound.py').read_text('utf8').split('np.save(')[0]
code=code.replace('arange(0,115','arange(0,200').replace('print(f1,f2','if False: print(f1,f2')
exec(code)
old=np.load(root.parent/'envelopes.npy')
a[:6800]=old[:6800]
def zone(db,lo,hi,attack):
 return nd.gaussian_filter1d(np.clip((db-lo)/(hi-lo),0,1),attack)
# Distinguish sustained reed fundamentals, rasp, ringing and the chopped choir.
horn=channel(199,385)
rasp=channel(1140,4700)
choir=channel(884,1210)
bell=channel(4700,9900)
def hitenv(db,mn,mx):
 return hold(scale(db-nd.minimum_filter1d(db,11,origin=5),mn,mx),.128)
def weighted(f,u,v):
 return nd.gaussian_filter1d(scale(f,u,v),.92)
b0=.424+256/2.3
xbeat=(t-b0)*2.3
A=zone(horn,-36,-14,3.5)
A1=zone(rasp,-43,-17,3.7)
A2=zone(choir,-39,-18,1.24)
A3=zone(bell,-55,-26,1.3)
R=nd.gaussian_filter1d(A,.90)
Z=zone(b,-33,-9,1.8)
W=nd.gaussian_filter1d(A2,9.9)
data=np.column_stack((a,A,A1,A2,A3,Z,nd.gaussian_filter1d(R,10),W,nd.gaussian_filter1d(A1,16)))
np.save(root/'curves.npy',data.astype('f'))
for j in range(6):
 s=data[(xbeat>=j*32)&(xbeat<(j+1)*32),20:]
 print(j,np.round(np.percentile(s,[15,50,90],axis=0),2))
