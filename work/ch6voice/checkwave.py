from tail import *
beats=np.ravel([j*8+4+np.array([0,1,2,2.5,3 if j%2 else 3.5]) for j in range(4)])
def ix(b):return round(sr*(t0-389+b/rate))
def similarity(x,y,i,w=400,f=100):
 # estimate lag of y relative to x within +-f samples
 z=signal.correlate(y[i-w-f:i+w+f],x[i-w:i+w],mode='valid')
 idx=z.argmax()
 return z[idx]/(np.linalg.norm(y[i-w+idx-f:i+w+idx-f])*np.linalg.norm(x[i-w:i+w])+1.e-14),idx-f
if __name__=='__main__':
 for f,g in [(700,14500),(2100,13500),(300,2400)]:
  ref=eq(a,f,g);mix=eq(m,f,g)
  for offset in [0,32,64]:
   y=mix[round(offset/rate*sr):]
   for b in beats:
    i=ix(b)+4200
    s,d=similarity(ref,y,i,w=4100,f=1200)
    print('%5.1f %4.2f %+4d'%(offset+b,s,d),end=('\n' if b%8>6.9 else ' | '))
  print()
