from pathlib import Path
import subprocess as sp,time,os,sys
os.chdir(Path(__file__).resolve().parent)
m='../outputs/Darkstar-I-Silver-v2-4K.mp4'
l='../outputs/Darkstar-I-Silver-v2.mp4'
deadline=time.monotonic()+140
while 'done' not in Path('silver-render3.log').read_text(encoding='utf-8-sig'):
 if time.monotonic()>deadline: raise RuntimeError('Master did not finish')
 time.sleep(1)
sp.run(['ffmpeg','-n','-v','error','-xerror','-threads','6','-filter_threads','5','-i',m,'-map','0:v:0','-map','0:a:0','-vf',"scale=1920:804:flags=lanczos+accurate_rnd,lutyuv=u=128:v=128:enable='lt(n,3417)'",'-c:v','h264_nvenc','-preset','p6','-profile:v','high','-tune','hq','-rc','vbr','-b:v','9200k','-maxrate','17500k','-bufsize','22M','-spatial-aq','1','-aq-strength','7','-rc-lookahead','26','-bf','3','-g','120','-forced-idr','1','-force_key_frames','56.95','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart','silver-compact709.mp4'],check=True)
sp.run([sys.executable,'verify_grade.py','silver-compact709.mp4'],check=True)
if Path(l).exists(): os.rename(l,'silver-previous-preview.mp4')
os.rename('silver-compact709.mp4',l)
print(Path(m).stat().st_size,Path(l).stat().st_size)
