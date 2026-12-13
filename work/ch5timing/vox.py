from v import *
def getwins(lo,hi,y=mid,offsets=(-96,-32,32,96)):
  z=np.stack([y[round(bt(i)*sr)-sr:][:16*sr] for i in offsets])
  return signal.sosfiltfilt(signal.butter(4,[lo,hi],btype='bandpass',fs=sr,output='sos'),z)
def rms(z):return np.sqrt((z**2).mean(axis=-1))
def correl(z):
 r=signal.correlate(z[0],z[1],mode='same')
 j=np.argmax(r)
 return round(r[j]*100/(z.shape[-1]*np.prod(rms(z)))),j-(z.shape[-1]//2)
def estimate(z):
  for i in range(len(z)):
    print(i,[correl(z[[i,j]]) for j in range(len(z))])
if __name__=='__main__':
 for lo,hi in ((3100,8000),(1000,3100),(190,400)):estimate(getwins(lo,hi))
 for i in np.arange(389.85,390.17,.01):
   f,M=spectral(i,sec=.01)
   print('%.3f'%i,bands(f,M))
