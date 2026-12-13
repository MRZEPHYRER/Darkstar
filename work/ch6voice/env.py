from checkwave import *
from scipy.ndimage import gaussian_filter1d as gf
def profile(x,ms=15,s=441):
 e=np.sqrt(np.maximum(gf((x[:(len(x)//s)*s]**2).reshape(-1,s).mean(1),ms*44.1/s),0))
 return 20*np.log10(e+1e-9)
b_now=[0,32,64]
freqs=[(300,780),(900,2300),(2400,5200),(5000,10000)]
def stats(y,start,lo=4):
  pr=np.stack([profile(eq(y,*pair),9) for pair in freqs])
  for b in start:
    t=t0+b/rate
    i=round((t-389)*100)
    f=pr[:,i-10:i+36]
    print('%4.1f %09.5f'%(b,t),' '.join('%3d'%np.mean(f[k,10:26]) for k in range(len(pr))),end=' | ')
    for k in range(4):
      print(''.join(' ._-+^#%@$'[int(np.clip(np.round((u+62)/5),0,9))] for u in f[k,::2]),end='|')
    print()
if __name__=='__main__':
 for a0 in [a,m]:stats(a0,beats)
 stats(m,beats+32)

