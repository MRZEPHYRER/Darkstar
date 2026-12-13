// The shoulder is in register. Two diffusion distances, with the outer limbs
// of the score losing definition first and the sung line recovering first.
struct Score{
 info:vec4f,previous:array<vec4f,5>,voice:vec4f,air:vec4f,
 rim:vec4f,dr:vec4f,body:vec4f,db:vec4f,
 story:vec4f,phrase:vec4f,drum:vec4f,song:vec4f,energy:vec4f,mask:vec4f,
 joints:vec4f,tips:vec4f
}
@group(0) @binding(0) var<uniform> sc:Score;
@group(0) @binding(1) var<storage,read> plate:array<u32>;
@group(0) @binding(2) var<storage,read> narrow:array<vec4f>;
@group(0) @binding(3) var<storage,read> far:array<vec4f>;
@group(0) @binding(4) var<storage,read_write> developed:array<u32>;
fn tap(q:vec2i,depth:bool)->vec4f{
 let s=clamp(q,vec2i(0),vec2i(X-1,Y-1));
 let idx=s.x+s.y*X;
 if depth{return far[idx];}
 return narrow[idx];
}
fn field(pos:vec2f,depth:bool)->vec4f{
 let p=vec2i(floor(pos));
 let u=fract(pos);
 return mix(mix(tap(p,depth),tap(p+vec2i(1,0),depth),u.x),
            mix(tap(p+vec2i(0,1),depth),tap(p+vec2i(1,1),depth),u.x),u.y);
}
fn Y709(c:vec3f)->f32{return dot(c,vec3f(.2126,.7152,.0722));}
fn grain(p:vec2f)->f32{
 var v=fract(p.xyx*vec3f(.1031,.1030,.0973));
 v+=dot(v,v.yzx+33.33);
 return fract((v.x+v.y)*v.z)-.5;
}
@compute @workgroup_size(16,16)
fn main(@builtin(global_invocation_id) id:vec3u){
 let i=vec2i(id.xy);
 if (i.x>=W||i.y>=H){return;}
 let index=i.x+i.y*W;
 let b=sc.info.w-1280.;
 let a=smoothstep(128.22,129.64,b);
 let die=smoothstep(129.6,136.,b);
 let tail=smoothstep(134.,150.,b)*(1.-smoothstep(157.,171.,b));
 let outOfFocus=a*(1.-smoothstep(160.,175.8,b));
 let flare=smoothstep(128.06,129.39,b)*(1.-smoothstep(129.39,134.,b));
 let x=vec2f(i)+.5;
 let p=(x-.5*sc.info.xy)/f32(H);
 let local=(p-sc.body.xy)/sc.body.z;
 let distance=length((local-vec2f(0.,.286))*vec2f(1.57,.80));
 let face=1.-smoothstep(.12,.49,length((local-vec2f(0.,-.064))*vec2f(1.,.79)));
 let human=exp(-5.1*distance*distance);
 let center=human+.67*face*(1.-human);
 let restore=smoothstep(155.,166.,b)*(1.-smoothstep(171.,176.,b));
 let fine=unpack4x8unorm(plate[index]).xyz;
 let pos=.25*x-.5;
 let silk=field(pos,false);
 let mist=field(pos,true);
 let edge=smoothstep(.14,1.08,length(p*vec2f(.9,1.48)));
 // Radiance departs toward the margin, then the last harmonics turn silver.
 let ink=smoothstep(.055,.29,abs(Y709(fine)-Y709(sqrt(mist.xyz))));
 let resolve=(.53+.24*die+.15*restore)*center*(.72+.31*ink);
 let lowpass=clamp(.895+.08*edge+.06*tail-resolve,.0,1.);
 let halo=clamp((.42+.22*edge+.19*flare+.14*tail)*(1.-.89*center),0.,1.);
 let blur=sqrt(max(vec3f(0.),mix(silk.xyz,mist.xyz,halo)));
 var color=mix(fine,blur,outOfFocus*lowpass);
 let level=Y709(color);
 let silver=vec3f(.908,.958,1.046)*level+vec3f(.008,.013,.031);
 color=mix(color,silver,(.19+.706*die)*outOfFocus);
 let breath=.5+.5*sc.song.w;
 let veil=mist.w*.35+Y709(sqrt(mist.xyz))*.65;
 let spread=exp(-3.4*abs(p.y-sc.body.y-.195*sc.body.z));
 let light=(.111+.322*veil+.237*spread)*(1.-.37*center);
 let cool=vec3f(.82,.91,1.0);
 let hot=vec3f(1.0,.977,.907);
 color+=flare*hot*light*(1.-color*.55);
 color+=outOfFocus*(.05+.075*mist.w)*cool*(1.-.84*center);
 // Ink withdraws from the paper through the held vowel.
 let night=vec3f(.009,.017,.049);
 let dim=(.152*die+.26*tail+.085*edge)*outOfFocus;
 color=mix(color,night,dim*(1.-.6*center));
 color+=outOfFocus*tail*(.024+.012*breath)*cool*veil;
 // A soft shoulder on the exposure curve keeps the high lines in the opening bloom.
 let excess=max(vec3f(0.),color-vec3f(.816));
 let white=.184*(1.-exp(-excess/.184));
 color+=min(1.,outOfFocus+flare)*(white-excess);
 // A fixed tooth survives the focus shift. No animated noise or camera motion.
 color+=outOfFocus*(.027*grain(x)+.019*grain(floor(x*.48)))*(1.-.52*center);
 developed[index]=pack4x8unorm(vec4f(color,1.));
}
