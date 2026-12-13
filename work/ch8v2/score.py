"""VIII v2. Keep the moving star's point of contact, not the old shoulder travel."""
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
import numpy as np

HERE=Path(__file__).resolve().parent
data=np.load(HERE.parent/'ch8'/'curves.npy')
b=(np.arange(len(data))/60-.424)*2.3-1280
def ramp(a,c):
 u=np.clip((b-a)/(c-a),0.,1.)
 return u*u*(3.-2.*u)
def path(rows):
 a=np.array(rows)
 return PchipInterpolator(a[:,0],a[:,1:],axis=0)(b.clip(a[0,0],a[-1,0]))

rim=data[:,28:32].astype(float)
body=data[:,36:40].astype(float)
prior=body.copy()
lock=ramp(.08,4.5)*(1.-ramp(189.0,191.25))
body[:,0]*=1.-lock
body[:,3]*=1.-lock
# One long ascent with room for the last raised palms. No bobbing from the drums.
# As the tail gets quieter, withdraw straight along the axis. Leave the closing
# posture in the engraving unchanged for the next chapter.
flow=path([
 [0,-.026,.123],[5,-.044,.084],[16,.021,.049],[25,-.076,.128],
 [32,-.014,.092],[39,-.067,.128],[46,-.038,.153],[54,-.019,.064],
 [64,-.057,.136],[71,-.021,.104],[81,-.090,.23],[88,-.128,.34],
 [96,-.181,.457],[106,-.164,.406],[112,-.168,.416],
 [120,-.141,.352],[125,-.165,.414],[128.3,-.171,.448],
 [135,-.092,.235],[143,-.039,.134],[153,-.015,.09],
 [160,-.035,.139],[169,-.058,.145],[176,-.117,.232],
 [182,-.129,.295],[188,-.133,.377],[192,-.057,.213]])
f=(lock*(1.-ramp(181.,188.)))[:,None]
body[:,1:3]+=f*(flow-body[:,1:3])
rim[:,:2]+=body[:,:2]-prior[:,:2]
# Smooth the point of tangency as her skirt becomes the star. The ball still
# turns, changing hemisphere without pulling on her shoulders.
m=data[:,45]
rim[:,0]*=1.-.91*m
rim[:,1]+=m*(body[:,2]-prior[:,2])*(.24+.046*np.sin(.19*b))
for d in (0,1):
 smooth=gaussian_filter1d(rim[:,d],27)
 rim[:,d]+=(smooth-rim[:,d])*ramp(3,10)*(1.-ramp(177,186))
# Preserve derivatives within the original opening and closing poses too.
for j,p in [(28,rim),(36,body)]:
 mask=(b>.064)&(b<191.35)
 data[mask,j:j+4]=p[mask]
 data[mask,j+4:j+8]=np.gradient(p,2.3/60.,axis=0)[mask]
orig=np.load(HERE.parent/'ch8'/'curves.npy')
assert np.array_equal(orig[[33417,38424]],data[[33417,38424]])
assert not data[(b>=5)&(b<=183)][:,[36,39,40,43]].any()
np.save(HERE/'curves.npy',data)
print('Locked shoulder and rotation, beats 5-183. Same opening and closing coordinates.')

