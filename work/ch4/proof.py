"""Check the final prints, including the exact handoff from Human v2."""
from pathlib import Path
import subprocess as sp
import numpy as np
here=Path(__file__).resolve().parent
def read(file,ss,frames,w,h):
 data=sp.check_output(['ffmpeg','-v','error','-nostdin','-xerror','-ss',str(ss),'-i',str(file),'-map','0:v','-an',
                       '-frames:v',str(frames),'-vf',f'scale={w}:{h}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'])
 z=np.frombuffer(data,'u1').reshape(-1,h,w,3)
 assert len(z)==frames
 return z
def proof(path,indices,out,cols,w):
 ids='+'.join('eq(n,%d)'%i for i in indices)
 sp.run(['ffmpeg','-nostdin','-xerror','-v','error','-y','-i',str(path),'-an',
         '-vf',f"select='{ids}',scale={w}:-2:flags=lanczos,tile={cols}x{(len(indices)+cols-1)//cols}:padding=3:color=0x2d2d2d",
         '-frames:v','1',str(here/out)],check=True)
if __name__=='__main__':
 full=here/'Darkstar-I-II-III-IV.mp4'
 small=here/'Darkstar-IV-Orbit.mp4'
 # Song time 236.933333 seconds. Read exactly twelve frames on either side.
 bridge=read(full,14204/60,26,960,402)
 z=np.abs(np.diff(bridge.astype(np.int16),axis=0)).mean((1,2,3))
 print('Seam motion',z.round(2),'exact handoff',z[11])
 assert z[11]<max(2.5,4.*np.median(z))
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss','236.733333','-i',str(full),'-an',
  '-vf',"select='eq(n,5)+eq(n,11)+eq(n,12)+eq(n,14)+eq(n,25)+eq(n,41)',scale=485:-2:flags=lanczos,tile=3x2:padding=2:color=0x333333",
  '-frames:v','1',str(here/'joined.png')],check=True)
 idx=[2.36,6.8,13.31,17.7,22.02,30.5,36.27,45.09,48.7,52.7,57,63.3,68.1,72.1,80.4,86.34,90.24,94.32,96.98,97.383]
 proof(small,[round(s*60) for s in idx],'final.jpg',4,394)
