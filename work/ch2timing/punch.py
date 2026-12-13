exec(open('notes.py').read().split('for i in range(128):')[0])
for n in range(6):
 print('round',n)
 t0=.424+(256+n*32)*b
 for m,z in [([0],'Kick'),([2,3],'Body'),([5,6],'Air')]:
  env=np.sqrt((v[m]**2).sum(0))
  mask=(t>=t0-.03)&(t<t0+32*b-.03)
  w=gaussian_filter1d(env[mask],1.6)
  prom={'Kick':.06,'Body':.055,'Air':.022}[z]
  pk=signal.find_peaks(w,prominence=prom,distance=58)[0]
  print(z,' '.join('%.3f(%+.2f)'%(t[mask][k],(t[mask][k]-t0)/b) for k in pk))
