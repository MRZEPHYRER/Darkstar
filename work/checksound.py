from pathlib import Path
import subprocess as sp,numpy as np,sys,os,json
from scipy.signal import correlate
cwd=Path(__file__).resolve().parent
os.chdir(cwd)
src=r'C:\CloudMusic\Taishi - Darkstar.mp3'
def pcm(p):return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',str(p),'-map','0:a:0','-t','111.733333','-ac','2','-ar','44100','-f','f32le','-']),dtype='<f4').reshape(-1,2)
ref=pcm(src)
for file in Path('../outputs').glob('Darkstar-I-*.mp4'):
 print(file.name,file.stat().st_size,flush=True)
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,start_time,nb_frames,duration,width,height,pix_fmt,bit_rate,avg_frame_rate,channels,sample_rate,color_space','-of','json',str(file)]))
 print(data)
 vid,au=data['streams']
 assert vid['codec_name']=='h264' and int(vid['nb_frames'])==6704 and vid['avg_frame_rate']=='60/1'
 assert au['channels']==2 and au['sample_rate']=='44100'
 dec=pcm(file)
 for s in [1.,27.,57.,84.,108.]:
  j=int(s*44100)
  a,b=ref[j:j+88200].mean(1),dec[j:j+88200].mean(1)
  corr=correlate(a,b,method='fft')
  lag=len(b)-1-np.argmax(corr)
  print(s,'lag',lag,'corr',np.round(np.corrcoef(a,b)[0,1],6))
  assert abs(lag)<10
 print('lr corr',[(round(float(np.corrcoef(x,y)[0,1]),6)) for x,y in zip(ref[:-2000].T,dec[:len(ref)-2000].T)],flush=True)
