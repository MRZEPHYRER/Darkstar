"""Show the deliberate IV/V v2 cut and verify its frame position."""
from verify import HERE as here, FIRST, CUT, END, FPS, FILES, count, decoded, require
import subprocess as sp
import numpy as np
def read(file,ss,frames,w,h):
 data=sp.check_output(['ffmpeg','-v','error','-nostdin','-xerror','-ss',str(ss),'-i',str(file),'-map','0:v','-an',
                       '-frames:v',str(frames),'-vf',f'scale={w}:{h}:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'])
 z=np.frombuffer(data,'u1').reshape(-1,h,w,3)
 require(len(z)==frames,f'Expected {frames} frames at {ss} s, got {len(z)}')
 return z
def proof(path,indices,out,cols,w):
 ids='+'.join('eq(n,%d)'%i for i in indices)
 sp.run(['ffmpeg','-nostdin','-xerror','-v','error','-y','-i',str(path),'-an',
         '-vf',f"select='{ids}',scale={w}:-2:flags=lanczos,tile={cols}x{(len(indices)+cols-1)//cols}:padding=3:color=0x2d2d2d",
         '-frames:v','1',str(here/out)],check=True)
if __name__=='__main__':
 _, small, full=FILES
 require(count(full)==END and count(small)==END-CUT,'Unexpected chapter duration')
 # Compare the actual decoded frames across the cut. A large change is intentional.
 span=12
 start=CUT-span
 require(decoded(full,start,2*span)==decoded(FIRST,start,span)+decoded(small,0,span),
         'IV/V v2 handoff does not match the encoded source images')
 bridge=read(full,f'{start/FPS:.9f}',2*span,960,402)
 z=np.abs(np.diff(bridge.astype(np.int16),axis=0)).mean((1,2,3))
 print(f'Intentional IV/V v2 cut at {CUT/FPS:.6f} s, {CUT-1} -> {CUT}, MAE {z[span-1]:.3f}')
 print('Frame-to-frame motion around cut',z.round(2))
 print('joined.png rows: IV (-12, -6, -1 frames), V v2 (0, +5, +12 frames)')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{start/FPS:.9f}','-i',str(full),'-an',
  '-vf',"select='eq(n,0)+eq(n,6)+eq(n,11)+eq(n,12)+eq(n,17)+eq(n,24)',scale=485:-2:flags=lanczos,tile=3x2:padding=2:color=0x333333",
  '-frames:v','1',str(here/'joined.png')],check=True)
 idx=[b/2.3 for b in (0.35,7.,14.,23.,31.,39.,47.,53.,59.,66.,73.,80.85,86.,90.2,95.8,100.1,103.,111.,119.7,127.93)]
 proof(small,[round(s*FPS) for s in idx],'final.jpg',4,394)
