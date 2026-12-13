"""V. Two prints of the same gesture. The limb and the face share a contour."""
from ch3v2.plate import Atlas as Base, score as human
from ch3v2.cutouts import D,Print,sk
from ch3v2.movement import sm,prep
import numpy as np

def score(original,read):
 source=human(original,read)
 lead=source[:source.index('// 1. A string')]
 post=source[source.index('void main(){'):]
 # Open the shutter gradually after the join. A longer exposure softens the
 # fastest travelling grooves as the horizon turns into the upright print.
 post=post.replace('*.00352;', '*mix(.00352,.00542,sm(768.,781.,info.w));')
 tail=read('ch4/fracture.glsl');tail=tail[tail.index('vec3 updraft('):]
 return '\n'.join([lead,read('ch4/stock.glsl'),read('ch4/flight.glsl'),tail,
                  read('ch5/rim.glsl'),read('ch5/sheet.glsl'),read('ch5/cue.glsl'),post])

# Joint tracks, in local beats. Fully released fingers at the end of each sung line.
# Beat | torso gaze | upper fore palm | opposite arm | leg | scale draft
keys=[
[-4,28,16, 49,-12,-29, 25,56,63,28,35,.093,.74],
[22,17,3,  24,-31,-29, 12,40,54,17,36,.084,.76],
[31,24,8,  16,-41,-55, 17,36,53,25,45,.093,.52],
[36,4,-20, -7,-58,-60, 18,29,39, 8,18,.125,.82],
[41,0,-38,-36,-65,-52,  6,21,34, 3,18,.151,.94],
[44.3,3,-33,-23,-59,-63,4,24,22, 7,21,.159,.95],
[48,15,-16, 2,-52,-71, 19,36,48,18,27,.174,.71],
[52,-6,-30,-26,-54,-41,5,19,21, 4,21,.182,.90],
[56,-8,-41,-41,-55,-64,-6,3,19, 3,19,.203,.98],
[60,2,-24,-17,-63,-78, 10,19,34,13,25,.232,.84],
[64,12,-16, 18,-65,-65,22,36,49,24,34,.267,.72],
[70,19, 4, 41,-30,-41, 30,58,62,28,48,.294,.54],
[75,7,-12, 10,-29,-41, 8,39,47,23,37,.317,.89],
[80,1,-33,-17,-41,-54, -2,9,28,10,24,.310,1.],
[83,7,-28, -6,-41,-33, 10,17,12,20,29,.289,.84],
[87.9,14,-18,23,-30,-12,21,36,49,27,38,.275,.75],
[91,7,-16,14,-23,-20, 18,32,41,13,25,.239,.88],
[96,2,-25,5,-13,-7, 9,29,31,6,20,.190,.99],
[100,11,-9,16,-19,-13, 9,34,50,19,31,.168,.82],
[105,18,-7,12,-29,-18, 20,41,52,27,39,.140,.72],
[109,16,-22, 5,-19,-26,18,37,49,21,25,.13,.79],
[112,8,-33,-13,-30,-16,9,21,27,10,22,.119,.98],
[116,0,-25, 1,-14,-4, 7,9,25,6,14,.114,.95],
[120,3,-4, 19,-17,-15,13,30,47,12,25,.095,.88],
[124,15,14, 41,-19,-43,29,42,63,21,36,.065,.63],
[130,25,20, 63,-25,-54,40,60,74,26,45,.055,.46]]
pose=prep(keys)

# Offsets of the same notch, brow, lips, neck and shoulder as the chapter IV cameo.
# The samples give the leading edge of the disc, not a picture of the head.
outline=np.array([
 [-.65,-.075],[-.50,-.047],[-.345,-.024],[-.268,.0],[-.195,.032],
 [-.118,.039],[-.079,.039],[-.040,.044],[-.017,.056],[-.006,.049],
 [.017,.061],[.056,.093],[.065,.098],[.073,.092],[.083,.064],
 [.093,.059],[.113,.070],[.120,.063],[.126,.052],[.134,.059],[.143,.052],
 [.154,.04],[.190,.043],[.208,.037],[.220,.023],[.229,-.012],
 [.2305,-.049],[.234,-.081],[.244,-.104],[.27,-.13],[.32,-.146],
 [.39,-.15],[.455,-.121],[.518,-.063],[.625,.04],[.78,.057],[.9,.035]])
# The final two scanlines of the second sheet hold the subpixel edge as a 16-bit pair.
ys=np.linspace(-.65,.90,D)
d=(prep(outline)(ys)[:,0]+.2)*2.4
u=np.rint(d*65535).astype('uint16')
lut=np.zeros((D,4),dtype='uint8')
lut[:,0]=u>>8
lut[:,1]=u&255
lut[:,3]=255

class Atlas(Base):
 def upload(self,Q,b,song):
  v=b-320.0
  out=np.zeros(8,'f')
  for m in (0,1):
   # The second print catches up during the turn. It shares the first print's time
   # and the same hand-drawn points by the return of the voice.
   a=v-m*(1.-sm(63,95,v))*3.74
   p=pose(np.clip(a,-4,130))
   p[1]-=2.45*(song[0]-.5)
   p[11]+=.05*(song[2]-.5)
   c=self.surf.getCanvas()
   c.clear(sk.ColorBLACK)
   c.save()
   c.translate(D/2,304)
   c.scale(.5,.5)
   tip=Print(c).dance(24+a*.405+.74*sm(71,84,a),p,False)*(.001*p[10])
   c.restore()
   layer=np.asarray(self.surf.makeImageSnapshot())
   if m:
    layer=layer.copy()
    layer[-2:]=lut
   Q.write_texture({'texture':self.texture,'origin':(0,m*D,0)},layer,{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
   out[m]=p[10]
   out[4+2*m:6+2*m]=[tip.real,tip.imag]
  return out
