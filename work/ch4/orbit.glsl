// 1. A planet balanced on one strand. The planet falls, the body rises.
vec2 root4(){
 float a=A;
 float z=32.+a;
 vec2 off=rot(vec2(.12,-.033-.015*sin(.17*z)),.084);
 float open=ease(.0,6.);
 float land=ease(24.,32.);
 float x=.118+.431*sin(a*.239-.09)-.133*ease(5.,15.)-.169*land;
 float y=-.067+.124*sin(.313*a-.67)-.034*cos(.65*a);
 return mix(off,mix(vec2(x,y),vec2(-.318,-.047),land),open);
}
vec3 firstOrbit(vec2 p){
 float a=max(0.,A);
 float lift=ease(0.,6.78);
 float core=ease(.35,8.);
 float phase0=ease(5.,19.);
 float throw0=ease(23.,31.85);
 vec2 fulcrum=root4();
 vec2 v=p-fulcrum;
 float pitch=-.084+.233*sin(.282*a)*lift-.082*throw0;
 vec2 q=rot(v,pitch);
 vec2 hand=tips.xy;
 vec2 f=rot(vec2(.019,-.033-.015*sin(.17*(32.+a))-.934+.199),.084);
 float cx=-.31*sin(.276*a)-.17*phase0;
 float cy=.114*cos(.36*a+.42);
 vec2 center=mix(f,vec2(cx,cy),core);
 center+=vec2(.19,.037)*throw0;
 vec2 w=p-center;
 float len=length(w);
 float th=atan(w.y,w.x);
 float rad=mix(.934,.44-.14*phase0+.126*sin(.283*a-1.9),core)+.021*drum*lift+.19*throw0;
 float r=len-rad;
 float seam=r+.0039*cut;
 float black=torn(seam,.009);
 float last=0.;
 float g=ease(.35,5.9);
 vec3 c=vec3(.0);
 if(A<6.5){c=many(f+(p-center)*(.934/rad));last=overprint;}
 // Silver lines are rubbed in concentric shocks. An angular fold travels around them.
 float y0=.49+.33*sin(th*2.-a*.422)+.195*sin(3.*th+a*.139);
 float track=r-.136*y0+.049*sin(3.*th+.19*a+4.*len);
 float outer=sm(-.012,.058,r)*sm(.43,.04,track);
 float soft=sm(-.23,.27,cut+.3*grain.z+.24*bleed.y);
 float etch=relief(track-.008*a,80.,.158+.066*soft,1.25);
 float sheen=sm(.028,.0,abs(seam));
 vec3 paper0=snow(p);
 vec3 fresh=mix(paper0,Pr,outer*(.16+.48*y0));
 fresh=mix(fresh,K,etch*outer*(.72+.23*soft));
 float bite=sm(.34,.04,abs(r))*(.79+.22*soft);
 float vane=fract(th/TAU-.043*run);
 float blades=sm(.06,.29,vane)*sm(.77,.4,vane);
 vec3 under=darkstock(p);
 float dry=relief(r+.029*sin(th*2.+a*.24)+.0064*a,98.,.141,1.09);
 float lit=sm(-.31,-.021,r);
 under=mix(under,ind,bite*blades);
 under=mix(under,ice,lit*dry*(.14+.73*blades)*soft);
 fresh=mix(fresh,under,black);
 fresh=mix(fresh,mix(Pr,ice,black),scurf(p)*bite);
 fresh=mix(fresh,foil(p),line(r,.0014));
 fresh=mix(fresh,ice,line(r+.012,.00088)*.81);
 float sector=sm(.49,.76,cos(th+.32*run))*.82;
 fresh=mix(fresh,foil(p),line(r-.044-.013*press,.00091)*sector);
 float moon=sm(.06,.18,len);
 float k=sm(-.035,.024,r)*sm(.232,.018,r);
 float v0=mod(A,4.);
 float front=.04+.42*(1.-exp(-.604*v0));
 fresh=mix(fresh,ind,line(r-front,.00154)*sm(3.8,.0,v0)*moon);
 fresh=mix(fresh,foil(p),line(r-front+.008,.00076)*sm(3.8,.0,v0));
 vec3 contrast=mix(K,linen,black);
 fresh=mix(fresh,contrast,speckles(p,.65)*(.26+.59*bite));
 // Strands radiate from one perforation on the moving plate.
 for(int j=0;j<2;j++){
  float sg=j==0?-1.:1.;
  float x=q.x,y=q.y;
  float d=y-sg*x*(.20+.55*sin(.15*a+sg*.89)+.12*drum)-x*x*(.32*cos(.18*a+.25*sg));
  float z=sg*d;
  float breadth=.03+.23*sm(.08,1.,abs(x))*(.68+.37*sin(3.7*x+.39*a+sg));
  float sh=sm(-.007,.014,z)*sm(.024,-.019,z-breadth);
  float knots=relief(d+.019*sin(x*6.1+.224*a+8.*z)-.004*a*sg,74.,.16,1.19);
  float s=sm(.07,.61,abs(x))*sh*sm(1.45,.54,abs(x));
  fresh=mix(fresh,contrast,s*(.10+.66*knots));
  fresh=mix(fresh,foil(p),line(d,.00122)*(.52+.41*soft));
 }
 float d=q.y+q.x*(.138*sin(a*.33)+.162*cos(.21*a))+.091*sin(q.x*2.5)*q.x;
 fresh=twine(fresh,p,d,.00133,.94);
 c=mix(c,fresh,max(g,ease(.0,2.3)*sm(.06,.0,abs(r))));
 float inversion=mix(last,black,g);
 // The reverse ink of the silhouette follows the printed field without obscuring the hands.
 c=impression(c,q,0.,sizes.x,mix(K,linen,inversion),mix(paper,K,inversion),1.);
 c=mix(c,foil(p),ember(q,.0027+.0022*lift));
 // The very first attack starts on her hand. Every kick sends a new ring across the disc.
 vec2 spring0=q-hand*(1.-phase0);
 float dx=length(spring0);
 float s=fract(A);
 float spread=.027+(.32+.081*phase0)*(1.-exp(-1.87*s));
 float pulse0=sm(.98,.09,s)*sm(-.01,.077,A)*tones[0].x;
 c=mix(c,mix(Pr,linen,inversion),line(dx-spread,.00173)*pulse0*.74);
 c=mix(c,foil(p),line(dx-spread*.91,.00093)*pulse0*.96);
 float first=sm(-.017,.16,A)*sm(3.34,.0,A);
 c=mix(c,leaf,line(dx-.60*(1.-exp(-.72*a)),.0021)*first);
 c=mix(c,leaf,ember(spring0,.0048+.006*drum)*sm(-.02,.065,A));
 vec2 bead=rot(w,-.37*run-.42)-vec2(rad,0.);
 c=mix(c,K,ember(bead,.024+.011*drum)*g);
 c=mix(c,foil(p),ember(bead,.017+.01*drum)*g);
 float flight=ease(27.75,32.);
 vec2 pin=hand+flight*vec2(.136,-.049);
 c=swift(c,q-pin,.018+.102*flight,.12,1.68*A+.35,linen,K,foil(p),ease(27.76,30.9));
 return c;
}
