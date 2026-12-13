from pitch import *
seq=[58,70,77,80,73,75,72,68,58,72,73,80,82,77,75,73,75,70,77,80,73,75,77,80,73,72,73,80,82,77,80,75]
for i in range(96):
 k=bt(i*.5)
 f,p=fft(k+.03,4800)
 fp,prev=fft(k-.14,4600)
 z=[]
 for m in [58,65,68,70,72,73,75,77,80,82,84,85,87,89]:
  fr=440*2**((m-69)/12)
  w=[]
  for j in range(1,6):
   mask=abs(f-j*fr)<(13+4*j)
   c=20*np.log10(p[mask].max())
   d=20*np.log10(prev[mask].max())
   w.append(max(0,c-d-4)*max(0,72+c))
  jscore=sum(w)/(1.+.2*(fr>700))
  z.append((jscore,note(fr)))
 z=sorted(z,reverse=True)
 print('%02d'%i, '%.2f'%k,note(440*2**((seq[i%32]-69)/12)), ' '.join('%s:%d'%(b,a) for a,b in z[:4]))
