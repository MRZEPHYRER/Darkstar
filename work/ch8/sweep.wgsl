// An ink stroke is swept in 3D before projection. The bundle ends in a moving hand.
struct Score{
 info:vec4f,previous:array<vec4f,5>,voice:vec4f,air:vec4f,
 rim:vec4f,dr:vec4f,body:vec4f,db:vec4f,
 story:vec4f,phrase:vec4f,drum:vec4f,song:vec4f,energy:vec4f,mask:vec4f,
 joints:vec4f,tips:vec4f
}
@group(0) @binding(0) var<uniform> sc:Score;
@group(0) @binding(1) var<storage,read> notes:array<vec4f>;
struct Ink{@builtin(position) pos:vec4f,@location(0) col:vec4f}
const pi=3.141593;
fn sat(x:f32)->f32{return clamp(x,0.,1.);}
fn sm(a:f32,b:f32,x:f32)->f32{let u=sat((x-a)/(b-a));return u*u*(3.-2.*u);}
fn rot(v:vec2f,a:f32)->vec2f{return vec2f(v.x*cos(a)-v.y*sin(a),v.x*sin(a)+v.y*cos(a));}
fn ray(a:f32)->vec2f{return vec2f(cos(a),sin(a));}
fn hash(n:f32)->f32{let q=fract(n*.1031);let u=q*(q+33.33);return fract(u*(u+u));}
fn clip(p:vec2f)->vec4f{return vec4f(p*vec2f(2.*sc.info.y/sc.info.x,-2.),.0,1.);}
fn tip(side:f32)->vec2f{
 return sc.body.xy+rot(select(sc.tips.zw,sc.tips.xy,side>0.)*sc.body.z,-sc.body.w);
}
fn bow(group:f32,j:f32,u:f32,b:f32,side:f32)->vec3f{
 let R=sc.rim.z;let A=sc.rim.w;
 let time=sc.story.x;
 let dress=sc.story.y;
 let toss=sm(19.,35.,b)*sm(76.,56.,b);
 let hold=sm(2.,9.,b)*sm(35.,25.,b);
 let lift=sm(124.,136.,b)*sm(181.,153.,b);
 let still=sm(178.,192.,b);
 let theta=.097*time+.78*group+side*.427;
 let start=tip(side);
 let shift=sin(.124*time+group*2.91)*.11+.118*cos(theta*1.6);
 let turn=sin(.126*time+side*group*.71);
 let m=sin(pi*u);let z=sin(pi*.5*u);
 let strength=.5+.156*group+.11*turn+.135*j;
 let width=.33+.16*cos(theta)+.27*toss+.08*lift;
 let v=vec2f(u*side*(1.65+.29*sin(theta*1.57)+.1*j),
     u*(shift-.212+.324*(group-1.)+.161*j)+m*(.26*sin(theta+.26*j)+.13*j+.15*group));
 let d=(.35+.46*toss+.129*j)*sin(u*5.4+theta)*z;
 let projected=1.6/(1.6+d);
 let sail=vec2f(v.x,v.y+.18*m*sin(u*6.93-.134*time+group)*width-.101*m*j)*projected;
 let pos=start+rot(sail,A*(.45+.45*toss+.23*lift)+side*.067*sin(.21*time));
 // Gather in the same spiral that closed Theophany.
 let pole=sc.rim.xy+rot(vec2f(0.,R),A);
 let a=time*.14+2.095*group+u*side*(4.07+.61*turn)+.29*j;
 let r=R+.019+j*.076+.061*sin(2.*a+.06*b+group)*m+.13*u*(1.+.49*turn);
 let circle=pole+ray(a)*r;
 let inner=mix(.0,.208,group*.5);
 let axis=side*u*(1.94+.134*j);
 let incline=axis/R;
 let delta=.028+j*(.052+.105*z)+z*(inner+.236*sin(group*1.72-theta)+.096*sin(6.*u+theta));
 let curtain=sc.rim.xy+rot(vec2f(0.,R)-vec2f(-sin(incline),cos(incline))*(R+delta),A);
 let drape=vec2f(sail.x,-1.*z*(.116+.18*group)+.48*sail.y+width*m*sin(4.3*u+.47*group+theta)+.241*z*j+.158*u*sin(.52*b+1.77*group+j));
 let strings=start+rot(drape,A);
 let origin8=mix(pos,curtain,hold);
 let destination8=mix(origin8,strings,dress*.92);
 let fan=mix(destination8,circle,max(sm(6.,.43,b),sm(166.,181.,b)));
 return vec3f(fan,(.61+.35*sat(d+.56))*(1.-.38*still));
}
fn note(n:vec4f,u:f32,j:f32,b:f32)->vec3f{
 let pitch=n.y;
 let side=n.w;
 let seed=n.x;
 let age=b-seed;
 let swell=sm(6.,24.,b)*sm(143.,123.,b);
 let R=sc.rim.z;
 let m=sin(pi*u);
 let t=sc.story.x;
 let power=sc.story.w;
 let d=sm(.0,.82,u);
 let turning=sm(13.,30.,b)*sm(70.,58.,b);
 let contact=tip(side);
 let a=side*(.242+(.52-pitch)*1.273+.162*cos(.211*t+seed*.79))-.12*sc.body.w;
 let offset=j*.019*(.22+u)*m;
 let z=.78*sin(4.08*u+seed*.75-.17*t)*m;
 let projection=1.68/(1.68+z);
 let x=(1.786+.65*pitch+.376*turning)*u;
 let y=.063*j*m+.264*sin(5.76*u+seed*.656+.12*t)*m+offset-.31*m*d;
 let local=rot(vec2f(side*x,y)*projection,-a+sc.rim.w*(.35+.48*turning));
 let projection8=contact+local;
 // Parallel arcs follow the score as the star becomes her moving hem.
 let ref8=sc.rim.xy;
 let angle8=side*u*(1.83+pitch*.48)/R;
 let separation=.091*sin(.24*t+seed*.425)+.166*(pitch-.46);
 let trace=.34*sm(127.,144.,b);
 let dy=.013*j+.023*age+(.109+trace)*sin(seed*1.782+u*2.13+.162*t)+separation;
 let track=ref8+rot(vec2f(0.,R)-vec2f(-sin(angle8),cos(angle8))*(R+dy*m+.023*age),sc.rim.w);
 let ingather=sm(.68,.24,hash(seed+4.17))*sm(1.,7.,b)*(1.-.74*sc.story.y);
 return vec3f(mix(projection8,track,ingather),sat(.74+.36*swell-.32*z));
}
fn foil(id:u32,iid:u32,b:f32)->Ink{
 let i=f32(iid-12000u);
 let b0=hash(i+.343);let b1=hash(i+49.387);let b2=hash(i+2.261);
 let b3=hash(i+9.425);let depth=hash(i+.237);
 let far=sm(.02,.9,depth);
 let rate=.052+.074*depth+.011*b0;
 let age=fract(b1+sc.story.x*rate);
 let amount=sm(.0,.19,age)*sm(1.,.54,age);
 let r=sc.rim.z;
 let rad=min(3.133,1.542/r);
 let arc=(2.*b0-1.)*rad;
 let t=sc.story.x;
 let side=select(-1.,1.,b2>.54);
 let travel=age*age*(.162+.85*depth)*(1.+.4*sc.story.w);
 let theta=arc+side*(.042+.072*depth)*sin(7.*age+.34*t)+.21*age*side/r;
 let unit=vec2f(sin(theta),-cos(theta));
 let centre=sc.rim.xy+rot(vec2f(0.,r)+unit*(r+travel-.032+.065*b3),sc.rim.w);
 let dir=rot(unit,sc.rim.w+side*(.213+.9*b3));
 let width=.00036+.00096*far+.00054*b0;
 let x=select(-1.,1.,id%2u==1u);let y=select(-1.,1.,id>1u);
 let long0=width*(1.39+.71*b1+(2.37+2.57*sc.story.y)*b3*b3*sc.story.w)*(.57+.54*amount);
 let p=centre+dir*long0*y+vec2f(-dir.y,dir.x)*width*(x+.38*y);
 let alpha=sat((.26+.45*depth)*amount*sm(.0,.28,b)*sm(192.,186.,b)*(.28+.76*sc.energy.w));
 var out:Ink;out.pos=clip(p);out.col=vec4f(.131,0.,select(.02,.98,b1>.31),1.)*alpha;return out;
}
@vertex fn trace(@builtin(vertex_index) id:u32,@builtin(instance_index) iid:u32)->Ink{
 let b=sc.info.w-1280.;
 if(iid>=12000u){return foil(id,iid,b);}
 let f=f32(id/2u)/256.;let edge=select(-1.,1.,id%2u==1u);
 var w=.00081;var blue=.5;var metal=.0;var cover=.63;var end=.0;
 var a:vec3f;var v:vec2f;
 let flip=sc.story.z;
 if(iid<1024u){
  let k=iid%46u;let g=iid/46u;
  let j=f32(k)/22.5-1.;
  let s=select(-1.,1.,g%2u==0u);
  let group=f32(g/2u);
  a=bow(group,j,f,b,s);
  v=bow(group,j,f+.00113,b,s).xy-bow(group,j,f-.00113,b,s).xy;
  let major=k%15u==0u;
  w*=select(.87,1.74,major);
  cover=select(.51,.86,major)*(.81+.18*cos(.51*b+j*1.31));
  blue=sat(.38+.29*sin(3.1*j+.84*group+.13*b)+.19*(1.-flip));
  metal=select(.02,.94,k==0u||k==30u||k==45u);
 }else{
  let n=notes[(iid-1024u)/5u];
  let j=f32((iid-1024u)%5u)-2.;
  let age=b-n.x;
  let life=5.4+6.93*n.y;
  let born=sat((age+.036)/(1.51-.72*n.z+.5*sm(128.,151.,b)));
  let head=born*(1.91-.91*born);
  let tail=sm(life*.22,life*1.03,age);
  let u=mix(tail,head,f);
  a=note(n,u,j,b);
  v=note(n,u+.00112,j,b).xy-note(n,u-.00112,j,b).xy;
  end=sm(.083,.0,head-u)*sm(1.,.67,born);
  w*=select(.91,1.79,j==0.)*(1.+end*.88);
  blue=select(.67,.1,j==0.);
  metal=select(.0,.97,j==0.&&n.z>.49)+end;
  cover=select(.47,.954,j==0.)*sm(-.018,.141,age)*sm(life,.62*life,age)*(.39+.61*n.z);
 }
 let taper=sm(.0,.046,f)*sm(1.,.96,f);
 let normal=vec2f(-v.y,v.x)*inverseSqrt(dot(v,v)+1.e-13);
 let p=a.xy+normal*edge*w*(.48+.52*taper);
 let opacity=sat(cover*a.z*taper);
 var out:Ink;
 out.pos=clip(p);
 out.col=vec4f(.71+.29*end,blue,sat(metal),1.)*opacity;
 return out;
}
@fragment fn paint(i:Ink)->@location(0) vec4f{return i.col;}
