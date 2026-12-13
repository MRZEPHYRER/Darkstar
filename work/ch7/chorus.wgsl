struct Score {
 info:vec4f, previous:array<vec4f,5>, voice:vec4f, air:vec4f,
 star:vec4f, vel:vec4f, girl:vec4f, dg:vec4f, face:vec4f, df:vec4f,
 hit:vec4f, note:vec4f, bank:vec4f, env:vec4f,
 sizes:vec4f,tips:vec4f
}
@group(0) @binding(0) var<uniform> sc:Score;
@group(0) @binding(1) var<storage,read> notes:array<vec4f>;
struct Ink { @builtin(position) p:vec4f, @location(0) dye:vec4f }
const pi=3.14159265;
fn direction(a:f32)->vec2f{return vec2f(cos(a),sin(a));}
fn spin(v:vec2f,a:f32)->vec2f{return vec2f(v.x*cos(a)-v.y*sin(a),v.x*sin(a)+v.y*cos(a));}
fn sm(a:f32,b:f32,x:f32)->f32{let k=clamp((x-a)/(b-a),0.,1.);return k*k*(3.-2.*k);}
fn curve(n:vec4f, u:f32, j:f32, b:f32)->vec3f{
 let C=sc.star.xy;let R=sc.star.z;
 let s=n.w;let sign0=select(-1.,1.,u32(s)%2u==1u);
 let k=.087*b+.28*n.y*cos(.124*b)+3.057*s;
 let h=sin(pi*u);
 let x0=sc.bank.x;
 // The same metal hairs leave the corona and flow through the eyelid.
 if((b>64.&&b<128.)||x0==3.||x0==4.||x0==11.||x0==12.){
  let m=sc.face.z;
  let limb=C+direction(sc.star.w)*R;
  let bend=.133*n.y+.098*cos(.11*b+.9*s)+.115*j;
  let range=.57+.11*cos(.14*b+1.211*s);
  let a=-.063-u*(1.89+.35*n.y);
  let y=.015*m+u*((s-3.)*range*.39+bend)+h*(.14+j*.082)*sin(.16*b+7.8*u+.71*s)+.06*h*sin(13.*u-.39*b+s);
  let start=limb+spin(sc.face.xy,sc.star.w);
  return vec3f(start+spin(vec2f(a,y),sc.star.w),sm(.0,.075,u)*sm(1.,.81,u));
 }
 if(x0>=17.&&sc.bank.y<.5){
  // Single unaccompanied answer for each syllable or pluck.
  let lane=select(select(7u+u32((x0-17.)*.5)*4u,23u,x0>=25.),25u,x0>=29.);
  let count=select(select(4u,2u,x0>=25.),6u,x0>=29.);
  let idx=u32(s)%count;
  let mark=notes[lane+idx];
  let copy0=f32(u32(s)/count);
  let age=b-mark.x-.118*copy0;
  if(age<-.02){return vec3f(C,0.);}
  let temporal=select(.62,1.,x0>=25.);
  let head=clamp(age/(1.24*temporal),.0,1.);
  let slide=sm(1.16,5.,age);
  let f=mix(slide,head,u);
  let w=sin(f*pi);
  let theta=.19*sin(mark.z*.63+.217*b)-.83*(mark.y-.44)+.136*copy0;
  let v=f*(1.63+.13*n.z);
  let y=j*.052*w+v*(.026*n.z+.08*cos(.26*b+s))+(.084+.063*mark.y)*w*sin(7.86*f+s+.188*b);
  let p=spin(vec2f(v,y),theta+.06*sin(b*.36));
  let side=select(mark.w,-mark.w,copy0>=1.);
  return vec3f(C+vec2f(p.x*side,p.y),sm(4.17,.49,age)*sm(-.03,.127,age)*sm(.0,.026,u)*(.98-.17*copy0));
 }
 // Seven independent sheets displaced about the same pole. z affects both size and density.
 let spread=.15+.1*sm(2.,10.,b)+.108*sc.hit.x+.157*sc.bank.y;
 let theta=s*2.39996+.124*b+.53*cos(.113*b+n.z)+.021*j;
 let sweep=(u-.36)*(3.6+.97*n.y+.67*sin(k))+.34*n.z;
 let angle=theta+sign0*sweep;
 let r=R+.055+.078*j+spread*(.66+.36*n.z+.83*j)*h+.06*cos(.17*b-s+u*5.67);
 let local=vec3f(r*cos(sweep),r*sin(sweep),.0);
 let tilt=(.64+.42*cos(k))*(.54+.46*sm(13.,35.,b));
 let depth=local.y*sin(tilt);
 let proj=1.78/(1.93+depth*.628);
 let offset=spin(vec2f(local.x,local.y*cos(tilt)*sign0),theta)*proj;
 let axis=direction(angle);
 let breath=.118*sm(.34,.014,min(u,1.-u));
 let pen=C+offset+axis*(.037*sin(4.*angle+.21*b+j)+breath+.076*j*h*sin(4.*sweep+k));
 return vec3f(pen,clamp(.74+.48*depth,.36,1.));
}
@vertex fn make(@builtin(vertex_index) id:u32,@builtin(instance_index) iid:u32)->Ink{
 let n=notes[iid/23u];let k=iid%23u;
 let j=(f32(k)-11.)/11.;
 let b=sc.info.w-1088.;
 let u=f32(id/2u)/384.;
 let edge=select(-1.,1.,id%2u==1u);
 let a=curve(n,u,j,b);
 let v=curve(n,u+.001,j,b).xy-curve(n,u-.001,j,b).xy;
 let normal=vec2f(-v.y,v.x)*inverseSqrt(dot(v,v)+1.e-13);
 let gilt=select(0.,1.,k==0u||k==11u);
 let accent=select(0.,1.,k==22u||k==11u);
 let major=select(.55,.98,k%5u==1u||k==0u||k==22u);
 let width=(.00069+accent*.00059+.00033*gilt)*(.45+.55*sin(u*pi));
 let alpha=clamp(a.z*sm(.0,.035,u)*sm(1.,.938,u)*major,.0,1.);
 let dye=vec3f(.81,.43+.32*sin(.31*b+n.y*4.+2.*j),gilt);
 var out:Ink;
 out.p=vec4f((a.xy+normal*width*edge)*vec2f(2.*sc.info.y/sc.info.x,-2.),0.,1.);
 out.dye=vec4f(dye,1.)*alpha;
 return out;
}
@fragment fn paint(i:Ink)->@location(0) vec4f{return i.dye;}
