"""IV · Orbit. Original III plate at the incoming cut."""
import numpy as np
from math import sin,pi
from scipy.interpolate import PchipInterpolator
from ch3v2.plate import Atlas as Base, score as human
from ch3v2.cutouts import D,Print,setup,sk
from ch3v2.movement import pose,sm,keys
def score(original,read):
 source=human(original,read)
 lead=source[:source.index('// 1. A string')]+'\nlayout(set=0,binding=5) uniform texture2D silk4;\n'
 close=source[source.index('// 4. A counterform'):source.index('vec3 picture(')]
 close=close[:close.index(' c=impression(c,v')]+' return c;\n}\n'
 post=source[source.index('void main(){'):]
 return '\n'.join([lead,close]+[read(('v3Hand/' if f=='release' else 'revIV/' if f in ('fracture','cue') else 'ch4/')+f+'.glsl') for f in ['stock','flight','orbit','flock','shutters','fold','verse','fracture','release','cue']]+[post])
# Dance phrases. The breath is in the shoulders and neck. The limbs continue through
# two-bar cadences. Pleats turn after the hip. Keep this clock continuous across cuts.
points=[
[-1,*keys[-3][1:]], [0,*keys[-2][1:]], [2,*keys[-1][1:]],
[4.3,-9,-36,-30,-65,-82, 0,8,19,6,15,.182,.97],
[7,4,-12,8,-15,-1, 28,24,32,16,23,.202,.89],
[10,22,7,50,-51,-86, 32,42,55,28,34,.222,.54],
[12.1,28,12,53,-22,-56,31,32,28,32,44,.207,.60],
[15.7,13,-9,22,0,29, 18,22,40,17,37,.24,.98],
[19,1,-23,-10,-23,-12, -3,10,23, 6,25,.236,.87],
[22,-10,-36,-27,-66,-64, 8,22,37,1,17,.219,.76],
[24,2,-13,21,-45,-72,24,38,48,20,32,.21,.60],
[26,23,9,47,-23,-29,36,32,53,32,35,.223,.54],
[29,14,-12,13,-20,7, 30,27,48,27,41,.245,.86],
[31.9,2,-24,-12,-22,-23,13,22,38, 12,24,.22,.95],
[35,0,-22,-28,-38,-20,4,23,38, 7,14,.203,.91],
[39,16,-19,-7,-43,-38,20,36,54,12,30,.187,.83],
[43,23,1,50,-32,-64,29,39,65,27,29,.15,.75],
[49,8,-24,3,-12,1,22,37,46,6,16,.14,.54]]
pts=np.array(points)
first=PchipInterpolator(pts[:,0],pts[:,1:])
def dance(a,m,song):
 b=a-(.85 if m else 0)
 if b<=0:return pose(96+b,False,song)
 if b<48:
  p=first(b)
  p[1]-=3.*(song[0]-.63)
  p[8]+=2*sin(.9*b)
  return p
 b=b-64
 p=pose(64+16*((1-cosine(b*.45))*.5),False,song)
 p[0]+=12*sin(b*.65+.3)
 p[1]+=8*sin(b*.52)
 p[8]+=10*sin(b*.83)
 p[9]+=9*sin(b*.61+.54)
 p[4]+=10*sin(b*1.2)
 return p
def cosine(x):return sin(x+pi*.5)
class Atlas(Base):
 def upload(self,Q,b,song):
  a=b-96.
  out=np.array([.2,.2,0,0,0,0,0,0],dtype='f')
  if 123.<a<164.9 or a>188.:
   from v3Hand.cameo import draw
   for m in range(2):
    layer,v=draw(self.surf,a,song,m)
    Q.write_texture({'texture':self.texture,'origin':(0,m*D,0)},layer,{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
    out[6:8]=[v.real,v.imag]
   return out
  for m in range(1+int(58<a<107)):
   if a>107 or 48<a<58:break
   p=dance(a,m,song)
   c=self.surf.getCanvas()
   c.clear(sk.ColorBLACK)
   c.save()
   c.translate(D/2,304)
   c.scale(.5,.5)
   tip=Print(c).dance(b-m*.85+1.9*sm(3.,20.,a)*sin(a*.37),p,False)*(.001*p[10])
   c.restore()
   layer=np.asarray(self.surf.makeImageSnapshot())
   Q.write_texture({'texture':self.texture,'origin':(0,m*D,0)},layer,{'bytes_per_row':D*4,'rows_per_image':D},(D,D,1))
   out[m]=p[10]
   out[4+2*m:6+2*m]=[tip.real,tip.imag]
  return out
