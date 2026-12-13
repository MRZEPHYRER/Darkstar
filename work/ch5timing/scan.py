from arp import *
tt,z=novelty(bt(0)-.05,bt(128)+.05)
times=bt(np.arange(512)/4)
def near(t,frame=16):
 j=np.rint((t-tt[0])*fs/32).astype(int)
 w=j[:,None]+np.arange(-frame,frame+1)
 k=w[np.arange(len(j)),np.argmax(z[w],axis=1)]
 return tt[k]-t,z[k]
offset,pwr=near(times)
_,midp=near(times+1/18.4,6)
p50=np.median(pwr)
print('pwr',np.percentile(pwr,[0,2,10,50,90,100]))
print('32pwr',np.percentile(midp,[0,2,10,50,90,100]))
print('dt',np.percentile(offset*1000,[0,2,10,50,90,100]))
for i in range(512):
 if abs(offset[i]-.002)>.008 or pwr[i]<p50*.45 or midp[i]>(pwr[i]+np.roll(pwr,-1)[i])*.4:
  print('%.2f %.4f dt%.1f pwr %.3f (%.3f) mid%.3f'%(i/4,times[i],offset[i]*1000,pwr[i],np.roll(pwr,-1)[i],midp[i]))
