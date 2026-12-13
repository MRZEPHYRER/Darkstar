from tones import *
m=np.array([58,60,61,63,65,68,70,72,73,75,77,80,82,84])
p=440*2**((m-69)/12)
def onset(A,B):
 f=F
 env=ndimage.gaussian_filter1d((A+B)*.5,65,axis=-1)
 pk=ndimage.maximum_filter1d(.5*(A+B),9,axis=-1)
 # only spectral peaks
 a=np.clip((A-B*.9)/(env+.0015),0,5)
 d=np.minimum(a,np.maximum(A/(env+.003),0))
 h=np.arange(1,20)[None,:]
 f0=p[:,None]*h
 ok=f0<8800
 ix=np.clip((f0/F[1]).round().astype(int),0,len(F)-1)
 v=ndimage.maximum_filter1d(d,11,axis=1)[:,ix]*ok
 # direct first harmonic + rest
 E=(v@(np.arange(1,20)**-.44))*(1+.9*v[:,:,0])
 return E
E=onset(.5*(A+C),B)
if __name__=='__main__':
 e=E/E.mean(1)[:,None]
 ef=e.reshape(4,128,-1)
 ec=.5*ef.mean(0)+.5*np.median(ef,axis=0)
 print(p[ec.argmax(1)].round().astype(int).reshape(-1,16))
 print(p[e.argmax(1)].round().astype(int).reshape(-1,16))
