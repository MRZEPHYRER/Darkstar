"""Vector cuts in a frame-local atlas. Coordinates are thousandths of a body length."""
from pathlib import Path
import os, sys, math
from math import sin,cos,radians,atan2,pi
sys.path.insert(0,str(Path(__file__).resolve().parent/'vendor'))
import skia as sk
import numpy as np
if __package__:
 from .movement import pose,sm
else:
 from movement import pose,sm

def unit(a):
 return complex(cos(radians(a)),sin(radians(a)))
def point(z):return (z.real,z.imag)
def tone(r,g=0,b=0):
 return sk.Paint(Color=sk.Color(int(r),int(g),int(b)),AntiAlias=True)
ink=tone(255)
shade=tone(209)
wash=tone(239)
foil=tone(255,255)
gap=tone(0)
reverse=tone(255,0,255)

class Print:
 def __init__(self,canvas):self.c=canvas
 def path(self,color,p,*parts):
  a=sk.Path()
  a.moveTo(*point(p))
  for z in parts:
   if type(z) is tuple:
    if len(z)==3:a.cubicTo(*point(z[0]),*point(z[1]),*point(z[2]))
    else:a.quadTo(*point(z[0]),*point(z[1]))
   else:a.lineTo(*point(z))
  a.close()
  self.c.drawPath(a,color)
 def arm(self,b,bearing,flex,palm,side):
  # Shoulder, humerus, ulna and hand are separate strokes. Wrist and thumb stay legible against the paper.
  S=complex(57*side,19+11*sin(radians(bearing)))
  v=unit(bearing if side>0 else 180-bearing)
  a=unit(flex if side>0 else 180-flex)
  f=unit(palm if side>0 else 180-palm)
  E=S+v*167
  W=E+a*149
  COL=ink if side>0 else wash
  self.path(COL,S-29j*v, (S+v*(65-31j),E-v*(42+15j),E-v*18j),
            (E+v*(24-18j),E+v*23j,E+v*17j),
            (E+v*(-28+14j),S+v*(79+31j),S+v*30j),(S+v*(-43+26j),S+v*(-38-27j),S-29j*v))
  self.path(COL,E-a*17j,(E+a*(63-26j),W-a*(43+11j),W-a*11j),
            (W+a*(14-11j),W+a*(16+10j),W+a*10j),
            (W+a*(-49+9j),E+a*(76+26j),E+a*17j),
            (E+a*(-25+18j),E+a*(-21-17j),E-a*17j))
  def c(x,y):return W+f*complex(x,y*side)
  self.path(COL,c(-6,10),(c(-1,0),c(-1,-14),c(10,-14)),
            (c(23,-16),c(36,-34),c(46,-33)),(c(50,-27),c(35,-14)),
            (c(49,-12),c(80,-19),c(91,-13)),(c(95,-10),c(75,-6),c(66,-4)),
            (c(71,-5),c(78,-3),c(85,-3)),(c(84,0),c(68,4),c(60,6)),
            (c(42,15),c(30,18),c(14,13)),(c(6,9),c(-6,10)))
  return c(90,-11)
 def leg(self,root,thigh,bend,near):
  v=unit(90-thigh)
  s=unit(90+bend)
  foot=unit(74+.73*bend+3*sin(.44*root.real+.04*bend))
  k=root+236*v
  A=k+213*s
  c=ink if near else shade
  self.path(c,root+v*49j,(root+v*(87+48j),k+v*(-72+24j),k+v*24j),
     (k+v*(39+24j),k+v*(33-21j),k-v*21j),(k+v*(-55-26j),root+v*(140-53j),root-v*49j))
  self.path(c,k+s*23j,(k+s*(65+41j),A+s*(-103+23j),A+s*13j),
     (A+s*(17+12j),A+s*(21-12j),A-s*12j),(A+s*(-69-9j),k+s*(112-29j),k-s*23j),
     (k+s*(-38-21j),k+s*(-32+22j),k+s*23j))
  self.path(c,A+13j*s,(A+foot*(1+20j),A+foot*(18+19j),A+foot*(33+10j)),
     (A+foot*(57+3j),A+foot*(86+8j),A+foot*(97-5j)),
     (A+foot*(99-14j),A+foot*(74-18j),A+foot*(54-18j)),
     (A+foot*(21-15j),A+foot*(10-12j),A-s*12j),A-s*18)
 def head(self,gaze,spine):
  center=complex(3,-102)+unit(gaze-spine)*22
  # A gently inclined profile. The chin is an actual undercut, while the face is blank.
  u=unit(gaze-spine)
  def H(x,y):return center+u*complex(x,y)
  self.path(ink,-39+25j,(-20-4j,H(-28,66),H(-42,22)),H(19,35),
         (H(13,58),15-23j,27-6j),(35+4j,47+5j,61+11j),38+40j)
  self.path(ink,H(-47,32),(H(-76,-36),H(-25,-76),H(29,-56)),
    (H(48,-49),H(52,-29),H(52,-7)),H(64,9),(H(65,12),H(54,14)),H(54,21),
    (H(57,25),H(54,29),H(50,30)),H(50,39),(H(50,56),H(42,59),H(23,57)),
    (H(-3,53),H(-27,44),H(-47,32)))
  self.path(ink,H(54,-26),(H(46,-81),H(-37,-91),H(-62,-38)),
            (H(-82,-4),H(-64,27),H(-42,43)),(H(-34,53),H(-29,51),H(-22,57)),
            (H(-20,22),H(4,12),H(15,-9)),(H(30,-32),H(30,-26),H(34,-32)),
            (H(35,-24),H(42,-17),H(56,-11)),H(48,-24))
  return H(-42,-16)
 def hair(self,b,hair,wind,spine):
  # The tips follow the turn late. The notch of daylight under the locks is intentional.
  z=sin(.69*b+1.7)
  w=sin(.78*b-1.)
  a=unit(-spine*.61+15*wind+10*z-2)
  def H(x,y):return hair+a*complex(-x,y)
  L=142+60*wind+15*sin(.47*b)
  Y=22+34*w-18*wind
  self.path(ink,H(-30,-28),(H(54,-51),H(.61*L,12+31*z),H(L,Y)),
            (H(L-36,Y+17),H(.62*L,14+27*z),H(.37*L,13+9*z)),
            (H(.66*L,46+24*z),H(.56*L,49+Y*.51),H(L-16,49+Y*.77)),
            (H(60,84+Y*.28),H(43,42),H(-14,48)))
  self.path(ink,H(6,-13),(H(72,-71+Y*.3),H(120,26+26*z),H(L+33,Y-13)),
            (H(L-44,10+32*z),H(64,-39+Y*.43),H(6,7)))
  self.path(ink,H(-6,11),(H(40,45),H(59,82+Y*.33),H(111,78+Y*.45)),
            (H(50,91+Y*.52),H(33,54),H(-24,35)))
 def body(self,b,p):
  x=9*sin(.38*b)
  # A continuous spine with compression at the waist, relaxed shoulders.
  self.path(ink,-19-15j,(-57+5j,-89+4j,-85+53j),(-79+99j,-48+133j,complex(x-56,180)),
     (complex(x-76,233),-92+257j,-78+321j),86+327j,
     (97+292j,complex(x+68,235),complex(x+55,191)),
     (complex(x+47,161),80+134j,89+101j),(95+78j,89+21j,71+9j),
     (56+2j,32-1j,21-15j))

 def silk(self,b,p):
  wind=p[11]
  phase=.71*b
  sweep=sin(phase-1.12)
  lag=sin(.62*b-2.3)
  x=9*sin(.38*b)
  top=complex(x-52,174)
  front=complex(x+52,174)
  fly=-260-177*wind+55*sweep
  h=649-92*wind+58*lag
  tip=complex(fly,h)
  tail=complex(fly*.65,637+47*sin(phase))
  crest=complex(-.28*abs(fly),517+57*sin(phase-1.83))
  skirt=complex(112+1.72*p[8],509+30*sin(.78*b-.9))
  # Ragged two-layer bias cut with a flying selvage and invisible sewn-in lead weights.
  self.path(wash,top,(-90+378j,-167+420j,tip-83-90j+50j*sweep),
    (tip-1-13j,crest-89+71j,tail-43+37j),(tail-5+44j,crest+45+93j,80+569j),front)
  self.path(ink,top,(-91+310j,-105+343j,crest-23-74j),
     (crest-81-25j,tip+97-47j,tip),
     (tip+73+8j,tail-83-58j,tail+55j),
     (tail+28-17j,crest+26+49j,crest+93+63j),
     (crest+159+90j,skirt-40+6j,skirt+54+36j),
     (skirt-31-49j,112+366j,84+297j),(77+250j,front+3+22j,front))
  self.path(ink,top+21j,(-128+411j,tip+65-159j,tip-101-101j+lag*74j),
     (tip+80-89j,crest-13-44j,top+29))
  self.path(reverse,top+18,(-65+345j,crest-34-16j,tail-12-74j),
     (crest+36-38j,-31+338j,top+18))
  self.path(foil,front-27,(19+354j,crest+30+53j,tail+14+17j),
     (crest+39+71j,26+363j,front-27))
  self.path(reverse,front-13+22j,(70+352j,skirt-104-46j,skirt-101+17j),
     (skirt-71-52j,73+362j,front-13+22j))
 def dance(self,b,p,mirrored):
  spine,gaze,hum,ulna,hand,back,wr,ph,hip,bend,h,wind=p
  self.c.save()
  self.c.rotate(spine)
  self.leg(complex(-31,304),-7-10*wind+12*sin(.41*b),bend+8+11*sin(.56*b),False)
  self.leg(complex(26,304),hip,bend*.60-3+7*sin(.6*b),True)
  self.arm(b,back+spine*.58,wr+spine*.70,ph+spine*.73,-1)
  self.body(b,p)
  self.silk(b,p)
  hair=self.head(gaze,spine)
  self.hair(b,hair,wind,spine)
  tip=self.arm(b,hum-spine,ulna-spine,hand-spine,1)*unit(spine)
  self.c.restore()
  return tip

D=896
def setup():
 surf=sk.Surface.MakeRaster(sk.ImageInfo.Make(D,D,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType))
 return surf
def paint(surf,b,mirror=False,song=None):
 p=pose(b,mirror,song)
 c=surf.getCanvas()
 c.clear(sk.ColorBLACK)
 c.save()
 c.translate(D/2,304)
 c.scale(-.5 if mirror else .5,.5)
 tip=Print(c).dance(b,p,mirror)
 c.restore()
 return np.asarray(surf.makeImageSnapshot()),p[10],tip*(p[10]*.001)
if __name__=='__main__':
 from PIL import Image,ImageDraw
 from sys import argv
 shots=[float(k) for k in argv[1].split(',')]
 width=int(argv[2])
 file=argv[3]
 cols=int(argv[4])
 surface=setup()
 film=Image.new('RGB',(width*cols,(width+21)*math.ceil(len(shots)/cols)),(21,21,21))
 pen=ImageDraw.Draw(film)
 for i,x in enumerate(shots):
  a,s,v=paint(surface,abs(x),x<0)
  u=a.astype('f')/255.
  rgb=u[:,:,:1]*(1-u[:,:,2:3])*(1-u[:,:,1:2]*np.array([.02,.29,.71]))
  img=Image.fromarray((rgb*242+9).astype('uint8')).crop((112,80,D-112,D-144)).resize((width,width),Image.Resampling.LANCZOS)
  at=(i%cols*width,i//cols*(width+21))
  film.paste(img,at)
  pen.text((at[0]+4,at[1]+width+2),str(x),'white')
 film.save(file)

