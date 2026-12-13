"""Run the timing and decoded join checks on the replacement section only."""
from pathlib import Path
import json,subprocess as sp
import numpy as np
here=Path(__file__).resolve().parent
source=here.parents[1]/'outputs'/'Darkstar-I-IX-v2-4K.mp4'
target=here/'IV-master.mp4'
def pos(t):return round(t*60)-19136
def check():
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',target]))['streams']
 assert len(data)==1
 stream=data[0]
 assert (stream['codec_name'],stream['width'],stream['height'],stream['avg_frame_rate'],stream['color_space'],stream['color_transfer'],stream['pix_fmt'])==('h264',3840,1608,'60/1','bt709','bt709','yuv420p')
 assert stream['nb_frames']=='924' and abs(float(stream['duration'])-15.4)<.0001
 print('Video only H.264 3840x1608 BT709, 924 frames, 60 fps')
 packets=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,dts,duration','-of','csv=p=0',target],text=True)
 pts=np.asarray([[int(v) for v in line.split(',')[:3]] for line in packets.splitlines() if line])
 step=pts[0,2]
 assert np.array_equal(np.sort(pts[:,0]),step*np.arange(924)) and np.all(np.diff(pts[:,1])==step) and np.all(pts[:,2]==step)
def get(file,start,n,w=480,h=202):
 raw=sp.check_output(['ffmpeg','-nostdin','-loglevel','error','-xerror','-ss',str(start/60),'-i',file,'-frames:v',str(n),'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'])
 return np.frombuffer(raw,'u1').reshape(n,h,w)
check()
indices=[0,30]+[pos(t) for t in [320.7,321.5,322.5,323.,323.5,323.9,324.,324.4,324.9,325.3,325.8,326.1,326.4,326.8,327.2,328.3,331.,334.3]]
expr='+'.join(f'eq(n,{k})' for k in indices)
sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-i',target,'-an','-vf',f"select='{expr}',scale=442:-2:flags=lanczos,tile=4x5:padding=2:color=0x151515",'-frames:v','1','-q:v','2','-y',here/'final.jpg'],check=True)
for i in [0,912]:
 a,b=get(source,i+19136,12),get(target,i,12)
 delta=abs(a.astype('i2')-b).mean((1,2))
 print('Scaled luma mismatch /255 at',19136+i, np.round(delta,3))
 assert delta.max()<2.
print('Ready')
