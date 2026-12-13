import numpy as np
from scipy.signal import correlate
from pack import *
def decode(p):
 args=[] if p!=music else ['-af',f'atrim=start_sample={start*735}:end_sample={end*735}']
 return np.frombuffer(sp.check_output(ff+['-i',p,'-map','0:a:0',*args,'-ar','44100','-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2)
def check_sound(p,ref):
 y=decode(p)[:len(ref)]
 print('Audio',p,len(y),len(ref),flush=True)
 assert len(ref)==len(y)==span
 for sec in [195.21,196.09,202.15,209.12,216.1,223.03,230.03,233.5,235.91]:
  j=round((sec-start/60)*44100)
  x1=ref[j:j+44100].mean(1);y1=y[j:j+44100].mean(1)
  lag=(len(y1)-1)-correlate(x1,y1,method='fft').argmax()
  r=np.corrcoef(x1,y1)[0,1]
  print('%7.2f'%sec,lag,round(float(r),5))
  assert lag==0 and r>.966
def hashframes(p,idx,n=8):
 return [r.split(',')[5].strip() for r in sp.check_output(ff+['-ss',str(idx/60),'-i',p,'-an','-frames:v',str(n),'-f','framehash','-hash','sha256','-'],text=True).splitlines() if r and not r.startswith('#')]
if __name__=='__main__':
 ref=decode(music)
 for path,base in [('Darkstar-III-Human.mp4','III-compact.mp4'),('Darkstar-III-Human-4K.mp4','III-master.mp4')]:
  check_sound(path,ref)
  for i in (0,831,1668,n-8):
   assert hashframes(path,i)==hashframes(base,i)
  print('frame match',path)
 source='../ch3join/Darkstar-I-II-III.mp4'
 test=np.frombuffer(sp.check_output(ff+['-ss','194.95','-i',source,'-map','0:v','-frames:v','240','-vf','scale=960:402:flags=area','-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(-1,402,960)
 for k in [13,14,15,16,17,36,78,130,188,230]:
  luma=test[k]
  print(k,round(194.95+k/60,4),'luma',luma.mean().round(2),luma.max(),'diff',np.abs(luma.astype(int)-test[k-1]).mean().round(4),'black',(luma<23).mean().round(5))
 assert (test[57:210]<23).mean()>.986
 print('PASS')
