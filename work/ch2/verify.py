from pathlib import Path
import subprocess as sp, numpy as np,sys,os,json
from scipy.signal import correlate
from pack import info,ff,check,music
os.chdir(Path(__file__).resolve().parent)
def decode(p):
 return np.frombuffer(sp.check_output(ff+['-i',p,'-map','0:a:0','-t','195.2','-ar','44100','-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2)
def verify(p,ref,shift):
 src=ref[shift:];y=decode(p)[:len(src)]
 print(p,len(y),len(src),flush=True)
 assert len(src)==len(y)
 for s in [0.,12.5,27.4,42.,55.3,69.,81.9]:
  j=round(s*44100)
  x1=src[j:j+44100].mean(1);y1=y[j:j+44100].mean(1)
  l=(len(y1)-1)-correlate(x1,y1,method='fft').argmax()
  r=np.corrcoef(x1,y1)[0,1]
  print('%7.2f'%s, l,round(float(r),5))
  assert l==0 and r>.965
def hashframes(p,idx,n=12):
 return [r.split(',')[5].strip() for r in sp.check_output(ff+['-ss',str(idx/60),'-i',p,'-an','-frames:v',str(n),'-f','framehash','-hash','sha256','-'],text=True).splitlines() if r and not r.startswith('#')]
if __name__=='__main__':
 source=decode(music)
 for path in sys.argv[1:]:
  verify(path,source,4927440)
  base='print-4K.mp4' if '4K' in path else 'bridge-and-II.mp4'
  for i in (0,5000):
   assert hashframes(path,i,8)==hashframes(base,i+109,8)
  print('frame match',path)
