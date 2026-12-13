from sound import *
def state(q):
 f,p=spec(time(q)+.002,.10269,8192)
 rms=db(np.mean(extract(time(q)+.002,.10269)**2))
 lows=db(p[(f<200)&(f>20)].sum())
 top=db(p[f>7200].sum())
 mids=db(p[(f>200)&(f<7200)].sum())
 flat=int((db(p[f>1000]).mean()-db(p[f>1000].mean())).round())
 width=db((np.diff(extract(time(q)+.002,.10269),axis=1)**2).mean())-rms
 j=find_peaks(db(p),distance=6)[0]
 j=j[np.argsort(p[j])[-4:][::-1]]
 freq=','.join('%d'%round(f[i]) for i in j[:2])
 return '%3d%3d%3d %3d %-10s'%(round(rms),round(lows),round(top),round(width),freq)
for b in range(128,192):
 print('%d %.3f'%(b,time(b)),'   '.join(state(b+a) for a in [0,.25,.5,.75]))
