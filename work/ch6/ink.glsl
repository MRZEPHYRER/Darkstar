// VI. Left and right pages share a single moving tangent.
float N, radius6,bearing6,swelling, abrasion,pressure6, noise6,peel, bass6, gust, hush6;
vec2 peg6,centre6;
vec4 palm6,solo6;
float in6(float a,float b){return sm(a,b,N);}
float span6(float a,float b,float c,float d){return in6(a,b)*(1.-in6(c,d));}
vec2 ray6(float a){return vec2(cos(a),sin(a));}
float echo6(float age,float w){return sm(-.012,.14,age)*exp(-max(.0,age-.14)*w);}
void calibrate6(){
 N=beat-896.;
 float bias=beat-info.w;
 vec4 g0=tones[0]+tones[1]*bias;
 peg6=g0.xy;
 radius6=g0.z;
 bearing6=g0.w;
 centre6=peg6-ray6(bearing6)*radius6;
 palm6=tones[4]+tones[5]*bias;
 solo6=tones[6]+tones[7]*bias;
 swelling=in6(112.,167.);
 pressure6=sat(tones[2].x);
 hush6=sat(tones[2].y);
 bass6=N<63.96?0.:echo6(tones[8].x+bias,1.97)*tones[8].w;
 gust=span6(62.8,65.,96.,106.);
 float r1=ga((N-65.59)*3.3)+ga((N-66.8)*4.8)+ga((N-67.42)*3.4);
 float r2=ga((N-81.53)*2.2)+ga((N-83.71)*3.2);
 abrasion=sat(.39*gust+.52*(r1+r2)+.49*gust*tones[9].x+.39*bass6*gust);
 peel=sat(span6(112.87,113.51,114.48,115.16)+span6(117.57,118.2,118.83,119.54)+span6(123.38,125.64,126.5,127.12));
 noise6=in6(143.,182.96);
}
float mica6(vec2 p){return sm(.186,.468,.82*grain.y+.59*bleed.y+.32*grain.z+.4*cut+.08*noise(p*29.));}
float inkpot6(){return sm(-.221,.232,.39*bleed.x+.21*grain.y+cut);}
float fold6(vec2 q,float stride,float seed){
 float zone=floor(q.y*stride+.011*cut+seed);
 return (h(vec2(zone,seed))-.5)*sm(.19,.91,h(vec2(zone,.3521)));
}
vec2 misregister(vec2 p){
 vec2 q=rot(p-peg6,-.26-.27*sin(N*.079));
 float a=fold6(q,38.,1.37)+.42*fold6(q,121.,.13)+.18*fold6(q,267.,3.6);
 return rot(vec2(a,.12*fold6(q,57.,.03)),.32);
}
vec3 liquid6(vec3 c,vec2 p,float d,float phi){
 float shine=inkpot6();
 float strength=in6(.6,3.97)*(1.-in6(62.15,66.));
 float accent=sm(-.03,.62,cos(2.*phi-.24*N));
 // The hollow answer preceding each whispered fragment travels along the limb.
 for(int k=0;k<2;k++){
  float u=mod(N,8.)+8.*float(k);
  float progress=1.-exp(-u*.23);
  float w=sm(0.,.34,u)*sm(10.4,3.,u)*strength;
  float mark=d-progress*(.572+.136*cos(2.*phi+.272*N));
  float r=ga(mark*13.)*w;
  c=mix(c,ultra,r*(.31+.42*shine));
  c=mix(c,ice,r*relief(mark-.007*u,107.,.149,1.)*(.43+.33*accent));
  c=mix(c,leaf,w*line(mark,.00116)*(.58+.33*shine));
  c=mix(c,ice,w*line(mark+.0128,.00092)*.73);
  float inward=d+.31*progress+.067*progress*sin(4.*phi-.31*N);
  c=mix(c,ice,w*line(inward,.00089)*(.3+.5*accent));
  c=mix(c,ice,w*relief(inward,92.,.114,1.)*ga(inward*29.)*.31);
 }
 return c;
}
vec3 plate6(vec2 p,float d,float phi){
 float sunlight=span6(26.,34.,57.,65.);
 float turn=span6(82.,98.,126.,138.);
 float bright=sat(.69*sunlight+.985*turn+.094*span6(136.,143.,153.,166.)+.033*noise6);
 float lap=sm(.0,.76,cos(2.*phi-.104*N)+.39*cut);
 float paint=inkpot6();
 float flake=mica6(p);
 float cloud=noise(p*2.23+vec2(-.016*N,.009*N))-.5;
 float ring=sm(.414,.011,abs(d)+.031*cut);
 float narrow=sm(.168,.008,abs(d));
 float sink=sm(.4,.0,abs(d+.16*cloud+.028*cut));
 vec3 dark=darkstock(p)*.91;
 vec3 blue=mix(midnight,cobalt,.18+.41*paint+.41*lap);
 vec3 pale=snow(p);
 float shell=d+.003*cut;
 float rip=sm(.16,-.04,d+.24*sin(phi*2.+.103*N)+.183*cut+.18*cloud-.23);
 float orbit0=sm(.146,.014,abs(d+.097+.036*sin(phi*4.+.151*N)));
 vec3 day=mix(dark,blue,.18+.71*ring);
 float daylight=sm(-.13,.21,bright*.68+.19*rip-.31+.12*cut+.33*cloud);
 day=mix(day,pale,daylight*(1.-in6(124.8,139.)));
 // An answering field of curved cuts, initially very sparse.
 float return6=span6(1.8,5.6,29.,34.);
 float foldY=d-.124*sin(3.*phi-.131*N)-.111*cos(phi*2.+.253*N);
 float body6=sm(.37,.0,abs(foldY-.46-.04*hush6));
 float trills=relief(foldY-.008*N,69.,.098,1.11);
 day=mix(day,cobalt,return6*body6*body6*(.07+.21*paint));
 day=mix(day,ice,return6*trills*body6*(.19+.27*paint));
 day=mix(day,foil(p),line(foldY-.408,.00092)*return6*body6*(.24+.39*paint));
 float shine=(.418+.57*paint);
 float blacklines=relief(d+.014*sin(phi*2.+.084*N),71.,.131,1.);
 float lighter=relief(shell+.0028*N,104.,.113,1.);
 day=mix(day,mix(ultra,K,.32+.44*paint),blacklines*(.16+.49*ring)*daylight);
 day=mix(day,ice,lighter*(.06+.38*sink)*(1.-daylight*.72));
 day=mix(day,ice,flake*(.22+.31*ring));
 day=mix(day,ultra,ring*(.07+.21*lap)*shine);
 day=mix(day,linen,sm(.16,.0,d)*(.64+.34*shine)*(.57+.3*lap));
 day=mix(day,linen,sm(.029,.0,d));
 vec3 night=mix(dark,midnight,.09+.32*ring);
 night=mix(night,ultra,orbit0*lap*(.128+.31*paint)*(.92-.42*turn));
 night=mix(night,ice,flake*(.044+.23*ring+.044*swelling));
 float lamella=relief(d+.018*sin(phi*3.+.076*N),91.,.135,1.);
 night=mix(night,ice,(.035+.28*orbit0+.19*narrow)*lamella*shine);
 night=mix(night,foil(p),line(d+.073+.034*sin(3.*phi+.111*N),.00102)*lap*.62);
 float rim=teeth(phi*max(radius6,.37),d,131.,.11+.147*swelling+.085*lap);
 float offset0=.014+.013*sin(phi*3.+N*.071);
 vec3 c=mix(day,night,torn(d,.006));
 c=mix(c,ice,line(d-offset0,.00092)*.67);
 c=mix(c,ice,line(d+.012,.00071)*.58);
 c=mix(c,linen,line(d,.00233));
 c=mix(c,foil(p),line(d,.00125));
 c=mix(c,ice,rim*(.37+.51*swelling)*shine);
 c=mix(c,leaf,teeth(phi*radius6,d,47.,.073+.14*swelling)*.73);
 return liquid6(c,p,d,phi);
}
// Read the wet strands against the actual value underneath, so the paper can invert.
vec3 strokes6(vec3 c,vec2 p,float d){
 vec2 uv=vec2(p.x*info.y/info.x,p.y)+.5;
 vec4 texture6=textureLod(sampler2D(winds,smp),uv,0.);
 if(texture6.a<.0001)return c;
 vec3 dye=texture6.rgb/max(.003,texture6.a);
 float v=dot(c,vec3(.2126,.7152,.0722));
 vec3 optic=mix(linen,K,sm(.34,.69,v));
 vec3 pigment=mix(optic,mix(ultra,cobalt,sm(.31,.67,v)),dye.g);
 pigment=mix(pigment,foil(p),dye.b);
 float cover=texture6.a*(.72+.27*dye.r+.072*grain.x);
 cover*=1.-.95*sm(.013,-.118,d)*swelling;
 cover*=1.-.51*span6(113.,120.,125.7,129.);
 float tipWarp=dye.b*dye.r;
 pigment=mix(pigment,leaf,tipWarp*.29*span6(3.,7.,53.,61.));
 c=mix(c,pigment,cover);
 return c;
}
