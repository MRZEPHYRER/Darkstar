import subprocess as sp
import numpy as np
s=open('rawprobe.py',encoding='utf8').read().split('for i in [0,25')[0]
exec(s)
source='../outputs/Darkstar-I-Silence.mp4'
base=['ffmpeg','-y','-hide_banner','-loglevel','error']
args=base+['-f','rawvideo','-pix_fmt','nv12','-s','3840x1608','-r','60','-i','pipe:0','-i',source,'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','17','-b:v','0','-profile:v','high','-bf','3','-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-force_key_frames','56.950','-forced-idr','1','-c:a','copy']
args[args.index('-i'):args.index('-i')]=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
opts=[[],['-vf',"format=yuv420p,lutyuv=u=128:v=128:enable='lt(n,3417)'"]]
outs=[sp.Popen(args+o+[f'start-{k}.mp4'],stdin=sp.PIPE,bufsize=2*sz) for k,o in enumerate(opts)]
for i in range(90):
 e=dev.create_command_encoder()
 frame(i,e)
 dispatch(e,convert,rnd(W,32),rnd(H,16))
 Q.submit([e.finish()])
 x=Q.read_buffer(nv)
 for out in outs:out.stdin.write(x)
for out in outs: out.stdin.close();out.wait()
from verify_grade import scan
for k,o in enumerate(opts):
 xx=scan(Path(f'start-{k}.mp4'))
 print(o,len(xx),np.max(xx),np.mean(xx))
