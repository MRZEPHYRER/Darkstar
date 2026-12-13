from pitch import *
seq=[58,70,77,80,73,75,72,68,58,72,73,80,82,77,75,73,75,70,77,80,73,75,77,80,73,72,73,80,82,77,80,75]
y=signal.sosfilt(signal.butter(4,[333,6000],output='sos',btype='bandpass',fs=44100),s,axis=0)
def segment(i):
 a=round((bt(i*.5)-194)*44100)
 return y[a+1080:a+6380]
from scipy.signal import correlate
for i in range(32,91):
 x0=segment(i)
 scores={}
 for j,m in enumerate(seq):
  x1=segment(j)
  num=sum(correlate(v,w,mode='same') for v,w in zip(x0.T,x1.T))
  lv=num[1600:3700].argmax()+1600
  coef=num[lv]/np.sqrt((x1*x1).sum()*(x0*x0).sum())
  if m not in scores or scores[m][0]<coef:scores[m]=(coef,lv-2650,j)
 print('%02d'%i,'%.3f'%bt(i*.5),seq[i%32],' '.join('%s:%d[%.3f,%d]'%(m,j,c,lag) for m,(c,lag,j) in sorted(scores.items(),key=lambda q:-q[1][0])[:3]))
