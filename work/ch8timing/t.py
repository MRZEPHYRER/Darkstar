from sound import *
dat=np.load('transients.npz')
t=dat['t'];q=dat['q']
if __name__=='__main__':
 for j in range(0,192,8):
  k=(t>time(j))&(t<time(j+8))
  r=q[k,:,:2]
  w=(r/r.mean(0)-1)
  def sig(power):
   c=np.exp(-2j*np.pi*beat(t[k])*power)
   a=(w*c[:,None,None]).mean(0)
   return np.abs(a)*100,np.angle(a)/(-2*np.pi*power*2.3)*1000
  a,g=sig(4)
  other=np.asarray([sig(i)[0].mean() for i in [1,2,3,4,5,6,8]])
  print('%3d'%j,np.round(other,1),'|',np.round(a.reshape(-1),0).astype(int),'|', np.round(g.reshape(-1)).astype(int))
