exec(open('notes.py').read().split('for i in range(128):')[0])
for i in range(8):
 print(i)
 t0=.424+(320+i*8)*b
 for j in range(10):
  ti=t0+j*.5*b
  f,p=fft(ti+.054,5200)
  pk=signal.find_peaks(p,distance=15)[0]
  pk=pk[(f[pk]>450)&(f[pk]<1200)]
  pk=pk[np.argsort(p[pk])[::-1]][:2]
  print('%.2f'%ti, ','.join('%d(%d)'%(f[j],20*np.log10(p[j])) for j in pk))
