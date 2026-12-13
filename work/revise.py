from pathlib import Path
def change(name,mods):
 p=Path(__file__).resolve().parent/name
 s=p.read_text(encoding='utf-8-sig')
 for a,b in mods:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf-8')
change('part1.glsl',[
 ('float w=.32+slack*.173;', 'float w=j==0?.32+slack*.173:.51;'),
 ('float part=inky(max(side,s));','if(j==1){side=mix(side,-y+.29+.096*cos(x*4.75+t*.47)+cut*.098,.75);}\n  float part=inky(max(side,s));'),
 ('float inner=length(vec2(x,1.07*dist));','''float aside=1.-ga((br-11.66)*1.22);
 float tear=sm(0.,.49,x)*(.12+.094*sin(.81*t))*aside*bloom;
 float drift=.39*sin((br-11.6)*.228)*flow*bloom;
 float inner=length(vec2(x-drift,dist+.107*aside*bloom));'''),
 ('float ring=inner-.186*flow*bloom-.034*tr;', 'float ring=inner-(.186+.051*aside)*flow*bloom-.029*tr;'),
 ('float cellu=atan(dist,x);','float cellu=atan(dist+.107*aside*bloom,x-drift);'),
 ('float sr=abs(dist)-width+.027+.014*cut;', 'float sr=abs(dist)-width+.027+.014*cut-tear+aside*.027*sin(7.*x+.38*t);'),
 ('sm(.4,.6,incise)*sm(.0,.022,ring)*sm(.2,.025,ring)*.75;', 'sm(.4,.6,incise)*sm(.0,.022,ring)*sm(.2,.025,ring)*.75;') if False else
 ('sm(.2,.025,ring)*.75);', 'sm(.2,.025,ring)*(.68-.64*aside));'),
 ('float m=inner+.015*cut;', 'float m=inner+.015*cut;\n c=mix(c,foil(p),line(sr,.00067)*bloom*aside*.82);'),
 ('c=mix(c,linen,ember(a,.008','c=mix(c,linen,ember(a-vec2(.27*sin((br-11.6)*.228)*flow*bloom,.0),.008')])
change('part2.glsl',[
 ('float imprint=stepper(1.95,1.1);','float imprint=.47*stepper(1.91,.13)+.53*stepper(2.,.89);'),
 ('-.09+.21*sin(t*.36)','-.026+.095*sin(t*.36)'),
 ('.095*sin(u*TAU);','.061*sin(u*TAU);'),
 ('float wave=.034+.068*strike+.032*hi;','float wave=.027+.042*strike+.028*hi;'),
 ('-.035+.061*sin','-.004+.061*sin'),
 ('+.078*sin(x*3.', '+.056*sin(x*3.'),
 ('.023+.051*stepper', '.03+.063*stepper'),
 ('float phase0=.8+.62*sin', 'float phase0=.48+.61*sin')])
