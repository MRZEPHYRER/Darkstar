// Scores and print registration use picture heights. One cell is one musical
// octave pair. In the answer, the cutter runs in the opposite direction.
struct Score{
 info:vec4f,previous:array<vec4f,5>,voice:vec4f,air:vec4f,
 rim:vec4f,dr:vec4f,body:vec4f,db:vec4f,
 story:vec4f,phrase:vec4f,drum:vec4f,song:vec4f,energy:vec4f,mask:vec4f,
 joints:vec4f,tips:vec4f
}
struct Pair { a:vec4f, v:vec4f }
@group(0) @binding(0) var<uniform> sc:Score;
@group(0) @binding(1) var<storage,read> pairs:array<Pair>;
struct Ink{ @builtin(position) pos:vec4f, @location(0) ink:vec4f, @location(1) uv:vec2f }
const pi=3.14159265;
fn sm(a:f32,b:f32,x:f32)->f32{let u=clamp((x-a)/(b-a),0.,1.);return u*u*(3.-2.*u);}
fn rot(v:vec2f,a:f32)->vec2f{return vec2f(cos(a)*v.x-sin(a)*v.y,sin(a)*v.x+cos(a)*v.y);}
fn unit(a:f32)->vec2f{return vec2f(cos(a),sin(a));}
fn hash(n:f32)->f32{let q=fract(n*.1031);let u=q*(q+33.33);return fract(u*(u+u));}
fn path(pair:Pair,u:f32,j:f32,b:f32)->vec2f{
 let g=pair.v.z;
 let k=pair.v.y;
 let hi=pair.a.z;
 let s=select(-1.,1.,k==0.||k==2.||k==5.);
 let tip=sc.body.xy+rot(select(sc.tips.zw,sc.tips.xy,s>0.)*sc.body.z,-sc.body.w);
 let clock=b-g*8.;
 let m=sin(pi*u);
 let a=1.13*hi+.346*k;
 let z=sin(.24*clock+u*5.2+.56*k);
 let drape=.13*j+.09*hi;
 let f=1.39/(1.39+(.29*z+.17*j)*m);
 if g<.5{
  let turn=u*(1.82+1.38*hi+.12*k)+.189*sin(.49*b)*m;
  let yaw=-.79+.282*k-.45*hi+turn*(.75+.166*j);
  let r=(.12+.77*u+.20*m*hi+.082*m*j+.075*m*z)*f;
  let xy=vec2f(s,1.)*unit(yaw)*r;
  return tip*(1.-u)+xy-(1.-u)*vec2f(s,1.)*unit(-.79+.282*k-.45*hi)*.12;
 }
 if g<1.5{
  let q=vec2f((1.67+.21*hi)*u,(.109*k-.26)*u+m*(.216*sin(6.2*u+.79*k+.24*b)+.21*j+.24-.62*hi));
  return tip+q*vec2f(s,1.)*f;
 }
 if g<2.5{
  let angle=u*(2.29+.83*hi+.56*k)+.26*k-.18*clock-.43;
  let r=.021+u*(.71+.246*hi+.13*j);
  let curve=vec2f(s*cos(angle),sin(angle)*(.46+.176*z+.12*j))*r;
  return rot(curve,(.29-.124*k)*s)*f+vec2f(0.,-.012*u+.074*u*j);
 }
 let d=sm(27.,31.6,b);
 let shift=(.074+.28*hi)*sin(5.37*u+1.86*hi+.41*k-.23*clock)+j*.091;
 let flow=u*(.92+.384*hi);
 let y=m*(shift+.061*j)*(.86-.58*d)+(.034*k-.075)*u;
 return mix(tip,vec2f(0.),.7)*max(0.,1.-u)+rot(vec2f(s*flow,y)*f,s*(.12-.053*k)*m);
}
fn mark(p:vec2f,c:vec3f,alpha:f32)->Ink{
 var o:Ink;
 o.pos=vec4f(p*vec2f(2.*sc.info.y/sc.info.x,-2.),.0,1.);
 o.ink=vec4f(c,1.)*clamp(alpha,0.,1.);o.uv=vec2f(-4.);
 return o;
}
@vertex fn trace(@builtin(vertex_index) id:u32,@builtin(instance_index) inst:u32)->Ink{
 let b=sc.info.w-1472.;
 let edge=select(-1.,1.,id%2u==1u);
 // The rest before the 22nd note shuts off all remaining ink.
 let finalTip=inst==4117u;
 let finalDashes=inst>=2804u && inst<2840u;
 let finalStroke=inst>=714u && inst<748u;
 let gate=select(sm(31.65,31.34,b),1.,finalTip||finalDashes||finalStroke);
 let last=sm(32.922,32.48,b)*(1.-sc.previous[3].x)*gate;
 if inst>=4096u{
  // A spot of liquid metal on the moving end of a freshly-engraved stroke.
  let n=pairs[inst-4096u];
  let age=b-n.a.y;
  let life=sm(-.025,.058,age)*sm(.69,.135,age)*n.v.x*last;
  let progress=clamp((age+.01)/(.657*(1.16-.3*n.a.z)),0.,1.);
  let u=progress*(1.91-.91*progress);
  let p=path(n,u,0.,b);
  let dir=normalize(path(n,u+.001,0.,b)-path(n,u-.001,0.,b)+vec2f(.000001));
  let q=vec2f(edge,select(-1.,1.,id>1u));
  let normal=vec2f(-dir.y,dir.x);
  let dotSize=.022+.019*n.a.z;
  var result=mark(p+(dir*q.x*1.81+normal*q.y)*dotSize,vec3f(.999,1.,1.),life);
  result.uv=q;
  return result;
 }
 if inst>=2048u{
  let n=pairs[(inst-2048u)/36u];
  let x=f32(inst);
  let depth=hash(x+27.534);let seed=hash(x+177.13);
  let age=b-n.a.y;
  let u=(age-.63*seed)/(.88+.48*depth);
  let life=sm(.0,.23,u)*sm(1.,.35,u);
  let s=hash(x+21.)-.5;
  let pos=path(n,u,s,b)+vec2f(s,depth-.5)*life*.098;
  let side=select(-1.,1.,id>1u);
  let unit0=unit(7.1*seed+u*1.25);
  let q=pos+(.00053+.00127*depth)*(edge*unit0+(1.63+2.89*seed)*side*vec2f(-unit0.y,unit0.x));
  return mark(q,vec3f(.76,1.,depth),life*last*(.22+.67*depth));
 }
 let pair=pairs[inst/34u];
 let voiced=inst%34u>=17u;
 let nib=inst%17u;
 let main=nib==8u;
 let j=f32(nib)/8.-1.;
 let g=pair.v.z;
 let age=b-select(pair.a.x,pair.a.y,voiced);
 let strength=select(pair.a.w,pair.v.x,voiced);
 let loss=select(1.,.64,g>2.5);
 let f=f32(id/2u)/256.;
 let speed=select(1.03,.657,voiced)*(1.16-.3*pair.a.z);
 let reach=clamp((age+.037)/speed,0.,1.);
 let front=reach*(1.91-.91*reach);
 let takeup=select(sm(4.,5.39,age),sm(.58,2.72,age),voiced);
 let u=select(mix(1.-front,1.-takeup,f),mix(takeup,front,f),voiced);
 let end=select(1.-front,front,voiced);
 let newInk=sm(.122,.0,abs(u-end))*sm(.99,.64,reach);
 let p=path(pair,u,j,b);
 let v=path(pair,u+.00078,j,b)-path(pair,u-.00078,j,b);
 let norm=vec2f(-v.y,v.x)*inverseSqrt(dot(v,v)+1.e-13);
 let w=select(.00055,.00147,main)*(1.+newInk*1.34)*(.94+.18*cos(f*17.+j));
 let taper=sm(0.,.037,f)*sm(1.,.976,f);
 let tint=select(.0,1.,voiced);
 let stroke=select(.60,1.,main);
 let cool=sm(-.02,.143,age)*(.32+.68*sm(3.8,.39,age))*sm(5.47,4.2,age);
 let warm=sm(-.032,.112,age)*sm(2.72,.44,age);
 let a=select(cool,1.27*warm,voiced)*(.27+.87*strength)*loss*stroke*taper*last;
 let col=vec3f(newInk,tint,select(.18,.96,main||nib==0u));
 return mark(p+norm*edge*w,col,a);
}
@fragment fn paint(i:Ink)->@location(0) vec4f{
 if i.uv.x < -1.5 {return i.ink;}
 let d=length(i.uv);
 let alpha=.32*exp(-d*d*4.9)+.81*sm(.185,.093,d)+.41*sm(.041,.0,abs(d-.27));
 return i.ink*min(1.,alpha);
}

