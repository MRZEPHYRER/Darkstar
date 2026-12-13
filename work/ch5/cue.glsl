// At the second entry of the voice, the limb itself takes on the profile.
// The little black cut closing the eye now lies inside its stellar counterpart.
vec3 visage(vec3 c,vec2 p,vec2 q,float d,float sd){
 vec2 u=vec2(-q.y,q.x)/scale5;
 float eye=awaken*ramp(99.3,105.1);
 float coat=sm(-.16,.09,cut+.27*grain.y+.13*bleed.x);
 float x=u.x;
 float z=(x+.072)/.119;
 float lid=u.y+.013-.023*sin(PI*z-.13)+.011*z;
 float lash=sm(-.045,.1,z)*sm(1.04,.82,z)*sm(.02,.16,z-.86+.97*ramp(99.3,106.));
 float eyelid=line(lid*scale5,(.001+.006*lash)*scale5)*lash;
 float ext=(u.y-.022+.088*sin(.034*V+u.x*4.)-.075*u.x);
 float room=sm(-.07,-.45,x);
 float g=sm(-.127,-.227,x+.061*cut)*sm(.06,-.004,sd)*eye;
 for(int i=0;i<3;i++){
  float j=float(i);
  float y=-.20+.195*j;
  float v=ext-y+.083*sin(3.04*u.x-.078*V+j*1.44)+j*.038*u.x;
  float w=(.008+.044*room)*(.57+.48*sin(4.*u.x+.039*V+j*2.));
  float stripe=sm(w+.0028,w-.002,abs(v));
  float lines0=relief(v,149.,.16,1.);
  c=mix(c,mix(cobalt,ice,lines0*.39),g*stripe*(.48+.36*coat));
  c=mix(c,i==1?leaf:ice,line((v-w)*scale5,.0013)*g);
 }
 // The hair and the outer arc are part of the same set of etched lines.
 float crown=length(u-vec2(-.248,.058))-.313;
 float crest0=sm(.047,-.153,u.y)*sm(-.034,-.27,x)*(1.-sm(-.2,.08,sd));
 float pen=sm(.092,.005,abs(crown-.041*cut));
 float arc=relief(crown+.027*sin(4.*x-.037*V),136.,.16,1.);
 c=mix(c,ultra,eye*crest0*pen*(.34+.43*coat));
 c=mix(c,ice,arc*eye*pen*crest0*(.24+.43*coat));
 c=mix(c,foil(p),eye*crest0*line(crown*scale5,.0015));
 c=mix(c,linen,eye*eyelid);
 c=mix(c,foil(p),eye*line(lid*scale5,.00195)*lash);
 return c;
}
// A last filament drawn from the eyelid. Same pin as at the head of the reel.
// There is no cut to a fresh scene at the breath.
vec3 endpaper(vec3 c,vec2 p,float sd){
 float leave=ramp(113.1,126.8);
 float close5=ramp(121.5,127.99);
 float lift=ramp(111.85,119.35);
 vec2 peg=P+rot(scale5*vec2(-.01132,.06295)*(1.-close5),turn5);
 vec2 r=p-peg;
 float x=r.x;
 float arc=r.y-.09*x-.22*x*x-.081*sin(4.54*x+.76)*x*(1.-close5);
 float front=sm(0.,.11,1.69*leave+x);
 float gate=front*sm(.002,-.001,x)*sm(.01,-.094,sd);
 float wash=sm(-.157,.093,.26*grain.y+.37*bleed.y+cut);
 float space=.174*leave*sm(.0,-1.15,x);
 float fan=sm(space+.001,space-.002,abs(arc+.02*x));
 float echo0=relief(arc+(.022+arc*.15)*sin(x*3.1-.055*V),73.,.094,1.);
 c=mix(c,ultra,gate*fan*wash*.17);
 c=mix(c,ice,gate*echo0*fan*(.12+.23*wash));
 c=mix(c,ice,gate*line(arc+space,.00082)*.64);
 c=twine(c,p,arc,.00136,front*sm(.002,-.001,x)*lift);
 float spread=length(r);
 float radius=.004+.019*close5;
 float w=sm(.18,.96,leave);
 c=mix(c,K,inky(spread-radius)*w);
 c=mix(c,foil(p),line(spread-radius,.00131)*w);
 c=mix(c,leaf,ember(r,.0057+.0021*close5)*lift);
 return c;
}
vec3 picture(vec2 p){
 movement();
 if(V<.01)return updraft(K,p);
 vec2 q=rot(p-P,-turn5);
 float d=limb(q);
 float angle0=atan(q.x,R-q.y);
 float s=R*angle0;
 float v=q.x/scale5;
 float chisel0=scale5*paperCut(v);
 float sd=d-awaken*chisel0;
 vec3 c=engraving(p,q,d,sd,angle0);
 if(V<24.){
  float blend=sm(1.,17.,V-4.*d+.97*p.x+.28*cut);
  c=mix(darkstock(p),c,blend);
 }
 c=strings5(c,p,q,s,d,sd);
 if(V<33.)c=crossing(c,p,q,d);
 if(V>27.&&V<105.)c=answer5(c,p,q,s,d);
 if(V>94.)c=visage(c,p,q,d,sd);
 if(V>23.&&V<113.)c=pair5(c,p,q,sd);
 if(V>111.8)c=endpaper(c,p,sd);
 if(V<9.55){
  float reveal=sm(0.,6.68,V-1.27*abs(p.x+.27)-.87*abs(p.y)+.34*cut);
  c=mix(updraft(K,p),c,reveal);
 }
 return c;
}
