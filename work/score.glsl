// A metallic ping that keeps resurfacing on a different ground.
vec3 overprint(vec2 p, vec3 c){
 float w=hit(12.,1.23);
 float answer=hit(9.,1.78);
 float point=1.-exp(-1.56*max(0.,br-12.));
 float n=floor(beat/32.);
 float dir=mod(n,2.)*2.-1.;
 vec2 q=p-vec2(.62*dir,.08*sin(n*13.));
 float r=length(q);
 float rad=.016+.17*point;
 vec3 counter=mix(leaf,Pr,sm(.22,.83,c.g));
 float impact=ga((r-rad)*43.)*w;
 float edge=line(r-rad+cut*.004,.0013);
 float fil=line(r-rad-.012,.00072);
 float burst=inky(r-.054*w)*(1.-inky(length(q+vec2(.016,-.002))-.05*w));
 c=mix(c,counter,.92*edge*w+.52*fil*w);
 c=mix(c,foil(p),impact*.36+burst*w*.77);
 float arc=atan(q.y,q.x);
 float chisels=rul(arc*57./TAU+.21*t,.16,pix*48.)*sm(-.05,.89,sin(arc*2.+n*.72));
 c=mix(c,counter,chisels*sm(.008,.01,r-rad)*sm(.038,.009,r-rad)*w);
 float fall=1.-exp(-2.18*max(0.,br-9.));
 vec2 strip=rot(p+vec2(.41*dir,.07),-.15*dir);
 float g=chisel(strip,.42*fall+.015,.008,.27*dir);
 float offset=sm(.009,.001,abs(strip.x+strip.y*.27*dir+.021));
 float chimeB=(n==5.||n==7.)?.93:.37;
 c=mix(c,counter,answer*chimeB*g);
 c=mix(c,foil(p),offset*answer*chimeB*.49);
 return c;
}
vec3 picture(vec2 p){
 if(beat<32.)return seed(p);
 if(beat<64.)return currents(p);
 if(beat<96.)return plates(p);
 if(beat<128.)return mouth(p);
 vec3 c;
 if(beat<160.)c=eclipse(p);
 else if(beat<192.)c=vellum(p);
 else if(beat<224.)c=offsetPrint(p);
 else c=corona(p);
 if(br>=9.&&br<16.4)c=overprint(p,c);
 return c;
}

