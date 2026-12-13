from mel2 import *
import json
FIRST=33417
def mkcue(b,kind,strength=1,**extra):
 t=float(time(b))
 f=round(t*60)
 return dict(beat=round(float(b),6),seconds=round(t,6),frame=f,local_frame=f-FIRST,local_s=round(t-FIRST/60,6),kind=kind,strength=round(float(strength),4),**extra)
def nm(n):
 return ['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'][n%12]+str(n//12-1)
R=[(0,'Gb'),(8,'Eb'),(16,'Bb'),(24,'F'),(32,'Gb'),(40,'Ab'),(48,'Bb')]
R=R+[(b+64,n) for b,n in R]+[(128,'Gb'),(144,'Eb'),(152,'F'),(160,'Gb'),(168,'Ab'),(176,'Bb')]
root_changes=[mkcue(b,'root',root=n,end_beat=e) for (b,n),(e,_) in zip(R,R[1:]+[(192,'')])]
hits=[mkcue(b,k,v) for b,k,v in [(0,'supersaw',1),(30,'bass_cut',.75),(31,'stutter',.9),(32,'drop',1),(56,'arp_lift',.72),(64,'vocal_entry',.84),(112,'swell',.65),(120,'kick_thins',.77),(124,'last_kick',.95),(128,'supersaw_return',1),(160,'vocal_lift',.65),(176,'final_hold',.78),(192,'coda',1)]]
gates=[mkcue(b,'gate',end_beat=e,end_seconds=float(time(e))) for b,e in [(30.96,31),(31.12,31.18),(31.36,31.41),(31.47,31.5),(31.60,31.67),(31.72,31.78)]]
drums=[mkcue(b,'kick',1 if b%4==0 else .88) for b in [*range(32,121),124]]+[mkcue(b,'snare',.64 if b<112 else .52) for b in range(33,128,2)]+[mkcue(b+.5,'hat',.43 if 64<=b<112 else .36) for b in range(32,128)]
drums.sort(key=lambda e:e['beat'])
vocals=[]
for base in [32,48]:
 for j,(b,n,l) in enumerate([(0,58,.45),(1,65,.45),(2,60,.4),(2.5,61,.5),(3.5,68,.45)]):
  vocals.append(mkcue(base+b,'la',.55,name=nm(n),midi=n,phrase=base,slot=j,end_beat=base+b+l))
for base in [64,128]:
 for offset,mel in [(0,[(0,65),(4,63),(7.5,65),(8.4,60),(13.5,0)]),(16,[(0,65),(4,63),(7.5,61),(8,60),(12,0)]),(32,[(0,58),(3.5,65),(8,63),(11.6,61),(14.5,0)]),(48,[(0,61),(3.6,60),(7.85,58),(16,0)])]:
  for j,((b,n),(e,_)) in enumerate(zip(mel,mel[1:])):
   vocals.append(mkcue(base+offset+b,'voice' if j==0 else 'bend',.94 if j==0 else .72,name=nm(n),midi=n,phrase=base+offset,slot=j,end_beat=base+offset+e))
cues=[]
for cell in range(16):
 for slot in range(32):
  b=cell*8+slot*.25
  if 30<=b<32:continue
  k=cell%8
  if k==7:
   n=[87 if slot<18 else 89,82,80,77,75,73][slot%6] if slot<30 else [89,84][slot-30]
  else:
   top=85 if k in (2,6) else 81 if k==3 and slot>=18 else 82
   bottom=69 if k==3 and slot>=18 else 70
   n=[top,77,75,73,72,bottom][slot%6] if slot<30 else [84,77 if k==3 else 80][slot-30]
  z=s[cell,slot,:]
  key=int(np.flatnonzero(notes==n)[0])
  strength=np.clip((z[key]-.4)/3.1,.20,1.)
  confidence=np.clip(1.-max(0.,z.max()-z[key])*.26,.35,.99)
  cues.append(mkcue(b,'arp',strength,midi=n,name=nm(n),pitch=round((n-69)/20,4),cell=cell,slot=slot,confidence=round(float(confidence),4)))
obj=dict(bpm=138,global_beat=1280,start_frame=FIRST,end_frame=38425,fps=60,beats=192,start_seconds=FIRST/60,end_seconds=38425/60,grid_start=float(time(0)),grid_end=float(time(192)),root_changes=root_changes,hits=hits,gates=gates,drums=drums,vocals=vocals,notes=cues)
with open('viii-cues.json','w') as f:json.dump(obj,f,indent=2)
print([(k,len(v)) for k,v in obj.items() if isinstance(v,list)])
