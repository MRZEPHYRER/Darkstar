from note import *
T,F,A=spectra(pre=.004,sec=.071)
_,_,B=spectra(pre=-.08,sec=.071)
_,_,C=spectra(pre=.027,sec=.077)
D=np.maximum((.5*A+.5*C)-B,0)
def strengths(D):
 mids=np.arange(56,85)
 pitch=440*2**((mids-69)/12)
 dp=np.maximum(F[1],.008*F)
 q=np.arange(1,13)
 freq=pitch[:,None]*q
 fw=np.minimum(1.6,np.maximum(.5,(F/1100)**.6))
 terms=ndimage.maximum_filter1d(D*fw,9,axis=1)
 ip=np.round(freq/F[1]).astype(int)
 arr=terms[:,np.clip(ip,0,len(F)-1)]*(ip<len(F))
 sm=np.sum(arr**.8*(1/q**.5),axis=-1)
 return mids,pitch,arr,sm
def report(D):
 mids,pitch,arr,sm=strengths(D)
 sm1=(sm-sm.mean(0))/(sm.std(0)+1.e-9)
 ig=sm.argmax(axis=1)
 print('note counts',[(round(pitch[j]),int((ig==j).sum())) for j in range(len(pitch))])
 print('weighted counts',[(round(pitch[j]),int(sm[:,j].sum())) for j in range(len(pitch))])
 for V in [sm1,D[:,100:500],D[:,500:1500],D[:,1500:]]:
  z=V-V.mean(0)
  z/=np.linalg.norm(z,axis=1)[:,None]
  sim=z@z.T
  print(sorted([(round(float(np.diag(sim,k).mean()),2),k) for k in range(1,421)],reverse=True)[:18])
  print(np.round(np.array([[np.diag(sim[i:i+128,j:j+128]).mean() for i in range(0,512,128)] for j in range(0,512,128)]),2))
 for i in range(0,512,32):print('%3d'%(i/4),' '.join('%3d'%round(pitch[n]) for n in ig[i:i+32]))
if __name__=='__main__':report(D)
