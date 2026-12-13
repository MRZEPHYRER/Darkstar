"""MSAA pen. Seven displaced resonant shells with 23 independently swept lines per shell."""
from pathlib import Path
import json
import numpy as np
class Chorus:
 def __init__(self,dev,w,W,H,score,source):
  # Only geometry is needed here. Each chord gets its own azimuth.
  bank=[[i/7.,np.sin(i*3.17+1),np.cos(i*3.79),i] for i in range(7)]
  cues=json.loads((Path(__file__).resolve().parents[1]/'ch7timing/vii-cues.json').read_text('utf-8-sig'))
  for c in cues['events']:
   if c['kind']=='pluck' or c.get('solo') and c['kind']=='voice':
    pitch=(c['hz']-233.)/233. if 'hz' in c else (.1,.88,.61,.94)[c['step']]
    bank.append([c['beat'],pitch,len(bank)-7,1. if len(bank)%2==1 else -1.])
  assert len(bank)==31
  self.notes=dev.create_buffer_with_data(data=np.array(bank,dtype='f'),usage=w.BufferUsage.STORAGE)
  def target(n):
   usage=w.TextureUsage.RENDER_ATTACHMENT
   if n==1:usage|=w.TextureUsage.TEXTURE_BINDING
   return dev.create_texture(size=(W,H,1),format='rgba8unorm',usage=usage,sample_count=n).create_view()
  self.view=target(1)
  self.work=target(4)
  self.out=[dict(view=self.work,resolve_target=self.view,clear_value=(0.,0.,0.,0.),load_op='clear',store_op='discard')]
  s=dev.create_shader_module(code=source)
  alpha=dict(src_factor='one',dst_factor='one-minus-src-alpha',operation='add')
  self.pipe=dev.create_render_pipeline(layout='auto',vertex=dict(module=s,entry_point='make'),fragment=dict(module=s,entry_point='paint',
     targets=[dict(format='rgba8unorm',blend=dict(color=alpha,alpha=alpha))]),
   primitive=dict(topology='triangle-strip',cull_mode='none'),multisample=dict(count=4))
  self.group=dev.create_bind_group(layout=self.pipe.get_bind_group_layout(0),entries=[
        dict(binding=0,resource=dict(buffer=score)),dict(binding=1,resource=dict(buffer=self.notes))])
 def issue(self,e,f):
  r=e.begin_render_pass(color_attachments=self.out)
  r.set_pipeline(self.pipe)
  r.set_bind_group(0,self.group)
  r.draw(2*385,23*7)
  r.end()

