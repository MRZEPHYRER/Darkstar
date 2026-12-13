// IV. The force on the page. A in beats since the first dance kick.
float A,press,strike,snap,air,lower,mid,rasp,high,drum,run,step4;
vec3 cobalt=vec3(.048,.118,.559),ultra=vec3(.095,.228,.906),midnight=vec3(.021,.043,.17);
float ease(float u,float v){return sm(u,v,A);}
float attack0(float x,float a,float d){return sm(-.012,a,x)*exp(-max(0.,x-a)*d);}
float spring(float x){return attack0(x,.146,4.86);}
void metronome(){
 A=beat-544.;
 B=beat-448.;
 call=cantus.x;chord=cantus.y;breath=cantus.z;pulse=cantus.w;
 float key=fract(A);
 float weight=tones[0].x;
 press=tones[0].y;strike=tones[0].z;snap=tones[0].w;
 air=tones[1].w;lower=tones[1].x;mid=tones[1].y;high=tones[1].z;
 rasp=tones[2].z;
 step4=mod(A,4.);
 drum=(spring(key)+spring(key+1.))*weight;
 run=A+.053*sin(6.2831853*(key-.076))-.023*sin(12.56637*key);
}
float relief(float u,float density,float w,float dd){
 return hatch(u+.005*cut,density,w,dd);
}
float speckles(vec2 p,float vel){
 return min(1.,shoal(p,12.,.089,vel)*.82+shoal(rot(p,.41),32.,.071,vel*1.57)*.59);
}
float fleck(float v){return sm(.186,.49,.67*grain.y+.47*bleed.y+.33*grain.z+v*.20+.26*cut);}
vec3 snow(vec2 p){
 return mix(paper,linen,.38+.76*cut+.12*grain.x);
}
vec3 darkstock(vec2 p){return mix(K,graphite(p),.64);}
float circleline(vec2 p,float r,float w){return line(length(p)-r,w);}
vec3 ringNote(vec3 c,vec2 p,float a,float power0,float r){
 float z=fract(a);
 float r0=r*(1.-exp(-2.21*z));
 float h0=sm(1.,.03,z)*power0;
 c=mix(c,leaf,line(length(p)-r0,.00146)*h0);
 c=mix(c,ice,line(length(p)-r0*.87,.00081)*h0*.51);
 return c;
}
