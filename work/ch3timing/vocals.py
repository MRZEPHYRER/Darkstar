from pitch import *
a=np.load('ch3.npz')
v,db,t=[a[k] for k in ('v','db','t')]
def attack():
 f,t0,p=signal.stft(x,44100,nperseg=1024,noverlap=980)
 t0+=194
 mag=np.abs(p)
 flux=(np.maximum(mag[:,6:]**.62-mag[:,:-6]**.62,0.)*np.clip((f[:,None]/440)**.5,0.3,2.3)).sum(0)
 t0=t0[3:-3]
 for ii in range(2):
  print('ONSET',ii)
  for i in range(0,64,8):
   z=[]
   for k in range(i,i+8):
    t1=bt(ii*32+k*.5)
    q=np.where(abs(t0-t1)<.058)[0]
    m=q[np.argmax(flux[q])]
    z.append('%+.0f (%d)'%((t0[m]-t1)*1000,flux[m]))
   print(i//2,', '.join(z))
def main():
 for i in range(0,192,2):
  w=bt(i*.5)
  m=(t>w)&(t<w+b)
  print('%02d %7.3f'%(i*.5,w),' '.join('%3d'%z for z in np.mean(db[:,m],1)),peaks(w+.095,10900,x,4,218,1930),' | ',peaks(w+.095,10900,s[:,0]-s[:,1],2,200,1930))
if __name__=='__main__':attack(); main()
