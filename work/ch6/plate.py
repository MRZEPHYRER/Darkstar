"""VI. Use the actual terminal shader of Beyond v2 for the pickup."""
from ch3v2.plate import Atlas as Base
from ch5v2.plate import score as fifth
from ch3v2.cutouts import D,Print,sk
from ch3v2.movement import sm,prep
from ch4.cameo import draw
import numpy as np

def score(original,read):
 old=fifth(original,read)
 lead=old[:old.index('void main(){')].replace('vec3 picture(vec2 p){','vec3 fifthPlate(vec2 p){')
 post=old[old.index('void main(){'):]
 palm=read('ch4/verse.glsl').split('vec3 verse(')[0]
 return '\n'.join([lead,palm,'layout(set=0,binding=6) uniform texture2D winds;',
        *(read('ch6/'+name+'.glsl') for name in ['ink','suture','fall','cue']),post])

# Torso, gaze, extending upper arm, forearm, fingertips, opposite arm,
# hip and knee. The shoulder follows the hand at the cut.
keys=[
 [50,8,-12,16,-24,-28,31,39,51,26,32,1,.57],
 [65,12,4,31,-24,-46,24,39,58,23,31,1,.63],
 [69,5,-24,-6,-36,-29,7,32,31,9,20,1,.88],
 [73,-8,-32,-24,-44,-63,-11,17,30,2,19,1,.97],
 [78,16,7,25,-21,-28,23,45,63,22,35,1,.83],
 [81,2,-16,12,-38,-44,14,34,46,11,22,1,.77],
 [85,-8,-28,-17,-48,-53,-7,13,24,0,15,1,.98],
 [89,8,-32,-21,-62,-70,14,24,41,19,23,1,.89],
 [93,17,-28,1,-62,-45,24,37,46,32,34,1,.78],
 [96,4,-36,-29,-77,-83,8,38,62,11,29,1,.62],
 [102,-7,-45,-41,-58,-74,4,28,39,1,19,1,.91],
 [108,9,-12,28,-36,-34,19,34,49,21,41,1,.81],
 [113,-3,-29,-18,-57,-65,6,25,31,12,21,1,.85],
 [118,11,-31,-34,-65,-38,14,36,41,22,35,1,.71],
 [122,9,-25,-14,-62,-69,19,29,39,16,19,1,.83],
 [125.79,-4,-47,-42,-79,-75,2,16,41,5,16,1,.96],
 [128,22,-4,21,-27,-36,32,55,69,26,41,1,.64],
 [133,28,14,34,-21,-39,37,64,77,33,49,1,.5],
 [140,5,-19,-4,-38,-65,10,19,39,13,30,1,.93],
 [146,-8,-32,-29,-47,-31,-19,-4,8,3,16,1,1.],
 [152,7,-10,7,-21,8,14,26,27,16,29,1,.89],
 [158,19,8,19,-13,-39,19,43,49,31,41,1,.76],
 [165,6,-21,-7,-26,-25,-8,9,14,11,19,1,.97],
 [175,-7,-35,-21,-27,1,-18,4,17,5,16,1,1.],
 [194,-2,-17,7,-3,1,-1,16,29,7,25,1,.7]]
pose=prep(keys)
class Atlas(Base):
 def upload(self,Q,b,song):
  v=float(b-448.)
  answer=np.array([1,1,0,0,0,0,0,0],dtype='f')
  if 23.<v<84.:
   data,z=draw(self.surf,192+min(39.,max(0.,(v-24.)*.72)),song,1)
   Q.write_texture({'texture':self.texture,'origin':(0,D,0)},data,{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
   answer[6:]=[z.real,z.imag]
  if 58.<v<181.:
   angles=pose(v)
   c=self.surf.getCanvas()
   c.clear(sk.ColorBLACK)
   c.save()
   c.translate(D/2,304)
   c.scale(.5,.5)
   z=Print(c).dance(18+v*.52,angles,False)*.001
   c.restore()
   data=np.asarray(self.surf.makeImageSnapshot())
   Q.write_texture({'texture':self.texture,'origin':(0,0,0)},data,{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
   answer[4:6]=[z.real,z.imag]
  return answer
