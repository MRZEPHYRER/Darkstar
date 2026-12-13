"""VII. One articulated figure. Store the edge of her profile alongside the body."""
from ch3v2.plate import Atlas as Base,score as human
from ch3v2.cutouts import D,Print,sk
from ch3v2.movement import prep
from ch5.plate import lut
import numpy as np

def score(original,read):
 source=human(original,read)
 lead=source[:source.index('// 1. A string')]+'\nlayout(set=0,binding=5) uniform texture2D choir;\n'
 post=source[source.index('void main(){'):].replace('*.00352;', '*.00472;')
 post=post.replace('int count=3;','int count=2;').replace('(float(s)-1.)','(float(s)-.5)')
 edge=read('ch5/rim.glsl')
 return '\n'.join([lead,read('ch4/stock.glsl'),edge[edge.index('float paperCut('):edge.index('void movement(')],edge[edge.index('float teeth('):edge.index('vec3 engraving(')],
    *(read('ch7/'+name+'.glsl') for name in ['organ','saw','idol','negative','cut']),post])
# Follow-through of hair, hem and wrist is evaluated on the original paper skeleton.
pose=prep([
[-1,15,34,71,65,59,47,53,66,26,23,1,.41],
[4,6,13,36,49,52,38,52,51,12,26,1,.58],
[9,-4,-13,27,-3,-9,10,22,35,7,14,1,.82],
[14,2,-32,8,-26,-33,-7,6,15,2,8,1,.94],
[18,-8,-46,-31,-53,-67,7,14,28,7,16,1,.74],
[23,8,-20,-41,-76,-63,34,46,58,29,33,1,.99],
[28,16,6,-8,-36,-71,58,43,38,31,34,1,.91],
[32,23,-6,27,-33,-53,53,71,84,14,34,1,.78],
[37,6,-19,7,-48,-41,34,56,69,5,17,1,1.],
[41,-16,-42,-23,-52,-59,16,33,37,12,21,1,1.],
[46,-7,-32,-8,-21,-26,7,9,28,5,18,1,.75],
[49,-4,-33,-11,-19,-21,-9,-14,-8,2,9,1,.87],
[54,4,-22,-19,-26,-32,-17,-23,-31,9,14,1,.96],
[59,1,1,9,16,5,3,12,19,14,21,1,.78],
[64,15,28,47,33,27,23,51,63,25,31,1,.66],
[71,12,9,47,29,17,33,51,49,15,34,1,.71],
[123,-7,-24,12,-22,-28,2,12,29,2,9,1,.91],
[128,-12,-46,-9,-19,-24,-11,-28,-38,3,19,1,1.],
[132,11,-4,-23,-67,-59,14,41,64,18,36,1,.86],
[136,27,22,39,-38,-76,46,72,81,29,44,1,.99],
[140,19,-7,54,33,-9,18,49,51,19,30,1,.72],
[144,7,-19,7,-9,-23,-2,-7,-21,4,18,1,.86],
[147,-1,-31,-29,-49,-58,-23,-41,-55,2,5,1,.94],
[151,16,-5,42,-29,-69,17,49,45,27,39,1,.9],
[156,-9,-39,-24,-58,-54,8,16,37,13,19,1,.78],
[160,3,-21,16,19,1,12,27,42,6,15,1,.61],
[165,-2,-27,-2,-41,-32,9,23,24,8,8,1,.98],
[171,14,18,47,19,13,48,56,44,21,24,1,.58],
[176,17,32,65,46,48,52,57,68,31,35,1,.55],
[180,7,9,64,52,54,45,63,71,19,26,1,.44],
[184,-2,-6,48,37,41,26,39,62,8,11,1,.29],
[189,4,-29,9,-23,-31,5,17,26,3,12,1,.62],
[193,-1,-42,-14,-46,-55,-6,3,4,1,8,1,.89]])
class Atlas(Base):
 def upload(self,Q,b,song):
  v=float(b-640.)
  out=np.array([1.,1.,0.,0.,0.,0.,0.,0.],dtype='f')
  if not hasattr(self,'ready'):
   Q.write_texture({'texture':self.texture,'origin':(0,2*D-2,0)},np.repeat(lut[None,:,:],2,axis=0),
                   {'bytes_per_row':D*4,'rows_per_image':2},(D,2,1))
   self.ready=True
  if 70<v<126:return out
  k=pose(v)
  k[1]+=3.71*(song[0]-.54)
  k[11]+=.079*(song[2]-.5)
  c=self.surf.getCanvas()
  c.clear(sk.ColorBLACK)
  c.save()
  c.translate(D/2,304)
  c.scale(.5,.5)
  tip=Print(c).dance(31+v*.661,k,False)*.001
  c.restore()
  Q.write_texture({'texture':self.texture,'origin':(0,0,0)},np.asarray(self.surf.makeImageSnapshot()),{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
  out[4:6]=[tip.real,tip.imag]
  return out

