@group(0) @binding(0) var<storage,read> plate:array<u32>;
@group(0) @binding(1) var<storage,read_write> small:array<vec4f>;
@compute @workgroup_size(16,16)
fn main(@builtin(global_invocation_id) id:vec3u){
 let p=vec2i(id.xy);
 if (p.x>=X||p.y>=Y){return;}
 var layer=vec4f(0.);
 for(var y=0;y<4;y++){
  for(var x=0;x<4;x++){
   let ij=min(4*p+vec2i(x,y),vec2i(W-1,H-1));
   let rgb=unpack4x8unorm(plate[ij.x+ij.y*W]).rgb;
   let lum=dot(rgb,vec3f(.2126,.7152,.0722));
   layer+=vec4f(rgb*rgb,smoothstep(.52,.92,lum));
  }
 }
 small[p.x+p.y*X]=layer*.0625;
}
