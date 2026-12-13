// 7. The last frame of the spinning wing becomes one great silent disc.
// Her profile now reads from the reverse of the sheet. Her fingers disappear
// into engraved arcs. The final arc is the uppermost thread of the next page.
vec3 liberation(vec2 p){
 float u=A-192.;
 float birth=sm(-.63,5.,u);
 float emerge=sm(1.,8.7,u);
 float reach=sm(7.,13.6,u);
 float release=sm(10.1,19.7,u);
 float leave=sm(14.75,22.5,u);
 float lift=sm(18.,27.,u);
 float silver=sm(-.8,1.96,u);
 float breathe=sin(.232*u-.37);
 float voice0=tones[2].y;
 vec2 centre=vec2(-.373+.43*birth+.315*reach-.295*release+.56*lift,-.091+.089*birth-.031*reach+.301*lift);
 float R=.315+.321*birth+.39*reach-.485*release+.441*lift;
 vec2 q=p-centre;
 float rho=length(q);
 float angle=atan(q.y,q.x);
 float rim=rho-R;
 float field=sin(angle*3.-.19*u+.22*sin(.38*u));
 float sweep0=.011*sin(angle*4.+.17*u)+.011*field;
 float etch=relief(rim+.04*sin(2.*angle-.27*u)-.007*u,97.,.15,1.07);
 float rib=hatch(rim+.024*field+.008*u,53.,.096,1.05);
 float shadow=sm(-.18,.23,.33*grain.x+.36*bleed.x+.74*cut);
 float penumbra=sm(.51,.0,abs(rim));
 float stain=sm(-.43,.41,field+.44*cut);
 float disc=torn(rim,.0054);
 vec3 void0=mix(darkstock(p),midnight,.29+.5*penumbra);
 vec3 dusk=mix(void0,cobalt,penumbra*(.132+.46*stain+.18*shadow));
 vec3 vellum=mix(snow(p),ice,.083*shadow);
 vec3 c=mix(dusk,vellum,disc);
 vec3 other=mix(linen,midnight,disc);
 c=mix(c,other,etch*penumbra*(.54+.23*stain+.14*shadow));
 c=mix(c,other,rib*penumbra*.25*stain);
 c=mix(c,leaf,line(rim,.00164));
 c=mix(c,foil(p),line(rim-.026,.00097)*(.38+.54*shadow));
 c=mix(c,ice,scurf(p)*penumbra*.41);
 c=mix(c,linen,speckles(p,.84)*(.22+.26*shadow));
 // At the second sung phrase a black eclipse crosses the exposure. Its
 // reflected silhouette is the very same profile that received the wing.
 float eclipse=sm(5.8,17.,u);
 vec2 pole=vec2(1.22-.89*eclipse+.63*lift,-.138+.126*reach+.56*lift);
 vec2 l=p-pole;
 float r2=.495+.248*eclipse+.526*lift;
 float d=length(l)-r2;
 float eclipseMask=torn(d,.006)*sm(1.2,7.,u);
 float lin=sm(.41,.0,abs(d));
 float score=relief(d-.009*u+.092*sin(l.y*3.19+.12*u),87.,.158,1.09);
 vec3 neg=mix(darkstock(p),mix(cobalt,midnight,.47+.35*shadow),.25+.5*lin);
 neg=mix(neg,ice,score*lin*(.16+.38*shadow));
 c=mix(c,neg,eclipseMask);
 c=mix(c,leaf,line(d,.00168)*emerge);
 float ink=disc*(1.-eclipseMask);
 vec3 front=mix(linen,mix(K,midnight,.23),ink);
 vec3 back=mix(midnight,linen,ink);
 // Reverse-cut portrait catches the rim of the turning dark star only briefly.
 vec2 face=vec2(.794-.149*emerge+.39*reach+.459*release,-.033-.113*reach);
 float twist=-.133+.204*emerge-.35*reach;
 vec2 hp=rot(p-face,twist)/(.992+.42*emerge+.65*reach);
 hp.x=-hp.x;
 float cutAway=sm(2.41,3.94,u)*sm(15.5,9.7,u);
 float stripe=relief(hp.y+.061*sin(hp.x*5.12-.148*u)+.009*u,115.,.179,1.);
 float fig=sm(.39,-.12,hp.x+.54*reach-.31*cut+.31*stripe);
 c=largeCut(c,hp,0.,front,back,.65,cutAway*(.82+.18*fig));
 // Keep the profile facing left. The forearm now reaches out from beneath
 // her own collar, with the fingertip transformed in the same hand space.
 float offer=sm(.6,7.17,u);
 float openWrist=sm(8.4,12.76,u);
 float withdraw=sm(12.37,19.84,u);
 vec2 palm=vec2(.402-.185*offer-.062*openWrist+.36*withdraw,
                .642-.352*offer-.085*openWrist+.287*withdraw);
 float handAngle=-.054-.123*offer+.106*openWrist-.18*withdraw;
 float handSize=1.17+.063*offer-.057*withdraw;
 vec2 hand=rot(p-palm,handAngle)/handSize;
 hand.x=-hand.x;
 vec2 nail=palm+rot(handSize*vec2(-tips.z,tips.w),-handAngle);
 float handSeen=sm(.31,3.8,u)*sm(19.9,15.,u);
 c=largeCut(c,hand,1.,front,back,.46,handSeen);
 // The same tip now leaves an arc of ink from the other side of the plate.
 float perch=sm(2.15,7.82,u);
 vec2 bird=mix(vec2(-.373,-.091),nail-vec2(.009,.031),perch);
 bird+=vec2(.98*release+.54*leave,-.325*sin(PI*release)-.283*leave);
 bird=mix(bird,vec2(.19+.465*leave+.402*lift,.026-.091*leave-.279*lift),release);
 bird.y+=.091*sin(.42*u)*release;
 float origin=mix(nail.x,-1.39,release);
 float xx=p.x-bird.x;
 float trail=p.y-bird.y;
 float arc=trail+xx*(.044+.29*sin(.274*u))-.113*xx*xx;
 float waves=.094*sin(3.31*xx-.414*u)+.039*sin(5.87*xx+.257*u);
 float loose=arc+waves*sm(.0,.65,-xx);
 float fan=(.065+.238*release+.136*lift)*sm(.0,1.03,abs(xx));
 float group=sm(fan+.092,0.,abs(loose))*sm(.019,.416,-xx);
 float bands=relief(loose+.026*sin(.4*u+11.*loose+xx*1.34)-.012*u,64.,.116,1.29);
 float z=sm(6.91,14.7,u);
 c=mix(c,front,bands*group*z*(.39+.54*shadow));
 for(int j=0;j<5;j++){
  float k=float(j)-2.;
  float curve=loose+.41*k*fan+.064*sin(4.13*xx+.76*k+.18*u)*sm(.0,.65,-xx);
  float a=sm(.05,-.07,xx)*z*(.42+.55*shadow);
  c=mix(c,j==1||j==3?foil(p):front,line(curve,.00133)*a);
 }
 c=twine(c,p,arc,.00129,.68+.17*voice0);
 float mark=length(p-bird);
 c=mix(c,foil(p),line(mark-.027-.215*sm(.0,6.3,u),.00111)*sm(9.,.9,u));
 c=mix(c,leaf,ember(p-nail,.0082)*handSeen);
 float size=.3-.095*birth+.209*release+.059*leave;
 float flap=.779*u-.243+.35*reach+.165*voice0;
 float pitch=.33-.42*birth+.35*reach-.26*release+.55*lift;
 c=swift(c,p-bird,size,pitch,flap,front,mix(cobalt,ice,.59*ink),foil(p),sm(26.4,23.,u));
 c=mix(c,leaf,ember(p-bird,.0086)*sm(27.,23.,u));
 return c;
}
