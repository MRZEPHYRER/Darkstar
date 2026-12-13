// A silver eclipse around the colophon. The pin is still the final syllable.
layout(set=0,binding=7) uniform texture2D letters;
vec3 inscription(vec3 previous,vec2 p){
 float time=info.z-654.796;
 float fade=1.-sm(4.758,5.397,time);
 float travel=1.-exp(-.93*max(time,0.));
 float x=p.x;
 float y=p.y;
 float radius=length(p);
 float a=atan(y,x);
 float dust=sm(.23,.52,grain.y*.82+bleed.x*.42+.24*grain.z+.26*cut);
 float foil0=sm(-.253,.26,cut+.23*grain.x+.21*bleed.y+.096);
 vec3 foilInk=mix(vec3(.82,.625,.336),vec3(1.,.918,.688),foil0);
 vec3 lunar=vec3(.767,.795,.863);
 vec3 lamp=vec3(1.,.975,.906);
 vec3 ink=mix(vec3(.013,.013,.021),vec3(.043,.046,.069),foil0*.72);
 float align=sm(.04,1.39,time);
 float R=.708-.065*travel;
 float wd=radius-R;
 float edge=wd+.0047*cut;
 float tide=.078*sin(4.*a+1.3-.151*time)+.021*cos(8.*a+time*.26);
 float arc0=wd-.14-.054*cos(3.*a-.27*time)+.7*tide;
 float body0=sm(-.014,.065,wd);
 float glint=sm(-.21,.876,.62*sin(2.*a+.58-.15*time)+.62*cut+.336+.22*grain.x);
 float thin=sm(.308,.003,abs(wd));
 float plume=sm(.47,.045,abs(arc0+.24*cut));
 float ribs=hatch(arc0+.011*wd*sin(141.*a+.166*time)+.018*wd*cut+.23*wd*sin(5.*a-.34*time),119.,.096,1.13);
 float engrave=hatch(wd+.018*sin(6.*a+.28*time)+.009*tide+.012*cut,95.,.178,1.);
 float spokes=hatch(a+.004*time,115.,.122,1./max(.18,radius));
 vec3 c=ink;
 vec3 midnight0=vec3(.053,.079,.201);
 float exposure=sm(.36,1.27,time+.3*glint);
 vec3 ash=mix(midnight0,lunar,glint*.48+.1*foil0);
 vec3 twilight=mix(c,ash,plume*body0*(.14+.36*ribs+.076*spokes));
 twilight=mix(twilight,lunar,thin*engrave*(.115+.25*glint)*(.44+.56*body0));
 twilight=mix(twilight,lunar,dust*plume*(.12+.26*body0));
 twilight=mix(twilight,foilInk,line(wd+.027,.00077)*(.32+.44*glint));
 twilight=mix(twilight,lamp,line(edge,.00138)*(.34+.46*glint));
 twilight=mix(twilight,lunar,line(wd-.015,.00066)*glint*.55);
 twilight+=lamp*ga(45.*wd)*glint*.108;
 c=mix(c,twilight,exposure);
 // The two ends of the last filament unfurl in the same direction as her hair.
 float outer=sm(.486,.743,abs(x));
 float amp=sm(.0,.398,abs(x)-.526);
 float tether=sm(.02,.82,time)*sm(.56,1.21,time+.21*abs(x));
 for(int i=0;i<3;i++){
  float j=float(i)-1.;
  float w=y-.082+(.16+.062*j)*sin(6.13*x+.611*j-.14*time)*amp+.132*j*amp;
  float breadth=.022+.083*amp;
  float flow=sm(breadth,.0,abs(w));
  float stroke=relief(w+.0033*time,128.+12.*j,.137,1.);
  c=mix(c,lunar,flow*stroke*outer*tether*(.266+.20*foil0));
  c=mix(c,i==1?foilInk:lunar,line(w,.00087)*outer*tether*(i==1?.86:.34));
 }
 // This is the same point as the end of the film. The rule grows out of it.
 vec2 k=p-vec2(0.,.085*align);
 float v=length(k);
 float thread=sm(.013,1.46,time);
 float gate=sm(.63*thread+.008,.60*thread-.008,abs(k.x));
 float pen=sm(.056,.213,abs(k.x))*sm(.48,.19,abs(k.x));
 c=mix(c,foilInk,line(k.y,.00087)*gate*sm(.032,.046,abs(k.x))*(.27+.62*pen));
 c=mix(c,lunar,line(v-.030,.00082)*thread*.56);
 c=mix(c,foilInk,line(v-.017,.00104)*thread);
 c=mix(c,foilInk,line(v-.007,.00054)*thread);
 c+=.17*foilInk*ga(v*63.);
 c=mix(c,lamp,ember(k,.0038));
 c+=grain.x*.051+grain.y*.027+bleed.z*.009;
 // Ink comes in on cotton grain, with no motion of the letterforms.
 vec2 uv=p*vec2(1608./3840.,1.)+.5;
 vec3 atlas=textureLod(sampler2D(letters,smp),uv,0.).rgb;
 float delay=.21*abs(x)+.12*cut+.043*grain.y;
 float late=sm(.063,.117,y);
 float imprint=sm(.25,1.04,time-.34*late-delay);
 float heading=sm(.02,.89,time-delay);
 c=mix(c,lunar,atlas.b*heading);
 c=mix(c,foilInk,atlas.g*imprint);
 c=mix(c,mix(lamp,vec3(.969,.958,.917),late),atlas.r*imprint);
 return mix(previous,c,sm(.0,.5,time))*fade;
}
