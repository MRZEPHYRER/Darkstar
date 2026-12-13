from scan import *
for ts in [642.06,643.40,645.52,647.25,649.04,650.38,652.49,654.03,654.67]:
 print(ts)
 for lo in np.arange(ts,ts+.32,.08):
  a0=np.array([round((lo-start+.01*k)*fs) for k in range(9)])
  print(f'{lo:.3f}', ' '.join(f'{db(np.sqrt((x[i:j]**2).mean())):3.0f}' for i,j in zip(a0,a0[1:])))
print('Trailing silent start', t[np.where(abs(a).max(axis=1)>0)[0][-1]])

