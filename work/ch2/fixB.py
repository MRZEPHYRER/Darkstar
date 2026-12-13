from pathlib import Path
def rep(file,entries):
 p=Path('work/ch2')/file
 s=p.read_text(encoding='utf-8-sig')
 for a,b in entries:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf-8')
rep('voice.glsl',[('float y=q.y-mid;','mid-=sm(9.,.0,b)*((.063+.069*glide)*sin(b*.236)+.04*sin(.19*b));\n float y=q.y-mid;')])
rep('letters.glsl',[
 ('vec2 curve=d*seg+vec2(.0,.034*sin(PI*seg)*cos(.41*b+float(j)));\n   float distance0=length(a-pre0-curve);','vec2 nrm=normalize(vec2(-d.y,d.x));\n   float distance0=dot(a-pre0,nrm)-.029*sin(PI*seg)*cos(.41*b+float(j));'),
 ('line(distance0,.00135)*sm(draw+.011,draw,seg)*power','line(distance0,.00138)*sm(draw+.011,draw,seg)*power*sm(.06,.11,length(a-pre0))*sm(.028,.049,length(a-q))*step(.001,seg)*step(seg,.999)'),
 ('(.82-.49*twist)','(.91-.29*twist)'),
 ('float aspect=1.-.48*twist;','float aspect=1.-.56*twist;')])
rep('cue.glsl',[('float gate=sm(60.,64.,B+1.32*p.x+.35*cut);','float gate=sm(60.,64.,B+(1.32*p.x+.35*cut)*sm(64.,62.,B));'),
 (' return perforation(p);',''' if(B<92.)return perforation(p);
 if(B<96.){float reveal=sm(92.,96.,B+(p.x+.49*cut)*sin((B-92.)*PI*.25));return mix(perforation(p),wings(p),reveal);}
 return wings(p);''')])
