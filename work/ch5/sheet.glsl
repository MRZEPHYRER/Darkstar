// The thread released in Orbit unwinds on the same plate.
float previous(float x){
 float u=A-216.;
 return -.106-.21*x+.12*(x+.28)*(x+.28)-.041*sin(3.85*x-.56*u);
}
vec3 crossing(vec3 c,vec2 p,vec2 q,float d){
 float start=ramp(.14,7.7);
 float clear=ramp(21.,33.);
 float moire=sm(-.29,.29,.35*grain.y+cut+.31*bleed.y);
 float sw0=1.-clear;
 float x=p.x;
 float j=(x+.268);
 float turn=p.y-previous(x);
 float field=mix(turn,-d,ramp(2.,18.));
 float y0=.386*(1.-clear);
 float volume5=sm(-.065,.033,field)*sm(y0+.034,y0-.038,field);
 float k=relief(field-.016*(A-216.)+.072*field*sin(3.7*x-.46*(A-216.)),79.,.17,1.09);
 c=mix(c,ultra,sw0*volume5*(.089+.37*moire));
 c=mix(c,ice,sw0*volume5*k*(.24+.5*moire));
 c=mix(c,ice,line(field-y0,.00088)*sw0);
 // The two sides of the old twist continue to rotate out of register.
 for(int i=0;i<3;i++){
  float b0=float(i);
  float d0=i==0?1.:-1.;
  float edge0=turn+(j+.06)*sin(.105*V+1.79*b0)*(.28+.19*b0)*start+
                   .14*j*j*start*d0;
  float depth=.25+.205*sin(.21*V+b0+1.91*x);
  float w=.026+.55*depth*start;
  float ridge=sm(w+.009,w-.003,abs(edge0));
  float g=relief(edge0+.004*b0+.011*script,85.,.102,1.25);
  float space=sm(b0*.8,b0*.8+2.9,V)*sw0*sm(1.22,.0,abs(x));
  c=mix(c,ice,(.32+.34*moire)*ridge*g*space);
  c=mix(c,i==0?leaf:ice,line(edge0-w,.00078)*space);
 }
 c=mix(c,foil(p),line(field,.00139)*sw0);
 float px=mix(-.268,P.x,ramp(1.,12.));
 vec2 pin=mix(vec2(px,previous(px)),P,ramp(2.,18.));
 float radius=.0346-.03*ramp(.72,18.);
 vec2 pt=p-pin;
 c=mix(c,K,inky(length(pt)-radius)*sw0);
 c=mix(c,leaf,line(length(pt)-radius,.00149)*sw0);
 c=mix(c,leaf,ember(pt,.0097-.005*ramp(1.,17.))*sw0);
 // The last swift leaves successively fainter impressions along the opening stave.
 if(V>2.7&&V<31.9){
  for(int i=4;i>=0;i--){
   float j0=float(i);
   float b=V-3.6-1.09*j0;
   float u=sat(b/22.);
   float g0=sm(-.6,1.45,b)*sm(22.,16.,b);
   float x0=-.268+1.47*u;
   vec2 here=vec2(x0,previous(-.268)-.32*sin(u*2.43)+.052*u+.044*u*sin(u*7.2));
   float a0=.28*cos(u*2.39)+.214;
   float size0=.025+.149*sm(0.,.45,u)-.144*sm(.45,1.,u);
   vec3 fg=mix(linen,K,ramp(13.,17.));
   c=swift(c,p-here,size0,a0,b*.634+.28,fg,mix(cobalt,ice,.59),foil(p),g0*exp(-j0*.655));
  }
 }
 return c;
}
// Arpeggios write strokes on the surface one after another. They keep their
// position during the next accent. No change of scale or alternating luma.
vec3 strings5(vec3 c,vec2 p,vec2 q,float s,float d,float sd){
 float reveal=ramp(.31,7.6);
 float wash=sm(-.18,.33,cut+.42*bleed.y+.26*grain.y);
 float tear=.13*cut+.08*grain.y;
 float arc=sm(.72,.09,abs(d));
 float s0=s+.95;
 float f=(d+.00093*cut);
 float turn0=.013*drift;
 float density=59.;
 float n=floor(f*density+.5);
 float v=h(vec2(n,51.6));
 float r=fract(n*.381966+.2);
 float stroke=relief(f,density,.071,1.);
 float y=fract((script*.022+s0*.255-.51*r-v*.293));
 float band=sm(.048,.069,y)*sm(.54,.21,y);
 float on=sm(-1.58,-.32,s+.11*script);
 float ink=band*on*arc*reveal*(1.-.73*awaken)*sm(.03,.29,abs(s));
 vec3 lineInk=mix(ice,K,sm(.01,.02,sd)*bloom);
 c=mix(c,lineInk,stroke*ink*(.15+.57*wash)*(.53+.47*v));
 c=mix(c,leaf,stroke*ink*sm(.173,.05,y)*.91);
 // Successive string harmonics fan out around the fingertip. A single gold strand survives.
 float arrive=ramp(14.,31.);
 float retreat=ramp(91.,106.);
 float cadence=phase5(54.,66.,85.,99.);
 float dy=q.y+.10*q.x*sin(turn0*2.8)+.20*sin(2.21*q.x+.046*V)-.20*sin(.046*V);
 float spread=(.041+.24*cadence+.05*sin(3.*q.x-.042*V))*(1.-.96*retreat);
 spread=.012+abs(spread)*sm(.0,.86,abs(q.x));
 float center=dy-.157*q.x*q.x;
 float weight=sm(spread+.014,spread-.01,abs(center));
 float bundle=relief(center+.02*sin(.124*V+6.*q.x),97.,.114,1.);
 c=mix(c,lineInk,weight*bundle*arrive*(1.-retreat)*(.28+.48*cadence));
 c=mix(c,ice,line(center+spread,.00071)*arrive*(1.-retreat)*.68);
 c=twine(c,p,center,.00137,arrive*(1.-retreat));
 return c;
}
vec3 pair5(vec3 c,vec2 p,vec2 q,float d){
 // Both wrists stay registered to the same point on the sheet.
 float stage=ramp(25.6,32.2);
 float sister=ramp(44.55,51.);
 float join=ramp(60.,80.);
 float pull=phase5(60.75,71.,76.,80.06);
 float stretch=phase5(81.6,85.89,86.3,88.04);
 float a=-.315+.079*join-.54*ramp(77.,95.);
 float h0=.128*(1.-stage)+.11*pull+.089*stretch+.018*phase5(20.,30.,33.,37.);
 float side=phase5(44.,47.,51.,53.)*.014;
 h0+=side;
 vec2 pt=P+rot(vec2(-.16*pull+.1*stretch,h0),turn5);
 vec2 far=P+rot(vec2(.16*pull-.10*stretch,-h0-.096*(1.-sister)),turn5);
 float r=length(p-P);
 float fine=phase5(29.,37.,53.,65.)+.67*phase5(74.,81.,89.,95.);
 if(stage>.001){
  c=mix(c,foil(p),line(r-.021-.1*fine,.00093)*fine*.62);
  c=mix(c,ice,line(r-.015-.116*fine,.00074)*fine*.51);
 }
 if(h0>.0001){
  c=mix(c,foil(p),rule4(p,pt,mix(P,far,sister),.00132)*sm(.0,.008,h0)*stage);
 }
 float angle1=turn5+(a-.019)*(1.-weld)-1.565*weld;
 float angle2=turn5+(-.065+a)*(1.-weld)-1.565*weld;
 // The white figure follows the tip of the eyelash. The reverse joins at the fingertip.
 vec2 slit=rot(vec2(.019,-.001),turn5);
 pt+=slit*awaken;
 far+=slit*awaken;
 // Its hem is the negative cut of the eye. Tilt the body until the folds run tangent.
 float lie=ramp(97.6,103.25);
 float wet=1.-.965*ramp(98.7,105.0);
 angle1+=1.49*lie;
 pt+=rot(vec2(.037,.008),turn5)*lie;
 float press5=1.-.92*ramp(94.7,101.5);
 vec2 coord=rot(p-pt,-angle1)/wet+tips.xy;
 vec2 counter=rot(p-far,-angle2)*vec2(-1.,-1.)/press5+tips.zw;
 c=impression(c,coord,0.,sizes.x,linen,midnight,stage*(1.-ramp(102.4,105.1)));
 c=impression(c,counter,1.,sizes.y,K,paper,sister*(1.-ramp(100.,101.5)));
 float shine=ramp(22.,30.)*(1.-ramp(97.,101.));
 c=mix(c,K,inky(r-.0108)*shine);
 c=mix(c,foil(p),line(r-.0124,.00135)*shine);
 c=mix(c,leaf,ember(p-P,.00505)*shine);
 return c;
}

// Two long, once-only sweeps after the attack of metal on the upper stave.
// They begin at the physical contact of the fingertips and move outwards.
// The shell opened by each stroke remains scored into the dark hemisphere.
vec3 answer5(vec3 c,vec2 p,vec2 q,float s,float d){
 float turn0=phase5(55.,65.,90.,98.);
 float opening=phase5(27.,32.,41.,48.)+.8*phase5(46.,51.,55.,64.);
 float inside=sm(-.002,-.031,d);
 float v=sm(-.15,.34,.26*grain.y+.22*bleed.x+cut);
 if(turn0>0.){
  float offset0=d+.229+.117*sin(2.59*s-.1*V)+.024*cos(3.7*s-.061*V);
  float arc=sm(.125,.0002,abs(offset0));
  float chi=sm(.02,.43,abs(s));
  float lift=sm(-.1,.2,.24*bleed.x+cut+.27*grain.y);
  float iron=relief(offset0,126.,.166,1.);
  c=mix(c,ultra,inside*arc*chi*(.23+.54*lift)*turn0);
  c=mix(c,ice,inside*arc*chi*iron*turn0*(.35+.36*lift));
  c=mix(c,foil(p),line(offset0,.00098)*turn0*inside);
 }
 if(opening>.0){
  float edge=sm(.04,.27,abs(s));
  float depth=sm(-.35,.10,d);
  float slit=sm(.3,.95,cos(s*8.+d*5.4+drift*.063));
  float dust=speckles(rot(p,.52)+vec2(.009*V,.012*V),.16);
  c=mix(c,ice,dust*inside*opening*edge*depth);
  c=mix(c,foil(p),line(d+.091+.098*sin(s*2.33+V*.08),.001)*opening*slit*edge);
 }
 if(V>79.99&&V<104.5){
  for(int i=0;i<2;i++){
   float m=float(i);
   float u=V-(80.047+7.999*m);
   float l=max(0.,u);
   float offset0=d+(.108+.098*m)*sm(0.,4.34,l);
   float gate=sm(0.,.19,u)*sm(15.99,7.8,u);
   float elapsed=u-abs(s)*2.03;
   float respond=sm(.02,.172,elapsed)*sm(2.4,.28,elapsed)*gate;
   float after=sm(.02,.44,elapsed)*gate*(.41+.59*sm(.0,.25,abs(s)));
   float distance0=abs(offset0);
   float fan=exp(-distance0*14.);
   float stroke=relief(offset0,63.,.118,1.);
   float star=teeth(s,d,78.,.18+.11*m);
   c=mix(c,ultra,fan*after*.51*inside);
   c=mix(c,ice,fan*stroke*after*inside*.68);
   c=mix(c,linen,line(offset0,.00148)*after*.89);
   c=mix(c,foil(p),line(offset0+.006,.00125)*after);
   c=mix(c,leaf,star*respond*sm(.0,.16,abs(s)));
   c+=vec3(1.,.792,.527)*respond*(.14*ga(14.*d)+.36*ga(32.*offset0))*(.72+.39*v);
  }
 }
 return c;
}
