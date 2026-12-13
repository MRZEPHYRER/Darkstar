"""One geometrical path per pair of notes. Engrave inwards, then answer outwards."""
from pathlib import Path
import numpy as np
class Answer:
 def __init__(self,dev,w,W,H,score,source):
  data=np.load(Path(__file__).with_name('pairs.npy'))
  self.frames=data[:,0]
  self.notes=dev.create_buffer_with_data(data=data,usage=w.BufferUsage.STORAGE)
  def target(n):
   mode=w.TextureUsage.RENDER_ATTACHMENT
   if n==1:mode|=w.TextureUsage.TEXTURE_BINDING
   return dev.create_texture(size=(W,H,1),format='rgba8unorm',usage=mode,sample_count=n).create_view()
  self.view=target(1)
  self.work=target(4)
  self.out=[dict(view=self.work,resolve_target=self.view,clear_value=(0.,0.,0.,0.),load_op='clear',store_op='discard')]
  s=dev.create_shader_module(code=source)
  alpha=dict(src_factor='one',dst_factor='one-minus-src-alpha',operation='add')
  self.pipe=dev.create_render_pipeline(layout='auto',vertex=dict(module=s,entry_point='trace'),fragment=dict(module=s,entry_point='paint',
     targets=[dict(format='rgba8unorm',blend=dict(color=alpha,alpha=alpha))]),
   primitive=dict(topology='triangle-strip',cull_mode='none'),multisample=dict(count=4))
  self.group=dev.create_bind_group(layout=self.pipe.get_bind_group_layout(0),entries=[
        dict(binding=0,resource=dict(buffer=score)),dict(binding=1,resource=dict(buffer=self.notes))])
 def issue(self,e,f):
  b=(f/60-.424)*2.3-1472
  k,j=np.searchsorted(self.frames,[b-10,b+.025])
  r=e.begin_render_pass(color_attachments=self.out)
  r.set_pipeline(self.pipe)
  r.set_bind_group(0,self.group)
  if j>k and b<33.08:
   r.draw(2*257,34*(j-k),0,34*k)
   r.draw(4,36*(j-k),0,2048+36*k)
   r.draw(4,j-k,0,4096+k)
  r.end()

