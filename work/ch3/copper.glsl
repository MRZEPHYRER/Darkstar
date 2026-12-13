// III. Human. Work in paper heights. The grain remains locked to the support.
float B,call,chord,breath,pulse;
vec3 graphite(vec2 p){
 return mix(Pr,K,.88-.15*haze(p)+cut*.17);
}
float gilt(vec2 p){
 return sm(-.22,.17,.14+cut+.61*grain.x+.27*grain.z);
}
float torn(float d,float w){
 return inky(d+w*(.39*cut+.22*grain.y+.13*bleed.x));
}
float crest(float at0,float span, float fall){
 return sm(at0-.045,at0+span,B)*exp(-max(B-at0-span,0.)*fall);
}
float hatch(float y,float n,float w,float aa){
 float m=n*pix*aa;
 float g=rul(y*n,w+.068*grain.y,max(.005,m*.73));
 return mix(g,2.*w,sm(.37,.81,m));
}
float scurf(vec2 p){
 return sm(.24,.49,.75*grain.y+.54*bleed.y+.37*grain.z+.31*cut);
}
vec3 twine(vec3 c,vec2 p,float d,float v,float gain){
 float near=sm(.018,.0,abs(d));
 c+=vec3(.106,.081,.045)*near*gain;
 c=mix(c,foil(p),line(d,v)*gain);
 return c;
}
float hinge(float x){
 return .075*sin(2.78*x+.122*B-1.37)-.053*cos(4.3*x-.101*B)+.112*sin(1.51*x-.131*B+1.5);
}
float edge0(float x){
 return hinge(x)*sm(5.6,26.,B)+.023*sin(x*7.5-B*.267)*sm(10.,19.,B);
}
float pluck(float x){
 float w=0.;
 for(int i=0;i<10;i++){
  float a=tones[i].x+(t-info.z);
  if(a<-.006||a>1.09)continue;
  float key=tones[i].y;
  float idx=tones[i].z;
  float locus=-.276+key*(.39+sm(4.,24.,B)*.89)-.39*sm(5.,17.,B)+.082*sin(.34*idx);
  float xx=x-locus;
  float z=a*1.45-abs(xx);
  w+=.019*ga((z-.025)/(.09+a*.29))*sin(32.*z+idx*2.78+13.*a)*exp(-2.46*a)*(.46+.54*tones[i].w);
 }
 return w;
}
// The same torn mark on two plates. No anatomy or ground. The fold is cut through to the other side.
vec3 signet(vec3 c,vec2 p,float len,float roll,vec3 ink,vec3 veil,float inked,float stamp){
 if(inked<.001)return c;
 vec2 v=rot(p,roll);
 float l=max(.0001,len);
 vec2 q=v/l;
 if(abs(q.x)>1.46||abs(q.y-.36)>1.)return c;
 float y=q.y;
 float sh=sin(B*.284+stamp*1.2);
 float w=clamp(y,0.,1.03);
 float drag=.53+.16*sh+.056*call;
 float bend=w*w*(-.61-.16*sh)+.22*w*sin(w*4.2+stamp+.09*B);
 float u=q.x-bend;
 float split=sm(.21,.75,w);
 float left=-.026-.112*sm(.0,.155,w)-w*.121+.087*sin(6.3*w)*split;
 float right=.011+.093*sm(.0,.364,w)-w*.031+.13*sin(4.*w-.43)*split;
 float tornEnd=(.839+.197*sin(u*10.+.66)+.057*sin(24.*u+2.1)+.033*sin(44.*u)+.023*sin(u*111.)+.009*sin(213.*u));
 float edge=max(max(left-u,u-right),max(-y+.004+1.1*u*u+.07*u,y-tornEnd));
 float sliver=abs(u+.079-.087*sin(4.*w+.6))-.015*sm(.26,.86,w);
 float mask=torn(edge*l,.011+.075*l);
 float ripple=torn(max(max(y-.82,-y+.04),sliver)*l,.0022);
 vec2 bulb=rot(q-vec2(-.008,-.116),.28);
 float phi=atan(bulb.y,bulb.x);
 float crest0=length(bulb*vec2(.906,1.208))-.092+.0042*sin(3.*phi+.68)+.0028*cos(8.*phi+.094*B)+.002*sin(17.*phi-1.1);
 float knot=torn(crest0*l,.011+.045*l);
 float print0=max(mask,knot);
 c=mix(c,ink,inked*print0);
 c=mix(c,veil,inked*mask*ripple*.79);
 float glint=inky(l*(abs(u-left-.035)-.0048))*mask;
 c=mix(c,foil(v),inked*.69*glint);
 return c;
}
