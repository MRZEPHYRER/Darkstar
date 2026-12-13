from vox import *
def cross(a):
  z=a.copy()
  z[3]=np.roll(z[3],1)
  m=(z[0]+z[1])*.5
  n=(z[2]+z[3])*.5
  corr=signal.fftconvolve(m*n,np.hanning(2000)/1000,mode='same')
  return 10*np.log10(np.maximum(corr,1e-9))
L=np.stack([cross(getwins(lo,hi)) for lo,hi in [(200,400),(400,910),(910,2000),(2000,4500),(4500,9200)]])
for i in np.arange(-.5,14.34,.08):
 ii=round((i+1)*sr)
 r=' '.join('%2d'%int(-k) if k>-48 else '  ' for k in L[:,ii])
 print('%.3f %.3f'%(bt(32)+i,bt(96)+i),r)
