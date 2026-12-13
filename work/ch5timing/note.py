from arp import *
def printpeaks(f,M,lo,hi,num=4):
 pk=signal.find_peaks(M,distance=10)[0]
 pk=pk[(f[pk]>=lo)&(f[pk]<=hi)]
 pk=pk[np.argsort(-M[pk])[:num]]
 return ' '.join('%4d %2d'%(round(f[j]),round(-20*np.log10(M[j]+1e-8))) for j in pk)
def spectra(y=s,pre=.014,sec=.076,n=8192,offset=0):
 t=bt(np.arange(512)*.25)+offset
 x=np.arange(round(sec*fs))+np.round((t[:,None]+pre)*fs).astype(int)
 f=np.fft.rfftfreq(n,1/fs)
 M=np.fft.rfft(y[x]*np.hanning(x.shape[1]),axis=1,n=n)/x.shape[1]
 return t,f,abs(M)
if __name__=='__main__':
 t,f,M=spectra()
 _,_,B=spectra(pre=-.094)
 D=np.maximum(0,M-B)
 for i in range(64):
  print('%5.2f'%(i/4),printpeaks(f,M[i],216,1250,3), ' | ',printpeaks(f,D[i],220,1300,3),' | ',printpeaks(f,D[i],1200,5000,3))
