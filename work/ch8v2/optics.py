"""Develop the plate after the drum release. Keep the unexposed frames lossless."""
class Optics:
 def __init__(self,W,H,src,out,uniforms,buf,U,shader,read,dispatch):
  self.src,self.out,self.n,self.dispatch=src,out,W*H*4,dispatch
  x,y=(W+3)//4,(H+3)//4
  def field():return buf(x*y*16,U.STORAGE)
  small,tmp,core,wide=field(),field(),field(),field()
  dims=f'const W={W};const H={H};const X={x};const Y={y};\n'
  self.passes=[]
  def add(code,bind,w=x,h=y):
   self.passes.append((shader(dims+code,bind),(w+15)//16,(h+15)//16))
  add(read('ch8v2/down.wgsl'),[src,small])
  blur=read('ch8v2/blur.wgsl')
  for start,finish,sx,sy in [(small,core,.0056,.0056),(core,wide,.037,.023)]:
   for v,a,b,s in [(0,start,tmp,sx),(1,tmp,finish,sy)]:
    sigma=max(.76,s*H/4.)
    radius=round(2.95*sigma)
    add(blur.replace('DIRECTION',[ '1,0','0,1' ][v]).replace('RADIUS',str(radius)).replace('VARIANCE',str(2*sigma*sigma)),[a,b])
  add(read('ch8v2/print.wgsl'),[uniforms,src,core,wide,out],W,H)

 def issue(self,encoder,i):
  if 36756<=i<38012:
   for op in self.passes:self.dispatch(encoder,*op)
  else:
   encoder.copy_buffer_to_buffer(self.src,0,self.out,0,self.n)

