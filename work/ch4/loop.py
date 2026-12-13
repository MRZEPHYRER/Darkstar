"""The knot is a ruled surface. Raster and depth before it meets the ink."""
class Loop:
 def __init__(self,dev,w,W,H,score,source):
  def target(fmt,samples,sample=False):
   use=w.TextureUsage.RENDER_ATTACHMENT
   if sample:use|=w.TextureUsage.TEXTURE_BINDING
   return dev.create_texture(size=(W,H,1),format=fmt,usage=use,sample_count=samples).create_view()
  self.view=target('rgba8unorm',1,True)
  self.work=target('rgba8unorm',4)
  self.depth=target('depth24plus',4)
  self.pass0=[dict(view=self.work,resolve_target=self.view,clear_value=(0.,0.,0.,0.),load_op='clear',store_op='discard')]
  self.depth0=dict(view=self.depth,depth_clear_value=1.,depth_load_op='clear',depth_store_op='discard')
  s=dev.create_shader_module(code=source)
  self.pipe=dev.create_render_pipeline(layout='auto',
   vertex=dict(module=s,entry_point='make'),
   fragment=dict(module=s,entry_point='light',targets=[dict(format='rgba8unorm')]),
   primitive=dict(topology='triangle-list',front_face='ccw',cull_mode='none'),
   multisample=dict(count=4),
   depth_stencil=dict(format='depth24plus',depth_write_enabled=True,depth_compare='less'))
  self.group=dev.create_bind_group(layout=self.pipe.get_bind_group_layout(0),entries=[dict(binding=0,resource=dict(buffer=score))])
 def issue(self,e,b):
  if not (93.4<=b<=132 or 158<=b<=195.2):return
  r=e.begin_render_pass(color_attachments=self.pass0,depth_stencil_attachment=self.depth0)
  r.set_pipeline(self.pipe)
  r.set_bind_group(0,self.group)
  r.draw(6*640*20)
  r.end()
