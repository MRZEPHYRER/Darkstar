"""Measure focus and shoulder registration on the delivered video and the score."""
import subprocess as sp
import numpy as np
from media import HERE,OUTPUTS,FF,FPS,require
from pack import SMALL,CUT
src=HERE/SMALL
if not src.exists():src=OUTPUTS/SMALL
path=np.load(HERE/'curves.npy')
def frame(beat):return round((.424+(1280.+beat)/2.3)*FPS)
first,last=frame(84),frame(178)
def images():
 cmd=[*FF,'-ss',f'{(first-CUT)/FPS:.9f}','-i',str(src),'-map','0:v:0','-an','-frames:v',str(last-first),
      '-vf','scale=960:402:flags=area,format=gray','-f','rawvideo','-']
 with sp.Popen(cmd,stdout=sp.PIPE) as stream:
  for i in range(first,last):
   pixels=np.frombuffer(stream.stdout.read(960*402),'u1').reshape(402,960)
   yield i,pixels.astype('f')
  require(stream.wait()==0,'Decode failed')
centers=[]
focus=[]
for i,y in images():
 b=(i/FPS-.424)*2.3-1280
 # Only track the black upper torso while it is on the luminous half of
 # the plate. Do not confuse airborne hair or the flaring skirt with sway.
 x0,y0,scale,angle=path[i,36:40]
 if 86<b<128:
  row=round(201+402*(y0+.085*scale))
  center=480
  dark=y[row-1:row+2].mean(0)<71
  if dark[center] and np.any(~dark[:center]) and np.any(~dark[center:]):
   a=np.where(~dark[:center])[0][-1]
   c=center+np.where(~dark[center:])[0][0]
   if c-a<.25*scale*402:centers.append((a+c)/2-center+.5)
 # Exclude the intentionally in-focus soloist from the edge energy reading.
 edges=np.abs(y[2::2,:]-y[:-2:2,:])[:,::2]
 fine=np.maximum(edges[:,:185],edges[:,-185:])
 focus.append([b,np.mean(fine),np.mean(y),np.mean(y>251)])
focus=np.array(focus)
print('Centres of measured torso sections, pixels in a 960-wide frame',len(centers),np.percentile(centers,[1,50,99]))
require(len(centers)>850 and np.percentile(np.abs(centers),95)<5.,'Check torso register')
print('beat range | mean outer edge energy | luma | near-white fraction')
def stat(a,c):
 f=focus[(focus[:,0]>=a)&(focus[:,0]<c),1:].mean(0)
 print(f'{a:6.2f}..{c:6.2f}',np.round(f,4))
 return f[0]
peak=stat(124,128)
impact=stat(128,128.25)
diffuse=stat(129.4,130.4)
stat(132,137)
hush=stat(147,158)
stat(160,164)
clear=stat(174,177)
require(impact>.6*peak and diffuse<.32*peak and hush<.21*peak and clear>hush*3,
        'Recheck focus timing on the rendered film')

