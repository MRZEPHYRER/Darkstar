from pathlib import Path
def fix(file,changes):
 p=Path(__file__).parent/file
 s=p.read_text(encoding='utf-8-sig')
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf-8')
fix('rest.glsl',[
 ('5.42+rank*5.1','4.23+rank*4.08'),
 ('float tall=(.043+.086*noise0+.034*fly+.048*accent+.035*step0+.019*ripple)/(1.+rank*.94);','float tall=(.039+.076*noise0+.023*fly+.031*accent+.024*step0+.016*ripple)/(1.+rank*.97);'),
 ('float offset=.077+.056*noise0+.025*ripple+.018*step0+rank*.21+.017*fly;', 'float offset=.079+.035*noise0+.021*ripple+.011*step0+rank*.191+.028*fly+.075*accent;'),
 ('float narrow=.234+.138*noise0;', 'float narrow=.167+.126*noise0;'),
 ('v.x-=.16*tall;', 'v.x-=.018*tall;'),
 ('v.x-=.09*v.y;', 'v.x-=.023*v.y;'),
 ('(.16*sin(roll*3.62+1.8*noise0)+.41*roll+.084*Chop*sin(roll*3.91))','(.135*sin(roll*3.62+1.8*noise0)+.20*roll+.047*Chop*sin(roll*3.91))'),
 ('float tips=.88+noise0*.12;', 'float tips=.998;'),
 ('float off=.054+.184*drift+.095*ebb;', 'float off=.156+.158*drift+.058*ebb;'),
 ('float len=(.061+.147*apex+.028*pressure)*fade;', 'float len=(.057+.099*apex+.015*pressure)*fade;'),
 ('vec2 v=vec2(xx-off,yy-.083*fade);','vec2 v=vec2(xx-off,yy-1.24*len);'),
 ('rot(v,.68-.47*drift)','rot(v,.43-.27*drift)'),
 ('v+vec2(-.51*len,.92*len),.12*len','v+vec2(.34*len,1.17*len),.128*len'),
 ('float carrier=(.26*sin(.29*b)*fade-.276*sm(19.,32.,b));','float carrier=(.073*sin(.29*b)*fade-.276*sm(19.,32.,b));'),
 ('float offset=.079', 'float offset=.079'),
 ('.39*spread','.27*spread'),('.48*open','.29*open')])
fix('cue.glsl', [('if(B<126.4)', 'if(B<126.94)'), ('float z=sm(126.59,128.32,B);', 'float z=sm(127.12,128.62,B);'), ('sm(126.46,127.05,B)', 'sm(126.94,127.53,B)'),
 ('float z=sm(158.,161.6,B+.84*sin(.86*(B-158.))*p.x);','float z=sm(158.,161.6,B+(.79*p.x+.43*cut)*sin(PI*(B-158.)/3.6));')])
fix('voice.glsl',[('float gate=','float gate=') ] if False else [('.044', '.044')] if False else [('float r=radius+.012*cut+.0011*grain.y;', 'float r=radius+.012*cut+.0011*grain.y;')])
