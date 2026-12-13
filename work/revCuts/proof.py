"""Proof sheets from the approved source and the isolated cut masters."""
from pathlib import Path
import subprocess as sp,sys
HERE=Path(__file__).resolve().parent
original=HERE.parents[1]/'outputs/Darkstar-I-IX.mp4'
sets={'VII':(28408,[502.35,503.23,504.,505.1,507.6,510,511,513,515,518.5,521,523.65,525.6,526.5,527.5,528.4]), 'II':(6704,[150.5,152,153.1,154,154.5,155,155.4,155.95,156.7,157.5,158.3,159.55,160.9,162,164,166.25])}
def sheet(chap,source,offset,stamps,title,width=414,cols=4):
 frames=[round(t*60)-offset for t in stamps]
 origin=max(0,min(frames)-4)
 expr='+'.join('eq(n,%d)'%(n-origin) for n in frames)
 run=['ffmpeg','-xerror','-nostdin','-v','error','-y','-ss',f'{origin/60:.9f}','-i',source,'-an',
  '-vf',f"select='{expr}',scale={width}:-2:flags=lanczos,tile={cols}x{(len(frames)+cols-1)//cols}:padding=2:color=0x232323",
  '-frames:v','1','-q:v','2',HERE/(chap+'-'+title+'.jpg')]
 sp.run(run,check=True)
if __name__=='__main__':
 for chap in sys.argv[2:]:
  offset,stamps=sets[chap]
  if sys.argv[1]=='source':sheet(chap,original,0,stamps,'before')
  else:sheet(chap,HERE/(chap+'-master.mp4'),offset,stamps,'after')

