"""Type animation in the last 5.57 seconds of IX. The decimal is the last light."""
from pathlib import Path
import sys, os
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))

def signature(c,sk,paint,unit):
 # Original geometric lettering on a 100-unit cap-height grid.
 # Origin is the animated point, drawn in the shader rather than in this mask.
 c.save()
 c.translate(1920,804)
 c.scale(unit,unit)
 pen=sk.Paint(Color=paint.getColor(),AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=6.75)
 pen.setStrokeJoin(sk.Paint.kMiter_Join)
 def mark(left,commands):
  path=sk.Path()
  for action,*v in commands:
   getattr(path,{'M':'moveTo','L':'lineTo','C':'cubicTo','Z':'close'}[action])(*v)
  c.save()
  c.translate(left,7.)
  c.drawPath(path,pen)
  c.restore()
 mark(-502,[('M',88,-82),('C',79,-93,66,-99,50,-99),('C',22,-99,1,-78,1,-50),('C',1,-22,22,-1,50,-1),('C',76,-1,96,-20,96,-46),('L',52,-46)])
 mark(-358,[('M',1,0),('L',1,-96.6),('L',36,-96.6),('C',56,-96.6,68,-85.5,68,-68.5),('C',68,-51.5,56,-40.5,36,-40.5),('L',1,-40.5)])
 mark(-251,[('M',-1,-96.6),('L',77,-96.6),('M',38,-96.6),('L',38,0)])
 mark(-97,[('M',51.2,-99.7),('L',10.3,-56.7),('C',4.3,-50.3,1,-42.6,1,-34),('C',1,-15.6,16,-1,34.8,-1),('C',53.8,-1,69,-15.6,69,-34),('C',69,-52.6,53.8,-67,34.8,-67),('C',24.5,-67,15.9,-63,10.3,-56.7)])
 mark(27,[('M',3,-96.6),('L',64,-96.6),('L',29,-58.2),('L',37,-58.2),('C',56,-58.2,68,-47.5,68,-30.5),('C',68,-13,54,-1,34,-1),('C',18,-1,6,-8,0,-20)])
 mark(158,[('M',0,-.3),('L',43,-97),('L',46,-97),('L',89,-.3),('M',17,-36),('L',72,-36)])
 mark(270,[('M',48,-60),('C',42,-67,34,-70,23,-70),('C',11,-70,2,-63,2,-53),('C',2,-30,48,-42,48,-18),('C',48,-7,39,-1,25,-1),('C',14,-1,5,-5,-1,-12)])
 mark(340,[('M',14,-92),('L',14,-19),('C',14,-6,24,1,39,-4),('M',-1,-67),('L',37,-67)])
 mark(404,[('M',1,-69),('L',1,0),('M',1,-38),('C',1,-58,14,-70,34,-70)])
 mark(458,[('M',68,-69),('L',68,0),('M',68,-35.5),('C',68,-55,53,-70,34,-70),('C',15,-70,0,-55,0,-35.5),('C',0,-16,15,-1,34,-1),('C',53,-1,68,-16,68,-35.5),('Z',)])
 c.restore()

def typebed(dev,Q,w):
 from ch3v2.cutouts import sk
 width,height=3840,1608
 surf=sk.Surface.MakeRaster(sk.ImageInfo.Make(width,height,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType))
 c=surf.getCanvas()
 c.clear(sk.ColorBLACK)
 top,meta,sub=[sk.Paint(Color=sk.Color(*rgb),AntiAlias=True) for rgb in ((255,0,0),(0,255,0),(0,0,255))]
 def line(text,name,pt,gap,x,y,paint,align=.5):
  face=sk.Typeface.MakeFromFile('C:/Windows/Fonts/'+name)
  assert face is not None
  font=sk.Font(face,pt)
  font.setSubpixel(True)
  font.setHinting(sk.FontHinting.kNone)
  font.setLinearMetrics(True)
  ids=font.textToGlyphs(text)
  assert all(ids)
  widths=font.getWidths(ids)
  edges=font.getBounds(ids)
  left=edges[0].left()
  right=sum(widths[:-1])+gap*(len(ids)-1)+edges[-1].right()
  x-=left*(1-align)+right*align
  for a,advance in zip(text,widths):
   c.drawString(a,x,y,font,paint)
   x+=advance+gap
 style=os.getenv('PRINT_VARIANT','a')
 def title(tag,x,y):
  line(tag,'MiSans-Regular.otf',39,8.5,x,y,meta)
 def name(tag,x,y):
  line(tag,'GOTHIC.TTF',74,2.05,x,y,sub)
 if style=='a':
  signature(c,sk,top,1.39)
  title('A FILM BY',1920,555)
  for x,label,person in ((1514,'VISUAL SUPERVISION','Mr.Zephyrer'),(2326,'MUSIC & ARRANGEMENT','Taishi')):
   title(label,x,1004)
   name(person,x,1109)
 elif style=='b':
  line('A FILM BY','segoeui.ttf',38,10,1920,518,meta)
  line('GPT 6','segoeuil.ttf',198,17,1879,814,top,1)
  line('3 Astra','segoeuil.ttf',198,17,1961,814,top,0)
  for y,label,person in ((1012,'VISUAL SUPERVISION','Mr.Zephyrer'),(1126,'MUSIC & ARRANGEMENT','Taishi')):
   line(label,'segoeui.ttf',39,6.3,1866,y,meta,1)
   line(person,'segoeuil.ttf',74,3.3,1974,y,sub,0)
 else:
  line('A FILM BY','GOTHIC.TTF',40,9,1920,580,meta)
  line('GPT 6','GOTHIC.TTF',169,21,1880,814,top,1)
  line('3 Astra','GOTHIC.TTF',169,21,1960,814,top,0)
  for x,label,person in ((1530,'VISUAL SUPERVISION','Mr.Zephyrer'),(2310,'MUSIC & ARRANGEMENT','Taishi')):
   line(label,'GOTHIC.TTF',37,7,x,1018,meta)
   line(person,'GOTHIC.TTF',72,3,x,1120,sub)
 layer=np.asarray(surf.makeImageSnapshot())
 tex=dev.create_texture(size=(width,height,1),format='rgba8unorm',usage=w.TextureUsage.TEXTURE_BINDING|w.TextureUsage.COPY_DST)
 Q.write_texture({'texture':tex},layer,{'bytes_per_row':width*4,'rows_per_image':height},(width,height,1))
 return tex.create_view()
def credit(shader,read):
 a='void main(){'
 b='c*=1.-bed.z;'
 assert shader.count(a)==1 and shader.count(b)==1
 return shader.replace(a,read('v3End/point.glsl')+'\n'+a).replace(b,b+'\n if(info.z>654.78)c=typeOut(c,p);')
s=(root/'film.py').read_text('utf8')
needle='  extra.append(answer.view)'
assert s.count(needle)==1
s=s.replace(needle,needle+'\n  extra.append(typebed(dev,Q,w))\n  src=credit(src,read)')
exec(compile(s,str(root/'film.py'),'exec'),dict(__file__=str(root/'film.py'),__name__='__main__',typebed=typebed,credit=credit))
