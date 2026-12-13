"""Decode the final review copy to check the visual onset and two large score transitions."""
from pathlib import Path
import subprocess as sp,numpy as np
HERE=Path(__file__).resolve().parent
stage=HERE
if not (stage/'Darkstar-VII-to-VIII-v2.mp4').exists():stage=HERE.parents[1]/'outputs'
BRIDGE=stage/'Darkstar-VII-to-VIII-v2.mp4'
VIII=stage/'Darkstar-VIII-Plenitude-v2.mp4'
def stamp(beat):return round((.424+(1280+beat)/2.3)*60)-33417
def sheet(path,frames,size,cols,name):
 expr='+'.join('eq(n,%d)'%n for n in frames)
 run=['ffmpeg','-xerror','-nostdin','-v','error','-y','-i',path,'-an',
  '-vf',f"select='{expr}',scale={size}:-2:flags=lanczos,tile={cols}x{(len(frames)+cols-1)//cols}:padding=2:color=0x232323",
  '-frames:v','1','-q:v','2',HERE/name]
 sp.run(run,check=True)
def event(path,idx,span=13):
 raw=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-ss','%.8f'%((idx-span)/60),
      '-i',path,'-an','-vf','scale=600:252:flags=area,format=gray','-frames:v',str(span*2+1),'-f','rawvideo','-'])
 h=np.frombuffer(raw,'u1').reshape(span*2+1,252,600)
 d=np.abs(np.diff(h.astype('i2'),axis=0)).mean((1,2))
 y=h.mean((1,2))
 at=idx+int(d.argmax())-span+1
 print('%d: largest change at %d, delta %.2f, Y %.2f to %.2f'%(idx,at,d.max(),y[span-1],y[span]))
 if abs(at-idx)>1:raise ValueError('Recheck passage')
event(BRIDGE,574)
event(VIII,stamp(32))
sheet(BRIDGE,[574+v for v in (-54,-19,-5,-1,0,3,11,21,38,61,102,190)],392,4,'handoff.jpg')
sheet(VIII,[stamp(k) for k in [0,.89,2.2,6,11.1,17,24.61,30.42,31.47,32.23,36,41,46,53,58,64.7,71.4,81.7,87.5,93,99,106.5,114.75,121.7,128.4,135,144.7,151,161,172,184.96,191.94]],367,4,'final.jpg')
sheet(BRIDGE,[574+stamp(k) for k in [124,127.5,128,128.55,129,129.5,130,132,134,138,144,149.51,155,160,168,176]],404,4,'release.jpg')

