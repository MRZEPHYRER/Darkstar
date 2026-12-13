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
a=args.parse_args()
W=a.width; H=a.height or int(round(W*1608/3840/2)*2)
audio=r'C:\CloudMusic\Taishi - Darkstar.mp3'
envelopes=np.load('envelopes.npy')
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
im=buf(W*H*4,U.STORAGE|U.COPY_SRC)
uniforms=buf(96,U.UNIFORM|U.COPY_DST)
paper=tex('stock/plate.png')
wrap=dev.create_sampler(address_mode_u='repeat',address_mode_v='repeat',mag_filter='linear',min_filter='linear')
def read(name):return Path(name).read_text('utf-8-sig')
src='\n'.join(read(k) for k in ('pre.glsl','part1.glsl','part2.glsl','score.glsl','post.glsl'))
if a.silver:
 from silver import silver_plate
 src=silver_plate(src)
proc=shader(src,[uniforms,im,paper,wrap])
def frame(i,e):
 t=i/60
 f=np.r_[np.array([W,H,t,(t-.424)*2.3],dtype='f'),envelopes[i]]
 Q.write_buffer(uniforms,0,f)
 dispatch(e,proc,rnd(W,16),rnd(H,16))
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

for i in [0,25,26,45,721,1031,1183,3416,3417,3540,6390]:
 e=dev.create_command_encoder()
 frame(i,e)
 dispatch(e,convert,rnd(W,32),rnd(H,16))
 Q.submit([e.finish()])
 plane=np.frombuffer(Q.read_buffer(nv),np.uint8)[W*H*1:].astype('i2')
 rgb=np.frombuffer(Q.read_buffer(im),np.uint8).reshape(-1,4)
 print(i,'UV:',plane.min(),plane.max(),plane.mean(),'RGB differences',np.max(np.ptp(rgb[:,:3],axis=1)), 'most frequent',np.bincount(plane).argmax())
