// A wedge opens in the ring before it opens in the plate.
// white: exposed paper, black: lost ink, z: edge, w: unaligned plate.
vec4 fault7(inout vec2 q,vec2 p){
 float f=sm(.07,1.,fracture);
 if(f<.003)return vec4(0.);
 float plate0=slot>.5?part:floor(tones[7].y/8.);
 float key=mod(plate0,4.);
 float phase0=.154*v7+plate0;
 float phase1=slot>.5?age7:v7-tones[7].y;
 float v=sin(plate0+1.);
 float variant=drive*sm(.08,.33,age7);
 vec2 z=p-ctr;
 float a=atan(z.y,z.x);
 float r=length(z);
 vec2 radial=z/max(r,.002);
 float d=r-rad;
 float die=0.,w=0.,line0=0.,bleed0=0.;
 if(slot==0.||key<.5||key>2.5){
  // Thin and thick sectors separate along different radii, like an exploded engraving.
  float speed=.008*phase1;
  float n=slot==0.?37.:59.;
  float theta=(a/TAU+speed)*n+phase0*.038+rad*.08;
  float lane=floor(theta);
  float t0=h(vec2(lane,plate0*.17+.306));
  float t1=h(vec2(lane,.617+plate0));
  float slat=sm(.24,.573,t0);
  float middle=sm(.025,.19,r);
  float shock=f*middle;
  float displace=shock*slat*((t1-.5)*.346+.067+.04*sin(phase1*3.4));
  q+=radial*displace+.17*displace*vec2(-radial.y,radial.x);
  float edge=cell(theta)*TAU*r/n;
  float trace=sm(.0,.14,abs(displace));
  float distance0=sm(.016,.11,d+.13)*sm(.839,.13,d);
  line0=line(edge,.00143)*trace*distance0;
  bleed0=trace*distance0*sm(.44,.71,t0);
  die=sm(.861,.968,t0)*shock*distance0;
  w=sm(.81,.94,t1)*shock*distance0;
 }
 if(slot>.5&&drive>.5){
  // Coarse digital blocks and a comb of missing strips.
  float axis=.008;
  if(key==1.)axis=1.576+.133*v;
  if(key==2.)axis=-.47+.21*v;
  if(key==3.)axis=.221+.069*v;
  vec2 b=rot(p,axis);
  float climb=age7*(.51+.47*v);
  float u=b.y*16.+climb;
  float sheet=floor(u);
  float b0=h(vec2(sheet,part+.658));
  float b1=h(vec2(sheet+3.83,.57+part));
  float hinge0=sin(age7*3.5+b1*2.)*.049;
  float sta=h(vec2(floor(b.y*148.),part+.157));
  float band=sm(.24,.67,b0);
  float shift=(b1-.5)*.645*band+.35*hinge0;
  float gate=sm(.22,.57,b1);
  float short0=sm(.23,.77,b0)*sm(.94,.73,b1)*sm(.05,.2,age7);
  float offset=shift*(.67+.33*sm(.19,.81,sta))*f;
  float splitter=cell(u)/16.;
  float outerEdge=sm(.002,.074,abs(offset));
  float down=.175*strip7(b.x,19.,part+.153);
  q+=rot(vec2(offset,down*short0+hinge0*.5)*(.74+.19*age7),-axis)*(.46+.54*sm(.016,.14,length(p-body7.xy)));
  line0=max(line0,line(splitter,.00119)*outerEdge);
  float gain=sm(.14,.76,age7)*sm(2.3,1.83,age7);
  float grab=sm(.54,.72,b0)*sm(.11,.36,abs(b.x-b1+.49));
  w=max(w,sm(.65,.82,b0)*sm(.34,.5,b1)*f*gain*.787);
  die=max(die,grab*sm(.46,.22,b1)*f);
  bleed0=max(bleed0,outerEdge*f*(.236+.76*gate));
 }
 return vec4(w,die,line0,bleed0);
}
vec3 faultInk7(vec3 c,vec2 q,vec2 p,vec4 fault){
 if(fracture<.016)return c;
 float fog0=chalk();
 float comb=hatch(p.y+.17*p.x*drive,113.,.097,1.);
 float y=dot(c,vec3(.25,.655,.095));
 vec3 inverse=mix(linen,midnight,sm(.19,.83,y));
 vec3 band=mix(ultra,ice,sm(.23,.76,fog0)+comb*.26);
 c=mix(c,band,fault.w*(.159+.256*comb));
 c=mix(c,inverse,sat(fault.x*(.74+.251*fog0)));
 c=mix(c,darkstock(p),fault.y*.98);
 c=mix(c,foil(p),fault.z*.89);
 return c;
}
// The last eight short answers gradually lose their overprint,
// until at 551.98 seconds even the figure is taken away.
vec3 staccato7(vec2 p,vec2 q,float d,float phase0){
 float cloud=chalk();
 float rise=rise7(189.31,192.17);
 float tail=rise7(183.98,185.8);
 float last=slot>=29.?1.:0.;
 float r=length(q-ctr);
 float echo0=sm(-.009,.26,age7);
 float crown=sm(.127,.005,abs(d));
 float flake=talc();
 float air7=last>.1?.21+.58*rise:1.;
 float ring=r-(.025+.195*(1.-exp(-2.3*tones[7].x)));
 float fluted=.14*ga(9.*d)+.29*ga(46.*d);
 vec3 c=darkstock(p)*.91;
 if(slot==27.){
  float breath7=sm(.61,.0,age7);
  return c*.29+leaf*line(p.y+.061*sin(p.x*5.7-.352*v7),.0016)*sm(.75,.0,abs(p.x))*breath7;
 }
 c=mix(c,midnight,crown*(.21+.52*cloud)*air7);
 c=mix(c,ultra,fluted*air7);
 float fall=relief(d-.012*age7+.011*sin(4.*phase0+.37*v7),76.,.142,1.);
 c=mix(c,ice,crown*fall*(.21+.52*cloud)*air7);
 c=mix(c,leaf,line(d,.00137)*(.31+.51*cloud)*air7);
 c=mix(c,ice,flake*sm(.177,.008,abs(d))*.32);
 c=mix(c,foil(q),line(ring,.00158)*sm(1.26,.0,tones[7].x));
 c=shell7(c,q,d,(.87+.11*la7)*(1.-.33*last));
 c=mix(c,leaf,line(p.y+.011*sin(9.*p.x+v7),.00095)*rise*sm(.18,.75,abs(p.x)));
 float f=sm(.19,.84,sin(7.*phase0+.5*v7)+.32*cut);
 c=mix(c,ice,rise*ga(7.7*d)*(.13+.47*f)*cloud);
 c=solo7(c,p,q,d);
 return c;
}
vec3 picture(vec2 p){
 conduct7();
 vec2 q=slips7(p);
 vec4 fault=fault7(q,p);
 vec2 delta=q-ctr;
 float d=length(delta)-rad;
 float phi=atan(delta.y,delta.x);
 if(slot>=17.&&drive<.5)return staccato7(p,q,d,phi);
 float sd=relief7(q,d);
 vec3 c=aureole7(q,sd,phi);
 c=shellScore7(c,q,sd,phi);
 c=inner7(c,q,sd,phi,chant);
 c=shell7(c,q,d,(.052+.83*sm(-.091,.021,d))*(1.-chant)+chant*.559*sm(.013,-.17,sd));
 c=profile7(c,q,sd);
 if(slot==0.)c=lens7(c,q);
 c=solo7(c,p,q,sd);
 c=shear7(c,p,q,sd,phi);
 c=faultInk7(c,q,p,fault);
 // The white-noise replies are the same fragmented film exposed through its negative.
 if(bleach>.001){
  float l=dot(c,vec3(.21,.71,.08));
  float nib=chalk();
  float comb=hatch(q.x*.21+p.y,167.,.148,1.);
  vec3 photo=mix(night7,snow(p),sm(.416,.098,l+.072*cut));
  float sheet=h(vec2(floor(p.y*34.),slot));
  photo=mix(photo,cobalt,sm(.73,.93,sheet)*(.23+.52*comb));
  photo=mix(photo,leaf,fault.z);
  float win=sm(.11,.56,abs(d)+.15*cut);
  c=mix(c,photo,bleach*(.82+.158*win));
 }
 return c;
}
