from vocals import *
for st,en in [(208.94,209.60),(214.8,216.7),(219.25,219.9),(222.85,223.49),(228.91,230.48)]:
 for ti in np.arange(st,en,.082):
  m=(t>ti)&(t<ti+.082)
  print('%.3f'%ti,' '.join('%3d'%z for z in np.mean(db[:,m],1)[[0,4,5,6]]),peaks(ti,3600,x,3,900,2000))
for j in [0,1,2]:
 tr=bt(j*32)
 index=(t>=tr-.05)&(t<tr+32*b-.05)
 y=gaussian_filter1d(v[0,index],4.5)
 pk=signal.find_peaks(y,prominence=.02,distance=50)[0]
 print(j,', '.join('%.3f[%+.1f](%.2f)'%(t[index][k],(t[index][k]-tr)/b,y[k]) for k in pk))
