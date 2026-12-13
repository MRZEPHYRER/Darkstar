"""IX. Four identical contours are engraved twice, one octave and four beats apart."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator

root=Path(__file__).resolve().parent
cues=json.loads((root.parent/'ch9timing'/'ix-cues.json').read_text('utf-8-sig'))
start,end=38425,39622
out=np.zeros((end,68),dtype=np.float32)
old=np.load(root.parent/'ch8v2'/'curves.npy')
out[:start]=old[:start]
f=np.arange(start,end)
b=(f/60-.424)*2.3-1472
def ease(u,v):
 s=np.clip((b-u)/(v-u),0,1)
 return (3-2*s)*s*s
def path(a):
 x=np.asarray(a,dtype=float)
 return PchipInterpolator(x[:,0],x[:,1:])(b.clip(x[0,0],x[-1,0]))
def tangent(z):return np.gradient(z,2.3/60.,axis=0)
d=out[start:]
d[:]=old[start-1]
def voice(items):
 rows=np.zeros((len(b),4))
 rows[:,0]=24
 for n in items:
  elapsed=(f-n['frame'])*2.3/60.
  a=np.maximum(0.,elapsed)
  width=(n['end_frame']-n['frame'])*2.3/60
  attack=np.minimum(1.,(a+.037)/.095)
  fall=np.maximum(0.,a-width*.43)
  amp=n['strength']*attack*np.exp(-fall*3.65)
  rows[elapsed>=0]=np.column_stack((elapsed,amp,np.full_like(b,n['pitch']),np.full_like(b,n['index'])))[elapsed>=0]
 return rows
mach=voice(cues['machine'])
vocal=voice(cues['vocals'])
tracks=[]
for a,v in zip(cues['machine'],cues['vocals']):
 assert a['slot']==v['slot'] and a['index']==v['index']
 tracks.append([(a['frame']/60-.424)*2.3-1472,(v['frame']/60-.424)*2.3-1472,v['pitch'],a['strength'],
     v['strength'],v['slot'],v['phrase'],v['end_frame']-v['frame']])
np.save(root/'pairs.npy',np.array(tracks,dtype='f'))
# The normal at the tangent starts downwards. By the second answer, the limb
# is nearly horizontal. It contracts to the centre of the large paper cut.
cy,r,roll=path([
 [-.02,0,.315,-np.pi],[.88,0,.289,-np.pi],[3.8,0,.392,-np.pi],
 [5.1,-.014,.435,-np.pi],[7.87,.0,.592,-np.pi],
 [9.,.021,.757,-np.pi],[10.8,.78,1.39,-np.pi],[12.,1.81,2.02,-np.pi],
 [13.86,2.9,2.97,-np.pi],[15.9,3.67,3.635,-np.pi],[17.2,1.11,1.29,-np.pi],
 [18.98,.016,.339,-np.pi],[20.,0,.231,-np.pi],[21.6,0,.185,-np.pi],
 [23.8,0,.218,-np.pi],[25.6,0,.19,-np.pi],[27.9,0,.147,-np.pi],
 [30.,0,.111,-np.pi],[31.44,0,.074,-np.pi],[32.,0,.052,-np.pi],[33.,0,.016,-np.pi]]).T
rim=np.column_stack((0*b,cy+r,r,roll))
girl=path([
 [-.02,0,-.057,.213,.028],[1.8,0,-.044,.165,.0],[4.,0,-.052,.191,0],
 [7.97,0,-.098,.317,0],[10.4,0,-.083,.281,0],[12.,0,-.112,.375,0],
 [14.2,0,-.169,.502,0],[16.,0,-.196,.558,0],[17.49,0,-.108,.328,0],
 [19.7,0,-.042,.143,0],[23.7,0,-.028,.091,0],[26.,0,-.043,.134,0],
 [28.,0,-.048,.154,0],[30.52,0,-.025,.092,0],[31.5,0,-.017,.059,0],[32.06,0,-.007,.025,0],[33.,0,0,.004,0]])
d[:,28:44]=np.column_stack((rim,tangent(rim),girl,tangent(girl)))
d[:,44]=old[start-1,44]+.91*(b+.055)
d[:,48]=old[start-1,48]+b+.055
d[:,25]=.2023+.27*ease(.01,3.8)+.10*vocal[:,1]
d[:,27]=.14194+.33*ease(0.,4.)
# These three controls precede the common ch8 uniforms and are read only in IX.
d[:,0:4]=mach
d[:,4:8]=vocal
d[:,8:12]=path([[-.02,0,.319,3.78,.0],[17.2,.0,.319,3.78,0],[20.,-.025,.305,3.91,0],
 [22.,-.041,.341,4.1,0],[24.1,-.052,.329,4.36,0],[27.9,-.036,.313,4.1,0]])
d[:,12:16]=np.column_stack((ease(31.31,31.665)*(1.-ease(31.85,32.06)),ease(32.5,32.888),ease(33.,38.15),0*b))
assert np.isfinite(d).all() and len(tracks)==22
np.save(root/'curves.npy',out)
print('IX frames',start,end,'beats',b[0],b[-1],'pairs',len(tracks))

