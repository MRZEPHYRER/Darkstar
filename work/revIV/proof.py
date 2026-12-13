"""Check the silent IV master and the specific kick accent and both responses."""
from pathlib import Path
import json,subprocess as sp
import numpy as np
here=Path(__file__).resolve().parent
source=here.parent/'ch4'/'IV-master.mp4'
target=here/'IV-master.mp4'
def pos(b):return int(round((.424+(544+b)/2.3)*60))-14216
def verify(file):
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
 assert len(data)==1
 stream=data[0]
 assert (stream['codec_name'],stream['width'],stream['height'],stream['avg_frame_rate'],stream['color_space'],stream['color_transfer'],stream['pix_fmt'])==('h264',3840,1608,'60/1','bt709','bt709','yuv420p')
 assert stream['nb_frames']=='5844' and abs(float(stream['duration'])-97.4)<.0001
 print(file,'video only H.264 3840x1608 BT709, 5844 frames, 60 fps')
 pts=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,dts,duration','-of','csv=p=0',file],text=True)
 pts=np.asarray([[int(v) for v in line.split(',')[:3]] for line in pts.splitlines() if line])
 step=pts[0,2]
 assert np.array_equal(np.sort(pts[:,0]),step*np.arange(5844)) and np.all(np.diff(pts[:,1])==step) and np.all(pts[:,2]==step)
def get(file,start,n,w=384,h=160):
 raw=sp.check_output(['ffmpeg','-nostdin','-loglevel','error','-xerror','-ss',str(start/60),'-i',file,'-frames:v',str(n),'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'])
 return np.frombuffer(raw,'u1').reshape(n,h,w)
def sample(file,beats,name,w=403,cols=4):
 indices=[pos(q) for q in beats]
 start=indices[0]
 expr='+'.join(f'eq(n,{k-start})' for k in indices)
 run=['ffmpeg','-nostdin','-v','error','-xerror','-ss',str(start/60),'-i',file,'-an',
      '-vf',f"select='{expr}',scale={w}:-2:flags=lanczos,tile={cols}x{(len(indices)+cols-1)//cols}:padding=2:color=0x151515",
      '-frames:v','1','-q:v','2','-y',here/name]
 sp.run(run,check=True)
def motion(file):
 origin=pos(160)
 data=get(file,origin,pos(191.6)-origin)
 diffs=np.abs(np.diff(data.astype('i2'),axis=0)).mean((1,2))
 onsets=np.array([diffs[pos(b)-origin:pos(b)-origin+7].max() for b in range(160,192)])
 print(file.parent.name,'four beat pattern, mean peak frame difference in first 117 ms',np.round(onsets.reshape(-1,4).mean(0),2))
 return onsets.reshape(-1,4)
verify(target)
for i in [0,pos(123),pos(134),pos(158),5843]:
 a,b=get(source,i,1,960,402),get(target,i,1,960,402)
 diff=np.abs(a.astype('i2')-b).mean()
 print('Luma difference from first print at song frame',14216+i,round(diff,3))
 assert diff<2.0
m0=motion(source)
m1=motion(target)
print('Heavy kick motion change',round(m1[:,2].mean()/m0[:,2].mean(),2),'x')
print('Other beats motion change',round(m1[:,[1,3]].mean()/m0[:,[1,3]].mean(),2),'x')
sample(target,[131.2,134.4,142,152,165,165.94,166.16,166.9,175.1,178.2,188,191.5,192.7,194.6,197,200,202.3,204.6,207.5,210,213,215,218,223.85],'final.jpg')
print('Done')
