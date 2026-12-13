from sound import *
notes=np.array([65,66,68,69,70,72,73,75,77,78,80,81,82,84,85,87,89])
names=np.array([['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'][n%12]+str(n//12-1) for n in notes])
freq=440*2**((notes-69)/12.)
N=8192
def mk():
 mid=x.mean(axis=1)
 side=np.diff(x,axis=1).ravel()*.5
 k=np.rint((time(np.arange(-.25,192,.25))-554+.003)*sr).astype(int)
 a=mid[k[:,None]+np.arange(round(.101*sr))]
 m=abs(np.fft.rfft(a*np.hanning(a.shape[1]),N))
 ps=np.array([m[:,np.round((freq*h)*N/sr).astype(int)] for h in range(1,9)])
 return m,ps
def score(ps):
 d=np.log(ps+1)
 w=np.array([2,1.3,1.3,.8,.6,.6,.45,.45])
 s=(d[:,1:,:]+np.clip(d[:,1:,:]-d[:,:-1,:],-.5,2)*1.6)
 val=(s*w[:,None,None]).sum(0)/w.sum()
 return val
m,p=mk()
s=score(p)
if __name__=='__main__':
 a=s.copy().reshape(-1,32,17)
 a=a-a.mean(1)[:,None,:]
 for i,z in enumerate(a):
  print('%3d'%int(i*8), ' '.join('%3s'%k for k in names[z.argmax(1)]))
