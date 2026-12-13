from pitch import *
def arr(i):return x[round((bt(i)-235)*sr):][:4770]
def rms(a):return np.sqrt((a*a).mean())
def hif(a,lo=1200,hi=4000):return signal.sosfilt(signal.butter(4,[lo,hi],btype='bandpass',output='sos',fs=sr),a)
def match(a,b):
  r=signal.correlate(a,b,mode='full')
  i=np.argmax(r)
  return '%2d@%3d'%(r[i]*100/(rms(a)*rms(b)*len(a)),i-len(a)+1)
def db(a):return round(20*np.log10(rms(a)))
def m(i):
  a=arr(64+i)
  b=arr(160+i)
  aa=hif(a)
  bb=hif(b)
  return ' '.join(['%5.2f'%i,'%.3f'%bt(64+i),'%.3f'%bt(160+i),str(db(aa)),str(db(bb)),match(aa,bb),peaks(bt(64+i)+.006,4250,x,2,430,3000),peaks(bt(160+i)+.006,4250,x,2,430,3000)])
for i in np.arange(0,32,.25):print(m(i))
