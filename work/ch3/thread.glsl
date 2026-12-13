// 1. A string with a memory. The counter-voice follows two quavers behind.
vec3 pinpricks(vec3 c,vec2 p,float weight){
 float second=sm(15.8,18.9,B);
 float open=sm(3.,22.,B);
 float launch=sm(23.,32.,B);
 for(int i=0;i<10;i++){
  vec4 event=tones[i];
  float a=event.x+t-info.z;
  if(a<-.009||a>2.107)continue;
  float m=event.y;
  float idx=event.z;
  float vol=event.w;
  float salt=h(vec2(idx+9.,.55));
  float locus=-.276+m*(.39+open*.89)-.39*sm(5.,17.,B)+.082*sin(.34*idx);
  float r=a*(.081+.088*m+.171*open);
  float dir=salt>.345?-1.:1.;
  float dx=r*(.11+.77*sin(.49*idx+.6))+.016*sin(3.3*a)*m;
  float cx=locus+dx;
  float cy=edge0(locus)+dir*(r*(.67+.53*salt)+.016*sin(4.2*a));
  vec2 v=p-vec2(cx,cy);
  float decay=sm(1.03+open*.86,.017,a)*weight;
  float debut=exp(-max(a,0.)*8.);
  float rad=.008+.012*vol+.009*debut+.006*open;
  if(abs(v.x)<.31&&abs(v.y)<.33){
   float re=(.016+.19*(1.-exp(-max(.0,a)*2.74)))*(.47+.49*vol);
   float angle=atan(v.y,v.x);
   float u=length(v)-re;
   float ring=line(u,.00088+.00075*debut)*sm(.633,.0,a)*(.4+.41*sin(angle+salt*34.));
   float arc=line(u+.008,.00075)*sm(.26,.046,a)*sm(-.5,.84,sin(angle-idx));
   float dust=scurf(p)*ga(67.*u)*sm(.7,.0,a);
   c=mix(c,paper,(ring+arc*.41+dust*.52)*decay*(.39+.58*debut+.14*open));
   float wisp=.81*shoal((v-vec2(dx*.4,dir*r*.16))*.78,56.,.105,.62)*ga(length(v)*18.)*sm(.76,.09,a);
   c=mix(c,ice,wisp*decay);
   float mark=ember(v,rad*(.27+.39*debut))*(1.-sm(.0,.3,a)*open);
   vec2 q=rot(v,.99*sin(2.7*idx+a)+.37-.75*dir);
   float slat=chisel(q,rad*(.26+.68*open+.61*launch),.27*rad,.25*salt);
   c=mix(c,mod(idx,4.)<.5?leaf:linen,max(mark,slat)*decay);
   c+=vec3(.19,.15,.089)*ga(57.*length(v))*debut;
  }
  if(a>.421&&second>.0){
   float r0=a-.43478;
   vec2 vv=p-vec2(locus-.077*r0,edge0(locus)-dir*(.014+r0*.218));
   float v0=sm(.432,.61,a)*sm(1.86,.63,a)*weight*second;
   c=mix(c,foil(p),chisel(rot(vv,.62*sin(idx)-.29*r0),rad*.71,.00217,-.42)*v0);
   c=mix(c,ice,ember(vv+vec2(.0071,-.027),.0035)*v0);
  }
 }
 return c;
}
vec3 overture(vec2 p){
 float x=p.x;
 float black=sm(-.013,1.1,B);
 float turn=sm(5.5,15.,B);
 float join=sm(15.86,21.,B);
 float rise=sm(23.,32.1,B);
 float reson=sm(4.15,17.,B);
 float d=edge0(x);
 float z=p.y-d;
 float flick=volume.x;
 float swing=pluck(x);
 float a=z-swing;
 float near=sm(.89,.021,abs(x));
 vec3 c=graphite(p);
 c=mix(c,mix(K*.48,c,.16),black*(1.-.73*rise));
 // A trace of an uninked matrix becomes legible on the second phrase.
 if(B>4.){
  float seed=-.276+.176*turn+.119*rise;
  float rx=x-seed;
  for(int k=0;k<2;k++){
   float s=k==0?-1.:1.;
   float delay=k==0?reson:join;
   float lift=.047*reson+.18*join+.34*rise+.036*flick;
   float y=s*z;
   float xx=rx+.13*s;
   float scale0=.63+.25*sin(5.2*xx+.29*B+1.12*s)+.25*sin(xx*1.83-.18*B);
   float u=abs(xx)*.69+.056*sin(5.1*xx-.12*B);
   float band=lift*(.087+.849*u+.096*sin(4.*xx+.31*B));
   float offset=s*sin(5.7*xx-.23*B)*.019*reson;
   float f=y-offset-.093*band+.014*sin(6.*x+7.*y+.187*B);
   float zone=sm(-.02,.034,f)*sm(.055,-.043,f-band)*delay;
   float soft=sm(.79+.51*join,.15,abs(x-.2*s));
   float arc=s*z-band-offset;
   float n=f+.014*cut+.063*sin(3.8*xx+.4*B+5.*y)*u+.011*swing;
   float engrave=hatch(n-.0026*B,82.,.108+.055*scale0,1.08);
   float lifted=sm(-.28,.13,cut+.37*bleed.y);
   c=mix(c,ind,zone*soft*scale0*.51);
   c=mix(c,paper,zone*soft*engrave*scale0*(.55+.26*lifted));
   c=mix(c,ice,line(arc,.00098)*delay*soft*sm(.12,.44,scale0));
   c=mix(c,leaf,line(arc+.006,.00065)*delay*soft*flick);
   c=mix(c,ice,scurf(p)*ga((arc+.017)*38.)*delay*soft*.73);
   float inner=f-band*(.47+.19*s)+.007*cut;
   c=mix(c,ice,line(inner,.00111)*delay*soft*.46);
  }
 }
 float ring=ga((a+.002)*37.)*near*(.38+.62*flick);
 float reach=sm(.33+.89*turn,.012,abs(x+.147));
 float mask=mix(1.,.024+reach*.43+.24*turn,black);
 float film=sm(.04,.0,abs(a))*.21*near;
 c+=vec3(.13,.107,.064)*film*(1.-black)+vec3(.105,.095,.076)*ring*(.119+.29*turn)*black;
 c=mix(c,foil(p),line(a,.00101+.00027*turn)*mask*(.69+.26*reson));
 float split=mod(B+32.,4.);
 float ch=ev(split,2.5)*sm(-.001,.065,B);
 float xs=-.276+.176*turn+.119*rise;
 vec2 key=vec2(p.x-xs,a);
 float k=length(key);
 c=mix(c,K,inky(k-.0066-.009*ch));
 c=mix(c,leaf,ember(key,.0061+.006*ch)*(.23+.77*max(1.-black,turn)));
 c=mix(c,ice,line(k-.012-.089*(1.-ch),.00084)*ch*.29);
 c=pinpricks(c,p,sm(34.,31.88,B));
 float spray=shoal(p,14.,.084,.52)*.56+shoal(rot(p,.34),29.,.063,1.23)*.35;
 c=mix(c,ice,spray*sm(.36,.02,abs(z))*sm(5.,12.1,B)*(.27+.62*flick));
 return c;
}
