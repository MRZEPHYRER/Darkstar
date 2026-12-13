from melody import *
def score2():
 h=np.array([.5,1,1.5,2,2.5,3,3.5,5,7])
 p=np.log(1+m[:,np.rint(h[:,None]*freq[None,:]*N/sr).astype(int)])
 z=p[1:]+(p[1:]-p[:-1]).clip(-2,2)*.6
 a=np.average(z,axis=1,weights=[1,2,.8,.6,.6,2,.4,1.7,1.5])
 a=a-a.reshape(-1,32,17).mean(1).repeat(32,axis=0)*.65 
 return a.reshape(-1,32,17)
s=score2()
if __name__=='__main__':
 for i,z in enumerate(s[:16]):
  print('%3d'%int(i*8),' '.join('%3s'%k for k in names[z.argmax(1)]))
