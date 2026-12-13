"""Timing notes for Taishi - Darkstar, movement VI. Run in this folder after a.py.
Local frame 0 is master frame 23399. Label time to nearest 60fps. The transient
meter uses the upper crossing of the 25-92 Hz band, around 8 ms after the dry onset."""
from b import db, t, sm, env, start, time, beat, np
import json
from pathlib import Path
CH6,CH7=23399,28408
def pos(s):
 return dict(t=round(float(s),6),beat=round(float(beat(s)),4),frame=int(round(60*s)),local=int(round(60*s))-CH6)
def cue(b,msg):return dict(**pos(time(b)),label=msg)
hz=44100
lo=sm[:,1]
z=t[np.flatnonzero(np.diff((lo>-16).astype(np.int8))==1)+1]
z=z[(z>417.7)&(z<470)]
k=np.arange(64,184,16)[:,None]+np.array([0,3.5,4,8,12])
k=k[k<184]; expected=time(k)
assert len(k)==len(z)==38 and np.max(np.abs(z-expected))<.012
bass=[dict(**pos(t0),peak_db=round(float(np.max(lo[(t>t0)&(t<t0+.178)])),2),energy_crossing_s=round(float(t1),6)) for t0,t1 in zip(expected,z)]
marks=[cue(b,m) for b,m in [(0,'open reverberant air'),(4,'soft breath notes'),(32,'long phrase with breath'),(48,'second long phrase'),(64,'bass and distortion enter'),(80,'second distorted phrase'),(96,'low strings under voice'),(106,'damped high end'),(112,'upper strings open'),(128,'fuller strings'),(144,'top end rising'),(160,'noise front'),(180,'last sub-bass'),(184,'reverb tail'),(192,'movement VII attack')]]
bright=[dict(**pos(s),label='filtered voice or digital grain') for s in [418.501,419.031,419.296,425.438,426.389,432.796]]+[dict(**pos(s),label='paper crackle',start=a,end=b) for s,a,b in [(439.362,439.12,440.06),(441.394,441.14,441.91),(444.656,443.69,445.20)]]
timeline=dict(frame_start=CH6,frame_end_exclusive=CH7,frames=CH7-CH6,sample_rate=44100,sample_start=735*CH6,sample_end_exclusive=735*CH7,bpm=138,beat0_s=start,bar_cues=marks,bass=bass,extras=bright)
Path('vi-cues.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2),'utf8')
print('n =',len(bass),' min, max delay (ms)',(z-expected).min()*1000,(z-expected).max()*1000)
print('end',marks[-1])
