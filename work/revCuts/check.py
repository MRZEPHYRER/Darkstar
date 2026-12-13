"""Audit stage masters against previously published 4K chapter copies."""
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
import numpy as np,subprocess as sp,sys,json
from fractions import Fraction
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'ch9release'))
from media import check,probe
out=here.parents[1]/'outputs'
tasks={
 'II':(6704,11712,'Signal',[134,152,155,164,175]),
 'VII':(28408,33417,'Theophany',[486,503,515,524,545])
}
def luma(f,frame):
 blob=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-ss',f'{frame/60:.9f}','-i',str(f),'-an',
           '-frames:v','1','-vf','scale=1920:804:flags=area,format=gray','-f','rawvideo','-'])
 return np.frombuffer(blob,dtype=np.uint8).reshape(804,1920).astype('f')
def raw(ch,ids):
 # Rate control depends on preceding frames, so compare the uncompressed
 # plates themselves at unchanged shots, independently of AVC quantization.
 py='D:/ANACONDA/envs/torch_gpu/python.exe'
 times=','.join(f'{i/60:.9f}' for i in ids)
 with TemporaryDirectory(dir=here,prefix='raw-') as folder:
  tmp=Path(folder)
  for script,name in [(here.parent/'film.py','old'),(here/'render.py','new')]:
   sp.run([py,'-B',str(script),'--signal' if ch=='II' else '--theophany',
     '--width','1920','--stills',times,'--solo','--name',str(tmp/name)],check=True)
  for i in ids:
   a,b=[np.asarray(Image.open(tmp/f'{tag}-{i:04d}.png'),dtype=np.int16) for tag in ['old','new']]
   d=np.abs(a-b)
   print('Uncompressed 1920 px frame, max delta, mean delta, changed channels',i,d.max(),d.mean(),np.count_nonzero(d))
   # In the II overlap (beats 92..96) both plates are already evaluated.
   # Only assert byte identity outside the edited plate's transition.
   if ch=='II' and 92<=(i/60-.424)*2.3-256<96:continue
   assert not d.any(),i
def verify(ch):
 a,b,title,dates=tasks[ch]
 old=out/('Darkstar-'+ch+'-'+title+'-4K.mp4')
 new=here/(ch+'-master.mp4')
 check(new,b-a,3840,silent=True)
 v=probe(new)[0]
 assert [v[k] for k in ('color_range','color_space','color_transfer','color_primaries')]==['tv','bt709','bt709','bt709']
 print('Relative frame, global seconds, mean |luma diff|, percentage > 20')
 ids=[]
 for k,i in enumerate([0]+[s*60-a for s in dates]+[b-a-1]):
  d=np.abs(luma(old,i)-luma(new,i))
  m=d.mean()
  print(i,round((i+a)/60,4),round(float(m),5),round(100*float((d>20).mean()),5))
  if k<2 or k>4 or (ch=='II' and k==2):
   assert (d>20).mean()<.0001,(i,m)
   ids.append(i+a)
  if k==3 and ch=='II':assert m>3.,(i,m)
  if k==2 and ch=='VII':assert (d>20).sum()>25,(i,m)
 raw(ch,ids)
if __name__=='__main__':
 for ch in sys.argv[1:]:verify(ch)

