"""One final impression under the silent tail. Raw Skia glyph masks at full master size."""
from pathlib import Path
import numpy as np
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
def typebed(dev,Q,w):
 from ch3v2.cutouts import sk
 width,height=3840,1608
 surf=sk.Surface.MakeRaster(sk.ImageInfo.Make(width,height,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType))
 c=surf.getCanvas()
 c.clear(sk.ColorBLACK)
 white=sk.Paint(Color=sk.Color(255,0,0),AntiAlias=True)
 foil=sk.Paint(Color=sk.Color(0,255,0),AntiAlias=True)
 silver=sk.Paint(Color=sk.Color(0,0,255),AntiAlias=True)
 def font(name,size):
  face=sk.Typeface.MakeFromFile('C:/Windows/Fonts/'+name)
  assert face is not None
  f=sk.Font(face,size)
  f.setSubpixel(True)
  f.setHinting(sk.FontHinting.kNone)
  return f
 def tracked(chunks,x,y,ink=white):
  parts=[]
  for text,f,k in chunks:
   assert all(f.textToGlyphs(text))
   for ch in text:parts.append((ch,f,k))
  x-=.5*(sum(f.measureText(a)+k for a,f,k in parts)-parts[-1][2])
  for a,f,k in parts:
   c.drawString(a,x,y,f,ink)
   x+=f.measureText(a)+k
 def label(txt,x,y,size=56):
  tracked([(txt,font('STSONG.TTF',size),17)],x,y,foil)
 tracked([('DARKSTAR',font('BASKVILL.TTF',74),34)],1920,264,silver)
 label('影像创作',1920,480,55)
 tracked([('GPT 6.3',font('BOD_R.TTF',274),8),(' ',font('BOD_R.TTF',278),17),('Astra',font('BOD_I.TTF',293),4)],1920,770)
 label('视觉风格监督',1510,1115)
 label('作曲与编曲',2330,1115)
 tracked([('Mr.Zephyrer',font('BASKVILL.TTF',106),3)],1510,1263)
 tracked([('Taishi',font('BASKVILL.TTF',106),4)],2330,1263)
 layer=np.asarray(surf.makeImageSnapshot())
 tex=dev.create_texture(size=(width,height,1),format='rgba8unorm',usage=w.TextureUsage.TEXTURE_BINDING|w.TextureUsage.COPY_DST)
 Q.write_texture({'texture':tex},layer,{'bytes_per_row':width*4,'rows_per_image':height},(width,height,1))
 return tex.create_view()
def credit(shader,read):
 a='void main(){'
 b='c*=1.-bed.z;'
 assert shader.count(a)==1 and shader.count(b)==1
 return shader.replace(a,read('revEnd/colophon.glsl')+'\n'+a).replace(b,b+'\n if(info.z>654.78)c=inscription(c,p);')
s=(root/'film.py').read_text('utf8')
needle='  extra.append(answer.view)'
assert s.count(needle)==1
s=s.replace(needle,needle+'\n  extra.append(typebed(dev,Q,w))\n  src=credit(src,read)')
exec(compile(s,str(root/'film.py'),'exec'),dict(__file__=str(root/'film.py'),__name__='__main__',typebed=typebed,credit=credit))

