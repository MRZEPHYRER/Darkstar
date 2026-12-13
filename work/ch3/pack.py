from pathlib import Path
import sys,os,subprocess as sp,json
from fractions import Fraction
os.chdir(Path(__file__).resolve().parent)
music=r'C:\CloudMusic\Taishi - Darkstar.mp3'
ff=['ffmpeg','-v','error','-hide_banner','-nostdin','-xerror','-y']
start=11712
end=14216
n=end-start
span=n*735
def run(args):sp.run(ff+args,check=True)
def streams(file):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
def check(file,mute=False):
 s=streams(file)
 v=s[0]
 print(file,v['width'],v['height'],v['nb_frames'],v['duration'],v['avg_frame_rate'],round(os.stat(file).st_size/1e6,2),'MB',flush=True)
 assert int(v['nb_frames'])==n
 assert Fraction(v['avg_frame_rate'])==60
 assert v['start_pts']==0 and int(v['duration_ts'])*Fraction(v['time_base'])==Fraction(n,60)
 assert v['color_space']=='bt709' and v['pix_fmt']=='yuv420p'
 if mute:return
 a=s[1]
 assert a['time_base']=='1/44100' and int(a['duration_ts'])==span and int(a['start_pts'])==0 and a['channels']==2
def package(src,dst):
 run(['-i',src,'-i',music,'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1','-c:v','copy',
 '-af',f'atrim=start_sample={start*735}:end_sample={end*735},asetpts=N/SR/TB,afade=t=in:ss=0:ns=88,afade=t=out:ss={span-794}:ns=794','-ar','44100','-ac','2','-c:a','aac','-b:a','320k','-metadata','title=Darkstar  /  III. Human','-metadata','comment=Music by Taishi - Darkstar | Chapter III | 03:15.200 - 03:56.933','-movflags','+faststart','-movie_timescale','4410000',dst])
 check(dst)
def reduce():
 run(['-threads','8','-filter_threads','6','-i','III-master.mp4','-map','0:v:0','-an','-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-b:v','10200k','-maxrate','19M','-bufsize','24M','-spatial-aq','1','-aq-strength','7','-rc-lookahead','26','-bf','3','-g','120','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movie_timescale','15360','-movflags','+faststart','III-compact.mp4'])
 check('III-compact.mp4',True)
if __name__=='__main__':
 check('III-master.mp4',True)
 package('III-master.mp4','Darkstar-III-Human-4K.mp4')
 reduce()
 package('III-compact.mp4','Darkstar-III-Human.mp4')
 sp.run([sys.executable,'../ch3join/join.py'],check=True)
