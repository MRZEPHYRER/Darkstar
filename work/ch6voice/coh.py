from checkwave import *
for f,g in [(2500,15000),(600,2250)]:
 for y in [m,s]:
  ref=eq(y,f,g); c=ref[round(32/rate*sr):]
  for b in np.arange(0,32,1):
   i=ix(b+.35)
   xc=signal.correlate(c[i-5250-1360:i+5250+1360],ref[i-5250:i+5250],mode='valid')
   j=np.argmax(xc)
   cc=xc[j]/np.linalg.norm(c[i-5250:i+5250])/np.linalg.norm(ref[i-5250:i+5250])
   print('%d:%.2f/%i'%(b,cc,j-1360),end='\n' if b%8==7 else '  ')

