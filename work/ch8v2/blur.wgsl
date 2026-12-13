@group(0) @binding(0) var<storage,read> src:array<vec4f>;
@group(0) @binding(1) var<storage,read_write> dst:array<vec4f>;
@compute @workgroup_size(16,16)
fn main(@builtin(global_invocation_id) id:vec3u){
 let p=vec2i(id.xy);
 if (p.x>=X||p.y>=Y){return;}
 var color=vec4f(0.);
 var n=0.;
 for(var i=-RADIUS;i<=RADIUS;i++){
  let q=clamp(p+i*vec2i(DIRECTION),vec2i(0),vec2i(X-1,Y-1));
  let weight=exp(-f32(i*i)/VARIANCE);
  n+=weight;
  color+=src[q.x+q.y*X]*weight;
 }
 dst[p.x+p.y*X]=color/n;
}
