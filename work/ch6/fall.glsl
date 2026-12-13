// A low sound presses a new groove, which remains after its onset.
vec3 thuds6(vec3 c,vec2 p,float d,float phi){
 if(N<63.96)return c;
 for(int i=0;i<2;i++){
  float t6=(i==0?tones[8].x:tones[8].y)+beat-info.w;
  if(t6<-.008||t6>7.6||tones[8].z<=float(i))continue;
  float expand=1.-exp(-.55*t6);
  float u=sm(-.013,.27,t6)*sm(7.63,.56,t6);
  float side=mod(tones[8].z-float(i),2.)==1.?1.:-1.;
  float d6=d-.36*expand*side;
  float weight=u*(.35+.65*inkpot6());
  float pad=ga(17.*d6);
  c=mix(c,ultra,pad*weight*.47);
  c=mix(c,ice,pad*weight*relief(d6,92.,.107,1.)*.66);
  c=mix(c,foil(p),line(d6,.00136)*u*.83);
  c=mix(c,linen,line(d6+.009*side,.00089)*weight);
 }
 return c;
}
vec3 scratch6(vec3 c,vec2 p,float d){
 float weight=peel+.63*abrasion;
 if(weight<.001)return c;
 vec2 q=rot(p,-.27);
 float strip=fold6(q,104.,5.);
 float lint=sm(.17,.41,abs(strip));
 float tear=sm(.153,-.147,cut+.081*grain.x+.16*sin(6.4*q.x-.4*N)-.06);
 float field=sm(.43,.04,abs(d));
 c=mix(c,midnight,weight*tear*lint*field*.78);
 c=mix(c,linen,relief(q.y,123.,.189,1.)*lint*tear*weight*field*.83);
 float chips=shoal(q,18.,.111,.34);
 c=mix(c,leaf,chips*weight*field);
 return c;
}
vec3 apogee6(vec3 c,vec2 p,float d,float a){
 if(N<124.)return c;
 float flow=sm(.0,.9,swelling);
 float k=in6(142.,173.3);
 float open=in6(125.,149.);
 float nib=inkpot6();
 float facet=sm(-.192,.3,cos(3.*a+.077*N)+.16*cut);
 float dist=d+.019*sin(5.*a+.175*N)+.018*cut;
 float edge=sm(.47,.026,abs(dist));
 float groove=relief(dist-.006*N,78.,.135,1.);
 float band=sm(.03,.117,d)*sm(.36,.125,d);
 // Finer and finer fibres grow out of the serration of the print.
 float lines=teeth(a*max(.34,radius6)+.021*N,d,187.,.44+.33*k);
 float corona=ga((d-.041)*9.7);
 c=mix(c,ultra,band*open*(.082+.34*nib));
 c=mix(c,linen,edge*groove*open*(.105+.27*facet));
 c=mix(c,linen,lines*open*(.33+.32*k)*(.41+.59*nib));
 c=mix(c,ice,corona*flow*(.08+.29*k));
 c=mix(c,foil(p),line(d-.042,.00169)*open*.88);
 c=mix(c,linen,line(d-.049,.00117)*open*.79);
 float v=in6(145.,180.);
 vec2 dust0=rot(p-centre6,.466);
 float dust=speckles(dust0,.44);
 c=mix(c,ice,dust*edge*open*(.37+.52*v));
 // Keep the black core intact until the noise wipes the whole field.
 float guard=sm(-.022,-.133,d)*open;
 c=mix(c,darkstock(p),guard*.95);
 return c;
}
vec3 cut6(vec3 c,vec2 p,float d,float a){
 if(N<151.)return c;
 float scorch=in6(158.,183.83);
 float blow=in6(174.,184.);
 float lint=inkpot6();
 float outer=sm(-.23,.061,d);
 float q=length(p);
 float axis=sin(a*5.+.22*N);
 // The finest surviving fibres have the curvature of the former limb.
 // Move the paper dust on three planes. The dark centre is left completely intact
 // until the last half bar, when the fibres consume the supporting black.
 float tail=in6(179.,184.);
 float flux=sm(-.16,.059,d+.73*tail+.06*cut);
 float dist=max(.002,length(p-centre6));
 float l=log(dist);
 float swirl=a+.86*l-.28*N;
 float field0=sm(-.14,.56,sin(6.*swirl)+.47*cos(swirl*13.)+.93*cut);
 vec2 local=vec2(a*.819+.017*l,l*.65);
 float storm=shoal(local,17.,.106,1.167)+.76*shoal(local+vec2(.119,-.217),41.,.113,2.315);
 float hatch6=relief(d+.056*sin(swirl*3.)-.016*N,101.,.192,1.);
 float filaments=teeth(a*.94+.09*l-.023*N,d+.46*tail,131.,.631);
 c=mix(c,leaf,filaments*scorch*.63*flux);
 c=mix(c,ice,storm*scorch*flux*.69);
 c=mix(c,linen,hatch6*scorch*field0*flux*.58);
 float gust0=sm(-.316,.118,cut+.14*grain.y+.12*axis);
 float cloud=sm(-.33,.34,1.09*tail-1.11+cut*.41+.18*bleed.x+.82*q);
 float tears=sm(.17,.40,.62*grain.y+.53*bleed.y+.24*grain.z);
 c=mix(c,ice,gust0*scorch*outer*.34);
 c=mix(c,linen,tears*scorch*flux*.42);
 c=mix(c,snow(p),cloud*(.39+.54*lint)*blow);
 float echo0=sm(-.014,.062,d+.68*tail+.023*cut);
 c=mix(c,linen,echo0*scorch*.15);
 c=mix(c,ice,line(d+.68*tail,.0021)*scorch*.84);
 c=mix(c,linen,in6(182.61,184.)*.89);
 return c;
}
vec3 silence6(vec2 p){
 float b=N-184.;
 float t0=1.-exp(-.327*max(.0,b));
 vec2 k0=vec2(-.073,.031)+vec2(.082,-.039)*t0;
 float r=length(p-k0);
 float core=r-.388-.131*t0+.23*sm(2.8,9.,b);
 float tracing=.038*t0-.051*sm(3.,8.,b);
 float v=inkpot6();
 float theta=atan(p.y-k0.y,p.x-k0.x);
 float trace=sm(-.13,.63,.39*sin(4.*theta+.41*b)+.35*cut+.17);
 vec3 c=darkstock(p)*.79;
 c=mix(c,midnight,sm(.23,.02,abs(core))*(.15+.45*trace));
 c=mix(c,ice,relief(core,68.,.097,1.)*ga(12.*core)*(.18+.32*v)*(1.-.532*t0));
 c=mix(c,ultra,sm(.16,.006,abs(core))*(.046+.087*trace));
 c=mix(c,foil(p),line(core+tracing,.00121)*sm(.55,.89,sin(3.*theta-.74*b))*.69);
 c=mix(c,ice,line(core,.00086)*trace*(.67-.31*t0));
 c=mix(c,ice,mica6(p)*(.13+.29*trace)*(1.-.5*t0));
 float arc=p.y+.071*sin(3.04*p.x-.83*t0)+.033*p.x-.091*t0;
 arc+=sm(1.6,8.4,b)*.109*sin(p.x*4.35+b*.36);
 float gap=sm(.014,.043,abs(p.x)-.072-.198*t0);
 c=twine(c,p,arc,.00107,gap*(.61-.29*t0));
 c=mix(c,leaf,ember(p-k0,.0074-.0023*t0));
 return c;
}
