#version 450
layout(local_size_x=16,local_size_y=16) in;
layout(set=0,binding=0,std140) uniform Score {vec4 info;vec4 env;vec4 attack;vec4 echo;vec4 bed;vec4 phase;};
layout(set=0,binding=1,std430) buffer B{uint col[];};
layout(set=0,binding=2) uniform texture2D stock;
layout(set=0,binding=3) uniform sampler smp;
const float PI=3.141592654,TAU=6.283185307;
const vec3 K=vec3(.038,.036,.04), soot=vec3(.083,.077,.071), Pr=vec3(.055,.115,.177), ind=vec3(.095,.207,.319),fog=vec3(.409,.508,.559),ice=vec3(.741,.786,.762),paper=vec3(.968,.894,.774),linen=vec3(1.,.965,.878),gold=vec3(.845,.595,.253),leaf=vec3(1.,.817,.507);
float pix,t,beat,br,low,tap,crack,sw,bow,hi,tr;
vec3 grain,bleed;
float cut;
float sat(float x){return clamp(x,0.,1.);}
float sm(float a,float b,float x){float u=sat((x-a)/(b-a));return u*u*(3.-2.*u);}
float ga(float x){return exp(-x*x);}
float inky(float x){return sm(pix*.84,-pix*.84,x);}
float line(float d,float r){return sm(r+pix*.69,r-pix*.69,abs(d));}
float cell(float x){return abs(fract(x+.5)-.5);}
float rul(float x,float w,float aa){return sm(w+aa,w-aa,cell(x));}
float h(vec2 p){vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973)); p3+=dot(p3,p3.yzx+33.33); return fract((p3.x+p3.y)*p3.z);}
float noise(vec2 p){vec2 i=floor(p);vec2 u=fract(p);u*=u*(3.-2.*u);return mix(mix(h(i),h(i+vec2(1,0)),u.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),u.x),u.y);}
vec2 rot(vec2 p,float a){return vec2(cos(a)*p.x-sin(a)*p.y,sin(a)*p.x+cos(a)*p.y);}
vec3 tex(vec2 p){return textureLod(sampler2D(stock,smp),p,0.).rgb-.5;}
float fray(vec2 p){
 return (noise(p*8.1)-.5)*.58+(noise(p*24.7)-.5)*.29+(noise(p*76.1)-.5)*.14+(noise(p*223.)-.5)*.067;
}
float ev(float x,float k){return x<0.?0.:exp(-k*x);}
float hit(float d,float k){return ev(br-d,k);}
float stepper(float d,float l){return sm(d,d+l,br);}
float bell(float x,float y,float z){return sm(x,y,z)*sm(2.*y-x,y,z);}
float thud(){
 if(beat<128.)return hit(0.,2.17)+.72*hit(20.,2.85)+.63*hit(22.,2.8)+.81*hit(28.,2.34)+.21*echo.x+.28*echo.y;
 return hit(0.,2.3)+.65*hit(8.,3.)+.54*hit(9.,3.)+.7*hit(20.,3.)+.67*hit(22.,3.)+.92*hit(24.,2.2)+.8*hit(28.,2.4);
}
float chime(){return hit(2.,1.3)+hit(12.,1.9)+.42*hit(14.,4.)+.38*hit(15.,4.)+.43*hit(16.,4.)+.6*hit(25.,3.)+.4*hit(31.,4.);}
float fold(vec2 p, float am){
 float slice=floor(p.y*23.+.09);
 float seed=h(vec2(slice,floor(phase.w*29.+t*4.)));
 return am*(seed-.5)*sm(.44,.8,h(vec2(slice,1.25)))*sm(.45,.1,abs(p.y));
}
float haze(vec2 p){
 return .35*ga(p.y*3.)+.38*noise(p*2.4+vec2(.4*t*.11,.38))+.21*noise(p*vec2(3.,12.)-vec2(t*.031,0.))+.12*noise(p*vec2(8.,29.));
}
float shoal(vec2 p,float n,float sz,float velocity){
 vec2 q=p*vec2(.81,1.07)*n;
 q.y+=velocity*t;
 vec2 row=floor(q.yy);
 q.x+=sin(.35*t+row.x*.8)*.28+velocity*.6*t;
 vec2 id=floor(q);
 float rnd=h(id+6.77);
 vec2 r=fract(q)-.5+.52*(vec2(h(id),h(id-33.))-.5);
 r=rot(r,1.2*sin(phase.x*.32+.4*t+rnd*36.)+.6);
 float w=sz*(.4+rnd)*(.64+.33*sin(2.2*t+42.*rnd));
 float d=abs(r.x)+abs(r.y+sin(r.x*19.)*.009)*2.4;
 return sm(w+pix*n,w-pix*n,d)*sm(.42,.46,rnd);
}
vec3 foil(vec2 p){
 return mix(gold*.772,leaf,sm(-.22,.28,.18+grain.y+bleed.y*.8+sin(11.*p.x+9.*p.y-t*.6)*.22));
}
float ember(vec2 p,float r){
 float phi=atan(p.y,p.x);
 return inky(length(p)-r*(1.+.072*sin(3.*phi+t*.63)+.05*sin(5.*phi)+.055*grain.y));
}
float chisel(vec2 q,float r,float w,float shear){
 q.x+=q.y*shear;
 float k=abs(q.y)/r;
 return inky(max(abs(q.x)-(1.-k*k)*w,abs(q.y)-r));
}
vec3 patina(vec3 c,vec2 p){
 float y=dot(c,vec3(.27,.62,.11));
 float gn=grain.x*.111+grain.y*.059+grain.z*.027+bleed.x*.035;
 float flecks=sm(.26,.49,bleed.y+grain.y*.58+grain.z*.13);
 c+=vec3(1.,.96,.91)*(gn*(.53+.47*sm(.03,.65,y))+(1.-y)*flecks*.076);
 c+=.0035*(h(p*18371.)-.5);
 return c;
}
