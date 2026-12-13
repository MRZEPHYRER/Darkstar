// Opening. One gold pin survives the previous print. The outer edges of the
// corona turn through the paper as an unfurling logarithmic spiral.
vec3 shell(vec2 p){
 float b=max(B,0.);
 float unfold=sm(0.,5.8,b);
 float slip=sm(5.84,9.,b);
 float reply=sm(15.62,19.,b);
 float turn=sm(21.,28.,b);
 float lift=.5+.5*sin(b*.307-.54);
 float ruffle=sm(.49,.96,choir.y);
 float scale0=sm(0.,1.94,b);
 vec2 center=vec2((-.26+.072*cos(.28*b))*slip+.42*reply-.19*turn,.092*sin(.23*b)*unfold);
 float spin=.46*b+.36*lift+slip*.57+1.32*reply-.22*turn;
 center=mix(center,vec2(-.096,.081),sm(25.,28.,B));
 vec2 q=p-center;
 float theta=atan(q.y,q.x),radius=length(q);
 vec3 c=graphite(p);
 float omega=sin(2.*theta-.91*spin+2.*radius)+.37*cos(3.*theta+.4*b);
 float shellR=.036+scale0*(.205+.099*slip+.094*lift+.075*turn+.04*Tongue+.07*ruffle);
 float body=shellR*(1.+(.162+.04*Gold)*omega*scale0);
 float mic=sm(.05,.25,radius)*unfold;
 float r=radius+.012*cut+.0011*grain.y;
 float a=theta-spin+.21*sin(.39*b+theta*2.)+.49*r;
 float dr=r-body;
 float drift=ga(dr*6.)*(.51+.35*lift)*scale0;
 c=mix(c,ind,drift*.56);
 // Wave that runs beyond the leaves of the shell
 float pulse=mod(G,8.);
 float ripple=radius-.035-1.21*(1.-exp(-.41*pulse));
 c=mix(c,ice,line(ripple+.005*cut,.0011)*ev(pulse,.54)*.79);
 float rib=rul(92.*(dr+.024*sin(theta*6.+2.*radius+b*.2)+.012*cut),.132+.05*grain.y,pix*112.);
 c=mix(c,ice,rib*drift*(.34+.41*Prick));
 // Two offset spirals share a continuous edge. Main block is wide, inside cuts are finer.
 float domain=log(max(.003,radius)/body)*1.06-a/TAU+.11*sin(2.*a-.37*spin)+.024*cut;
 float s=fract(domain);
 float cover=sm(.26,-.045,dr+.042*cut+.033*sin(3.*theta-b*.2));
 float relief=sm(.036,.152,radius)*scale0*cover;
 float wedge=.5+.5*cos(a+1.5*s+.31*b);
 float lum=sm(-.14,.57,s+.41*wedge-.47+.22*grain.z+.11*bleed.z);
 float broad=sm(.036,.081,s)*sm(1.,.982,s);
 float engraver=1.86*pix/max(radius,.045);
 float burin=rul((s+.072*sin(3.*a+.27*b+3.*s))*19.+.15*b,.214+.093*grain.z,min(.486,engraver*16.));
 float lip=sm(.74,.886,s+.096*cut+.074*sin(3.*a+b*.34));
 vec3 plate=mix(Pr,ice,.10+.26*lum);
 plate=mix(plate,linen,burin*(.38+.57*lum));
 plate=mix(plate,mix(ice,linen,lum),lip*(.12+.85*wedge));
 plate=mix(plate,K,sm(.17,.029,s)*.8);
 c=mix(c,plate,relief*(.22+.77*broad));
 float barbs=sm(.23,.48,grain.x+.49*bleed.z+cut*.61);
 c=mix(c,paper,barbs*ga(14.*dr)*unfold*.89);
 float arris=cell(domain);
 c=mix(c,foil(q),sm(.0023+pix,.0017-pix,arris*max(.06,radius))*sm(.036,.15,radius)*cover*unfold);
 c=mix(c,linen,line(dr,.0009+.00119*Tongue)*scale0*.62);
 // The bright point turns into a guide wire
 float f=.036+(.013+.049*lift+.033*Gold)*scale0;
 c=mix(c,K,inky(radius-f+.002*grain.y));
 c=mix(c,foil(p),line(radius-f+.005*cut,.00185));
 float stem=q.y-(.092*unfold+.011*Bell)*sin(q.x*3.73)*sin(.34*b+1.58*q.x)-q.x*.099*sin(.46*b);
 float draw=sm(-.59,1.71,B);
 c=mix(c,foil(q),line(stem,.00096)*sm(1.23*draw+.03,1.16*draw,abs(q.x))*draw*.89);
 c=mix(c,leaf,ember(q,.008+.0084*Tongue*sm(.0,.15,b)+.0062*Prick*unfold));
 if(B>=4.) c=needle(c,q-vec2(.642*cos(.098*b-.13),-.172+.043*sin(.52*b)),mod(B,8.)-4.,.91);
 float sand=shoal(rot(q,.078*b),22.,.056,.84)*sm(.22,.014,abs(dr));
 c=mix(c,ice,sand*(.26+.67*Prick)*unfold);
 return c;
}
// The central imprint travels through two thin sheets meeting edge-on.
// Each voice speaks by turning its paper inside out.
vec3 bellows(vec2 p){
 float b=B-32.;
 float u=b/32.;
 float glide=sm(-2.,9.,b);
 float reply=sm(13.7,19.,b);
 float crown=sm(22.,28.,b);
 float quiet=sm(27.88,32.,b);
 float bend=sin(.226*b)+.19*Tongue;
 float tilt=-.53+.68*glide+.39*reply-.86*crown+.34*quiet;
 vec2 anch=mix(vec2(-.096,.081),vec2(.24*cos(u*PI+.29),.045*sin(.4*b)),sm(1.,11.,b));
 vec2 q=rot(p-anch,tilt);
 float sx=q.x;
 float mid=(.063+.069*glide)*sin(sx*3.+b*.236)+.04*sin(sx*6.2+.19*b);
 mid-=sm(9.,.0,b)*((.063+.069*glide)*sin(b*.236)+.04*sin(.19*b));
 float y=q.y-mid;
 float throat=.16+.083*cos(b*.386)+.04*Tongue;
 float force=sm(.52,.97,choir.y);
 vec3 c=graphite(p);
 for(int j=0;j<2;j++){
  float sign0=j==0?1.:-1.;
  float lead0=j==0?1.-reply:reply;
  float x=sign0*sx;
  float Y=sign0*y;
  float shoulder=sin(x*2.4-.134*b+sign0*.67);
  float amp=.29+.12*lead0+.06*force+.065*sin(.18*b+sign0)+.045*Tongue;
  float sweep=exp(-pow(abs((x-.42+.133*sin(b*.29+sign0))/.58),2.));
  float under=.009+throat*.45*(1.-sweep)+.083*shoulder+.049*sin(2.42*x+b*.21);
  float W=.035+amp*sweep*1.32+.16*quiet;
  float e=Y-under;
  float edge=e-W+.148*cut;
  float flut=e/W;
  float pleat=flut+.053*sin(x*6.1+b*.183+4.1*flut)+.012*cut;
  float principal=sm(.034,.36,W)*sm(-.05,.005,e)*sm(.018,-.018,edge);
  float grainbed=sm(-.16,.18,grain.z+.63*cut+.23*bleed.x);
  float pen=rul(45.*pleat-.21*b,.238+.074*grain.z,min(.42,pix*59./W));
  float sine=cos(1.61*x+2.9*flut+.33*b);
  float swell=sm(-.86,.48,sine+.29*cut)*.85;
  vec3 sha=mix(Pr,ice,(.17+.53*lead0)*swell);
  sha=mix(sha,K,pen*(.31+.54*grainbed));
  sha=mix(sha,linen,(1.-pen)*(.21+.67*swell)*(.45+.51*grainbed));
  c=mix(c,sha,principal*.97);
  c=mix(c,ice,line(e+.002*grain.y,.0012)*sm(.0,.3,W)*.88);
  float page=sm(.033,.176,edge+.062*grain.z)*sm(.26,.36,W);
  c=mix(c,mix(fog,paper,.96),page*(.49+.51*glide));
  c=mix(c,foil(q),line(e-.005,.00086)*sm(.09,.32,W)*.95);
  float tear=ga(19.*edge)*sm(.24,.46,grain.z+bleed.y*.59);
  c=mix(c,paper,tear*.87);
 }
 float window=length(vec2(sx,.90*y))-.065-.091*force-.03*Tongue-.065*quiet;
 c=mix(c,K,inky(window+cut*.012));
 c=mix(c,foil(q),line(window,.00113));
 float pin=y+.024*sin(sx*6.+t*.58)*sin(3.*sx);
 c=mix(c,foil(q),line(pin,.00142+.00064*Prick));
 c=mix(c,linen,ember(vec2(sx,pin),.009+.011*Tongue+.008*Prick));
 c=needle(c,q-vec2(-.54*cos(.114*b-.12),.135),mod(b,8.)-4.,.92);
 return c;
}
