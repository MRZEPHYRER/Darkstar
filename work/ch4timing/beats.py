from pitch import *
vo=y=signal.sosfilt(signal.butter(3,[1150,7900],fs=sr,output='sos',btype='bandpass'),s[:,0]-s[:,1])
def pulses():
 for i in range(7):
  print(i,bt(i*32))
  for ch in [0,7]:
   a=[]
   for k in range(i*32,(i+1)*32):
    mask=(t>=bt(k))&(t<bt(k)+.15)
    r=gaussian_filter1d(v[ch,mask],2)
    a.append('%02.0f'%(100*r.max()))
   print(ch,' '.join(a))
for ii in range(7):
 c=[]
 for i in range(32):
  k=ii*32+i
  mask=(t>=bt(k))&(t<bt(k)+.15)
  if v[0,mask].max()<.35:c.append((k,round(bt(k),3),round(float(v[0,mask].max()),2)))
 print(c)
pulses()
for i in range(178,195):
 k=i*.5
 mask=(t>=bt(k))&(t<bt(k)+.2174)
 print(k,round(bt(k),3),db[:,mask].mean(axis=1).astype(int),peaks(bt(k)+.01,5750,x,4,180,5000))
