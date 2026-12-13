"""MSAA plate for the short syllables and later orchestral lines."""
from pathlib import Path
import numpy as np
from ch5v2.brush import Brush
class Ribbons(Brush):
 def __init__(self,dev,w,W,H,score,source):
  path=Path(__file__).parent
  # The common brush pass expects a row per gesture, with beat positions in the first column.
  data=np.load(path/'strokes.npy')
  self.frames=data[:,0]
  self.notes=dev.create_buffer_with_data(data=data,usage=w.BufferUsage.STORAGE)
  def target(n):
   usage=w.TextureUsage.RENDER_ATTACHMENT
   if n==1:usage|=w.TextureUsage.TEXTURE_BINDING
   return dev.create_texture(size=(W,H,1),format='rgba8unorm',usage=usage,sample_count=n).create_view()
  self.view=target(1)
  self.work=target(4)
  self.out=[dict(view=self.work,resolve_target=self.view,clear_value=(0.,0.,0.,0.),load_op='clear',store_op='discard')]
  s=dev.create_shader_module(code=source)
  alpha=dict(src_factor='one',dst_factor='one-minus-src-alpha',operation='add')
  self.pipe=dev.create_render_pipeline(layout='auto',
   vertex=dict(module=s,entry_point='make'),fragment=dict(module=s,entry_point='paint',
     targets=[dict(format='rgba8unorm',blend=dict(color=alpha,alpha=alpha))]),
   primitive=dict(topology='triangle-strip',cull_mode='none'),multisample=dict(count=4))
  self.group=dev.create_bind_group(layout=self.pipe.get_bind_group_layout(0),entries=[
        dict(binding=0,resource=dict(buffer=score)),dict(binding=1,resource=dict(buffer=self.notes))])
 def issue(self,e,f):
  b=(f/60-.424)*2.3-896
  n=int(np.searchsorted(self.frames,b+.018,side='right'))
  start=int(np.searchsorted(self.frames,b-39))
  r=e.begin_render_pass(color_attachments=self.out)
  if b<184.05 and n>start:
   r.set_pipeline(self.pipe)
   r.set_bind_group(0,self.group)
   r.draw(2*257,19*(n-start),0,19*start)
  r.end()
