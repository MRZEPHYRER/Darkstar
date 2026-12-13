// Each pulse is a single expanding imprint on the paper. Its radius grows
// monotonically from the accent. Nothing in the scene shakes about a fixed point.
vec3 consonants(vec3 c,vec2 p,vec2 pole,float d,float a){
 float grain0=sm(-.165,.23,.032+.33*grain.y+.46*bleed.y+cut);
 float crown=sm(-.12,.78,cos(a*2.-.286*V)+.19*cut);
 float rise=phase5(23.,33.,66.,91.);
 float edge=sm(.165,.027,abs(d));
 // Gold and silver deposited on the corona by the turning wet ends of the strokes.
 float rake=teeth(a*max(.28,R)+.0015*script,d,91.,.199+.127*crown);
 float chisel=teeth(a*max(.28,R)-.003*script,d,151.,.14);
 float skip=sm(.01,.32,length(p-pole));
 float beam=rise*edge*(.19+.81*crown)*(.48+.57*grain0)*skip;
 c=mix(c,linen,rake*beam*.87);
 c=mix(c,leaf,chisel*beam*.81);
 if(V<31.88||V>98.25)return c;
 for(int i=0;i<5;i++){
  float when=i==0?32.:i==1?48.:i==2?64.:i==3?80.047:88.05;
  float age=V-when;
  if(age<-.02||age>10.2)continue;
  float lift0=sm(-.02,.34,age)*sm(10.2,3.5,age);
  float l=max(age,0.);
  float scale0=1.-exp(-.477*l);
  float inner=i<2?1.:-1.;
  float ar=inner*d;
  float m=i<2?.48:i==2?.64:.48;
  float dist0=ar-m*scale0;
  float across=sm(-.006,.018,ar)*sm(.055,-.036,dist0);
  float light=sm(.28,.97,.51+.45*cos(a*2.0+.3*when-.34*l)+.12*cut);
  float envelope=ga(dist0*10.5);
  float g=lift0*(.22+.76*light);
  float engraving0=relief(dist0+.007*sin(a*5.+l*.5)*sm(.03,.18,R+d),79.,.159,1.25);
  c=mix(c,mix(cobalt,ultra,grain0),envelope*g*.59);
  c=mix(c,ice,engraving0*across*g*(.27+.53*envelope));
  c=mix(c,foil(p),line(dist0,.00147)*g);
  c=mix(c,linen,line(dist0+.008,.0011)*g);
  if(i>=3){
   // The sharp metallic sounds travel away from the point the hand crossed.
   float s=length(p-pole);
   float transit=age-.017-1.81*s;
   float aa=sm(.0,.168,transit)*sm(1.63,.18,transit);
   float f=aa*ga(d*11.);
   c=mix(c,leaf,teeth(a*R,d,53.,.256)*f);
   c+=vec3(1.,.76,.55)*f*(.16+.31*grain0+.24*ga(d*49.));
  }
 }
 return c;
}
