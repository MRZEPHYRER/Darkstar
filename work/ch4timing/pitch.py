from start import *
a=np.load('ch4.npz')
v,db,t=[a[k] for k in ('v','db','t')]
def fft(t0,n=5200,out=32768,a=x):
 idx=int((t0-235)*44100)
 x0=a[idx:idx+n]
 p=np.abs(np.fft.rfft(x0*np.hanning(n),n=out))/n
 f=np.fft.rfftfreq(out,1/44100)
 return f,p
def note(f):
 m=round(69+12*np.log2(f/440))
 return 'C C# D D# E F F# G G# A A# B'.split()[m%12]+str(m//12-1)
def peaks(t0,n=5300,a=x,count=4,lo=130,hi=2000):
 f,p=fft(t0,n,a=a)
 pk=signal.find_peaks(p,distance=14)[0]
 pk=pk[(f[pk]>lo)&(f[pk]<hi)]
 pk=pk[np.argsort(p[pk])[::-1]]
 return ' '.join('%4d%3s(%d)'%(f[k],note(f[k]),20*np.log10(p[k])) for k in pk[:count])
if __name__=='__main__':
 for i in range(0,224,2):
  w=bt(i)
  m=(t>w)&(t<w+b*2)
  print('%03d %7.3f'%(i,w),' '.join('%3d'%z for z in np.mean(db[:,m],1)),peaks(w+.15,13200,x,3,175,1900),' | ', peaks(w+.15,13200,(s[:,0]-s[:,1])*.5,2,175,1900))
