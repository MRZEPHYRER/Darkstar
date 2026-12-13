"""Chapter V second pass. Measure the reciprocal scales in heights of the print."""
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
root=Path(__file__).resolve().parent
curves=np.load(root.parent/'ch5/curves.npy')
clock=(np.arange(len(curves))/60-.424)*2.3-768
# beat, centre, radius, angle of hand on the limb, distance to limb,
# length of the cutout, inclination of her body.
keys=np.array([
 [-1,-.268,-.081,.035, .10,.77,.287,.03],
 [0,-.268,-.081,.035,   .10,.77,.287,.03],
 [4,-.224,-.04,.052,    .21,.72,.285,.04],
 [9,.045,.06,.084,      .13,.62,.283,.10],
 [16,.227,.016,.117,    .16,.49,.281,.10],
 [22,-.02,-.098,.156,   .42,.426,.272,-.12],
 [25,-.162,-.124,.19,   .36,.397,.264,-.16],
 [32,-.292,-.035,.245,  .018,.322,.229,.08],
 [39.9,-.245,.100,.329,-.51,.247,.191,.36],
 [44,-.151,.082,.358,  -.48,.22,.172,.34],
 [48,-.081,.045,.383,  -.245,.198,.151,.17],
 [56,.06,-.076,.449,    .294,.145,.127,-.07],
 [63.98,.016,-.04,.537, .452,.12,.101,-.32],
 [69,-.108,.047,.641,   .18,.098,.085,-.12],
 [76,-.311,.157,.847,  -.36,.065,.063,.24],
 [80.047,-.464,.122,.976,-.402,.006,.053,.25],
 [84,-.657,.01,1.119,   -.19,-.069,.044,.12],
 [88.046,-.909,-.215,1.31,.20,-.135,.037,-.28],
 [92,-1.193,-.247,1.501,.204,-.102,.031,-.19],
 [96,-1.33677,-.10319,1.596,-.016796,-.049,.026,.05],
 [100,-1.35,-.104,1.62,-.025,-.025,.022,.08],
 [104,-1.41,-.10,1.68,-.088,-.041,.012,.2],
 [130,-1.67,-.23,2.31, .03,-.04,.006,.12]])
path=PchipInterpolator(keys[:,0],keys[:,1:])
val=path(np.clip(clock,-1,130))
def smooth(lo,hi):
 t=np.clip((clock-lo)/(hi-lo),0.,1.)
 return t*t*(3.-2.*t)
b=smooth(94.,116.)
d=smooth(117.85,129.2)
r=1.596+1.48*smooth(96.,118.)-.96*d
theta=1.554-.286*b+.38*d
cx=.259-.087*b-.28*d-r*np.sin(theta)
cy=-.13+.19*b-.053*d+r*np.cos(theta)
v=smooth(91,96)
val[:,:3]=val[:,:3]*(1-v[:,None])+np.column_stack((cx,cy,r))*v[:,None]
vel=np.gradient(val,2.3/60,axis=0)
curves[:,44:48]=val[:,:4]
curves[:,48:52]=vel[:,:4]
curves[:,52:55]=val[:,4:]
curves[:,56:59]=vel[:,4:]
# Register the final note tips to the very filament drawn by V's original endpaper().
a=(1.48+.66*smooth(96.,121.)+.13*d)*(1-smooth(121.5,127.99))
e=(.259-.087*b-.28*d)+1j*(-.13+.19*b-.053*d)+np.exp(1j*theta)*a*(-.01132+.06295j)
curves[:,60:62]=np.column_stack((e.real,e.imag))
np.save(root/'curves.npy',curves)
file=root.parent/'ch5timing/notes.csv'
notes=np.loadtxt(file,delimiter=',',skiprows=1)
assert len(notes)==512 and np.all(np.diff(notes[:,0])>0)
assert np.isfinite(notes).all() and np.all((notes[:,1:]>=0)&(notes[:,1:]<=1))
# Choose the nearest film frame. The first audible sample belongs to the cut.
ticks=np.rint(notes[:,0]*60).astype(int)
ticks[0]=20060
score=np.column_stack((ticks-20060,notes[:,1:3],np.arange(len(ticks))))
np.save(root/'strokes.npy',score.astype('f'))
print('strokes / first / last / error ms',len(score),ticks[0],ticks[-1],np.max(abs(ticks/60-notes[:,0]))*1000)
print('star diameter / gesture length / ratio')
for b in (22,32,48,64,80,88,96):
 k=path(b)
 print(b,*np.round((2*k[2],k[5],2*k[2]/k[5]),4))
