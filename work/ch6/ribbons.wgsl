// Silver filaments. Each voice has a brush of parallel strands.
// For the strings the same strands are swept into 3-D planes around the star.
struct Score {
 info:vec4f, previous:array<vec4f,5>, voice:vec4f, air:vec4f,
 geo:vec4f, velocity:vec4f, phrase:vec4f, color:vec4f,
 palm:vec4f, vp:vec4f, girl:vec4f, vg:vec4f, bass:vec4f, gloss:vec4f,
 sizes:vec4f, tips:vec4f
}
@group(0) @binding(0) var<uniform> sc:Score;
@group(0) @binding(1) var<storage,read> notes:array<vec4f>;
struct Ink { @builtin(position) p:vec4f, @location(0) dye:vec4f }
const pi=3.14159265;
fn dir(th:f32)->vec2f{return vec2f(cos(th),sin(th));}
fn rot(p:vec2f,a:f32)->vec2f{return vec2f(cos(a)*p.x-sin(a)*p.y,sin(a)*p.x+cos(a)*p.y);}
fn sm(a:f32,b:f32,x:f32)->f32{return smoothstep(a,b,x);}
fn sat(x:f32)->f32{return clamp(x,0.,1.);}
fn curve(n:vec4f, u:f32, j:f32,t:f32,age:f32)->vec3f{
 let pin=sc.geo.xy;
 let r=sc.geo.z;
 let a=sc.geo.w;
 let g=n.w;
 let h=n.y;
 let m=sin(pi*u);
 if(g<9.){
  let bank=select(1.,-1.,u32(g)%2u==0u);
  let wind=sin(.282*t+g*.549);
  let gain=sm(24.,37.,t);
  let bend=(h-2.)*.091+.042*j;
  let shape=.108+.158*n.z+.122*wind;
  let recede=1.-sm(3.9,11.8,age);
  let slant=bank*(.18+.108*sin(.32*t+g));
  let x=-u*(1.54+.15*sin(.25*t+.4*g))+.064*m*sin(5.*u+.5*t);
  let y=u*(slant+bend*.93+.139*wind)+m*(bend+shape*bank*sin(u*3.92-.183*t+1.135*g));
  let loop0=m*bank*(.056+.057*j+.11*bend)*sin(8.72*u-.342*t+g);
  let vec=vec2f(x,y*(.54+.46*recede)+loop0);
  return vec3f(pin+rot(vec,.116*sin(t*.208)-.042*gain),1.);
 }
 let ctr=pin-r*dir(a);
 if(g<15.){
  // Little coils of ink released as each low thud lifts the contact.
  let sign0=select(-1.,1.,u32(h)%2u==1u);
  let th=a+sign0*(u*(1.57+.48*sin(.18*t+g))+.014*j);
  let delta=(.058*j+.067*sin(5.14*u+.208*t+g)+.107)*m;
  let rad=r+delta+.03*j*u+.039*age*(.22+.78*u);
  return vec3f(ctr+rad*dir(th),1.);
 }
 let crest=sm(111.,163.,t);
 let torrent=sm(150.,182.4,t);
 let bend=sin(2.381*h);
 let forward=select(1.,-1.,u32(h)%2u==1u);
 let clock=t*.084+.0012*max(0.,t-128.)*max(0.,t-128.);
 let triad=f32(u32(h)%3u);
 let arc0=h*2.39996+clock*(.45+.38*forward)-.156*j;
 let angle=arc0+forward*u*(3.85+.82*bend+.81*torrent);
 let groove=.128+.31*(.5+.5*sin(h*5.1))+.006*h;
 let flutter=.065*cos(angle*2.+h*.714-.11*t)+.045*sin(angle*3.-.11*t+h);
 let radius=r+.057+(.13+groove)*(1.-.5*u)+.044*j+.027*j*cos(angle)+flutter;
 let a0=vec3f(radius*dir(angle),j*.056+.054*sin(angle*2.0+.06*t));
 let inclination=.56+.49*cos(h*.61+.041*t)+.20*j*sin(.176*t+h)+.20*torrent;
 let z=rot(a0.yz,inclination);
 let tilt=.45*clock*forward+.94*h+.41*bend+.19*sin(angle+h)+.094*j;
 let obs=rot(vec2f(a0.x,z.x),tilt);
 let scale=2.73/(2.73+.33*z.y);
 let point=ctr+obs*scale;
 // Only the near half of a line can be printed over the stellar disc.
 let over=length(point-ctr)-r;
 let depth=1.-(1.-sm(-.006,.002,over))*sm(-.032,.017,z.y);
 return vec3f(point,depth);
}
@vertex fn make(@builtin(vertex_index) id:u32,@builtin(instance_index) iid:u32)->Ink{
 let n=notes[iid/19u];
 let k=iid%19u;
 let j=(f32(k)-9.)/9.;
 let major=select(0.,1.,k==9u);
 let fore=select(0.,1.,k==0u||k==18u);
 let gilt=select(0.,1.,k==9u||(k==0u&&u32(n.y)%4u==0u));
 let t=sc.info.w-896.;
 let age=t-n.x;
 let s=f32(id/2u)/256.;
 let edge=select(-1.,1.,id%2u==1u);
 var life=10.4+2.2*n.z;
 var speed=2.08+.67*(1.-n.z);
 var width=.00084+.0026*major+.00083*fore;
 var cover=.36+.46*major+.34*fore;
 var blue=.66-.55*fore+.29*sin(3.11*j+.63*n.w+.19*t);
 var metal=gilt;
 if(n.w<9.){
  cover*=select(.254,1.13,k%3u==0u||k==9u);
  cover*=.41+.63*n.z;
  cover*=1.-.48*sm(28.,57.,t);
  metal*=select(.37,1.,u32(n.y)%2u==0u);
  width*=1.+.53*major;
 }else if(n.w<15.){
  speed=2.45;
  life=7.55;
  cover*=.81;
 }else{
  life=31.4+.21*n.y;
  speed=6.+1.28*sin(n.y);
  cover=.62+.31*major+.31*fore;
  width=.00104+.00068*fore+.00103*major;
  blue=.28+.31*cos(.115*t+n.y*.75+j*2.8);
  metal=gilt*select(.17,1.,u32(n.y)%3u==1u);
  cover*=1.-.38*sm(159.,182.,t);
 }
 let soften=sm(.56*life,life,age);
 let travel0=sat((age+.056-.062*abs(j))/speed);
 let head=travel0*(1.72-.72*travel0);
 let tail=sm(.21*life,1.1*life,age);
 let u=mix(tail,head,s);
 let a=curve(n,u,j,t,age);
 let v=curve(n,u+.0012,j,t,age).xy-curve(n,u-.0012,j,t,age).xy;
 let normal=vec2f(-v.y,v.x)*inverseSqrt(dot(v,v)+1.e-13);
 let flash=(1.-sm(.004,.089,head-u))*(1.-sm(.74,1.,travel0));
 width*=.37+.63*sm(.0,.078,min(s,1.-s))+.9*flash;
 let p=a.xy+normal*width*edge;
 let alpha=sat(cover*(1.-soften)*sm(-.019,.145,age)*a.z)*sm(.0,.05,s)*sm(.0,.031,1.-s);
 let tint=vec3f(.73+.27*flash,sat(blue),sat(metal+.79*flash));
 var out:Ink;
 out.p=vec4f(p*vec2f(2.*sc.info.y/sc.info.x,-2.),0.,1.);
 out.dye=vec4f(tint,1.)*alpha;
 return out;
}
@fragment fn paint(i:Ink)->@location(0) vec4f{return i.dye;}
