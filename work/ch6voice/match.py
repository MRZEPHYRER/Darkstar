from checkwave import *
f,g=2200,12000
ref=eq(a,f,g)
mix=eq(m,f,g)
for b1 in beats+32:
 i=ix(b1)
 p=[]
 for b in beats:
    j=ix(b)
    s,d=similarity(np.r_[np.zeros(5000),ref[j-5400:j+11000]],np.r_[np.zeros(5000),mix[i-5400:i+11000]],10400+3200,w=3190,f=3500)
    p.append([s,d,b])
 print('%5.1f %4.2f %+4d, %5.1f'%(b1,*max(p)))

