#version 450
layout(local_size_x=8,local_size_y=8) in;
layout(set=0,binding=0,std430) readonly buffer A{uint col[];};
layout(set=0,binding=1,std430) buffer B{uint yuv[];};
const uint W=XXu;
const uint H=YYu;
vec3 rgb(uint id){ uint q=col[id];return vec3(float(q&255u),float((q>>8u)&255u),float((q>>16u)&255u));}
uint Y(vec3 c){return uint(dot(c,vec3(0.182586,0.614231,0.062007))+16.5);}
uint uv(vec3 c){return uint(dot(c,vec3(-0.100644,-0.338572,0.439216))+128.5)|(uint(dot(c,vec3(0.439216,-0.398942,-0.040274))+128.5)<<8u);}
void main(){
 uint x=gl_GlobalInvocationID.x*4u,y=gl_GlobalInvocationID.y*2u;
 if(x>=W||y>=H)return;
 uint p=y*W+x;
 vec3 a=rgb(p),b=rgb(p+1u),c=rgb(p+2u),d=rgb(p+3u);
 vec3 e=rgb(p+W),f=rgb(p+W+1u),g=rgb(p+W+2u),h=rgb(p+W+3u);
 yuv[p/4u]=Y(a)|(Y(b)<<8u)|(Y(c)<<16u)|(Y(d)<<24u);
 yuv[(p+W)/4u]=Y(e)|(Y(f)<<8u)|(Y(g)<<16u)|(Y(h)<<24u);
 yuv[(W*H+y/2u*W+x)/4u]=uv((a+b+e+f)*0.25)|(uv((c+d+g+h)*0.25)<<16u);
}
