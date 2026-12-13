// Each attack owns a primary stroke and two offset hairs. At the tangent
// the wet end changes from a cubic brush stroke to a circular engraving.
struct Score {
 info:vec4f, old:array<vec4f,11>, disk:vec4f, poses:array<vec4f,3>, lid:vec4f
}
@group(0) @binding(0) var<uniform> sc:Score;
@group(0) @binding(1) var<storage,read> key:array<vec4f>;
struct Ink {
 @builtin(position) p:vec4f, @location(0) dye:vec4f
}
const pi=3.14159265;
fn dir(th:f32)->vec2f{return vec2f(cos(th),sin(th));}
fn rise(a:f32,b:f32,x:f32)->f32{return smoothstep(a,b,x);}
fn sat(x:f32)->f32{return clamp(x,0.,1.);}
struct Stroke {
 a:vec2f,b:vec2f,c:vec2f,d:vec2f,
 centre:vec2f, pull:vec2f, angle:f32, r:f32, winding:f32, roll:f32, join:f32
}
fn curve(l:Stroke,along5:f32)->vec2f{
 let u=sat(along5);
 let w=1.-u;
 let a=l.a*(w*w*w)+3.*w*u*(w*l.b+u*l.c)+l.d*(u*u*u)-l.pull*(6.75*u*u*w*w);
 let v=max(0.,along5-1.);
 let theta=l.angle+l.winding*(v*mix(l.join,3.5,rise(0.,.62,v)));
 let rad=l.r-.004*min(1.,v*5.);
 let ring=l.centre+dir(theta)*rad;
 let coil=l.centre+l.r*dir(l.angle+l.winding*((u-1.)*(1.65+1.43*l.roll)));
 return select(mix(a,coil,l.roll),ring,along5>1.);
}
@vertex fn make(@builtin(vertex_index) id:u32,@builtin(instance_index) iid:u32)->Ink {
 let i=iid/3u;
 let hair=f32(iid%3u);
 let note=key[i];
 let n=note.w;
 let pitch=note.y-.5;
 let power=note.z;
 let v=sc.info.w-768.;
 let age=(round(sc.info.z*60.)-20060.-note.x);
 let late=rise(84.,97.,v);
 let end=rise(96.,114.,v);
 let t=n*.25;
 let x=f32(i%32u)/31.-.5;
 let group=floor(n/32.);
 var side=select(-1.,1.,(i/32u)%2u==1u);
 if(i>=8u && i<24u){side=1.;}
 let wing=select(-1.,1.,(i/64u)%2u==1u);
 let dy=select(hair*2.-1.,0.,hair>1.5);
 let main=select(.0,1.,i%4u==0u);
 let bar=select(0.,1.,i%16u==0u);
 let voice=rise(27.,37.,v)*(1.-rise(54.,69.,v));
 let speed=19.+8.*(1.-power)+3.*voice;
 let duration=mix(346.,201.,rise(52.,75.,t))+37.*power-24.*rise(85.,98.,t);
 let old=age/duration;
 let k=sat((age+1.)/speed);
 let wet=1.-rise(.05,1.,old);
 let live=1.-rise(.57,1.,old);
 let young=1.-rise(.76,2.28,age/speed);
 let nib=select(0.,1.,hair>1.5);
 let first=select(.0,.29,i==0u);
 let head=first+ .031+1.032*(1.-pow(1.-k,1.36))+.84*rise(.8,4.5,age/speed)+.69*old;
 let tail=rise(.19,.96,old)*(head-.23);
 let penEnd=select(0.,1.,t>=96.);
 let u=mix(tail,head,f32(id/2u)/320.);
 let sweep=rise(2.,14.,v);
 let grad=x+.31*pitch+.022*dy;
 let lift=sin(v*.161+1.13*group);
 let tilt=cos(.226*v-1.04*group);
 let c=sc.disk.xy;
 let radius=sc.disk.z;
 let blue=select(.0,1.,(i/8u)%4u==2u);
 let gold=select(.0,1.,i%8u==4u);
 // The music changes octaves faster than the page changes direction.
 // Nearby notes stay in closely related curves within each eight-beat run.
 var p0=vec2f(side*1.199, clamp(.179*lift+(.47+.287*sweep)*grad+.062*wing+.16*pitch,-.446,.446));
 var p1=vec2f(side*(.71+.17*tilt),-.42*lift+.95*grad+.17*wing-.118*pitch);
 if(i<8u){
   let rank0=f32(i)/7.+.23*pitch+.023*dy;
   p0.y=.164-.451*rank0+.035*lift;
   p1.y=-.437+.218*rank0-.055*lift;
 }
 if(i>=8u && i<24u){
   p0.y=clamp(.091+1.042*grad+.078*lift,-.438,.438);
   p1.y=.241+.193*tilt+1.26*grad;
 }
 let ang=-pi*.5+.21*tilt+.59*grad+.27*sin(v*.124);
 var sign0=-side;
 var theta=ang;
 var radius0=radius+(.012+.112*(grad+.69)+.007*dy)*(.19+.81*sweep)*(.33+.67*wet);
 var lever=.347+.065*tilt+.074*x;
 if(t>=16.){
  theta=-pi*.5*wing+.50*grad+.32*sin(v*.132+side*1.8)+.16*lift;
  sign0=-side*wing;
 }
 // In the third phrase a family of grooves is peeled off the near hemisphere.
 // It is written on the black side of the disc and travels to the same rim.
 if(t>=64.){
  let f=rise(64.,74.,t);
  let top=select(-1.,1.,(i/16u)%2u==0u);
  let vertical=.14*sin(v*.17)+.064*cos(.29*v);
  theta=vertical+top*(.096+.53*grad+.21*lift)*(.18+.36/radius);
  sign0=top;
  p0=vec2f(-1.202,clamp(.29*lift+grad*.717+pitch*.146,-.464,.464));
  p1=vec2f(-.69+.24*tilt,grad*.958-.63*lift+.32*top);
  radius0=radius-(.018+.235*(grad+.65)-.009*dy)*(.37+.63*f);
  lever=.42+.14*tilt+.15*grad;
 }
 if(t>=96.){
  let l=rise(96.,120.,t);
  theta=-.02+.113*grad-.055*cos(v*.14);
  sign0=select(-1.,1.,wing<0.);
  p0=vec2f(-1.201,clamp(.321*lift+.74*grad-.094,-.468,.468));
  p1=vec2f(-.624,.95*grad-.74*lift);
  radius0=radius-.081-.057*grad;
  lever=.071+.13*(1.-l);
 }
 let ring=mix(c+radius0*dir(theta),sc.lid.xy,penEnd);
 let serve=rise(60.,70.,t);
 let route=serve*(1.-rise(92.,96.,t));
 let reach=.36+.28*cos(.15*v-1.785*group)+.14*grad;
 let p2=mix(ring-dir(theta+pi*.5)*sign0*lever,ring+vec2f(-.268,.046*lift-.04+.23*grad),penEnd);
 let pull=vec2f(.35*reach*route+.13*late,.35*lift*route+.13*grad*route);
 let roll=rise(.32,.965,old)*(.97-.73*late)*(1.-penEnd);
 let s=Stroke(p0,p1,p2,ring,c,pull,theta,radius0,sign0,roll,min(8.2,3.*lever/max(.03,radius0)));
 let where0=mix(u,min(1.,u),penEnd);
 let pt=curve(s,where0);
 let vel=curve(s,min(u+.0013,2.97-1.97*penEnd))-curve(s,where0-.0013);
 let normal=vec2f(-vel.y,vel.x)*inverseSqrt(dot(vel,vel)+1.e-11);
 let signEdge=select(-1.,1.,id%2u==1u);
 // Pointed wet nib followed by finer, much longer dry marks.
 let trail=(head-u);
 let head0=(1.-rise(.0,.219,trail))*young;
 let strong=.61+.46*power+.44*main+.41*bar;
 let nibsize=(.00084+.00056*wet+.00146*young+.0026*head0)*strong*(1.-.24*end);
 let eyebrow=(.19+.81*rise(-.002,.022,trail));
 let width=max(.00034,mix(.00062+.00031*young,nibsize,nib)*eyebrow);
 let pos=pt+normal*signEdge*width;
 var opacity=mix(.38+.24*young,.64+.36*young,nib)*live;
 opacity*=mix(.67,1.,wet)*(.49+.51*rise(.0,.027,trail));
 opacity*=1.-rise(1.08,1.305,u)*(.69-.40*voice);
 opacity*=1.-.25*end;
 opacity*=1.-penEnd*rise(.94,1.0,u)*.83;
 opacity*=mix(.27,1.,rise(.0,.085,u+1.-wet));
 let tip=1.-rise(.0,.096,trail);
 let gilded=min(1.,gold*.94+tip*young*(.79+.21*main));
 let co=min(1.,blue*.83+.33*(1.-nib)+.14*main);
 var out:Ink;
 out.p=vec4f(pos*vec2f(2.*sc.info.y/sc.info.x,-2.),0.,1.);
 out.dye=vec4f(young,co,gilded,1.)*opacity;
 return out;
}
@fragment fn paint(in0:Ink)->@location(0) vec4f{return in0.dye;}
