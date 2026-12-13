// V. The choir is a row of tiny paper incisions. No faces or ground plane.
// Heads are the circles from the preceding movement. The negative comes alive.
float drum(){
 float b=mod(B-128.,16.);
 return (ev(b-8.,2.6)+ev(b-14.,3.3)+ev(b,2.86))*sm(177.,175.,B);
}
float song(float x,float b){
 return .126*sin(3.22*x-.153*b)+.058*cos(6.3*x-.213*b)+.047*sin(1.6*x+.32*b);
}
float derivative(float x,float b){
 return .406*cos(3.22*x-.153*b)-.365*sin(6.3*x-.213*b)+.075*cos(1.6*x+.32*b);
}
vec3 singers(vec3 c, vec2 q, float b, float sign0, float rank, float strength){
 if(strength<.002)return c;
 float direction=sign0*(1.-2.*step(.5,rank));
 float n=4.23+rank*4.08;
 float drift=b*(.016+.006*rank)*direction;
 float j=floor((q.x+drift)*n+.5);
 float noise0=h(vec2(j+31.12,2.9*rank+sign0));
 float x=j/n-drift;
 float y=song(x,b);
 float rel=x-.62*sin(.243*b);
 float accent=ga(2.8*rel);
 float beatwave=mod(b-abs(x)*.38+16.,2.);
 float step0=mark(beatwave,.235,2.29);
 float fly=sm(0.,17.,b)*(.47+.53*sm(.09,.98,Chop));
 float ripple=sin(b*.87+4.1*x+rank*1.56);
 float tall=(.039+.076*noise0+.023*fly+.031*accent+.024*step0+.016*ripple)/(1.+rank*.97);
 float offset=.079+.035*noise0+.021*ripple+.011*step0+rank*.191+.028*fly+.075*accent;
 float tail=.36+.31*ripple;
 vec2 p=vec2(q.x-x,sign0*(q.y-y)-offset);
 float narrow=.167+.126*noise0;
 vec2 v=p;
 v.y-=.51*tall;
 v.x-=.018*tall;
 v.x-=.023*v.y;
 float roll=v.y/tall;
 float warp=tall*(.135*sin(roll*3.62+1.8*noise0)+.20*roll+.047*Chop*sin(roll*3.91));
 float id0=sm(.095,.18,tall);
 float tips=.998;
 float span=(1.-roll*roll)*narrow*tall*(.76+.43*roll);
 float contour=abs(v.x-warp)-span+.0016*grain.y+.008*cut;
 float stamp=inky(max(contour,(abs(roll)-tips)*tall));
 float disk=length(p+vec2(.0,.69*tall))-.128*tall;
 float head=inky(disk+.0009*grain.x);
 vec3 tone=sign0>0.?K:paper;
 float alive=(.85+.15*Chop)*sm(.09,.3,sin(b*.32+noise0*8.)*.14+.42);
 float alpha=strength*alive*sm(1.32,.93,abs(x));
 float edge=sm(.08,.48,noise0);
 c=mix(c,tone,stamp*alpha);
 c=mix(c,mix(tone,foil(v),.77*accent+.19*step0),head*alpha);
 float nick=abs(v.x-warp+span*.36)-.00079;
 c=mix(c,foil(v),inky(nick)*stamp*alpha*(.42+.44*edge));
 return c;
}
vec3 responso(vec2 p){
 float b=B-128.;
 float cast=sm(.0,9.,b);
 float spread=sm(5.,17.,b);
 float open=sm(14.,28.,b);
 float breathe=sm(28.,33.,b);
 float accent=drum();
 float lowwave=Pressure;
 float rot0=-.12-.23*cos(.194*b)+.115*open;
 vec2 q=rot(p,rot0);
 q.y-=.46*(1.-cast)-.09*open+.04*sin(.29*b)+.035*lowwave;
 float x=q.x;
 float height=song(x,b);
 float d=q.y-height;
 float breathe0=.018*Chop*sin(3.16*x-.26*b);
 float feather=d+.147*cut+breathe0;
 float crest=d+.015*cut;
 float f=sm(.097,.26,abs(d));
 vec3 c=mix(graphite(p),paper,sm(-.004,.004,feather));
 float rough=sm(-.19,.28,cut+grain.y*.65+.21*bleed.z);
 c=mix(c,ind,sm(.0,-.011,crest)*sm(-.22,.084,d)*.93);
 c=mix(c,ice,inky(-crest)*sm(.13,-.041,d)*.93);
 float curl=.044*sin(x*6.3+.44*b+7.8*d);
 float wash=ga((d+.024)*6.);
 float flute=rul((d+.011*cut+curl*sm(.0,.25,abs(d)))*88.+.17*b,.156+.099*grain.z,pix*107.);
 c=mix(c,mix(linen,K,sm(-.016,.02,d)),flute*wash*(.36+.47*rough));
 c=mix(c,mix(ice,Pr,inky(-crest)),fleck(p,.41)*wash);
 float note=sm(.065,.78,Chop);
 // The two sides arrive in canon: first a white response, then its reverse.
 c=singers(c,q,b,-1.,1.,.27*spread);
 c=singers(c,q,b,1.,1.,.29*open);
 c=singers(c,q,b,-1.,0.,sm(-.4,4.,b)*(.75+.23*note));
 c=singers(c,q,b,1.,0.,sm(6.78,13.3,b));
 float wire=d+.017*sin(14.*x-b*.82)*(.35+lowwave);
 c=mix(c,foil(q),line(wire,.00123+.0012*accent));
 float knotX=.61*sin(b*.204-.72);
 vec2 seed=vec2(x-knotX,wire);
 float rm=.029+.013*note+.033*lowwave+.025*accent;
 float circle=length(seed);
 c=mix(c,mix(K,linen,inky(crest)),inky(circle-rm+.0026*cut));
 c=mix(c,foil(p),line(circle-rm,.00154));
 c=mix(c,leaf,ember(seed,.0063+.0054*lowwave));
 float signal=1.-exp(-1.049*mod(b,2.));
 float wr=.054+signal*(.124+.047*note);
 c=mix(c,mix(ice,Pr,inky(-crest)),line(circle-wr,.0012)*sm(.86,.1,signal)*.88);
 float cracked=.13*sw+.38*accent;
 float mark0=shoal(q,16.,.089,.95)*ga(4.3*d);
 c=mix(c,mix(paper,K,inky(-crest)),mark0*cracked);
 // Primary ink plate rises to reveal a dense silver undertone on the vocal bursts.
 float rc=length(vec2(q.x-.52*sin(b*.13),q.y+1.588-.18*sin(.21*b)))-1.123-.083*lowwave-.047*Chop;
 float edge=rc+.091*cut;
 float horiz=sm(-.19,.0,edge);
 float hair=rul((rc+.029*sin(x*6.+.24*b)+.013*cut)*92.-.1*b,.179+.073*grain.z,pix*99.);
 c=mix(c,Pr,inky(edge)*.98);
 c=mix(c,paper,hair*sm(.054,-.034,rc)*(.44+.42*rough));
 c=mix(c,foil(q),line(rc,.00101)*sm(.55,.22,abs(d)));
 return c;
}
// VI. A last held breath: ribs of paper unweave. Only the string
// that will be plucked in chapter III remains.
vec3 evensong(vec2 p){
 float b=B-160.;
 float pressure=Pressure;
 float force=drum();
 float front=sm(-1.,3.,b);
 float apex=sm(0.,8.,b);
 float drift=sm(6.,17.,b);
 float ebb=sm(14.,27.,b);
 float rest=sm(22.,31.4,b);
 float fade=sm(31.,17.,b);
 float tension=(.19+.81*sm(.04,.77,choir.z))*fade;
 float tilt=.15+.38*sin(.117*b)*fade;
 vec2 q=rot(p,tilt*fade);
 float x=q.x;
 float axis=(.17*sin(x*2.68-.23*b)+.048*cos(x*5.17+b*.121))*fade+.048*sin(x*2.73)*sm(32.,29.,b);
 axis+=.05*pressure*sin(5.*x);
 float y=q.y-axis;
 float span=(.17+.138*apex+.042*force+.036*pressure)*fade;
 vec3 c=graphite(p);
 // A broken-carved block below the silk.
 float edge=y+.044*fade+.13*cut*fade-.66*ebb;
 c=mix(c,paper,sm(-.005,.008,edge)*(1.-ebb));
 for(int j=0;j<2;j++){
  float sign0=j==0?1.:-1.;
  float xx=sign0*x;
  float yy=sign0*y;
  float rhythm=sin(3.19*xx+.18*b+.74*sign0);
  float bearing=.232*sign0*cos(.18*b)+.11*drift;
  float swell=.45+.56*ga((xx-bearing-.094)*1.82);
  float radius=span*(.061+1.41*swell+.15*rhythm);
  float cross0=yy-radius;
  float distance0=cross0+cut*.115*fade;
  float mat=sm(.12,-.045,distance0)*sm(-.01,.061,yy);
  vec3 base=mix(Pr,K,.37+.32*rhythm);
  vec3 paint=mix(ice,linen,.61+.36*rhythm);
  if(j==0){base=mix(paper,ice,.41+.31*rhythm); paint=K;}
  float stray=sm(-.27,.31,grain.z+.37*bleed.y+cut);
  c=mix(c,base,mat*fade);
  // An engraving defined in physical distances to avoid chatter as it vanishes.
  float z=yy+.056*fade*sin(.73*sign0+.22*b+6.22*xx+6.*yy)+.006*cut;
  float grooves=rul(z*91.-.31*b,.184+.084*grain.z,pix*102.);
  c=mix(c,paint,grooves*mat*(.45+.53*stray)*fade);
  float edge0=ga(14.*distance0)*sm(.22,.39,grain.z+.47*bleed.x);
  c=mix(c,paint,edge0*fade);
  c=mix(c,foil(p),line(cross0,.00086)*fade*.84);
  // A single dark leaf and its counterprint split away from the hinge.
  float off=.156+.158*drift+.058*ebb;
  float len=(.057+.099*apex+.015*pressure)*fade;
  vec2 v=vec2(xx-off,yy-1.24*len);
  float shape=plumeBit(rot(v,.43-.27*drift),max(.001,len),.29,.83);
  float pin=ember(v+vec2(.34*len,1.17*len),.128*len);
  vec3 ink0=j==0?K:paper;
  c=mix(c,ink0,max(shape,pin)*fade);
 }
 float crumb=shoal(rot(p,.16),13.,.087,.63);
 float lint=shoal(rot(p,-.19),33.,.058,.46);
 c=mix(c,ice,(crumb*.71+lint*.37)*sm(.38,.12,abs(y))*sm(9.,15.,b)*fade);
 float string0=y+.022*sin(x*14.+b*.7)*fade+.017*sin(x*11.)*pressure;
 float tendril=sm(.89,.021,abs(x));
 float film=sm(.04,.0,abs(string0))*(.21+.54*pressure)*tendril;
 c+=vec3(.13,.107,.064)*film;
 c=mix(c,foil(p),line(string0,.00101+.00039*tension)*(.69+.29*fade));
 float carrier=(.073*sin(.29*b)*fade-.276*sm(19.,32.,b));
 vec2 key=vec2(x-carrier,string0);
 float rad=.055*fade+.0066+.018*pressure;
 c=mix(c,K,inky(length(key)-rad));
 c=mix(c,foil(p),ring(key,rad,.00165)*fade);
 c=mix(c,leaf,ember(key,.0061+.015*pressure));
 return c;
}
