"""Verify the continuation of the same gold pin and star from V v2 to VI."""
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
 # Verify the joined stream against both originals before evaluating continuity.
 span=12
 start=CUT-span
 require(decoded(full,start,2*span)==decoded(FIRST,start,span)+decoded(small,0,span),
         'V v2 to VI handoff does not match the encoded source images')
 bridge=read(full,f'{start/FPS:.9f}',2*span,960,402)
 z=np.abs(np.diff(bridge.astype(np.int16),axis=0)).mean((1,2,3))
 print(f'V v2 / VI seam at {CUT/FPS:.6f} s, {CUT-1} -> {CUT}, MAE {z[span-1]:.3f}')
 print('Frame-to-frame motion around cut',z.round(2))
 print('joined.png rows: V v2 (-12, -6, -1 frames), VI (0, +5, +12 frames)')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{start/FPS:.9f}','-i',str(full),'-an',
  '-vf',"select='eq(n,0)+eq(n,6)+eq(n,11)+eq(n,12)+eq(n,17)+eq(n,24)',scale=485:-2:flags=lanczos,tile=3x2:padding=2:color=0x333333",
  '-frames:v','1',str(here/'joined.png')],check=True)
 # Only the actual seam is held to the continuity test. In-chapter edits can be abrupt.
 ref=np.median(np.r_[z[:span-1],z[span:]])
 limit=max(2.5,4*ref)
 print(f'Adjacent MAE median {ref:.3f}, seam limit {limit:.3f}')
 require(z[span-1]<limit,'Unexpected discontinuity at V v2 to VI. Inspect joined.png')
 # Global music clock. Include the last sound and quiet tail as separate samples.
 beats=[.25,5.,12.,21.,30.,37.,46.,55.,63.,66.,74.,83.,91.,98.,107.,118.,
        128.,137.,149.,160.,171.,181.,185.,190.]
 ids=[round((.424+(896+b)/2.3)*FPS)-CUT for b in beats]
 ids[-1]=END-CUT-1
 proof(small,ids,'final.jpg',4,394)
