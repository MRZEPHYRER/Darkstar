from tones import *
m,p,arr,sm=strengths(D)
def est(z=D):
  m,p,arr,sm=strengths(z)
  sel=(m>=58)&(m<=82)&np.isin(m%12,[0,1,3,5,8,10])
  pf=p[sel]; mf=m[sel]
  v=arr[:,sel,:]
  v/=np.median(np.max(v,axis=(1,2)))
  v=np.minimum(v,1.6)
  # Dampen subharmonics. A direct fundamental counts alongside separately rising partials.
  E=(v@np.arange(1,13)**-.4)*(.65+v[:,:,0]**.72)
  e=E/E.mean(axis=1)[:,None]
  e=.6*np.median(e.reshape(4,128,-1),0)+.4*e.reshape(4,128,-1).mean(0)
  return pf,mf,E,e
for d in [D,np.maximum(.7*A+.3*C-.8*B,0),np.maximum(A-.8*B,0)]:
 pf,mf,E,e=est(d)
 print(np.round(pf[e.argmax(1)]).astype(int).reshape(-1,16))
