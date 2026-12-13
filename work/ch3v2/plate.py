"""Non-destructive alternate plate. Keep the exact opening and musical analysis."""
from silver import silver_plate
from .cutouts import D,setup,paint
import numpy as np
def score(original,read):
 bridge=silver_plate(original)
 pre=bridge[:bridge.index('// I. Seed')]
 pre=pre.replace('vec4 phase;', 'vec4 phase;vec4 cantus;vec4 volume;vec4 tones[10];vec4 sizes;vec4 tips;')
 pre=pre.replace('layout(set=0,binding=1','layout(set=0,binding=4) uniform texture2D prints;\nlayout(set=0,binding=1')
 post=bridge[bridge.index('void main(){'):]
 cut=read('ch3/copper.glsl').split('// The same torn mark')[0]
 return '\n'.join([pre,cut,read('ch3v2/transfer.glsl'),read('ch3/thread.glsl'),read('ch3v2/solo.glsl'),read('ch3v2/presence.glsl'),read('ch3v2/tutti.glsl'),read('ch3/cue.glsl'),post])

class Atlas:
 def __init__(self,dev,w):
  self.surf=setup()
  self.texture=dev.create_texture(size=(D,D*2,1),format='rgba8unorm',usage=w.TextureUsage.TEXTURE_BINDING|w.TextureUsage.COPY_DST)
 def upload(self,Q,b,song):
  out=np.zeros(8,'f')
  out[:2]=.2
  if b<30:return out
  for m in range(1+int(47.7<b<69)):
   layer,h,v=paint(self.surf,b,bool(m),song)
   Q.write_texture({'texture':self.texture,'origin':(0,m*D,0)},layer,{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
   out[m]=h
   out[4+2*m:6+2*m]=[v.real,v.imag]
  return out
