vec3 surface8(vec2 q,float d,float a){
 float s=a*limb8.z;
 vec3 c=abyss8(q,s,d,a);
 float edge=torn(-d,.007);
 if(edge>0.)c=mix(c,curtain8(q,s,d,a),edge);
 c=harmonics8(c,q,s,d);
 if(lace8>0.)c=acoustic8(c,q,s,d);
 c=cymbal8(c,q,s,d);
 return c;
}
vec3 picture(vec2 p){
 measure8();
 vec2 q=channel8(p);
 vec2 k=rot(q-limb8.xy,-limb8.w);
 float r=limb8.z;
 float d=length(k-vec2(0.,r))-r;
 float a=atan(k.x,r-k.y);
 vec3 c=surface8(q,d,a);
 if(abs(a)>2.821)c=mix(c,surface8(q,d,a-TAU*sign(a)),.5*sm(2.821,PI,abs(a)));
 if(b8<4.86){
  // The hairline of the old plate is still visible through the attack.
  float travel=from8(0.,4.8);
  float y=p.y+.011*sin(9.*p.x+192.+.46*b8)+.124*p.x*p.x*travel;
  float cord=sm(.21,.72,abs(p.x))*from8(3.22,.0);
  c=mix(c,leaf,line(y,.00124)*cord);
  float v=sm(-.06,.14,d)*sm(1.26,.002,d);
  float shaft=sin(8.*a-.28*b8)+.78*cos(11.*a+.06*b8);
  float spec=hatch(a-.001*b8,71.,.143,1./max(.2,r+d));
  float aurora=sm(-.147,.96,shaft+.41*cut)*(.47+.62*spec);
  float start=(.706+.284*chord8)*(1.-travel);
  c=mix(c,sunlight8,sat(v*start*(.316+.81*aurora)));
  c+=sunlight8*ga(8.1*d)*.21*start;
 }
 c=fragments8(c,q,d);
 c=mantle8(c,q,d);
 c=firmament8(c,q,d);
 c=resolve8(c,q,d,a);
 c=solo8(c,q,d);
 if(cut8>.0){
  float nick=sm(.43,.75,h(vec2(floor(q.y*130.),floor(b8*9.6))));
  float gap=sm(.15,.0,abs(d));
  c=mix(c,darkstock(p),cut8*(.37+.26*flutter8+.18*nick));
  c=mix(c,ice,nick*strobe8*gap*.55);
  c=mix(c,deep8,nick*tones[9].x*.89);
  c=mix(c,leaf,line(q.y-.023*tones[9].y,.0022)*strobe8);
  c=mix(c,foil(p),line(d,.00184));
 }
 return c;
}
