"""A common moving normal, pin and tangent for the two plates."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
here=Path(__file__).resolve().parent
v=np.load(here.parent/'ch5v2/curves.npy')
w=np.load(here.parent/'ch6/curves.npy')
b=(np.arange(len(v))/60.-.424)*2.3-896.
def smooth(u,y):
 t=np.clip((b-u)/(y-u),0,1)
 return t*t*(3.-2.*t)
d=smooth(-10.15,1.2)
a=np.stack((.172-.28*d,.06-.053*d,3.076-.96*d,1.268+.38*d-np.pi*.5),axis=-1)
new=w[:len(b),28:32].astype('d')
# For a full bar either side of the cut, the old head and new limb share
# a spline. Its tangent is continuous: the planet brakes, hangs, then turns.
blend=smooth(-5.68,-3.35)*(1.-smooth(3.56,5.25))
key=np.array([[-6.,.04,.032,2.79,-.188],[-4.6,-.001,.022,2.616,-.119],[-3.25,-.049,.013,2.453,-.055],
 [-1.65,-.090,.006,2.30,.007],[-.3,-.099,.002,2.194,.035],
 [1.0,-.058,-.006,2.073,.003],[2.9,.061,-.026,1.934,-.107],
 [4.35,.137,-.031,1.815,-.196],[5.8,.179,-.011,1.65,-.229]])
z=CubicSpline(key[:,0],key[:,1:],bc_type='natural')(np.clip(b,-6.,5.8))
v0=np.where((b<0)[:,None],a,new)
g=v0+(z-v0)*blend[:,None]
x,y,r,angle=g.T
circle=np.stack((x-r*np.cos(angle),y-r*np.sin(angle),r,angle),axis=-1)
# The last speck of gold is already on the lash before it reaches the rim.
s=(2.14+.13*d)*(1.-smooth(-6.50,-.01))
peg=x+1j*y+np.exp(1j*(angle+np.pi/2))*s*complex(-.01132,.06295)
span=(b>=-5.72)&(b<5.1)
idx=np.nonzero(span)[0]
for dst in (v,w):
 dst[idx,44:48]=circle[idx]
 dst[idx,48:52]=np.gradient(circle,2.3/60,axis=0)[idx]
 dst[idx,60]=peg.real[idx]
 dst[idx,61]=peg.imag[idx]
ids=np.nonzero((b>=-.13)&(b<5.35))[0]
w[ids,28:32]=g[ids]
w[ids,32:36]=np.gradient(g,2.3/60,axis=0)[ids]
for q in [23395,23398,23399,23400,23403,23422]:
 print(q,'pin',peg[q],'frame step in 4K',abs(peg[q]-peg[q-1])*1608)
np.save(here/'V.npy',v)
np.save(here/'VI.npy',w)

