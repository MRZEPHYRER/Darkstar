vec3 picture(vec2 p){
 pulseScore();
 if(B<-.59)return corona(p);
 if(B<0.)return mix(corona(p),shell(p),sm(-.59,0.,B));
 if(B<28.)return shell(p);
 if(B<32.9){float gate=sm(28.,32.9,B+.61*p.x+.21*cut);return mix(shell(p),bellows(p),gate);}
 if(B<59.)return bellows(p);
 if(B<64.08){
  float gate=sm(60.,64.,B+(1.32*p.x+.35*cut)*sm(64.,62.,B));
  return mix(bellows(p),perforation(p),gate);
 }
 if(B<92.)return perforation(p);
 if(B<96.){float reveal=sm(92.,96.,B+(p.x+.49*cut)*sin((B-92.)*PI*.25));return mix(perforation(p),wings(p),reveal);}
 if(B<126.94)return wings(p);
 if(B<128.7){
  float z=sm(127.12,128.62,B);
  float sweep=length(p-vec2(1.07,.375))-.697-1.93*z+cut*.076;
  float curtain=sm(.032,-.013,sweep)*sm(126.94,127.53,B);
  return mix(wings(p),responso(p),curtain);
 }
 if(B<158.)return responso(p);
 if(B<161.6){
  float z=sm(158.,161.6,B+(.79*p.x+.43*cut)*sin(PI*(B-158.)/3.6));
  return mix(responso(p),evensong(p),z);
 }
 return evensong(p);
}
