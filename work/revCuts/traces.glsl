// IV. Open engraved lines. Keep the same note register, axis, attack,
// bend and release as the old plate, with no enclosed pointed shapes.
// The pitch controls both the reach and the spacing of the filaments.
vec3 feather(vec2 p,vec3 c,float j,float g,float pos,float note,float age,float amp,float rev,float weight){
 float count=mod(g,2.)<.5?5.:6.;
 float x=(j/(count-1.)-.5);
 float local=.07*sin(.32*B+j)+.16*note;
 float theta=x*1.85+local+.31*rev+.12*sin(.45*pos+.41*j)-.77+.16*sin(.43*g);
 vec2 origin=vec2(-.48+.31*sin(.11*B),.32-.26*rev);
 vec2 q=rot(p-origin,-theta);
 float grow=sm(-.02,.44,age);
 float flick=mark(age+.025,.07,2.);
 float span=(.76+.60*(.42+note)+.16*rev+.094*flick+.16*amp);
 float len=span*grow;
 if(len<.002||weight<.002||q.x<.0||q.x>1.31*len)return c;
 float s=q.x/span;
 float bend=.103*sin(s*PI)*(.77+.48*rev)+.19*sin(2.63*s)*cos(g+j*1.31+pos*.51)*s;
 float u=q.y-bend;
 // An open fan drawn with a single ruling pen. Vary the endings as
 // parallel fragments of eccentric arcs rather than tapering to a point.
 float spread=(.080+.018*amp+.021*flick+.033*rev)*(.10+1.42*s+.33*sin(3.81*s));
 float y=(u+.0019*grain.z+.0037*cut)/spread;
 if(abs(y)>1.2)return c;
 float lines=8.+floor((note+.5)*5.);
 float index0=floor(y*lines+.5);
 float seed=h(vec2(index0+j*26.,g+47.));
 float end0=len*(.966-.052*y+.098*sin(j*1.61+g*.38+.77*y)-.058*y*y);
 float end1=end0+(.139*seed-.066)*grow;
 float d=q.x-end1;
 float glow=sm(.13,-.02,d)*sm(.065,.29,q.x);
 float opacity=sm(.003,-.002,d)*weight*sm(1.09,.79,abs(y));
 float strand=(y*lines-index0)*spread/lines;
 float gauge=.00064+.00102*seed+.00045*flick;
 float mesh=line(strand,gauge);
 float accent=ga(21.*(q.x-end0+.064));
 float exposed=sm(.1,.56,dot(c,vec3(.21,.72,.07)));
 vec3 ink=mix(linen,Pr,exposed);
 vec3 mist=mix(ice,K,exposed);
 float silk=sm(-.23,.03,cut+.36*grain.y+.107*sin(3.23*y+.54*pos+j));
 c=mix(c,mist,.28*silk*glow*weight*sm(1.02,.33,abs(y)));
 c=mix(c,ink,mesh*opacity*(.58+.27*seed+.11*silk));
 // Two foil filaments and a passing glissando are tied to the attack.
 float main0=line(u,.00164+.0012*flick)*sm(.002,-.002,q.x-end0-.117*grow);
 float fine=line(u+spread*.62,.00095)*sm(.012,-.047,q.x-end0);
 c=mix(c,foil(p),max(main0,.83*fine)*weight);
 float arc=q.x-end0+.104*grow;
 float arrival=line(arc,.00135+.00165*flick)*weight*sm(1.15,.81,abs(y));
 c=mix(c,foil(p),arrival*(.51+.45*ev(age,.37)));
 c=mix(c,ink,accent*mesh*opacity*.58);
 return c;
}
