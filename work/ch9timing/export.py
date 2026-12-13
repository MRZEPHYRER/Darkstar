"""Build the last passage from C:/CloudMusic/Taishi - Darkstar.mp3.
Run python export.py with this folder as working directory. Onset and sustain
are estimates measured in the final stereo mix, not isolated parts.
"""
from pathlib import Path
import subprocess,json
import numpy as np
if not Path('tail.f32').exists():
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i','C:/CloudMusic/Taishi - Darkstar.mp3','-vn','-af','atrim=start_sample=28179900','-ac','2','-ar','44100','-c:a','pcm_f32le','-f','f32le','tail.f32'], check=True)
from scan import time,track,vocal,synth,a,fs,start,t
# Audited onset relative to pulse, measured using both consonant / vowel energy
# and the first rise of the corresponding partial. Units in milliseconds.
v_offsets=[0,4,10,4,0,-15,0,-10,-12,-10,0,0,7,-10,-10,-10,0,0,5,-10,-8,0]
m_offsets=[0,0,5,15,5,12,5,0,10,5,5,20,5,18,16,2,15,3,5,18,12,7]
v_ends=[165,195,206,205,200,175,185,190,195,170,210,190,210,195,205,195,190,210,190,202,155,215]
m_ends=[365,325,218,370,357,370,280,218,218,310,365,365,305,218,370,380,370,300,220,212,260,255]
def addtime(t):
 return dict(seconds=round(t,6),frame=round(t*60),beat=round((t-.424)*2.3-1472,6))
def group(name,source,offsets,ends):
 cues=[]
 for j,((b,hz),dt,dur) in enumerate(zip(source,offsets,ends)):
  tt,h,r=track(b,hz)
  low=np.argmax(h[22:52])+22
  high=float(h[low]); pk=float(tt[low])
  if name=='machine' and b==28:
   # Weak 624 Hz components are close to a breath consonant.
   low=np.argmax(h[31:60])+31
   high=float(h[low]);pk=float(tt[low])
  ref=time(b)
  on=ref+dt*.001
  if b==0:on=38425/60
  clip=ref+dur*.001
  phrase=int(np.searchsorted([5,11,16],j,side='right'))
  mark=dict(**addtime(on),grid_beat=b,grid_seconds=round(ref,6),index=j,
       phrase=phrase,slot=j-[0,5,11,16][phrase],hz=hz,peak_db=round(high,2),
       peak_seconds=round(ref+.001*pk,6),pitch=round((12*np.log2(hz/(2 if name=='machine' else 1)/233.08))/12,5),
       strength=round(min(1.,10**((high+11.3)/26)),4),end_seconds=round(clip,6),end_frame=round(clip*60))
  cues.append(mark)
 return cues
vocals=group('vocals',vocal,v_offsets,v_ends)
machine=group('machine',synth,m_offsets,m_ends)
def last(th):
 return round(float(t[np.where(abs(a).max(axis=1)>10**(th/20))[0][-1]]),6)
marks=[dict(**addtime(start0),kind=k) for start0,k in [
 (38425/60,'VIII_to_IX'),(654.058,'last_but_one_vowel_end'),(654.19,'rest_start'),
 (654.27,'last_breath'),(time(32),'last_vocal'),(654.552,'last_pitched_tail'),(654.721,'breath_release'),
 (last(-60),'below_minus_60_db_peak'),(last(-80),'below_minus_80_db_peak'),(660.36,'source_end')]]
doc=dict(fps=60,sample_rate=fs,start_frame=38425,decoded_seconds=660.36,decoded_samples=29121876,
         description='seconds, frame = absolute timing estimated in the stereo mix. beat = local measured onset relative to (t-.424)*2.3-1472. grid_beat = local reference score. The 22 pairs of identical index are displaced by 4 beats. pitch = octaves over Bb3 for vocals or Bb4 for machine. end_seconds = approximate pitched gate, excluding reverb and consonants. strength = compressed peak of the main partial. All frames rounded to nearest 1/60 s.',
         vocals=vocals,machine=machine,marks=marks)
assert len(a)+28179900==doc['decoded_samples']
assert all(v['grid_beat']-m['grid_beat']==4 for v,m in zip(vocals,machine))
Path('ix-cues.json').write_text(json.dumps(doc,indent=2),encoding='utf8')
print('Vocal times',','.join(str(round(k['seconds'],3)) for k in vocals))
print('Machine times',','.join(str(round(k['seconds'],3)) for k in machine))
print(marks)
