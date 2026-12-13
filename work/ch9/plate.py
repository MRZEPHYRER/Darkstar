"""One moving figure. Two cuts from the same pose, one almost the width of the paper."""
import numpy as np
from ch8.plate import score as previous, pose as endpose, Player
from ch8v2.plate import Atlas as Previous
from ch3v2.cutouts import D,sk,unit
from ch3v2.movement import prep,sm

def score(original,read):
 src=previous(original,read).replace('vec3 picture(vec2 p){','vec3 last8(vec2 p){')
 a=src.index('void main(){')
 post=src[a:].replace('uvec3 z=uvec3','c*=1.-bed.z;\n uvec3 z=uvec3')
 return '\n'.join([src[:a],'layout(set=0,binding=6) uniform texture2D canon;',read('ch9/ink.glsl'),read('ch9/echo.glsl'),post])

gesture=prep([
 [0,*endpose(192.)],
 [1.73,3,9,53,66,74,49,52,71,9,20,1,.39],
 [3.95,0,-14,22,42,19,41,37,28,7,8,1,.53],
 [5.12,0,-25,2,-24,-36,31,19,13,8,17,1,.69],
 [6.53,0,-22,-9,-17,-21,13,6,8,10,13,1,.83],
 [7.95,0,-36,-28,-51,-67,-4,-16,-11,5,12,1,.82],
 [10.86,0,-9,19,37,44,26,43,58,14,24,1,.46],
 [12.05,0,-19,19,3,-15,12,19,23,8,21,1,.62],
 [13.96,0,-39,-19,-46,-51,-3,-25,-34,2,12,1,.97],
 [15.12,0,-25,-12,-19,-25,-6,-11,-18,8,10,1,.88],
 [16.10,0,-6,4,13,16,16,7,10,17,18,1,.94],
 [18.07,0,9,48,51,42,42,61,73,14,17,1,.63],
 [19.98,0,-3,38,6,-16,26,31,41,8,18,1,.76],
 [21.,0,-16,21,-17,-31,22,16,15,4,16,1,.83],
 [22.36,0,-22,1,-38,-42,13,6,12,13,25,1,.94],
 [23.96,0,-31,-19,-48,-57,1,-9,-7,6,17,1,.83],
 [25.94,0,-11,17,3,-21,11,21,23,5,9,1,.63],
 [27.98,0,8,44,51,64,46,69,86,11,19,1,.36],
 [29.22,0,-13,33,-6,-31,41,26,32,14,22,1,.63],
 [30.56,0,-32,-12,-33,-51,14,3,-14,7,7,1,.76],
 [31.56,0,-4,27,11,18,33,36,42,9,13,1,.63],
 [32.45,0,4,48,61,69,59,71,69,12,19,1,.37],
 [33.13,0,17,69,81,94,67,74,80,8,23,1,.1]])
class Atlas(Previous):
 def upload(self,Q,b,song):
  v=float(b-1024.)
  if v<0:return super().upload(Q,b,song)
  k=gesture(min(v,33.13))
  k[1]+=3.71*(song[0]-.54)
  k[11]+=.079*(song[2]-.5)
  # The shoulder, wrist, tip of each finger and angle of the head refer to
  # the same skeleton on both layers. No scaling up a frame or a bitmap.
  tick=31+192*.661+192*.50+2.5+.50*v-.08*max(0.,v-17.)
  c=self.surf.getCanvas()
  for layer in range(2 if 13.6<v<28.5 else 1):
   c.clear(sk.ColorBLACK)
   c.save()
   c.translate(D/2,489 if layer else 304)
   zoom=1.18 if layer else .5
   c.scale(zoom,zoom)
   figure=Player(c)
   finger=figure.dance(tick,k,False)*.001
   if not layer:
    right=finger
    left=figure.left*unit(k[0])*.001
   c.restore()
   Q.write_texture({'texture':self.texture,'origin':(0,layer*D,0)},np.asarray(self.surf.makeImageSnapshot()),{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
  return np.array([1.,k[11],k[0]*np.pi/180,k[1]*np.pi/180,right.real,right.imag,left.real,left.imag],dtype='f')

