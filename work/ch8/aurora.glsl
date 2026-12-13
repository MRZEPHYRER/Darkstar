// The wall is printed through three staggered layers of light. Longitudinal
// registration follows the curved limb, the fine engraving its own moving phase.
vec3 curtain8(vec2 p,float s,float d,float a){
 float clock0=clock8;
 float y0=sm(-.026,.048,d);
 float ink0=pulp8();
 float size=limb8.z;
 float parallax=1./max(.31,1.+d/size);
 float arc0=s+.132*sin(.136*clock0+3.*a)+.036*cos(4.*s+.172*clock0);
 float sway=.23*sin(2.41*arc0-.164*clock0+.13*d)+.15*cos(6.03*arc0+.21*clock0);
 float haze0=noise(vec2(2.6*s+.109*clock0,d*1.84-.137*clock0));
 float dim=sm(.13,.71,haze0*.51+cut*.43+.082*sin(27.*s)+.073*grain.y);
 float basin=sm(.018,.617,.543+.34*sway+.22*sin(.153*clock0+4.36*s)+.33*cut);
 float distance0=sm(.77,.033,abs(d));
 float height=.474+.31*wind8+.351*storm8+.13*chord8;
 float heat=sm(.02,.54,.327+.34*sway+.55*ink0+.18*dim-.29*d);
 float wash=sm(-.171,.346,day8-.592+.211*sway+.17*cut+.29*haze0-.087*d);
 vec3 night=mix(deep8,indigo8,.29+.26*distance0+.24*dim);
 vec3 paper0=mix(vec3(.83,.843,.867),snow(p),ink0);
 vec3 warm=mix(indigo8,vec3(.45,.265,.116),honey);
 vec3 light=mix(vec3(.727,.802,1.),sunlight8,honey);
 vec3 gold8=au8(p);
 float vertical=.286+.272*from8(4.,12.)-.23*from8(160.,181.);
 float glow=ga((d-.022)*3.21);
 float glint=sm(.061,.002,abs(d-.019));
 float mist=sm(.06,.61,sway+.222+.32*cut+.165*sin(13.*arc0-.163*clock0)+.053*grain.y);
 vec3 c=mix(night,mix(cobalt,warm,honey*.91),(.22+.56*glow+.123*basin)*(.42+.58*dim));
 c=mix(c,paper0,wash*.842);
 // Broad dark ink spaces are the intervals between the ranks. A large
 // slow change of register is visible behind the glinting upper filaments.
 float shade=sm(.011,.274,sway+.15*mist+.054*cut);
 float mass=sat((.118+.672*basin+.208*shade));
 float band=sat(.86+.086*wind8+.052*air8);
 float fog7=sm(.362,.004,abs(d));
 float lightning=.0;
 float gild=.0;
 for(int i=0;i<3;i++){
  float k=float(i);
  float back=(k-1.);
  float travel=clock0*(.027+.017*k)*back;
  float bend=(.021+.039*k)*sin(.116*clock0+1.729*k)+.045*sin(3.1*a+back*1.9);
  float x=s+d*(bend+.018*d)+.018*sin(d*4.69+2.0*k+.264*b8)*sea8;
  float horizontal=mix(x,p.x+.16*limb8.w*p.y+d*bend,vertical*sm(.85,4.,size));
  float u=horizontal+travel+.173*k;
  float stride=9.+k*k*6.;
  float coordinate=u*stride;
  float index=floor(coordinate);
  float gate=h(vec2(index,19.14+k));
  float shine=h(vec2(index,7.31+k));
  float carrier=.577+.24*sin(6.71*u+.187*clock0+k)+.15*cos(14.56*u-.11*clock0);
  float amp=height*(.11+.179*k+.38*carrier+.31*mist);
  float extent=(.051+.946*pow(.61*gate+.39*shine,1.74))*(.272+1.17*amp);
  float shift=.079*sin(4.11*u+.21*clock0+.7*k)+.022*cut;
  float slope=d-.036*k+.057+shift*.44;
  float m=fract(coordinate)-.5;
  float tooth=sm(.5,.27,abs(m));
  float fil=sm(.48,.058,abs(m+.161));
  float interrupted=sm(.99,.013,max(0.,slope)/max(.019,extent));
  float prism=sm(-.124,.053,slope)*interrupted;
  float weave=sm(.0,.16,gate)*(.48+.52*tooth);
  float veil=ga(1.51*slope/max(.027,amp));
  float scrim=sm(.013,.37,carrier-.218+.053*cut)*veil;
  float optic=relief(u+.012*shift,64.+46.*k,.157,parallax);
  float ridges=hatch(u-.012*shift,138.+76.*k,.091,parallax);
  float line0=line(m/stride,.00059+.00069*shine);
  float front=sm(.145,.92,gate);
  float bias=sm(.63,.98,shine);
  float deep=sm(.0,.147,d)*sm(.741,.13,d);
  vec3 tint=mix(mix(cobalt,ultra,dim),gold8,honey*(.53+.48*bias));
  vec3 value=mix(tint,light,.34+.564*gate);
  float f=prism*weave*(.53+.47*ink0)*(.347+.654*mass);
  c=mix(c,tint,scrim*weave*.193);
  c=mix(c,night,sm(.31,.04,gate)*scrim*.38);
  c=mix(c,value,f*(.518+.46*fil));
  c=mix(c,linen,scrim*optic*(.127+.32*front+.196*mist));
  c=mix(c,mix(midnight,gold8,.48),ridges*f*(.15+.29*shade));
  c=mix(c,light,line0*scrim*gate*(.327+.62*dim));
  float seam=sm(.005,.001,abs(abs(m)-.481)/stride)*scrim;
  c=mix(c,gold8,seam*.167);
  float last=sm(.126,.01,abs(slope-extent*.67));
  float chip=line(slope-extent*.73,.00121)*sm(.71,.938,shine);
  c=mix(c,linen,chip*sm(.41,.13,abs(m)));
  lightning+=veil*fil*front*.279*carrier;
  gild=max(gild,sm(.51,.95,shine)*scrim*tooth*.462);
 }
 float sweep=mix(0.,.052*sin(s*2.69-b8*.227),.36+.64*sea8);
 float curl=d-.09+sin(2.3*s-.186*clock0)*.071+sweep;
 float high0=sm(.31,.022,abs(curl));
 float rake=relief(curl-.005*b8,84.,.157,1.);
 c=mix(c,light,gild*.314*heat);
 c=mix(c,ice,high0*rake*.272*ink0);
 c=mix(c,light,sat(.43*lightning+.26*glow*heat));
 float dazzle=sm(.34,.007,abs(d))*(.51+.48*mass);
 c=mix(c,linen,dazzle*.56);
 c+=light*(glow*.11*dim+glint*.34+.071*lightning);
 float powder=dust8();
 c=mix(c,ice,powder*sat(.19+.34*heat+.27*distance0));
 return c;
}
vec3 abyss8(vec2 p,float s,float d,float a){
 vec3 black8=mix(K,darkstock(p),.81);
 float flake=dust8();
 float dw=d+.011*cut;
 float d0=sm(.46,.0,abs(d));
 float light=sm(-.22,.451,sin(2.11*s+.112*b8)+.39*cut);
 float v=pulp8();
 float dent=dw+.071*sin(3.14*s-.176*clock8)+.014*cos(6.*a+.19*clock8);
 float g=ga(8.13*(dent+.104));
 vec3 edge=mix(midnight,cobalt,.07+.4*light);
 vec3 c=mix(black8,edge,(.106+.62*d0)*(.56+.44*v));
 c=mix(c,ultra,relief(dent-.013*clock8,97.,.135,1.)*g*(.293+.33*v));
 c=mix(c,ice,relief(dw+.0041*clock8,117.,.134,1.)*d0*(.041+.214*light));
 c=mix(c,leaf,line(dent+.061,.00073)*g*light*.77);
 c=mix(c,ice,flake*(.056+.23*d0));
 c=mix(c,deep8,sm(-.166,-.415,d)*.47);
 return c;
}
vec3 cymbal8(vec3 c,vec2 p,float s,float d){
 float grip=pulp8();
 float lens=sm(.143,.0,abs(d));
 float direct=sm(-.12,.416,sin(s*3.14-.14*clock8)+.012*cut);
 float flare=sm(.015,.001,abs(d));
 vec3 foil0=au8(p);
 // The drum parts the sheets by a few millimetres, never the frame itself.
 float age=tones[6].x+beat-info.w;
 if(age<2.2){
  float f=1.-exp(-1.025*max(age,.0));
  float g=sm(-.014,.104,age)*sm(1.57,.14,age);
  float l=d+.35*f;
  float echo0=d-.24*f;
  c=mix(c,ultra,ga(14.*l)*g*.317);
  c=mix(c,ice,ga(22.*l)*g*relief(l,81.,.14,1.)*.76);
  c=mix(c,foil0,line(l,.00174)*g*(.6+.34*grip));
  c=mix(c,linen,line(echo0,.00106)*g*.79);
 }
 float swell=.023*push8;
 float row=relief(d-.018*clock8,93.,.193,1.);
 float f0=sm(.123,.0,abs(d-.062-.018*sin(4.12*s+.126*b8)));
 c=mix(c,mix(cobalt,midnight,.42),f0*row*.631);
 c=mix(c,foil0,relief(d+.038*swell,69.,.176,1.)*lens*(.33+.53*grip));
 c=mix(c,linen,line(d+.011+swell,.00087)*(.54+.41*direct));
 c=mix(c,leaf,line(d-.016-swell*.5,.00112));
 c=mix(c,linen,line(d,.0034));
 c=mix(c,foil0,line(d-.00051,.00167));
 float snare=tones[9].z;
 float after=tones[9].w;
 float taps=relief(s+.047*d-.022*clock8,97.,.119,1.);
 c=mix(c,leaf,ga(16.*(d-.083))*taps*after*1.27);
 c=mix(c,linen,soft8(d+.019,.082)*taps*snare*direct*.84);
 c=mix(c,foil0,line(d-.043-.064*(1.-snare),.00134)*snare*.82);
 c+=.082*flare*vec3(1.,.89,.667);
 return c;
}
