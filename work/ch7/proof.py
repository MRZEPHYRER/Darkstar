"""Check that the sole inversion in the bridge occurs at the supersaw, not 8 beats early."""
from pathlib import Path
import subprocess as sp, numpy as np,sys
p=Path(__file__).resolve().parent
src=p.parent/'ch7release'
if not (src/'Darkstar-VI-to-VII.mp4').exists():src=p.parents[1]/'outputs'
bridge=src/'Darkstar-VI-to-VII.mp4'
VII=src/'Darkstar-VII-Theophany.mp4'
LEAD=27719
arrival=28408-LEAD
early=28200-LEAD
def sheet(f,ids,target,w,cols):
 s='+'.join('eq(n,%i)'%n for n in ids)
 sp.run(['ffmpeg','-nostdin','-xerror','-hide_banner','-loglevel','error','-y','-i',f,
         '-an','-vf',f"select='{s}',scale={w}:-2:flags=lanczos,tile={cols}x{(len(ids)+cols-1)//cols}:padding=3:color=0x181818",
         '-frames:v','1','-q:v','2',p/target],check=True)
def measure(f):
 k=arrival+63
 raw=sp.check_output(['ffmpeg','-nostdin','-xerror','-v','error','-i',f,'-map','0:v','-an','-frames:v',str(k),
    '-vf','scale=480:202:flags=area,format=gray','-f','rawvideo','-'])
 img=np.frombuffer(raw,'u1').reshape(k,202,480)
 y=img.mean(axis=(1,2))
 v=np.r_[0.,np.abs(np.diff(img.astype('i2'),axis=0)).mean(axis=(1,2))]
 print('Max image change at local frame',v.argmax(),'song time',(v.argmax()+LEAD)/60)
 for i in (120,early,arrival):
  print('%7.4fs | brightness %.2f to %.2f | motion %.2f'%( (LEAD+i)/60,y[i-1],y[i],v[i]))
 print('Largest adjacent difference during 8 beat decay %.2f' % v[early:arrival].max())
 if not(v.argmax()==arrival and v[early:arrival].max()<6. and y[arrival-1]-y[arrival]>80):
  raise RuntimeError('Inspect last eight beats and Supersaw entrance')
measure(bridge)
sheet(bridge,[early-20,early-1,early,early+1,early+40,early+110,arrival-5,arrival-1,arrival,arrival+2,arrival+10,arrival+47],'join.jpg',385,4)
b=[.3,5,17.9,31.2,41.8,50.86,56.5,62.7,68.2,81.4,92,99.85,104,118,124.7,128.5,130.69,133.43,135.17,139.28,144.61,146.48,152.54,158.62,161.55,163.11,165.55,170.72,181.24,183.1,186.78,191.98]
sheet(VII,[min(5008,round((.424+(1088+x)/2.3)*60)-28408) for x in b],'final.jpg',375,4)

