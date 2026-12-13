// IV. Mobius strip. Parameter v changes sign after one revolution.
struct Score {
 info:vec4f, env:vec4f, attack:vec4f, echo:vec4f, bed:vec4f, phase:vec4f, song:vec4f, sound:vec4f,
 trans:vec4f, tone:vec4f, hold:vec4f
}
@group(0) @binding(0) var<uniform> s:Score;
struct Vertex {
 @builtin(position) position:vec4f, @location(0) uv:vec2f,
 @location(1) world:vec3f, @location(2) beat:f32
}
const pi:f32=3.14159265;
fn rot(p:vec2f, a:f32)->vec2f{
 return vec2f(p.x*cos(a)-p.y*sin(a),p.y*cos(a)+p.x*sin(a));
}
fn point(u:f32,b:f32)->vec3f{
 let f=smoothstep(3.,13.,b);
 let phase=.26*sin(.243*b);
 return vec3f((.76+.087*cos(b*.21))*sin(u),(.31+.051*cos(.34*b))*sin(2.*u+phase)+.24*(1.-f)*cos(u),.39*cos(u));
}
@vertex fn make(@builtin(vertex_index) id:u32)->Vertex {
 let tab=array(vec2f(0,0),vec2f(1,0),vec2f(1,1),vec2f(0,0),vec2f(1,1),vec2f(0,1));
 let ij=vec2f(f32((id/6u)%640u),f32(id/3840u))+tab[id%6u];
 let uv=ij/vec2f(640.,20.);
 let u=uv.x*2.*pi;
 let v=2.*uv.y-1.;
 let a=s.info.w-544.;
 let second=step(150.,a);
 let b=a-96.-64.*second;
 let amp=fract(b);
 let strong=smoothstep(0.,.185,b-2.-4.*floor((b-2.)/4.))*exp(-max(0.,b-2.-4.*floor((b-2.)/4.)-.185)*2.9);
 let kick=mix(smoothstep(0.,.158,amp)*exp(-max(amp-.158,0.)*4.5)*s.trans.x,strong,second);
 let x=point(u,b);
 let tangent=normalize(point(u+.002,b)-point(u-.002,b));
 let f=normalize(cross(tangent,vec3f(0.,0.,1.)));
 let g=normalize(cross(tangent,f));
 let phase=b*.19+1.5*u+.51*sin(u-b*.25)+.145*cos(3.*u+.27*b);
 let radial=cos(phase)*f+sin(phase)*g;
 let rise=smoothstep(-.26,3.86,b);
 let expand=smoothstep(21.,32.61,b);
 let width=(.073+.081*rise+.034*kick+.049*s.hold.y+.024*sin(2.*u-.43*b))*(1.+.29*second);
 var q=x+v*radial*width;
 let turn=rot(q.yz,.34*sin(b*.225)+.31*(1.-rise)+.13*second);
 let tumble=rot(vec2f(q.x,turn.y),-.39*sin(.247*b)+.186*cos(.31*b)-.19*second);
 let yaw=.126*cos(.304*b)+.133*cos(.157*b)+second*(.46+.36*sin(.153*b));
 let p=rot(vec2f(tumble.x,turn.x),yaw);
 let scale=(.122+.95*rise+.27*expand+.026*kick)*(1.+second*.37);
 let aspect=s.info.y/s.info.x;
 let pos=p*scale*vec2f(2.*aspect,-2.);
 var out:Vertex;
 out.position=vec4f(pos,.5-.42*tumble.y,1.);
 out.uv=vec2f(u,v);
 out.world=vec3f(p,tumble.y);
 out.beat=b;
 return out;
}
@fragment fn light(v:Vertex,@builtin(front_facing) top:bool)->@location(0) vec4f {
 let b=v.beat;
 let u=v.uv.x;
 let w=v.uv.y;
 let normal=normalize(cross(dpdx(v.world),dpdy(v.world)));
 let shade=dot(normal,normalize(vec3f(-.56,-.72,.64)));
 let rib=w*19.+.41*sin(3.*u-.43*b+w*7.)+.19*cos(2.*u+b*.33);
 let aa=fwidth(rib);
 let cuts=mix(1.-smoothstep(.125-aa*.6,.125+aa*.6,abs(fract(rib+.5)-.5)),.25,smoothstep(.32,.81,aa));
 let twist=abs(w);
 let rim=smoothstep(.948,.98,twist);
 let leaf=1.-smoothstep(.004,.025+fwidth(w),abs(twist-.866));
 let tide=sin(2.*u-.51*b);
 let inner=clamp(.26+.55*abs(shade)+.21*v.world.z+.102*tide,.03,1.);
 let obsc=smoothstep(.12,.54,inner);
 let base=mix(.067+.51*inner,.53+.53*inner,obsc);
 let engraved=mix(base,1.-.81*base,cuts*(.58+.25*cos(u*.0+3.*u-.2*b)));
 let grey=mix(engraved,.92,rim);
 let salt=vec3f(.96,.749,.34);
 let blue=smoothstep(14.9,23.8,b+sin(2.*u+.36*b)*3.65)+step(150.,s.info.w-544.);
 let printed=vec3f(.052,.107,.504)+vec3f(.11,.21,.48)*inner;
 let cobalt=mix(printed,vec3f(.87,.90,1.),cuts*.54+rim*.46);
 let pigment=smoothstep(.11,.83,.35+.68*sin(u+.28*b)-.3*shade);
 let tone=mix(vec3f(grey),cobalt,min(1.,blue)*pigment);
 return vec4f(mix(tone,salt,leaf),1.);
}
