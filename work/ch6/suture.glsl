// A continuous correspondence between the single mark on the limb,
// the outer fingertip of the palm, and the right hand of the small cut.
vec2 palmTip6(){return palm6.xy+rot(tips.zw*palm6.z,-palm6.w);}
vec2 humanTip6(){return solo6.xy+rot(tips.xy*solo6.z,-solo6.w);}
vec2 contact6(){
 vec2 start=peg6+vec2(-1.827,.416+.174*sin(N*.19));
 if(N<24.)return start;
 if(N<61.)return mix(start,palmTip6(),in6(24.,34.));
 if(N<73.)return mix(palmTip6(),humanTip6(),in6(64.,71.));
 return humanTip6();
}
vec3 cord6(vec3 c,vec2 p){
 vec2 goal=contact6();
 vec2 path=goal-peg6;
 float len=max(length(path),.001);
 float azimuth=atan(path.y,path.x);
 vec2 u=rot(p-peg6,-azimuth);
 float m=sat(u.x/len);
 float release=in6(125.67,128.24);
 float blank=sm(-.006,.004,abs(m-.53)-.56*release);
 float arch=sin(PI*m);
 float slack=.022+.194*(1.-in6(18.,36.))+.046*span6(39.,48.,81.,93.);
 float base=slack*sin(N*.264+.51)+.028*cos(4.32*m-N*.189);
 float y=u.y-arch*base;
 vec2 old=p-peg6;
 float orig=old.y-.09*old.x-.22*old.x*old.x;
 float raw=mix(-orig,y,in6(.1,10.));
 float free6=sm(.0,.096,len);
 float print0=sm(-pix,.001,u.x)*sm(len+.002,len-.001,u.x)*free6;
 float tear=sm(.125,.0,abs(m-.53))*peel*in6(109.,123.);
 raw+=arch*.013*sin(31.*m+N*1.64)*peel*in6(107.,115.);
 raw+=release*(m<.53?.12:-.094)*arch;
 float tension=span6(95.,108.,125.67,128.2);
 float exposed=span6(79.,93.,127.1,129.);
 float halo=sm(.036,.003,abs(raw))*print0;
 c=mix(c,linen,.68*halo*exposed*blank);
 float fan=.028+.078*arch*(1.-in6(56.,86.))+.016*hush6;
 float echo0=raw-.077*arch*cos(6.5*m-.183*N);
 float bristle=relief(echo0+.00164*N,102.,.126,1.);
 float cloak=ga(echo0/max(.001,fan))*sm(.04,.19,abs(u.x))*print0;
 float alive=print0*blank*(1.-in6(127.,129.));
 float fray0=tear*sm(.11,.6,h(vec2(floor(m*124.),6.)));
 c=mix(c,ultra,cloak*span6(.98,5.5,46.,61.)*(.13+.18*inkpot6()));
 c=mix(c,ice,cloak*bristle*span6(.1,6.,70.,87.)*.43);
 c=mix(c,linen,line(echo0-fan*.77,.00078)*span6(.12,4.,41.,64.)*print0*.57);
 c=mix(c,K,line(raw+.00131,.00247)*alive*exposed*.98);
 // Three successive scratches separate the filaments. They recoil
 // separately into the star and the lifted fingertip.
 for(int j=0;j<4;j++){
  float f=float(j);
  float e=(j%2==0?1.:-1.)*(.016+.018*f);
  float split=raw-arch*e*(.14+peel*.87+.17*sin(N*.561+.44*f)+.42*release);
  float cutback=sm(-.006,.012,abs(m-.53)-.58*in6(125.32+.11*f,127.61+.19*f));
  c=mix(c,mix(midnight,gold,.277*f),line(split,.00094)*cutback*print0*tension*(.29+.61*peel));
 }
 vec2 at=rot(p-(peg6+.53*path),N*.138);
 float burst0=span6(125.55,125.92,126.,128.16);
 float radius=.42*in6(125.65,128.7);
 c=mix(c,K,line(length(at)-radius,.00147)*burst0*.75);
 c=mix(c,leaf,line(length(at)-radius+.007,.00183)*burst0);
 c=mix(c,K,shoal(at,17.,.134,.12)*sm(radius+.058,radius-.011,length(at))*burst0*.92);
 c=twine(c,p,raw,.00141+.00027*pressure6,alive*(1.-fray0));
 c=mix(c,linen,line(raw,.00062)*alive*(.36*pressure6+.61*peel));
 // One short light trace for each sung syllable, without displacing the thread.
 float pulse0=(1.-sm(.01,.076,abs(m-fract(tones[2].z))))*pressure6*print0;
 c=mix(c,leaf,pulse0*ga(raw*144.));
 return c;
}
vec3 stamp6(vec3 c,vec2 p,float ds){
 float r=length(p-peg6);
 float w=1.-in6(129.,142.);
 float k6=.023-.008*in6(19.,41.)-.004*in6(62.,81.)-.004*in6(109.,127.);
 float speaking=span6(1.,4.,54.,63.);
 float k=tones[2].z;
 float dist0=fract(k);
 float cycle=1.-exp(-3.*dist0);
 c+=vec3(.85,.66,.38)*ga(25.*r)*(.29*pressure6+.21*bass6+.28*peel);
 c=mix(c,ice,line(r-k6-.028-.119*cycle,.00097)*speaking*sm(1.,.18,dist0)*.74);
 c=mix(c,leaf,line(r-k6-.015-.054*cycle,.00104)*speaking*sm(.99,.1,dist0));
 c=mix(c,K,inky(r-k6)*w);
 c=mix(c,foil(p),line(r-k6,.00126)*w);
 c=mix(c,leaf,ember(p-peg6,k6*.297+.00058)*w);
 return c;
}
vec3 palmPrint6(vec3 c,vec2 p,float d){
 float appear=span6(25.3,33.,65.,72.4);
 if(appear<.001)return c;
 vec2 q=rot(p-palm6.xy,palm6.w)/palm6.z;
 float shadow=sm(.138,-.125,d);
 vec3 ink=mix(K,snow(p),shadow);
 vec3 negative=mix(linen,midnight,shadow);
 float mat=sm(-.31,.16,q.x+.78-.86*(1.-appear)+.21*cut);
 float g=sm(.14,.27,abs(q.y+.163));
 float rate=span6(48.,62.,66.5,72.);
 vec2 register0=vec2(.024,.039)*sin(.187*N)+.4*misregister(p);
 float pull=span6(37.,46.,69.,72.);
 for(int i=2;i>0;i--){
  float a=float(i);
  vec2 warp=q+register0*(.36+.24*rate)*a+vec2(.09*a,.035*a)*pull;
  c=largeCut(c,warp,1.,i==1?cobalt:ice,midnight,.62,appear*.28*pull*mat);
 }
 float stroke=relief(q.x+.56*q.y+.102*sin(q.y*9.+N*.132),72.,.138,1.);
 ink=mix(ink,ultra,.16*(1.-shadow)+.07*stroke+.34*stroke*sm(.083,.45,q.y));
 float sliver=sm(.52,.81,h(vec2(floor(109.*q.y),5.4)));
 float lift=1.-.61*rate*sliver;
 c=largeCut(c,q,1.,ink,negative,.37,mat*lift*appear);
 return c;
}
vec3 little6(vec3 c,vec2 p,float d){
 float gain=span6(63.81,70.2,161.,174.3);
 if(gain<.001)return c;
 vec2 q=rot(p-solo6.xy,solo6.w);
 float h0=solo6.z;
 float threshold=p.y-solo6.y+.013*cut;
 float inverse=1.-sm(-.009,.009,.39*in6(89.,91.7)-.173-threshold)
                  *sm(-.009,.009,.37*(1.-in6(132.,135.))-.181-threshold);
 float separate=sm(.93*h0,.36*h0,length(q-vec2(0.,.28*h0)));
 vec3 counter=mix(paper,K,inverse);
 vec3 ink=mix(K,linen,inverse);
 float counterlight=1.-in6(131.,136.);
 // Use local paper values at the reversal to avoid a dark matte around her.
 c=mix(c,counter,separate*gain*mix(.30,.47,counterlight));
 vec2 offset=vec2(.0025,.00176);
 c=impression(c,q+offset,0.,h0,counter,counter,gain*.68);
 c=impression(c,q-offset,0.,h0,counter,counter,gain*.68);
 c=impression(c,q,0.,h0,ink,mix(cobalt,counter,.34),gain);
 return c;
}
