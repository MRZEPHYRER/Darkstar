"""Use the kick coincident with the most pronounced metal strike of each four-beat group."""
from pathlib import Path
from scipy.signal import butter, sosfiltfilt
import numpy as np, json,subprocess
here=Path(__file__).resolve().parent
if not (here/'clip.f32').is_file():
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i','C:/CloudMusic/Taishi - Darkstar.mp3','-vn','-af','atrim=start_sample=12789000:end_sample=14817600','-ac','2','-ar','44100','-c:a','pcm_f32le','-f','f32le',str(here/'clip.f32')],check=True)
x=np.fromfile(here/'clip.f32',dtype='f').reshape(-1,2).mean(1)
def filt(lo,hi):
 return sosfiltfilt(butter(4,[lo,hi],btype='bandpass',output='sos',fs=44100),x)
lo=filt(35,97)
mid=filt(1050,3900)
def power(sig,t,n):
 i=round((t-290)*44100)
 return float(np.sqrt(np.mean(sig[i:i+n]**2)))
data=np.load(here.parent/'ch4'/'curves.npy')
score=[]
for b in range(162,192,4):
 sec=.424+(b+544)/2.3
 score.append(dict(beat=b,seconds=round(sec,6),frame=round(sec*60),kick=power(lo,sec,7320),metal=power(mid,sec,3600)))
q=(np.arange(len(data))/60-.424)*2.3-544
age=q-120.
weight=np.zeros_like(age)
for mark in score:
 strength=mark['kick']/np.mean([m['kick'] for m in score])
 body=mark['metal']/np.mean([m['metal'] for m in score])
 g=float(np.clip(.7*strength+.3*body,.89,1.11))
 mark['strength']=g
 after=np.arange(len(q))>=mark['frame']
 age[after]=q[after]-mark['beat']
 weight[after]=g
data[:,40]=age
data[:,41]=weight
np.save(here/'curves.npy',data)
(here/'kicks.json').write_text(json.dumps(score,indent=2),'utf8')
print(score)
