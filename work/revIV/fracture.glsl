// 6. A paper phenakistoscope. A single wing, held at twelve phases of the same beat.
float indexTurn(float t0){
 return floor(t0)+sm(.0,.54,fract(t0));
}
vec3 iris4(vec2 p){
 float u=A-160.;
 float first=ease(159.5,166.23);
 float open=ease(165.3,173.8);
 float close=ease(173.82,182.74);
 float cutin=ease(179.,186.);
 float rest=ease(186.,192.);
 // One push on the middle metallic strike. Keep rotation continuous in between.
 float htime=tones[3].x+beat-info.w;
 float impact=attack0(htime,.149,3.14)*tones[3].y;
 float swell=attack0(htime,.346,1.93)*tones[3].y;
 float one=impact;
 float two=swell;
 float three=impact;
 float response=swell;
 float lift=.144*impact+.022*swell;
 float roll=.162*u+.093*swell;
 vec2 center=vec2(.55-.61*first-.373*open+.859*close-.802*rest,.066*cos(.278*u)-.036);
 vec2 q=p-center;
 float r=length(q);
 float theta=atan(q.y,q.x);
 float R=.208+.163*first+.145*open-.164*close+.19*rest+lift;
 float phi=theta-roll;
 float ring=r-R;
 vec2 press0=rot(q,-.22+.29*sin(.197*u));
 float aisle=press0.x-.19*sin(press0.y*4.+.234*u);
 float d=ring+.033*cut;
 float sector=sm(-.19,.11,-cos(2.*theta-.387*u)+.19*cut);
 float s=sm(.14,.82,cos(3.*theta+.321*u));
 float pad=sm(.011,-.018,d-.135);
 float block0=sm(.036,-.023,aisle-.61*press0.y+.24*cut);
 float rim=r-R-.193+.061*sin(2.*phi+.39*u);
 float wash=sm(.31,.061,abs(rim));
 vec3 blue=mix(midnight,cobalt,.19+.31*s+.26*sector+.21*two);
 vec3 c=mix(blue,K,block0*.85);
 float w=sm(.112,.37,abs(r-R))*(.43+.28*response);
 c=loop4(c,p,w*sm(161.,167.9,A)*sm(191.,185.,A)*.66);
 float carve=relief(rim-.01*u+.042*press0.y,92.,.131,1.29);
 c=mix(c,ice,carve*wash*(.22+.36*sector));
 c=mix(c,foil(p),line(rim,.00127)*.72);
 c=mix(c,linen,speckles(p,1.12)*sm(.25,.76,r)*(.54+.17*swell));
 // Separate, deliberately missing spokes. Copper glints on the second of the three attacks.
 float n=12.;
 float ring0=phi*n/TAU;
 float j=floor(ring0+.5);
 float angle=j*TAU/n+roll;
 vec2 cell=rot(q,-angle);
 float inkcut=fract(.5+ring0);
 float slip=h(vec2(mod(j,n),17.24));
 float echo0=sin(3.*angle-.823*u);
 float cut=R+.068*echo0+.27*slip+.155*one*(.2+.8*slip);
 float plane=sm(.006,-.003,r-cut)*sm(.019,.113,r)*sm(.04,.24,inkcut);
 float fx=sm(.52,.94,inkcut);
 vec3 tone=mix(ultra,midnight,.35+.35*sin(3.*angle+.056*u));
 tone=mix(tone,ice,.14*slip+.15*three+.14*fx);
 float print0=sm(.0,.32,r)*sm(.07,.31,inkcut)*sm(1.,.9,inkcut);
 c=mix(c,tone,plane*(.63+.28*two)*print0);
 float hatch0=relief(cell.y-.42*cell.x+.008*u,104.,.105,1.17);
 c=mix(c,ice,hatch0*plane*fx*.41);
 c=mix(c,foil(p),line(inkcut*r*TAU/n,.00104)*sm(.0,.18,r)*sm(.034,.0,r-cut)*.87);
 float stamp=sm(.092,.0,abs(ring));
 c=mix(c,ice,line(ring-.024,.00117)*.68);
 c=mix(c,leaf,line(ring,.00147)*.88);
 // A single pressure wave in the metallic ink instead of a repeated radial jitter.
 float wave=r-(R-lift)-.088-.44*(1.-exp(-max(htime,0.)*1.11));
 float wake=sm(-.01,.15,htime)*sm(2.45,.31,htime);
 float throat=sm(.0,.17,wave+.176)*sm(.038,-.011,wave);
 c=mix(c,foil(p),line(wave,.00235)*wake);
 c=mix(c,ice,throat*relief(wave,94.,.15,1.1)*wake*.67);
 c=mix(c,leaf,sm(.013,.0,abs(wave+.011))*wake*.24);
 float flap=.72*u+j*TAU/n+.39*two;
 vec2 bird=cell-vec2(R,.0);
 float bw=.262*R+.024*one;
 c=swift(c,bird,bw,1.47+.19*echo0,flap,linen,midnight,foil(p),sm(159.73,162.,A));
 // A quieter axis crosses the rapidly changing strips.
 float spin=-.27*sin(u*.28)-.175;
 vec2 axis=rot(q,spin);
 float key=axis.y+.022*sin(7.*axis.x-u*.319);
 c=twine(c,p,key,.00124,.85);
 float core=.102+.071*first+.054*open-.04*close+.042*impact+.158*rest;
 float mask=torn(r-core,.006);
 c=mix(c,snow(p),mask);
 float track=(r-core)+.003*grain.y;
 c=mix(c,ind,relief(track,125.,.111,1.11)*sm(.039,.0,abs(track))*.52);
 c=mix(c,foil(p),circleline(q,core,.00154));
 c=mix(c,K,circleline(q,.86*core,.00073)*mask);
 c=mix(c,K,ember(q,.008+.025*impact));
 float spin0=theta+.35*A;
 c=mix(c,foil(p),ember(rot(q,-roll*2.13)-vec2(.86*core,0.),.0081+.017*two));
 c=swift(c,q-vec2(.011,.032),core*(1.12+.091*two),.367+.149*sin(.38*u),1.71*u+.11*impact,midnight,ice,gold,1.);
 return c;
}
// Last updraft. The flock is released into individual scratches of silver leaf.
// The bright line is retained for the first arpeggio of V.
vec3 updraft(vec3 c, vec2 p){
 float u=A-216.;
 float tear=ease(214.,220.5);
 float white=ease(217.8,224.);
 float rise=ease(218.5,223.99);
 float x=p.x;
 float arc=length(p-vec2(.61,.548+.61*rise))-.752-.539*rise;
 float band=arc+.046*sin(5.19*x-.37*u)*(1.-.72*rise);
 float pen=sm(.33,.02,abs(band));
 float d=arc+.057*cut+.039*sin(6.*p.y+.41*u);
 float dye=sm(-.24,.23,1.97*white-abs(d)-.45+.16*cut)*sm(.06,.95,white);
 float dim=sm(-.084,.178,.57+arc+.17*sin(3.*x+.17*u)+.36*rise);
 vec3 bg=mix(mix(cobalt,midnight,sm(-.43,.1,arc+cut*.036)),K,dim);
 c=mix(c,bg,dye);
 float h0=relief(band+.009*run,107.,.198,1.25);
 float taper=sm(-.13,.32,cut+.27*grain.x);
 c=mix(c,ice,h0*pen*(.46+.32*taper)*tear*(1.-.62*rise));
 c=mix(c,foil(p),line(band,.00124)*tear);
 c=mix(c,linen,scurf(p)*pen*tear*.7);
 for(int i=0;i<3;i++){
  float j=float(i);
  vec2 stream=rot(vec2(x,band),-.31+.066*j);
  float k=shoal(stream+vec2(.041*u+.006*u*u,-.013*j),10.+j*9.,.142-j*.019,.87+.57*j);
  float gate=ease(213.82+j,218.49+j)*sm(.46+.06*j,.02,abs(band-.08*cos(3.*x+.21*u)));
  c=mix(c,i==0?leaf:linen,k*gate*.96);
 }
 // During the final white-noise swell, the crescent spreads into a harp.
 float open4=ease(218.19,224.);
 float fan=open4*(.156+.23*open4);
 float u0=(x+.28);
 float turn=p.y+.106+.21*x-.12*u0*u0+.041*sin(3.85*x-.56*u);
 float edge=turn+.008*cut;
 float cover=sm(-.038,.04,edge)*sm(fan+.03,fan-.04,edge);
 float h=relief(edge-.016*u+.072*turn*sin(3.7*x-.46*u),79.,.17,1.09);
 float smooth1=sm(-.16,.32,cut+.22*bleed.x+.16*grain.y);
 c=mix(c,ultra,open4*cover*(.11+.43*smooth1)*(.61+.35*air));
 c=mix(c,ice,h*cover*(.26+.49*smooth1)*open4);
 c=mix(c,foil(p),line(turn,.00146)*rise);
 c=mix(c,ice,line(turn-fan,.00091)*rise);
 float pinX=.751-1.019*rise;
 float pinY=-.106-.21*pinX+.12*(pinX+.28)*(pinX+.28)-.041*sin(3.85*pinX-.56*u);
 vec2 pin=p-vec2(pinX,pinY);
 float rc=length(pin);
 c=mix(c,K,inky(rc-.035-.011*drum)*rise);
 c=mix(c,foil(p),line(rc-.035-.011*drum,.00144)*rise);
 c=mix(c,leaf,ember(pin,.0097+.006*drum)*rise);
 float plume=sm(.31,.0,abs(turn+.054))*open4;
 c=mix(c,linen,plume*speckles(rot(p,.61),2.)*.87);
 return c;
}
