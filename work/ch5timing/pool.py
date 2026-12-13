from tones import *
m,p,arr,sm=strengths(D)
j=(m>=58)&(m<=84)&(np.isin(m%12,[0,1,3,5,8,10]))
mf=m[j]
pf=p[j]
# Size 512x13x12
v=arr[:,j,:]
v/=np.median(np.max(v,axis=(1,2)))
v=np.minimum(v,1.6)
def agg(z):return .6*np.median(z.reshape((4,128)+z.shape[1:]),0)+.4*np.mean(z.reshape((4,128)+z.shape[1:]),0)
hs=(1/np.arange(1,13))**.36
# reduce subharmonic bias, by requiring significant fundamental
E=np.sum(v**1.0*hs,axis=2)
score=E*(.5+v[:,:,0]**.6)
z=agg(score)
if __name__=='__main__':
 print(mf,pf.round().astype(int))
 for k in range(0,128):
  i=z[k].argsort()[-3:][::-1]
  print('%2d.%02d'%(k//4,k%4*25),' '.join('%4d:%4.2f'%(round(pf[u]),z[k,u]) for u in i),' '.join('%4d'%round(pf[u]) for u in score[k::128].argmax(1)),'  ',' '.join('%2d'%round(u*100) for u in agg(v)[k,i[0],:6]))
