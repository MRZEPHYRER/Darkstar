from pathlib import Path
def change(name,mods):
 p=Path(__file__).resolve().parent/name
 s=p.read_text(encoding='utf-8-sig')
 for a,b in mods:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf-8')
change('pre.glsl', [
 ('return hit(0.,2.3)+.65*hit(8.,3.)', '''if(beat<128.)return hit(0.,2.17)+.72*hit(20.,2.85)+.63*hit(22.,2.8)+.81*hit(28.,2.34)+.21*echo.x+.28*echo.y;
 return hit(0.,2.3)+.65*hit(8.,3.)''')])
change('part1.glsl', [
 ('(.36+.4*bow)*ink*wake','(.48+.53*bow)*ink*wake'),
 ('float outburst=ks*ga((r-r0-.08)*6.);','''float outburst=ks*ga((r-r0-.08)*6.);
 c+=vec3(.21,.171,.11)*outburst;
 float trail=ga((r-r0-.041-.115*(1.-burst))*31.)*sm(.19,.49,sin(a*3.-br*.61));
 c=mix(c,ice,trail*burst*sm(-.18,.33,grain.z+bleed.y));'''),
 ('float impulse=tr+hit(12.,2.2)+hit(16.,3.6)+.57*hit(7.,2.3);', 'float impulse=.63*tr+.83*hit(12.,2.2)+.26*hit(16.,3.6)+.61*hit(1.96,2.2)+.45*ev(t-15.95,6.)+.33*ev(t-16.40,6.);'),
 ('float force=.11*impulse+.046*echo.w+.065*bow;', 'float force=.063*impulse+.026*echo.w+.059*bow;'),
 ('float po=.54*sin(.39*t)+.27*cos(.67*t);', 'float po=(.54*sin(.39*t)+.27*cos(.67*t))*sm(0.,3.,br)-.067*sm(3.,0.,br);'),
 ('float n=5.+floor(phase.z*15.);','float n=5.+floor(phase.z*15.);'),
 ('float impulse=.0;','float impulse=.0;'),
 ('float index=ix+3.;','float index=ix+3.;'),
 ('float w=j==0?.32+slack*.173:.51;', 'float w=j==0?.32+slack*.173:.51;'),
 ('float focus=.29*t;','float focus=.29*t;'),
 ('float sr=abs(dist)-width+.027+.014*cut-tear+aside*.027*sin(7.*x+.38*t);', 'float sr=abs(dist)-width+.027+.014*cut-tear+aside*.021*sin(7.*x+.38*t);')])
change('part2.glsl', [
 ('float split=stepper(1.96,.77);', 'float split=.42*stepper(1.928,.125)+.58*stepper(2.03,.62);'),
 ('float span=.19*(.38+.62*twist);','float span=.19;'),
 ('float amount=.14*cr+.34*tension+.038*am+.047*hit(12.,1.9);','float amount=.28*cr+.34*tension+.047*am+.067*hit(12.,1.9);'),
 ('float phaseA=.261*br+phase.w;', 'float phaseA=.261*br+phase.w;'),
 ('float r=length(q);\n vec2 unit','float r=max(length(q),.00001);\n vec2 unit'),
 ('float slip=stepper(1.97,.79);','float slip=stepper(1.97,.79);'),
 ('float a=-.52+.35*slip', 'float a=-.52+.35*slip'),
 ('float ramp0=', 'float ramp0=') if False else
 ('float k=sm(32.,31.28,br);','float k=sm(32.,31.28,br);')])
