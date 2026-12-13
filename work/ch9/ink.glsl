// IX. Voice and the octave above. The plate measures 1 paper-height from top
// to bottom. When the star covers the sheet it still has a true circular limb.
float beat9,tone9,cry9,tick9,word9,still9,wake9,metal9;
vec3 body9=vec3(.018,.019,.028), tin9=vec3(.751,.788,.864);
vec3 night9=vec3(.043,.054,.137);
float go9(float x,float y){return sm(x,y,beat9);}
float hold9(float a,float b,float c,float d){return go9(a,b)*go9(d,c);}
void voice9(){
 measure8();
 beat9=beat-1472.;
 float off=beat-info.w;
 tick9=max(.0,env.x+off);
 word9=max(.0,attack.x+off);
 cry9=attack.y;
 tone9=env.y;
 still9=go9(23.,29.);
 metal9=go9(29.8,19.);
 wake9=sm(31.71,31.32,beat9);
}
vec3 silver9(vec3 c){return mix(silver(c),c,metal9);}
float toneField9(float x,float freq){
 return hatch(x+.00146*cut+.00027*grain.x,freq,.143,1.);
}
vec3 coin9(vec2 p){
 float v=sm(-.162,.27,cut+.13+grain.y*.18);
 return mix(au8(p),sunlight8,.45*v+.109);
}
vec3 shadow9(vec2 p){
 float v=sm(.16,.69,.28+cut+grain.y*.071);
 return mix(body9,graphite(p),.24+.38*v);
}
// Thin segmented rings at the attacks of the high answer. The fracture lives on
// the lithographic edge. The small figure never receives a horizontal offset.
vec3 incision9(vec3 c,vec2 p,float d,float a,float r){
 float wave=sm(0.,.179,tick9)*sm(1.81,.053,tick9);
 float u=max(.0,tick9);
 float z=1.-exp(-2.19*u);
 float size=.094+.142*env.z;
 float q=d+size*z+.046*sin(3.*a-.396*beat9)*z;
 float cut0=sm(.11,.78,.4+.19*sin(6.*a+.68*env.w)+.42*cos(3.*a-.168*beat9)+.24*cut);
 float cap=tone9*cut0;
 float comb=hatch(q+.004*cut,135.,.198,1.);
 float od=sm(.026,.0,abs(q));
 float haze0=sm(.015,.119,abs(q))*sm(.271,.085,abs(q));
 float teeth=hatch(a+.274*env.z,72.,.111,1./max(.12,r));
 vec3 light=mix(tin9,coin9(p),.63*env.z);
 c=mix(c,light,(.23+.72*comb)*od*(cap+.37*wave*cut0));
 c=mix(c,light,line(q,.00112)*wave*cut0);
 c=mix(c,ice,teeth*haze0*cap*.42);
 return c;
}
vec3 limb9(vec2 p){
 vec2 q=p-pole8;
 float r=length(q);
 float a=atan(q.y,q.x);
 float d=r-limb8.z;
 float angle=a+.06*beat9;
 float fleck0=dust8();
 float fire=pulp8();
 float lift=hold9(8.3,12.6,15.81,18.4);
 float erase=go9(16.2,19.21);
 float fade=go9(23.5,29.5);
 float teeth=floor((a/TAU+.5)*96.);
 float chisel0=h(vec2(teeth,env.w));
 float notch=sm(.44,.91,chisel0)*sm(.36,.06,abs(d));
 float ripple=.058*tone9*notch*sm(.0,.22,r);
 float z=d+ripple;
 float rim0=torn(z,.007);
 float halfmoon=sm(-.57,.58,sin(angle-.274)+.18*cos(3.*angle+.11*beat9)+cut*.43);
 float tide=.092*sin(2.*angle-.301*beat9)+.036*cos(5.*a+beat9*.586);
 float behind=ga(4.73*(d-.09+tide));
 float backlight=sm(-.38,.93,.34+cut+.24*bleed.x+.14*grain.y+.12*sin(8.*p.x-1.63*p.y-.43*beat9));
 float wash=go9(5.29,.34)*(1.-go9(.31,2.4)*sm(.38,.7,d));
 vec3 foil9=coin9(p);
 vec3 night=shadow9(p);
 vec3 cloud=mix(night,night9,(.31+.46*backlight)*(.3+.7*behind));
 vec3 pale=mix(tin9,snow(p),.29+.63*backlight);
 vec3 out0=mix(cloud,pale,max(wash*.89,lift*(.76+.22*backlight)));
 float wall=sm(.89,.043,d);
 float mist=sm(-.16,.66,.23+.31*cos(8.*a+beat9*.17)+.24*sin(7.*a-.06*beat9)+.73*cut);
 float shade=sm(.0,.67,halfmoon+.182*sin(17.*a-.14*beat9)+.36*cut);
 float corona=sat(.88*behind*(.29+.71*mist+.421*wall));
 out0=mix(out0,mix(tin9,linen,shade),corona*(.49+.35*shade));
 float zone=sm(.32,.015,abs(d));
 float edge=ga(19.6*(d-.018-.024*sin(4.*angle+.22*beat9)));
 float groove=z+.23*d*tide+.46*d*cut*sm(.0,.21,abs(d));
 float w=groove+.123*d*sin(4.*a-.217*beat9)+.026*zone*sin(6.*a+7.*d+.21*beat9);
 float reed=toneField9(w-.012*beat9,101.);
 float catch0=toneField9(d-.007*beat9,71.);
 float ill=sm(.03,.73,mist+.276*cut+.12*cos(a*31.+beat9*.31));
 float torn0=sm(.39,.8,h(vec2(floor((a/TAU+.5)*230.),9.57)))*wall;
 float shafts=hatch(a-.0036*beat9,122.,.149,1./max(.13,r));
 float ray=sm(.9,.046,d)*sm(.02,.14,d);
 out0=mix(out0,mix(night9,ice,halfmoon),(.15+.57*shafts)*ray*ill*(.54+.39*torn0)*(.77+.22*tone9));
 out0=mix(out0,foil9,ray*torn0*shafts*(.27+.25*shade));
 vec3 inside=mix(night,night9,.26+.49*zone+.11*fire);
 inside=mix(inside,cobalt,.22*zone*halfmoon+.13*edge);
 inside=mix(inside,tin9,zone*(.16+.72*catch0)*ill*.53);
 inside=mix(inside,foil9,edge*(.22+.64*reed)*(.38+.54*fire));
 inside=mix(inside,ice,fleck0*.174*zone);
 vec3 c=mix(out0,inside,rim0);
 float lace=sm(.235,.0,abs(d+tide*.45));
 float hard0=sm(-.33,.42,cos(4.*angle+.1*beat9)+.5*cut);
 c=mix(c,mix(ice,foil9,hard0),(.15+.627*reed)*(.52+.44*fire)*lace);
 c=mix(c,night,zone*catch0*(.22+.27*halfmoon));
 float filament=z+.021+.017*sin(4.*a-.285*beat9);
 c=mix(c,foil9,line(filament,.00123)*(.57+.44*mist));
 c=mix(c,linen,line(z,.00246));
 c=mix(c,foil9,line(z+.00034,.00142));
 c+=.15*foil9*ga(48.*d);
 c=incision9(c,p,d,a,r);
 // First response pulls the light skin away from an opaque, enormous star.
 float clear=sm(.02,.27,r)*sm(.43,.14,abs(d));
 c+=behind*clear*foil9*(.054+.093*cry9);
 // The halo extinguishes everywhere except behind its human impression.
 float dark=sm(.034,.188,d)*(.74+.26*sm(.04,.29,r));
 c=mix(c,night,erase*dark);
 return mix(c,night,fade*sm(.26,.049,abs(d))*.51);
}
vec3 writing9(vec3 c,vec2 p){
 vec2 uv=p*vec2(info.y/info.x,1.)+.5;
 vec4 dye=textureLod(sampler2D(canon,smp),uv,0.);
 if(dye.a<.0003)return c;
 vec3 pigment=dye.rgb/max(.0003,dye.a);
 float dark=sm(.63,.19,silver(c).r);
 vec3 metal=mix(mix(bronze8,deep8,.49),mix(coin9(p),linen,.35),dark);
 vec3 cold=mix(midnight,mix(tin9,ultra,.27),dark);
 vec3 paper0=mix(body9,linen,dark);
 vec3 mark=mix(mix(cold,paper0,pigment.b*.69),mix(paper0,metal,.81*pigment.b),pigment.g);
 mark=mix(mark,metal,pigment.r*.78);
 float power=.891+.13*pulp8();
 return mix(c,mark,sat(dye.a*power*(1.+.68*pigment.r)));
}

