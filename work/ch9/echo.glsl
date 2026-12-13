// The singer answers in pressure marks. Each curved incision opens at a single
// fingertip, then transfers to the larger relief and finally the empty paper.
vec3 echo9(vec3 c,vec2 p){
 if(beat9<3.975||beat9>31.61)return c;
 float side=mod(attack.w,11.);
 bool forward=side<.1||abs(side-2.)<.4||abs(side-5.)<.4||abs(side-7.)<.4||side>9.5;
 vec2 palm=forward?right8:left8;
 float breath=go9(16.28,19.);
 vec2 q=p-mix(palm,vec2(0.),breath);
 float a=atan(q.y,q.x);
 float ripple=sin(3.*a+attack.w*.19)+.42*cos(8.*a-.18*beat9);
 float reach=.008+(.18+.27*attack.z)*(1.-exp(-1.51*word9));
 float angle=sm(-.31,.72,.36+.52*sin(2.*a+.67*attack.w)+.28*cut);
 float w=length(q)-reach-.063*ripple*reach;
 float taper=sm(.86,.236,word9)*sm(-.001,.088,word9)*angle*wake9;
 float luma=silver(c).r;
 vec3 color=mix(mix(leaf,linen,.42),midnight,sm(.32,.73,luma));
 float trail=sm(.035,.0,abs(w+.017))*(.19+.56*toneField9(w,91.));
 c=mix(c,color,sat((.81*line(w,.00123)+.41*line(w+.011,.00069)+trail)*taper));
 float beam=exp(-24.*abs(w))*cry9*angle;
 c+=.141*beam*coin9(p);
 return c;
}
// A second impression of the same moving head. Its throat and the central
// star are registered. Etching continues across the edge in opposite colours.
float paper9(vec2 p){
 vec2 q=(p-echo.xy)/echo.z;
 vec2 uv=vec2(.5,489./896.)+q*(1180./896.);
 if(min(uv.x,uv.y)<.002||max(uv.x,uv.y)>.998)return 0.;
 uv.y=.5+.5*uv.y;
 return textureLod(sampler2D(prints,smp),uv,0.).r;
}
vec3 profile9(vec3 c,vec2 p){
 if(beat9<=15.77||beat9>=27.94)return c;
 float appear=go9(15.86,18.83);
 float unmake=go9(23.66,27.88);
 float y=p.y+.024*sin(6.2*p.x+.255*beat9)+.054*cut;
 float i=floor(y*117.);
 float shuffle=h(vec2(i,4.));
 float dissolve=sm(-.07,.071,.68+y*.86+.284*shuffle-1.58*unmake);
 float press0=sm(-.12,.11,1.51*appear-abs(p.x)*.86-.26*abs(p.y)-.22*shuffle-.09);
 float print9=press0*dissolve;
 float shear=(1.-print9)*(.226+.13*tone9)*(shuffle-.5);
 vec2 q=p+vec2(shear,.0);
 vec2 nick=.0053*vec2(cut+.45*grain.x+.41*bleed.x,grain.y*.38-.22*bleed.x);
 float a=paper9(q+nick);
 float b=paper9(q+vec2(.008,-.002)+nick);
 float offset=.026+.016*sin(beat9*.43);
 float lag=paper9(q+vec2(offset+.014*cry9,.007));
 float fringe=paper9(q-vec2(.013+offset,.008));
 float face=sm(.24,.68,a);
 vec2 pos=p-pole8;
 float angle=atan(pos.y,pos.x);
 float r=length(pos);
 float d=r-limb8.z;
 float flow=sin(2.*angle+.381*beat9)+.34*cos(6.*angle-.143*beat9);
 float curl=d+.036*flow+.147*d*sin(2.*angle+3.8*d+.46*beat9);
 float h0=toneField9(curl-.016*beat9,112.);
 float h1=toneField9(curl+.021*d+.008*beat9,83.);
 float bank=sm(-.19,.59,.19+.16*grain.y+.18*sin(4.*angle-.17*beat9)+.76*cut+.22*flow);
 float v=sm(.019,.54,d+.03*cut);
 float tear=sm(.43,.16,abs(d+.22*flow));
 vec3 shadow=shadow9(p);
 vec3 g=coin9(p);
 vec3 ink=mix(snow(p),tin9,.11+.33*v+.12*cut);
 ink=mix(ink,night9,(.11+.56*h0)*bank*(.52+.44*v));
 ink=mix(ink,g,h1*(.15+.41*tear));
 ink=mix(ink,midnight,.23*sm(.02,.61,abs(p.x))*(.25+.71*bank));
 float slant=p.y+.053*cos(p.x*6.34+.41*beat9)+.49*p.x;
 float margin=sm(.061,.48,r);
 float fray0=hatch(slant-.009*beat9+.06*cut,63.,.22,1.);
 float missing=sm(.72,1.04,.45*fray0+shuffle*.38+.34*unmake+.28*cut);
 ink=mix(ink,night9,missing*.74*margin);
 float high=sm(-.34,.18,d);
 vec3 reg=mix(c,shadow,.84*high);
 float trace=sm(.33,.0,abs(curl-.21));
 reg=mix(reg,ice,trace*(.057+.44*h0)*(.25+.75*bank)*high);
 reg=mix(reg,g,line(curl-.168,.00124)*trace*high);
 reg=mix(reg,ultra,.23*fringe*high);
 reg=mix(reg,g,.43*lag*high);
 reg=mix(reg,midnight,.66*b*high);
 reg=mix(reg,ink,face*high);
 // A clean pinhole in the larger impression carries the smaller dancer.
 float inner=torn(d,.004);
 reg=mix(reg,c,inner);
 reg=mix(reg,g,line(d-.002,.00204));
 reg=mix(reg,night9,line(d-.004,.00204)*face);
 reg=mix(reg,linen,line(d+.002,.00136));
 float cloud=sm(.0,.38,abs(d));
 vec3 softened=mix(c,shadow,cloud*go9(15.86,18.43)*(1.-.94*unmake));
 return mix(softened,reg,sat(print9*(1.-.89*missing*unmake)));
}
vec3 girl9(vec3 c,vec2 p){
 vec2 q=rot(p-girl8.xy,girl8.w);
 float size=girl8.z;
 if(length(q)>1.14*size)return c;
 float r=length(q-vec2(0.,.254*size))/size;
 float k=sm(.73,.2,r);
 float d=edge8(p);
 float pos=sm(.002,-.003,d+.001*cut);
 vec3 base=mix(body9,linen,pos);
 vec3 under=mix(linen,body9,pos);
 float need=mix(sm(.68,.22,silver(c).r),sm(.27,.67,silver(c).r),pos);
 c=mix(c,under,k*(.073+.53*need));
 vec2 shift=vec2(.0024,.0011)*sm(.053,.28,size);
 float opacity=go9(31.66,31.29);
 c=impression(c,q-shift,0.,size,leaf,sunlight8,.78*opacity);
 c=impression(c,q+shift,0.,size,midnight,ultra,.63*opacity);
 c=impression(c,q,0.,size,base,mix(cobalt,ice,.58*still9),opacity);
 float palm=min(length(p-right8),length(p-left8));
 c=mix(c,coin9(p),sm(.0069,.0001,palm)*cry9*opacity);
 return c;
}
// A pin with two incomplete pressure rings, taken back to the scale and ink
// of the first seconds of I. The short rest before the final note is real.
vec3 pin9(vec3 c,vec2 p){
 float r=length(p);
 float a=atan(p.y,p.x);
 float dissolve=go9(24.16,30.58);
 float size=limb8.z;
 float hit0=go9(31.975,32.055);
 float press=sm(.53,.0,word9)*cry9;
 float u=sm(.0,.89,word9);
 float long0=.052+.37*go9(26.71,30.5)-.34*go9(30.6,31.65);
 float seam=p.x+cut*.001;
 float slit=line(seam,.00087)*sm(long0+.028,long0,abs(p.y));
 float d=r-size;
 float rip=sin(3.*a+.118*beat9)*.009+.034*sin(2.*a-.19*beat9);
 float w=d-.046-.459*u+rip*u;
 float tone=sm(-.06,.31,cut+.53*grain.y+.34*bleed.x);
 vec3 metal=mix(ice,linen,tone);
 vec3 dark=mix(K,body9,.68);
 vec3 empty=shadow9(p)*.78;
 float haze0=ga(5.831*(d-.03))*sm(.57,.062,abs(p.y))*(.37+.67*tone);
 vec3 print0=empty+vec3(.078,.077,.091)*haze0;
 print0=mix(print0,tin9,slit*(.38+.4*press));
 print0=mix(print0,metal,line(w,.00087)*sm(.88,.0,word9)*(.27+.29*tone));
 print0=mix(print0,metal,line(d-.016,.00074)*(.32+.37*tone));
 print0=mix(print0,metal,line(d,.00108)*(.67+.31*tone));
 print0=mix(print0,ice,slit*sm(.12,.05,abs(p.y))*sm(.0,.07,r));
 float life=sm(.89,.19,word9)*sm(.0,.099,word9);
 print0=mix(print0,ice,sm(.061,.0,abs(w))*toneField9(w,93.)*life*.29);
 print0=mix(print0,dark,torn(d,.005));
 float disc=sm(.008,-.007,d+.022);
 vec3 quiet=mix(print0,c,.59*disc*(1.-go9(28.7,31.5)));
 c=mix(c,quiet,dissolve);
 float flower=hit0*sm(33.11,32.47,beat9);
 float height=go9(32.92,32.38);
 float seed=.043*height+.006+.011*press;
 c=mix(c,linen,ember(p,seed)*flower);
 c=mix(c,paper,ember(p,.0051)*go9(31.49,31.69));
 c=mix(c,empty,bed.x*.964);
 c=mix(c,empty,bed.y);
 float after0=go9(32.75,32.94);
 float amount=go9(36.81,33.0);
 float fine=.009+.041*amount*amount;
 c=mix(c,ice,line(r-fine-.012,.00074)*after0*amount*.27);
 c=mix(c,linen,ember(p,.0012+.0031*amount)*after0*amount*.83);
 return c;
}
vec3 picture(vec2 p){
 voice9();
 if(beat9<0.)return last8(p);
 vec3 c=limb9(p);
 c=profile9(c,p);
 if(beat9>24.13)c=pin9(c,p);
 c=echo9(c,p);
 c=writing9(c,p);
 if(beat9<31.67)c=girl9(c,p);
 if(beat9<2.47){
  // The first metallic attack prints over the closing frame of VIII.
  float r=length(p);
  float turn=go9(.026,2.43);
  float split=sm(.22,-.048,r-1.55*turn+.14*cut+.046*grain.y);
  vec3 tail=last8(p);
  c=mix(tail,c,sat(.63*split+.37*go9(.047,.64)));
 }
 return silver9(c);
}

