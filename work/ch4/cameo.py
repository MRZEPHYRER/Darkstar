"""The same profile seen at a different scale, from two unconnected pieces of paper.
Control points in thousandths of an image height. All gestures are redrawn on the beat curve."""
import math
from math import sin,cos,pi
from ch3v2.cutouts import Print,sk,ink,foil,gap,wash,shade,reverse,unit,tone
from ch3v2.movement import sm
import numpy as np
def face(c,b,v,song):
 p=Print(c).path
 # Chiselled cheek under a projecting fringe. No inner modelling.
 y=sin(.233*b)
 s=sin(.41*b)
 t=sin(.26*b-1.2)
 p(ink,-165+72j,(-175+246j,-237+352j,-554+494j),-637+901j,390+938j,
   (218+553j,-31+465j,14+211j),39+142j)
 p(ink,-236+38j,(-302-172j,-169-348j,57-299j),
   (157-274j,217-172j,211-80j),
   (211-55j,216-30j,227-17j),
   (214-11j,224+4j,240+24j),267+59j,
   (273+70j,264+76j,237+83j),
   (222+87j,231+104j,242+113j),
   (238+119j,232+124j,224+126j),
   (232+131j,234+140j,219+149j),
   (201+160j,223+188j,211+206j),
   (194+236j,150+223j,99+213j),
   (30+199j,-26+250j,-117+199j),(-196+150j,-234+79j,-236+38j))
 # The blue reverse is pulled out of the upper lock and cut at the free edge.
 p(ink,-55+144j,(-361+218j,-416-221j,-175-313j),
   (-65-367j,181-378j,237-133j),
   (220-175j,180-157j,144-210j),
   (163-123j,90-35j,40+43j),
   (66-65j,63-105j,53-130j),(-8-75j,32+83j,-55+144j))
 p(ink,100-253j,(145-185j,163-95j,248-58j),
   (181-95j,131-128j,98-182j))
 # Long paper filaments stream from the same notch as in the small silhouette.
 for i in range(6):
  z=sin(.432*b-1.09*i)
  d=sin(.27*b-.92*i)
  root=complex(-90-10*i,-249+67*i)
  a=root+complex(-282,-158+74*z+27*i)
  e=complex(-941,-383+154*i+157*d)
  k=e+complex(300,104*z-43*i+110)
  p(wash if i in (0,4) else ink,root,(a,k,e),(k+57j,a+103j,root+114j))
  p(foil if i==1 or i==4 else reverse,root+37j,(a+41j,k+16j,e-20j),(k+25j,a+58j,root+37j))
 # One closed lash and an open notch through the hair to keep the neck legible.
 p(reverse,98-29j,(133-8j,182-4j,207-17j),(182+5j,157+4j,98-29j))
 p(reverse,-184+188j,(-72+103j,-79+49j,-64+8j),(-67+92j,-87+132j,-184+188j))
 p(foil,-321+621j,(-45+389j,-44+302j,-61+190j),(-29+313j,-63+436j,-321+621j))
 p(reverse,116+519j,(64+470j,-125+440j,-136+313j),(-129+449j,46+470j,116+519j))
 # One loose lock with changing curvature.
 p(ink,-120-72j,(complex(-214+25*y,116),complex(-300+57*s,231),complex(-569,333+48*t)),
   (complex(-305+31*s,271),complex(-161+37*y,154),-120-72j))

def palm(c,b,v,song):
 p=Print(c).path
 # Slightly staggered openings of the far fingers, never a rigid fan.
 mod0=b%16
 arriving=sm(0,5.9,b)-sm(10,16,b)+sm(16,23,b)
 letgo=sm(14.,25.,b)*v
 lift=sm(23.,32.,b)
 exhale=sm(7.,12.75,mod0)-sm(12.75,16.,mod0)
 bend=.5+.48*sin(.296*b-1.27)
 wrist=(.2+.7*arriving-.4*exhale)
 # The forearm and heel of the hand have one continuous outer contour.
 p(ink,-750+796j,(-618+454j,-240+183j,-108+27j),(-80-9j,-68-27j,-22-30j),
   (22-31j,85-5j,162-34j),171+35j,
   (114+72j,51+89j,-7+92j),
   (-128+98j,-355+683j,-393+883j),-744+986j)
 # A single thumb lifted from behind the palm.
 tip=complex(28+57*wrist,-88-34*exhale-17*letgo)
 p(wash,-104+38j,(-68-22j,-27-28j,tip-28+29j),
   (tip-13+3j,tip-1-5j,tip+4+2j),
   (tip+14+25j,tip-20+62j,39+7j),-43+49j)
 ends=[]
 for j in range(4):
  z=sin(.388*b+.29*j)
  a=.32*exhale+.39*letgo+.08*z
  s0=complex(68-3*j,-7+16*j)
  base=complex(150-6*j,-26+18*j)
  tip=complex([372,372,342,296][j]+13*z,-119+32*j-62*a+13*bend+20*sin(.328*b+.18*j)+j*(7*exhale+4*z+7*letgo))
  line=tip-base
  first=base+line*.46+complex(0,18+6*z)
  end=base+line*.85+complex(2,8+5*z)
  w=11.94-.84*j
  p(ink if j>0 else wash,s0-14j,(base-10j,first-1j*w,end-1j*w),
    (tip-16-1j*w,tip+4-6j,tip+2-1j),
    (tip+2+7j,tip-21+1j*w,end+1j*w),
    (first+(w+1)*1j,base+(w+12)*1j,s0+29j))
  ends.append(tip)
 # Broken key line at the wrist, carried through the reverse.
 p(reverse,-383+497j,(-237+217j,-159+156j,-36+83j),(-148+155j,-212+224j,-383+497j))
 p(foil,-460+477j,(-304+217j,-94+14j,37+13j),(-115+12j,-279+212j,-460+477j))
 return ends[0]

def draw(surf,a,song,m):
 b=a-(192 if a>180 else 128)
 v=float(a>180)
 c=surf.getCanvas()
 c.clear(sk.ColorBLACK)
 c.save()
 c.translate(448,448)
 c.scale(.5,.5)
 point=0j
 if m==0:face(c,b,v,song)
 else:point=palm(c,b,v,song)
 c.restore()
 return np.asarray(surf.makeImageSnapshot()),point*.001
