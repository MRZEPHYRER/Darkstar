"""Rendering cues for chapter VII. Beat boundaries follow the 138-BPM clock.
The silence threshold is measured on the decoded stereo MP3 at -69 dB RMS.
Use slices for cuts and events for gestures. Some vocal and pluck layers overlap."""
from sound import *
import json
from pathlib import Path
from scipy.ndimage import gaussian_filter1d
FIRST,END=28408,33417
def mark(b,kind,end_b=None,**args):
 t=float(time(b));f=int(round(t*60))
 d=dict(kind=kind,beat=round(float(b),6),seconds=round(t,6),local_s=round(t-FIRST/60,6),frame=f,local_frame=f-FIRST)
 if end_b is not None:
  d.update(end_beat=round(float(end_b),6),end_s=round(float(time(end_b)),6),end_frame=int(round(float(time(end_b))*60)))
 return d|args
harmony=[]
for r in (0,64):
 for b,n,hz in [(0,'Gb',92.5),(16,'Eb',77.78),(24,'F',87.31),(32,'Gb',92.5),(40,'Ab',103.83),(48,'Bb',116.54)]:
  harmony.append(mark(b+r,'root',note=n,hz=hz))
event=[mark(0,'supersaw',64),mark(64,'lead_voice',128)]
for a in [128,144]:
 for b,w in [(0,1),(.75,.84),(1.5,.65),(4,1),(8,1),(12,1)]:
  event.append(mark(a+b,'kick',weight=w))
 for b in [4.75,5.25,5.5,5.75,8.5,8.75,9.5,9.75,12.5,12.75,13,13.5]:
  event.append(mark(a+b,'glitch_tick'))
 for b in [0,1,8,9,12]:
  event.append(mark(a+b,'voice_fragment',b+a+.45))
for a in [160,164,168,172]:
 for j in range(4):
  event.append(mark(a+j*.5,'pluck',a+j*.5+.5,step=j))
for a in [160,161,168,169,172,176,177,184,185,186,186.5,187,188]:
 freq=[233,349,233,349,311,233,349,233,349,415,466,415,311][[160,161,168,169,172,176,177,184,185,186,186.5,187,188].index(a)]
 event.append(mark(a,'voice',a+.5,hz=freq,solo=a>=176))
event.append(mark(180,'breath',beat(551.979286)))
event.append(mark(beat(551.979286),'silence',beat(552.586429)))
event.append(mark(beat(555.770714),'riser',192))
event.append(mark(192,'next_chapter'))
slices=[]
labels=['kick_glitch','distortion','kick_glitch','distortion','kick_ticks','distortion','kick_ticks','distortion']*2+['voice_plucks','noise','plucks','noise','voice_plucks','noise','plucks_voice','noise','voice_solo','noise','breath_to_silence','noise','voice_solo','voice_solo','voice_to_riser','riser']
for j,k in enumerate(labels):
 a=128+j*2
 slices.append(mark(a,k,a+2))
vocal=[mark(a,'mono_phrase',b)for a,b in [(176,beat(550.296429)), (beat(550.380714),beat(550.706429)),(184,beat(553.736429)),(beat(553.820714),beat(555.732143))]]
out=dict(song='Taishi - Darkstar',fps=60,bpm=138,first_frame=FIRST,end_exclusive=END,beat0_s=start,root_changes=harmony,slices=slices,events=sorted(event,key=lambda q:q['beat']),exposed_vocals=vocal)
Path('vii-cues.json').write_text(json.dumps(out,indent=2),'utf-8')
print(len(slices),len(event),harmony[0],event[-1])
