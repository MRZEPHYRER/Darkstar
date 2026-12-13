from pathlib import Path
import subprocess as sp, sys, time, os, concurrent.futures as cf
os.chdir(Path(__file__).resolve().parent)
m='../outputs/Darkstar-I-Silver-v2-4K.mp4'
l='../outputs/Darkstar-I-Silver-v2.mp4'
while 'done' not in Path('silver-render2.log').read_text(encoding='utf-8-sig'):
 time.sleep(2)
def check(p):
 return sp.run([sys.executable, 'verify_grade.py', p],check=True)
with cf.ThreadPoolExecutor(max_workers=2) as pool:
 audit=pool.submit(check,m)
 sp.run(['ffmpeg','-loglevel','error','-xerror','-y','-i',m,'-map','0:v:0','-map','0:a:0','-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','libx264','-threads:v','8','-profile:v','high','-preset','veryfast','-crf','19','-maxrate','15M','-bufsize','24M','-bf','3','-g','120','-force_key_frames','56.95','-forced-idr','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart','silver-compact.mp4'],check=True)
 print('checking preview',flush=True)
 check('silver-compact.mp4')
 audit.result()
 if not Path('silver-previous-preview.mp4').exists():
  os.rename(l,'silver-previous-preview.mp4')
 os.rename('silver-compact.mp4',l)
 print('ready',Path(m).stat().st_size,Path(l).stat().st_size)
