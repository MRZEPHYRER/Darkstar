from sound import *
def row(t,d=.035):
 f,p=spec(t,d,4096)
 a=extract(t,d)
 width=db(np.mean(np.diff(a,axis=1)**2))-db(np.mean(a*a))
 j=find_peaks(db(p),distance=6)[0]
 j=j[np.argsort(p[j])[-4:][::-1]]
 return db(np.mean(a*a)),db(p[f>8000].sum()),width,','.join('%d'%round(f[i]) for i in j[:3])
if __name__=='__main__':
 for b in list(np.arange(128,144,.125))+list(np.arange(160,190,.125)):
  if (b%4>=2 and b<184):continue
  print('%7.3f %7.3f'%(b,time(b)),' %3d %3d %3d %s'%row(time(b)+.004))
