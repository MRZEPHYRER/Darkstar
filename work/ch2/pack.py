from pathlib import Path
import os,subprocess as sp,time,sys,json,shutil
import numpy as np
root=Path(__file__).resolve().parent
os.chdir(root)
music=r'C:\CloudMusic\Taishi - Darkstar.mp3'
ff=['ffmpeg','-v','error','-hide_banner','-nostdin','-xerror','-y']
def run(args):sp.run(ff+args,check=True)
def info(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))['streams']
def check(path,frames):
 v=info(path)[0]
 print(path,v['width'],v['height'],v['nb_frames'],v['duration'],v['start_time'],v['avg_frame_rate'],flush=True)
 assert int(v['nb_frames'])==frames and v['avg_frame_rate']=='60/1' and float(v['start_time'])==0 and abs(float(v['duration'])-frames/60)<.0001
def packet_cut(path,dst):
 # IDR at 109, exactly 1.816666... s after the prefatory frames.
 run(['-ss','1.816667','-i',path,'-map','0:v:0','-c:v','copy','-an','-movie_timescale','15360','-avoid_negative_ts','disabled',dst])
 check(dst,5008)
def package(src,dst):
 run(['-i',src,'-i',music,'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1','-c:v','copy',
  '-af','atrim=start_sample=4927440:end_sample=8608320,asetpts=N/SR/TB,afade=t=in:ss=0:ns=88,afade=t=out:ss=3680086:ns=794','-ar','44100','-ac','2','-c:a','aac','-b:a','320k','-metadata','title=Darkstar  /  II. Signal','-metadata','comment=Music by Taishi - Darkstar | Chapter II | 01:51.733 - 03:15.200','-movflags','+faststart','-movie_timescale','4410000',dst])
 check(dst,5008)
 a=info(dst)[1]
 print('audio',a['start_pts'],a['duration_ts'],a['time_base'],flush=True)
 assert a['time_base']=='1/44100' and int(a['duration_ts'])==3680880 and int(a['start_pts'])==0
def reduce():
 run(['-threads','8','-filter_threads','6','-i','print-4K.mp4','-map','0:v:0','-an','-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-b:v','10200k','-maxrate','19M','-bufsize','24M','-spatial-aq','1','-aq-strength','7','-rc-lookahead','26','-bf','3','-g','120','-force_key_frames','expr:eq(n,109)','-forced-idr','1','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movie_timescale','15360','-movflags','+faststart','bridge-and-II.mp4'])
 check('bridge-and-II.mp4',5117)
def main():
 if 'master' in sys.argv:
  check('print-4K.mp4',5117)
  packet_cut('print-4K.mp4','II-master.mp4')
  package('II-master.mp4','Darkstar-II-Signal-4K.mp4')
 if 'small' in sys.argv:reduce()
 if 'compact' in sys.argv:
  packet_cut('bridge-and-II.mp4','II-compact.mp4')
  package('II-compact.mp4','Darkstar-II-Signal.mp4')
 if 'join' in sys.argv:sp.run([sys.executable,'../ch2join/join.py'],check=True)
if __name__=='__main__':main()
