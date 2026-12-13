"""Decoded-picture checks for IX and the review cut. All labels use the song grid."""
from pathlib import Path
import numpy as np
import json,subprocess as sp
HERE=Path(__file__).resolve().parent
STAGE=HERE.parent/'ch9release'
def src(name):
 p=STAGE/name
 return p if p.exists() else HERE.parents[1]/'outputs'/name
def ff(f,*args):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(f),'-map','0:v','-an',*args])
def data(f,w,h,n):
 buf=ff(f,'-vf',f'scale={w}:{h}:flags=area,format=gray','-fps_mode','passthrough','-f','rawvideo','-')
 return np.frombuffer(buf,np.uint8).reshape(n,h,w)
def sheet(path,frames,size,cols,name):
 expr='+'.join('eq(n,%d)'%n for n in frames)
 ff(path,'-vf',f"select='{expr}',scale={size}:-2:flags=lanczos,tile={cols}x{(len(frames)+cols-1)//cols}:padding=2:color=0x232323",
  '-frames:v','1','-q:v','2','-y',str(HERE/name))
def loc(v):return round((.424+(1472+v)/2.3)*60)-38425
F=src('Darkstar-IX-Echo.mp4')
B=src('Darkstar-VIII-to-IX.mp4')
master=HERE/'IX-master.mp4'
cues=json.loads((HERE.parent/'ch9timing'/'ix-cues.json').read_text('utf8'))
n=39622-38425
# Verify the note controls on the frames actually bound for rendering.
pairs=np.load(HERE/'pairs.npy')
samples=np.load(HERE/'curves.npy')
for key,column in [('machine',0),('vocals',1)]:
 for i,a in enumerate(cues[key]):
  assert a['frame']==round((.424+(1472+float(pairs[i,column]))/2.3)*60)
  assert abs(samples[a['frame'],column*4])<.0001 and samples[a['frame'],column*4+1]>.03
print('22 high and 22 sung events hit their rounded source frames.')
if not F.exists():
 f=data(master,360,150,n)
else:
 frames=data(B,360,150,1776)
 seam=np.abs(np.diff(frames[566:593].astype('i2'),axis=0)).mean((1,2))
 print('VIII-IX MAE per frame around transition',np.round(seam,3))
 assert seam[12]<7
 f=frames[579:]
 assert np.array_equal(data(F,360,150,n),f)
 sheet(B,[579+v for v in [-58,-21,-2,-1,0,1,9,19,30,58,78,111]],418,4,'join.jpg')
y=f.mean((1,2))
v=np.abs(np.diff(f.astype('i2'),axis=0)).mean((1,2))
print('Mean luma per second',' '.join(str(round(y[i:i+60].mean())) for i in range(0,n,60)))
print('Maximum frame difference',v.max(),'at',np.argmax(v)+38426)
print('Motion mean per second',' '.join(str(round(v[i:i+60].mean(),2)) for i in range(0,n-1,60)))
for a in cues['marks'][1:-1]:
 pos=a['frame']-38425
 print(a['frame'],a['kind'],'luma',round(y[pos],3),'max',f[pos].max(),'bright pixels',np.sum(f[pos]>115))
near=(f[39249-38425:39280-38425,65:85,170:190]>155).sum((1,2))
print('Core on last voice',near,'first bright frame',39249+np.where(near>15)[0][0])
assert abs(39249+np.where(near>15)[0][0]-39260)<=2
assert np.max(f[-120:])<=2
assert y[loc(21)]>40 and y[loc(30)]<27
assert np.max(v)<28
assert np.min(np.convolve(v[:loc(32.6)],np.ones(30)/30,'valid'))>.12
print('End in black and pre-release motion confirmed.')
if F.exists():
 sheet(F,[loc(i) for i in [.0,1.44,2.73,4.23,5.31,6.65,7.86,9.23,11.1,12.6,13.88,15.28,16.32,17.33,18.18,19.2,20.07,21.28,22.23,23.85,24.57,25.7,26.12,27.27,28.27,29.25,30.6,31.31,31.74,32.17,32.53,33.2]],406,4,'echo.jpg')
 sheet(F,[i-38425 for i in [39234,39240,39246,39251,39256,39259,39260,39261,39265,39272,39275,39280,39283,39289,39320,39464]],360,4,'rest.jpg')

