// The orbit is held in the tangent plane at P. x is distance along the chord,
// y is depth towards the centre. All positions below are in frame heights.
float V,script,drift,turn5,R,awaken,bloom,weld,departure,scale5;
vec2 P;
float ramp(float a,float b){return sm(a,b,V);}
float phase5(float a,float b,float c,float d){return ramp(a,b)*(1.-ramp(c,d));}
float limb(vec2 q){return length(q-vec2(0.,R))-R;}
float paperCut(float y){
 float u=(.5+895.*sat((y+.65)/1.55))/896.;
 vec2 edge=textureLod(sampler2D(prints,smp),vec2(u,1.-1./1792.),0.).rg;
 return dot(edge,vec2(256.,1.))/616.8-.2;
}
void movement(){
 metronome();
 V=beat-768.;
 script=tones[3].x*128.;
 drift=tones[3].z*128.;
 // The only movement retained from the dance is its momentum in the loose paper.
 float vv=max(V,0.);
 A=224.+2.62*(1.-exp(-vv/2.62))+.089*vv;
 run=A-.024;
 drum=0.;
 float sail=ramp(3.,31.);
 float lift=ramp(31.7,49.);
 float arch=ramp(48.,65.);
 float drift0=ramp(59.,82.);
 float bank=ramp(68.,96.5);
 float glide=ramp(94.,116.);
 departure=ramp(117.85,129.2);
 P=vec2(-.268+.734*sail-.356*lift-.4*arch+.43*drift0+.119*bank-.087*glide-.28*departure,
         -.081+.042*sail-.095*lift+.195*arch-.077*drift0-.114*bank+.19*glide-.053*departure);
 turn5=-.24+.697*ramp(2.,31.)-.77*ramp(32.,52.)+.43*ramp(52.,69.)
       +1.454*ramp(69.,96.45)-.286*glide+.38*departure;
 R=2.42-1.56*ramp(2.,24.)+.176*ramp(25.,41.)+3.44*ramp(39.,64.)
      -2.88*ramp(68.,92.)+1.48*ramp(96.,118.)-.96*departure;
 awaken=ramp(95.6,106.6)*(1.-ramp(121.94,127.85));
 bloom=ramp(10.,33.)-.83*ramp(51.,67.)+.77*ramp(80.,96.)-.91*ramp(116.,128.);
 weld=ramp(86.,97.);
 scale5=1.48+.66*ramp(96.,121.)+.13*departure;
}
// Jagged silver dust is printed into a second, slowly turning layer.
float grit(vec2 q){
 return sm(.19,.48,.52*bleed.y+.72*grain.y+.34*grain.z+.39*cut+.18*(noise(q*9.)-.5));
}
float finish5(vec2 p, float s){
 return sm(-.22,.24,cut+.19*bleed.x+.1*grain.y+.24*(noise(p*s)-.5));
}
// Feathered metal teeth on the unlit side. Their order comes from the
// accumulated attacks. Each new stroke stays where it was engraved.
float teeth(float s,float d,float n,float spread){
 float x=s*n;
 float id=floor(x);
 float v=h(vec2(id,30.1));
 float m=.07+.93*pow(v,3.);
 float l=spread*m;
 float tip=1.-sm(l*.095,l,abs(d));
 float pulse5=sm(.09,.2,v);
 float a=sm(.16+pix*n,.065-pix*n,abs(fract(x)-.5));
 return tip*pulse5*a;
}
vec3 engraving(vec2 p,vec2 q,float d,float sd,float angle0){
 float s=angle0*R;
 float flake=grit(p);
 float tooth=finish5(p,4.9);
 float paint=clamp(.18+.69*tooth+.22*grain.y,0.,1.);
 float path=script*.025+.004*drift;
 float early=1.-ramp(25.,47.);
 float last=ramp(94.,107.);
 float white=clamp(bloom,0.,1.);
 float hold5=phase5(22.,32.,96.,106.);
 float quiet=1.-sm(.224+.205*ramp(48.,72.),.074,abs(s))*max(hold5,.94*ramp(113.,124.));
 float fine5=.19+.81*quiet;
 float deep=phase5(45.,63.9,76.,94.);
 float sung5=phase5(31.,37.,48.,59.)+phase5(89.,103.,114.,126.);
 // Broadsides of light beyond the dark limb.
 float back=sm(-.45,.62,.2+.32*sin(2.9*s-.055*V)+.68*d+.12*cut);
 float mantle=sm(-.168,.063,d-.27+.28*cos(1.69*s-.059*V)+.18*cut);
 float marble=noise(p*2.5+vec2(0.,-.014*script))-.5;
 float sky=sm(-.05,.28,.46*white+.068+marble*.25+.06*cut-.31*d+.15*sin(2.*s+.034*V));
 vec3 day=mix(mix(midnight,cobalt,.27+.37*tooth+.23*marble),snow(p),sky);
 day=mix(day,K,(1.-white)*(.27+.26*back+.23*mantle));
 day=mix(day,K,sm(.155,.76,d)*early*.43);
 float curve=d+.007*cut;
 float band=.072+.063*white+.15*early+.081*(1.-white)*last;
 float a=curve/band;
 float burn=sm(1.96,-.12,a);
 float lift=sm(2.7,.26,a);
 // A rack of parallel intaglio strokes. Wavelength is constant in paper space.
 float inlay=relief(d+.0002*drift,87.,.19,1.);
 float radial=relief(d+.015*sin(2.3*angle0+path*1.4),48.,.086,1.1);
 float occlude=sm(.03,.26,curve)*sm(.85,.16,curve);
 float segment=sm(-.17,.52,sin(3.9*s-.07*V)+.33*cos(10.*angle0+.05*V));
 day=mix(day,mix(ultra,K,.37+.37*back),burn*(.44+.46*white));
 day=mix(day,mix(K,midnight,.46),inlay*(.20+.76*white)*(.074+.92*lift)*(.81+.19*quiet));
 day=mix(day,ice,radial*(.065+.42*(1.-sky))*(.48+.48*burn));
 day=mix(day,snow(p),.70*sky*sung5*sm(.034,.205,d));
 day=mix(day,ice,occlude*flake*.43);
 float split=.091+.093*sin(2.3*angle0-.033*V)+.096*early;
 float course=curve-split;
 float oblique=sm(-.006,.006,course)*sm(.143,.138,course+.023*sin(s*3.46-path));
 float far0=relief(curve+.034*sin(angle0*4.+path),106.,.185,1.1);
 day=mix(day,mix(K,ice,.13+.87*far0),oblique*(.11+.48*segment)*(.32+.64*(1.-white)));
 float burst=teeth(s,curve,186.,.11);
 day=mix(day,linen,burst*.70);
 // On the instrumental turn the pale paper folds behind its blue reverse.
 float lap=.044+.365*deep;
 float offset0=curve-lap-.125*sin(s*3.3-.057*V)-.031*cos(s*6.4-.025*V);
 float nib=sm(-.0008,.003,offset0+.002*cut);
 float ink0=sm(.02,.46,offset0-.045*cut+.065*marble);
 float comb=relief(offset0-.021*curve,94.,.13,1.);
 vec3 reverse0=mix(mix(cobalt,ultra,.14+.34*paint),darkstock(p),ink0);
 reverse0=mix(reverse0,ice,comb*(.22+.22*paint)*(1.-ink0));
 reverse0=mix(reverse0,ice,flake*(.33+.43*ink0));
 day=mix(day,mix(day,snow(p),.74),deep*(1.-nib));
 day=mix(day,reverse0,nib*deep);
 day=mix(day,foil(p),line(offset0,.00162)*deep);
 day=mix(day,K,line(offset0+.012,.00089)*deep);
 day=mix(day,ice,line(offset0-.017,.00079)*deep);
 float pen=ga(curve*14.);
 day=mix(day,linen,pen*(.38+.45*paint));
 day=mix(day,linen,sm(.03,-.002,curve)*.88);
 // The face is a subtraction from the same black paper. Echoes are worn on the inside.
 vec3 night=darkstock(p)*.85;
 float shore=sm(-.304,-.011,curve+.048*cut+.07*marble);
 float wash0=sm(-.26,.35,cos(2.1*s+.038*V)+.76*cut-.21);
 float veil=shore*wash0;
 night=mix(night,midnight,.57*veil+.22*shore);
 night=mix(night,ultra,veil*(.075+.23*paint)*(1.-.86*last));
 float grain0=sm(-.29,.067,curve+.044*sin(3.*s-.035*V)+.1*cut);
 float bevel=relief(curve-.028*sin(2.2*angle0-path),86.,.118,1.);
 night=mix(night,ice,grain0*(.052+.26*wash0)*bevel);
 night=mix(night,ice,flake*(.105+.34*shore)*(.44+.53*paint));
 float gate=sm(.78,1.,sin(3.5*s+.1*drift)+.37*tooth);
 night=mix(night,foil(p),line(d+.058+.034*cos(s*2.-path),.00096)*gate*.76);
 night=mix(night,ice,line(curve+.016,.00083)*(.14+.62*tooth));
 // Keep the join free of hatch and dust so both cuts read at a small scale.
 day=mix(day,paper,(1.-quiet)*.69*sm(.43,.0,d));
 night=mix(night,K,(1.-quiet)*.94*sm(-.31,-.05,d));
 vec3 c=mix(day,night,torn(sd,.0036));
 float stroke=ga(sd*91.)*(.29+.56*paint);
 c=mix(c,ice,.29*stroke*fine5);
 c=mix(c,linen,line(sd,.00184)*(.84+.15*tooth));
 c=mix(c,foil(p),line(sd,.00113));
 c=mix(c,foil(p),line(d-.033,.00093)*(.28+.56*segment));
 float sparks=teeth(s+.005,sd,103.,.203);
 c=mix(c,linen,sparks*.52*quiet*(1.-.84*awaken)*sm(.17,.01,abs(sd))*(.33+.67*paint));
 c=mix(c,leaf,teeth(s-.15,sd,32.,.107)*.53*quiet*(1.-.67*awaken));
 return c;
}
