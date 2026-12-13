from scan import *
for cues in [vocal,synth]:
 for b,hz in cues:
  tt,h,r=track(b,hz)
  low=np.argmax(h[22:52])+22
  high=h[low]
  prev=np.where(h[:low]<high-10)[0]
  i=prev[-1]+1 if len(prev)>0 else 24
  if not -25<=tt[i]<=45:i=np.argmin(h[15:26])+16
  over=np.where(h[low:]<high-15)[0]
  end=over[0]+low if len(over) else len(h)-1
  print(f'{b:4.1f} {time(b):7.3f} Hz {hz} on {tt[i]:3d} pk {tt[low]:3d} dB {high:5.1f} over {tt[end]:3d} ms +125..325', ' '.join(f'{u:4.0f}' for u in h[49:90:5]))

