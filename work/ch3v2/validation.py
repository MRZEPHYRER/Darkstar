"""Inspect the composited, compressed movie, independent of the vector plate."""
import subprocess as sp, numpy as np
from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
p=here/'Darkstar-III-Human-v2.mp4'
old=here.parents[1]/'outputs'/'Darkstar-III-Human.mp4'
def frames(p):
 src=sp.Popen(['ffmpeg','-v','error','-nostdin','-xerror','-i',str(p),'-an','-vf','scale=800:336:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 while True:
  raw=src.stdout.read(800*336*3)
  if not raw:break
  yield np.frombuffer(raw,'u1').reshape(336,800,3)
 assert src.wait()==0
def roughness():
 i=0
 y=None
 base=None
 stats=[]
 for im,ref in zip(frames(p),frames(old)):
  a=im[:,:,1].astype('i2')
  delta=abs(a-ref[:,:,1])
  e=0 if y is None else abs(a-y).mean()
  original=ref[:,:,1].astype('i2')
  e0=0 if base is None else abs(original-base).mean()
  base=original
  stats.append([e,delta.mean(),(delta>80).sum(),e0])
  y=a
  i+=1
 assert i==2504
 a=np.array(stats)
 print('frame count',i,'prelude mean absolute error vs v1',a[:800,1].mean())
 print('high contrast pixels changed per sec',np.round([i.mean() for i in np.array_split(a[827:,2],28)]))
 for j in range(3):
  d=a[835*j:835*(j+1),0]
  print(j,'mean,95%,peak per-frame difference',d.mean(),np.percentile(d,95),d.max(),'at',d.argmax()/60+195.2+835*j/60)
 assert a[:800,1].mean()<1.1
 # The approved sequence has high-frequency hatch lines. Compare at identical resolutions.
 extra=a[:,0]-a[:,3]
 print('v1 vs v2 peak motion',a[:,3].max(),a[:,0].max(),'max per-frame increase',extra.max(),extra.argmax()/60+195.2)
 print('Worst-frame original/new pairs',a[np.argsort(extra)[-7:]][:,[0,3]].round(2))
 print('motion correlation',np.corrcoef(a[:,0],a[:,3])[0,1])
 assert extra.max()<2.5 and np.corrcoef(a[:,0],a[:,3])[0,1]>.99
def strip():
 times=[195.22,196.3,205.3,209.7,210.8,212.81,215.9,217.8,220.2,221.42,222.67,223.46,225.01,226.63,229.36,231.85,233.47,236.91]
 framesel=','.join([])
 expr='+'.join('eq(n,%d)'%round(60*(t-195.2)) for t in times)
 sp.run(['ffmpeg','-v','error','-nostdin','-y','-xerror','-i',str(p),'-an','-vf',"select='"+expr+"',scale=482:-2:flags=lanczos,tile=3x6:padding=2:color=0x363636",'-frames:v','1',str(here/'final.png')],check=True)
if __name__=='__main__':
 roughness()
 strip()
