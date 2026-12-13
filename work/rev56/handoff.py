"""Private print script. Only the last few beats of V and opening of VI change."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
def patch(t,old,new):
 assert t.count(old)==1,(t.count(old),old)
 return t.replace(old,new)
def changes(source,second):
 src=patch(source,' scale5=1.48+.66*ramp(96.,121.)+.13*departure;',"""
 scale5=1.48+.66*ramp(96.,121.)+.13*departure;
 if(V>122.33 && V<133.02){
  vec4 hinge56=tones[4]+(beat-info.w)*tones[5];
  R=hinge56.z;
  turn5=hinge56.w+.5*PI;
  P=hinge56.xy+R*vec2(cos(hinge56.w),sin(hinge56.w));
 }""")
 src=patch(src,'vec3 endpaper(',read('rev56/filament.glsl')+'\nvec3 endpaper(')
 src=patch(src,' float front=sm(0.,.11,1.69*leave+x);',''' if(V>124.0)arc=chord56(p-peg,arc);
 float front=sm(0.,.11,1.69*leave+x);''')
 src=patch(src,' float space=.174*leave*sm(.0,-1.15,x);',''' float space=.174*leave*sm(.0,-1.15,x)*(1.-.71*ramp(124.,131.));''')
 src=patch(src,' c=twine(c,p,arc,.00136,front*sm(.002,-.001,x)*lift);',''' c=twine(c,p,arc,.00136,front*sm(.002,-.001,x)*lift);
 c=signal56(c,p,arc,x);''')
 if second:
  src=patch(src,'float raw=mix(-orig,y,in6(.1,10.));','''float raw=mix(-orig,y,in6(.1,10.));
 if(N<5.75)raw=-chord56(old,orig);''')
  src=patch(src,' c=mix(c,leaf,pulse0*ga(raw*144.));',''' c=mix(c,leaf,pulse0*ga(raw*144.));
 c=signal56(c,p,-raw,old.x);''')
  first=src.index(' if(N<5.1){')
  last=src.index(' return c;',first)
  src=src[:first]+""" if(N<4.84){
  vec3 earlier=fifthPlate(p);
  float phase56=N-.66*min(1.38,abs(p.x-peg6.x))+.083*cut;
  // Wash from the shared gold pin out along each edge, keeping only one outline.
  float base56=sm(.0,4.81,N);
  float follow56=sm(.16,3.64,phase56);
  float h56=sm(.04,.68,abs(d));
  float print56=mix(base56,follow56,.47+.32*h56);
  c=mix(earlier,c,print56);
  if(N>=3.43){
   vec3 wet=strokes6(c,p,d);
   c=mix(c,wet,1.-sm(4.09,4.84,N));
  }
 }
"""+src[last:]
  src=patch(src," c=strokes6(c,p,d);\n c=scratch6"," if(N>=4.06)c=mix(c,strokes6(c,p,d),in6(4.06,4.84));\n c=scratch6")
 return src
def read(path):
 return (root/path).read_text('utf-8-sig')
s=read('film.py')
s=patch(s,"'ch6/curves.npy' if a.unvoiced","'rev56/VI.npy' if a.unvoiced")
s=patch(s,"'ch5v2/curves.npy' if a.cascade","'rev56/V.npy' if a.cascade")
s=s.replace(' src=score(src,read)',' src=changes(score(src,read),a.unvoiced)',1)
exec(compile(s,str(root/'film.py'),'exec'),dict(__file__=str(root/'film.py'),__name__='__main__',changes=changes))

