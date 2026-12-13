// 2. The die and its impression. One extremely large turning edge, one minuscule human sign.
float songline(float x){
 float pick=sm(31.9,35.9,B);
 float turn=sm(46.,53.5,B);
 float close=sm(54.,64.,B);
 float y=.104*sin(2.07*x+.134*B+.48)-.068*cos(4.31*x-.146*B+.4);
 y+=.079*sin(.179*B)+.031*sin(7.01*x-.27*B+.85)*breath;
 y+=x*(.17-.42*turn)+.10-.074*turn;
 y-=.11*sm(32.,37.,B)+.057*sm(47.95,50.,B)-.046*sm(45.8,48.,B);
 y=mix(edge0(x),y,pick);
 return mix(y,.037*x-.097,close);
}
// A relief of fine curving cuts. The free ends lift first, the binding gives way last.
vec3 hems(vec3 c, vec2 p, float x0, float slope,float gate, float spread){
 float n=B-32.;
 float f=sm(31.84,35.8,B);
 float release=sm(46.,48.1,B)-sm(48.,51.6,B);
 float second=sm(47.95,55.,B);
 float close=sm(58.,64.,B);
 float side=gate>.5?-1.:1.;
 float x=p.x;
 float y=p.y;
 float s=abs(x-x0)*.67+.18;
 float amp=1.+.14*volume.y+.101*volume.x-.19*release;
 float field=0.;
 float turn=sin(.207*n);
 float stain=sm(-.24,.24,cut+.29*bleed.z);
 vec3 dark=mix(Pr,K,.35+.33*turn);
 vec3 pale=mix(paper,linen,.64-.4*turn);
 vec3 under=mix(dark,pale,gate);
 vec3 ink=mix(pale,dark,gate);
 for (int i=0;i<2;i++){
  float si=i==0?1.:-1.;
  float rel=x+si*.14+.096*cos(n*.21);
  float v=si*(y-songline(x))+.012*sin(3.21*x+3.*y+.17*n);
  float a=abs(rel+.24*si);
  float swell=(.47+.24*sin(3.41*rel+.21*n+si*.18)+.17*cos(1.63*x-.11*n))*amp;
  float lower=.032+.174*sm(32.,40.,B)*(.38+.54*swell)+.068*second;
  float u=lower+.22*a*f+.044*sin(3.38*x-.172*n+si)*sin(.12*n+.3);
  float width=s*(.2+.33*f+.32*second)*swell+.009;
  u+=.044*release+.18*close;
  float q=v-u+.071*sin(4.36*x+2.6*v+.167*n)*f;
  float d=q+.016*cut;
  float turn0=q-.083*width+.122*sin(3.6*x-.22*n+3.*q)*width;
  float edge=turn0+.007*cut;
  float fine=hatch(turn0+.007*cut-.003*si*n,79.,.161+.057*stain,1.15);
  float edge2=edge-.59*width;
  float mat=sm(-.09,.076,d)*sm(.083,-.072,d-width)*(.65+.29*swell);
  float cloud=sm(-.049,.01,d)*sm(.07,-.05,edge2)*(.12+.22*stain+.11*amp);
  float push=mix(.2,.66,sm(.26,.9,abs(rel-.23*si)));
  c=mix(c,ink,cloud*push);
  c=mix(c,ink,fine*mat*(.43+.27*swell+.1*call)*(.43+.51*stain));
  c=mix(c,under,scurf(p)*mat*.89);
  c=mix(c,ink,line(q,.00098)*(.71-.54*close));
  c=mix(c,foil(p),line(q-.05*width,.00082)*(.31+.42*stain));
 }
 return c;
}
vec3 diptych(vec2 p){
 float sing=sm(31.95,33.1,B);
 float initial=sm(32.,42.,B);
 float hold=sm(41.,47.9,B);
 float drop=sm(45.6,48.2,B)-sm(48.04,51.5,B);
 float lift=sm(47.9,51.,B);
 float split=sm(47.94,50.3,B);
 float tide=sm(50.,59.,B);
 float close=sm(57.43,64.,B);
 float fold0=sm(61.83,64.12,B);
 float n=B-32.;
 // The first impression draws a vast, incomplete curve across the paper.
 float x0=1.38-1.32*sm(31.42,41.41,B)+.19*hold-.405*sm(47.9,55.,B)+.155*sm(55.,63.55,B);
 float slant=(.41*cos(n*.237)-.08-.32*lift+.51*tide)*(1.-close);
 float y=p.y+.167*sin(n*.23-.31);
 float arc=p.x-x0+y*slant+.45*y*y*(1.-close);
 float lip=.008+.022*drop+.013*sm(49.,62.,B);
 float edge=arc+cut*lip;
 float white=sm(-.0015,.0015,edge);
 float b0=sm(.27,-.19,arc)*sm(-.379,.0,arc);
 float veil=hatch(arc+.007*cut-.0039*n,109.,.14,pow(1.+abs(slant+.9*y),.83));
 float chalk=sm(.02,-.21,arc)*sm(-.54,-.16,arc);
 vec3 c=mix(graphite(p),paper,white);
 float body=sm(.32,.01,abs(arc));
 float tiny=scurf(p);
 c=mix(c,mix(ind,ice,white),body*(.4+.42*breath+.39*cut));
 c=mix(c,mix(ice,K,white),veil*b0*(.25+.39*volume.z));
 c=mix(c,mix(Pr,ice,white),tiny*body*.88);
 c=hems(c,p,x0,slant,white,b0);
 c=mix(c,foil(p),line(arc,.00136)*.95);
 c=mix(c,mix(paper,K,white),line(arc+.008,.00084)*.77);
 float d=p.y-songline(p.x);
 float yaw=d-.7*pluck(p.x)*sm(62.,58.,B);
 float play=sm(63.8,59.,B);
 float w=.00125+.00051*volume.x;
 c=twine(c,p,yaw,w,.93);
 c=mix(c,mix(linen,K,white),line(yaw+.012+.017*sin(.71*B+3.09*p.x),.00074)*.48*play);
 float bits=shoal(p,15.,.102,.49)*.79+shoal(rot(p,.45),36.,.072,.54)*.56;
 c=mix(c,mix(ice,Pr,white),bits*(.22+.61*ga(4.*d))*play);
 c=pinpricks(c,p,.42*play);
 float xa=-.063-.167*sm(32.,44.,B)-.123*lift+.122*tide;
 float xb= .334-.168*tide;
 float len=.112+.105*sing+.025*call-.047*drop+.038*lift;
 float roll=.07+.24*sin(.214*n+.53)+.043*breath;
 xa=mix(xa,-.014,close); xb=mix(xb,.014,close);
 float wa=mix(len,.209,close);
 float ra=mix(roll,-.395,close);
 float rb=mix(-.41+.19*sin(n*.33+.4),-.395,close);
 vec2 va=p-vec2(xa,songline(xa));
 vec2 vb=p-vec2(xb,songline(xb));
 // A grain splits away from its own paper. Her counterpart need not move in time with her.
 c=signet(c,va,wa,ra,linen,K,sing*sm(.0,.09,.34*sing-va.y+.022*cut),0.);
 c=signet(c,vb,mix(.138+.118*lift+.027*call,.209,close),rb,K,paper,sm(47.94,49.18,B)*sm(.0,.098,.36*split-vb.y+.033*cut),1.-close);
 float chime=ev(mod(B,4.),2.31)*sm(63.86,62.,B);
 float ring=length(va)-.016-.102*(1.-chime);
 c=mix(c,paper,line(ring,.0009)*chime*.46*sing*(1.-close));
 c=mix(c,leaf,ember(va,.0059+.0046*chime));
 c=mix(c,foil(p),ember(vb,.0058+.0042*chime)*split);
 return c;
}
