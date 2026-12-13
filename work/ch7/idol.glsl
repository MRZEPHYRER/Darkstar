// The old edge of V resurfaces inside the supersaw. The iris is the same Dark Star.
vec2 temple7(vec2 p){
 return (rot(p-ctr,-disc.w)-vec2(rad,0.)-mask7.xy)/mask7.z;
}
float relief7(vec2 p,float d){
 if(chant<.001)return d;
 vec2 u=temple7(p);
 float u0=u.y;
 float curve=paperCut(u0);
 float shift=sm(.44,.19,abs(u0))*sm(-.36,-.081,u.x);
 float tune=.0035*sin(v7*.24)*sm(.016,.0,abs(u.y-.117));
 return mix(d,(u.x-curve-tune)*mask7.z,chant*shift);
}
vec3 profile7(vec3 c,vec2 p,float d){
 if(chant<.001)return c;
 vec2 q=temple7(p);
 float a=mask7.z;
 float x=q.x;
 float z=(x+.118)/.136;
 float arc=q.y+.009-.017*sin(z*PI-.26)+.012*z;
 float lashes=sm(-.067,.033,z)*sm(1.0,.88,z);
 float rise=mask7.w;
 float open0=.038*rise*sm(.0,.39,z)*sm(.99,.48,z);
 float right=sm(.89,.44,z);
 float room=sm(-.012,-.137,x);
 float v=chalk();
 float matte=sm(.003,-.014,d)*chant;
 float contact=sm(-.16,.06,x)*sm(.094,.019,abs(q.y));
 float relief0=relief(arc+.017*cos(x*6.1+.147*v7),117.,.137,1.);
 float half0=.031+.022*sin(2.61*x+.126*v7);
 for(int i=0;i<4;i++){
  float f=float(i);
  float y0=q.y+.08*sin(x*3.16+.71*f+.091*v7)+.176*x-(f-1.6)*.165;
  float span0=(.032+.015*f+.024*sin(x*5.5-.143*v7+f*1.22));
  float slip=abs(y0)-span0;
  float comb=relief(slip-.0028*v7,113.,.154,1.);
  float band=sm(.11,.0,abs(slip));
  float weight=matte*room*(.24+.69*v);
  c=mix(c,cobalt,sm(.0,-.026,slip)*weight*.72);
  c=mix(c,ice,band*comb*weight*.71);
  c=mix(c,foil(p),line(slip*a,.00121)*weight);
 }
 // A thin gold underprint runs beneath the eyelid.
 float lower=arc-open0*.395;
 float upper=arc+open0*.923;
 float pin=length(vec2((x+.0425),arc+.011*rise));
 float pool=sm(.001,-.001,lower)*sm(-.001,.001,upper)*lashes;
 c=mix(c,ultra,ga(arc*17.)*room*matte*.15*relief0);
 c=mix(c,ice,pool*matte);
 c=mix(c,midnight,sm(.020,.018,pin)*pool*matte);
 c=mix(c,foil(p),line((pin-.0154)*a,.00142)*pool*matte);
 c=mix(c,K,sm(.010,.009,pin)*pool*matte);
 c=mix(c,leaf,line((pin-.0047)*a,.00127)*matte*pool);
 c=mix(c,linen,line(upper*a,(.00145+.0044*right)*a)*matte*lashes);
 c=mix(c,leaf,line(lower*a,.00122)*matte*lashes);
 float gild=ga((q.y-.12)*29.)*ga((x-.049)*21.);
 c=mix(c,foil(p),line((q.y-.121-.135*x)*a,.00101)*gild*matte);
 return c;
}
vec3 solo7(vec3 c,vec2 p,vec2 q,float d){
 if(reed<.001)return c;
 vec2 where=mix(q,p,(1.-drive)*(.76-.61*sm(.32,.89,fracture)));
 vec2 rel=rot(where-body7.xy,body7.w);
 float size=body7.z;
 vec2 anchor0=body7.xy+rot(tips.xy*size,-body7.w);
 vec2 point0=p-anchor0;
 float darkSide=sm(.003,-.014,d);
 vec3 body=mix(K,linen,darkSide);
 vec3 back=mix(paper,shade7,darkSide);
 float edge7=sm(.89,.38,length(rel/size-vec2(0.,.27)));
 float sliver=sm(.14,.67,fracture);
 float u0=strip7(q.y+q.x*.109,138.,floor(v7*2.09));
 float lift=show7(-1.,3.,55.,63.);
 float fall=sm(0.,.24,v7);
 float alpha=reed*(.73+.27*fall);
 if(slot==27.)alpha=0.;
 // The thread goes through her fingers rather than through the page centre.
 float arc=point0.y-.03*point0.x-.036*sin(4.7*point0.x+.176*v7)*point0.x;
 float handed=sm(-.016,.033,point0.x);
 float trail=sm(.79,.036,abs(point0.x));
 c=twine(c,p,arc,.00103,lift*handed*reed*(.58+.37*trail));
 c=mix(c,leaf,ember(point0,.0032)*lift*reed);
 c=mix(c,back,edge7*alpha*(.19+.11*sliver));
 vec2 pull=vec2(.0029+.014*fracture+.047*sliver*u0,.0033+.005*sin(v7*.44));
 float drift=sm(.4,1.03,fracture);
 if(size>.13){
  c=impression(c,rel+pull*1.6,0.,size,ultra,midnight,.74*alpha);
  c=impression(c,rel-pull,0.,size,leaf,ultra,.6*alpha);
  if(drift>.02)c=impression(c,rel-4.8*pull,0.,size,body,back,.31*alpha*drift);
 }
 c=impression(c,rel+vec2(.0018,.0021),0.,size,back,back,alpha);
 c=impression(c,rel,0.,size,body,mix(cobalt,back,.19),alpha);
 return c;
}
