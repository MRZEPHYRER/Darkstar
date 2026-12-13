from pathlib import Path
import sys,struct,os,argparse,subprocess as sp,time,math
from collections import deque
root=Path(__file__).resolve().parent
os.chdir(root)
sys.path.insert(0,str(root/'packages'))
import wgpu as w, numpy as np
from PIL import Image,ImageDraw
args=argparse.ArgumentParser()
args.add_argument('--width',type=int,default=960)
args.add_argument('--height',type=int)
args.add_argument('--stills',type=str)
args.add_argument('--name',type=str,default='check')
args.add_argument('--cols',type=int,default=3)
args.add_argument('--thumb',type=int,default=530)
args.add_argument('--solo',action='store_true')
args.add_argument('--start',type=int,default=0)
args.add_argument('--end',type=int,default=6704)
args.add_argument('--output',type=str)
args.add_argument('--test',action='store_true')
args.add_argument('--cq',type=int,default=16)
args.add_argument('--preset',default='p5')
args.add_argument('--skip',type=int,default=1)
args.add_argument('--silver', action='store_true',help='Alternate monochrome print with selectively registered gold. Use the original full-length soundtrack.')
args.add_argument('--signal', action='store_true',help='Chapter II and the overlap at the end of chapter I; absolute timeline.')
args.add_argument('--hymn', action='store_true',help='Chapter III, after the last string of Signal.')
args.add_argument('--human', action='store_true',help='Chapter III v2, articulated cut paper figures.')
args.add_argument('--orbit', action='store_true',help='Chapter IV. Orbit. Uses the revised Chapter III human plate.')
args.add_argument('--beyond', action='store_true',help='Chapter V. Beyond. The first four plates remain available independently.')
args.add_argument('--cascade', action='store_true',help='Chapter V, second print. Individual note paths on a growing dark star.')
args.add_argument('--unvoiced', action='store_true',help='Chapter VI. Unvoiced. Begin on the closing plate of Beyond v2.')
args.add_argument('--suspend', action='store_true',help='Second ending of VI, leave the silver exposure open until the supersaw.')
args.add_argument('--theophany', action='store_true',help='Chapter VII. Theophany. Absolute timeline at 60 fps.')
args.add_argument('--plenitude', action='store_true',help='Chapter VIII. Plenitude. Absolute timeline at 60 fps.')
args.add_argument('--afterglow', action='store_true',help='Chapter VIII, second print with a still spine and optical decay.')
args.add_argument('--echo',action='store_true',help='Chapter IX. Echo. Final answering voice.')
a=args.parse_args()
if a.echo:a.plenitude=True
if a.afterglow:a.plenitude=True
if a.suspend:a.unvoiced=True
if a.theophany or a.plenitude:a.human=True
if a.unvoiced:a.cascade=True
if a.orbit or a.beyond or a.cascade:a.human=True
if a.human:a.hymn=True
W=a.width; H=a.height or int(round(W*1608/3840/2)*2)
audio=r'C:\CloudMusic\Taishi - Darkstar.mp3'
envelopes=np.load('ch9/curves.npy' if a.echo else 'ch8v2/curves.npy' if a.afterglow else 'ch8/curves.npy' if a.plenitude else 'ch7/curves.npy' if a.theophany else 'ch6/curves.npy' if a.unvoiced else 'ch5v2/curves.npy' if a.cascade else 'ch5/curves.npy' if a.beyond else 'ch4/curves.npy' if a.orbit else 'ch3/curves.npy' if a.hymn else 'ch2/curves.npy' if a.signal else 'envelopes.npy')
adapter=next(x for x in w.gpu.enumerate_adapters_sync() if x.info['backend_type']=='Vulkan' and x.info['adapter_type']=='DiscreteGPU')
print(adapter.info['device'],W,H,flush=True)
dev=adapter.request_device_sync()
Q=dev.queue
U=w.BufferUsage
def buf(size,Usage):return dev.create_buffer(size=size,usage=Usage)
def tex(path):
 img=np.asarray(Image.open(path).convert('RGBA'))
 h,n,_=img.shape
 tex=dev.create_texture(size=(n,h,1),format='rgba8unorm',usage=w.TextureUsage.TEXTURE_BINDING|w.TextureUsage.COPY_DST)
 Q.write_texture({'texture':tex},img,{'bytes_per_row':n*4,'rows_per_image':h},(n,h,1))
 return tex.create_view()
def shader(src,inputs):
 mod=dev.create_shader_module(label="compute",code=src)
 pipe=dev.create_compute_pipeline(layout='auto',compute={'module':mod,'entry_point':'main'})
 group=dev.create_bind_group(layout=pipe.get_bind_group_layout(0),entries=[{'binding':i,'resource':({'buffer':v} if isinstance(v,w.GPUBuffer) else v)} for i,v in enumerate(inputs)])
 return pipe,group
def rnd(x,d):return (x+d-1)//d
def dispatch(e,p,n,m):
 pass_=e.begin_compute_pass()
 pass_.set_pipeline(p[0])
 pass_.set_bind_group(0,p[1])
 pass_.dispatch_workgroups(n,m,1)
 pass_.end()
im=buf(W*H*4,U.STORAGE|U.COPY_SRC|U.COPY_DST)
uniforms=buf(16+4*envelopes.shape[1]+(32 if a.human else 0),U.UNIFORM|U.COPY_DST)
paper=tex('stock/plate.png')
wrap=dev.create_sampler(address_mode_u='repeat',address_mode_v='repeat',mag_filter='linear',min_filter='linear')
def read(name):return Path(name).read_text('utf-8-sig')
src='\n'.join(read(k) for k in ('pre.glsl','part1.glsl','part2.glsl','score.glsl','post.glsl'))
extra=[]
if a.human:
 if a.echo:
  from ch9.plate import score,Atlas
 elif a.afterglow:
  from ch8v2.plate import score,Atlas
 elif a.plenitude:
  from ch8.plate import score,Atlas
 elif a.theophany:
  from ch7.plate import score,Atlas
 elif a.suspend:
  from ch7.suspend import score,Atlas
 elif a.unvoiced:
  from ch6.plate import score,Atlas
 elif a.cascade:
  from ch5v2.plate import score,Atlas
 elif a.beyond:
  from ch5.plate import score,Atlas
 elif a.orbit:
  from ch4.plate import score,Atlas
 else:
  from ch3v2.plate import score,Atlas
 src=score(src,read)
 bodies=Atlas(dev,w)
 extra=[bodies.texture.create_view()]
 if a.plenitude:
  from ch8.sweep import Sweep
  aurora=Sweep(dev,w,W,H,uniforms,read('ch8/sweep.wgsl'))
  extra.append(aurora.view)
 if a.echo:
  from ch9.answer import Answer
  answer=Answer(dev,w,W,H,uniforms,read('ch9/answer.wgsl'))
  extra.append(answer.view)
 if a.theophany:
  from ch7.chorus import Chorus
  corona=Chorus(dev,w,W,H,uniforms,read('ch7/chorus.wgsl'))
  extra.append(corona.view)
 if a.cascade:
  from ch5v2.brush import Brush
  brush=Brush(dev,w,W,H,uniforms,read('ch5v2/brush.wgsl'))
  extra.append(brush.view)
 if a.unvoiced:
  from ch6.ribbons import Ribbons
  winds=Ribbons(dev,w,W,H,uniforms,read('ch6/ribbons.wgsl'))
  extra.append(winds.view)
 if a.orbit:
  from ch4.loop import Loop
  silk=Loop(dev,w,W,H,uniforms,read('ch4/loop.wgsl'))
  extra.append(silk.view)
elif a.hymn:
 from ch3.hymn import score
 src=score(src,read)
elif a.signal:
 from ch2.signalprint import score
 src=score(src,read)
elif a.silver:
 from silver import silver_plate
 src=silver_plate(src)
plate=im
if a.afterglow:
 from ch8v2.optics import Optics
 plate=buf(W*H*4,U.STORAGE|U.COPY_SRC)
 veil=Optics(W,H,plate,im,uniforms,buf,U,shader,read,dispatch)
proc=shader(src,[uniforms,plate,paper,wrap]+extra)
def frame(i,e):
 t=i/60
 f=np.r_[np.array([W,H,t,(t-.424)*2.3],dtype='f'),envelopes[i]]
 if a.human:f=np.append(f,bodies.upload(Q,f[3]-448.,envelopes[i,25:28]))
 Q.write_buffer(uniforms,0,f)
 if a.cascade and (not a.unvoiced or i<23560):brush.issue(e,i)
 if a.unvoiced:winds.issue(e,i)
 if a.theophany:corona.issue(e,i)
 if a.plenitude and (not a.echo or i<38512):aurora.issue(e,i)
 if a.echo:answer.issue(e,i)
 if a.orbit:silk.issue(e,float(f[3]-544.))
 dispatch(e,proc,rnd(W,16),rnd(H,16))
 if a.afterglow:veil.issue(e,i)
if a.stills:
 ns=[round(60*float(t)) for t in a.stills.split(',')]
 tw=a.thumb;th=round(H*tw/W)
 mont=Image.new('RGB',(tw*a.cols,(th+20)*rnd(len(ns),a.cols)),(34,34,34))
 pen=ImageDraw.Draw(mont)
 for i,k in enumerate(ns):
  e=dev.create_command_encoder()
  frame(k,e)
  Q.submit([e.finish()])
  b=Q.read_buffer(im)
  sub=Image.frombytes('RGBA',(W,H),bytes(b)).convert('RGB')
  if a.solo:sub.save('%s-%04d.png'%(a.name,k))
  x=i%a.cols*tw;y=i//a.cols*(th+20)
  mont.paste(sub.resize((tw,th), Image.Resampling.LANCZOS),(x,y))
  pen.text((x+3,y+th+2),'%07.3f s'%(k/60),'white')
 mont.save(a.name+'.jpg',quality=96,subsampling=0)
 sys.exit()
sz=int(W*H*1.5)
assert sz%4==0 and W%8==0
nv=buf(sz,U.STORAGE|U.COPY_SRC)
convert=shader(read('nv12.glsl').replace('XX',str(W)).replace('YY',str(H)),[im,nv])
if a.output:
 dur=(a.end-a.start)/60
 cmd=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','nv12','-s',str(W)+'x'+str(H),'-r',str(60//a.skip),'-i','pipe:0',
  '-ss',str(a.start/60),'-t',str(dur),'-i',audio,'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-c:v','h264_nvenc','-preset',a.preset,'-tune','hq','-rc','vbr','-cq',str(a.cq),'-b:v','0','-profile:v','high','-bf','3','-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
  '-c:a','aac','-b:a','320k','-af',f'afade=t=out:st={dur-.018}:d=0.018','-metadata','title=Darkstar   /   I. The Silent Body','-metadata','comment=Music by Taishi - Darkstar | Chapter I | 00:00.000 - 01:51.733','-movflags','+faststart',a.output]
 if a.signal or a.hymn:
  assert a.skip==1
  cmd[cmd.index('-i'):cmd.index('-i')]=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
  cmd[cmd.index('-ss'):cmd.index('-c:v')]=['-map','0:v:0','-an']
  cmd[cmd.index('-c:a'):cmd.index('-movflags')]=['-force_key_frames','expr:eq(n,109)','-forced-idr','1'] if a.start==6595 else []
  cmd[cmd.index('-movflags'):cmd.index('-movflags')]=['-movie_timescale','15360']
 elif a.silver:
  assert a.start==0 and a.end==6704 and a.skip==1
  cmd[cmd.index('-ss'):cmd.index('-map')]=['-i','../outputs/Darkstar-I-Silence.mp4']
  cmd[cmd.index('-c:a'):cmd.index('-metadata')]=['-force_key_frames','56.950','-forced-idr','1','-c:a','copy']
  # The raw NV12 is already BT.709. Tag both ends to prevent an implicit FFmpeg rematrix.
  cmd[cmd.index('-i'):cmd.index('-i')]=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
  cmd[cmd.index('-y')]='-n'
 out=sp.Popen(cmd,stdin=sp.PIPE,bufsize=sz*2)
def push(b):
 if a.output:out.stdin.write(b)
def get(q):
 b,f=q.popleft()
 f.sync_wait()
 push(b.read_mapped(copy=False))
 b.unmap()
 return b
q=deque()
start=time.perf_counter()
for j,i in enumerate(range(a.start,a.end,a.skip)):
 b=get(q) if len(q)>=4 else buf(sz,U.MAP_READ|U.COPY_DST)
 e=dev.create_command_encoder()
 frame(i,e)
 dispatch(e,convert,rnd(W,32),rnd(H,16))
 e.copy_buffer_to_buffer(nv,0,b,0,sz)
 Q.submit([e.finish()])
 q.append((b,b.map_async(w.MapMode.READ)))
 if j%180==0 or j==60:
  dt=time.perf_counter()-start
  print(i,'/',a.end,'%.1fs %.1ffps'%(dt,j/dt),flush=True)
while q:get(q)
if a.output:
 out.stdin.close()
 assert out.wait()==0
print('done',round(time.perf_counter()-start,2),flush=True)


