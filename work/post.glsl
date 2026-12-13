void main(){
 uvec2 id=gl_GlobalInvocationID.xy;
 if(id.x>=uint(info.x)||id.y>=uint(info.y))return;
 pix=1./info.y;
 low=attack.x;tap=attack.y;crack=attack.z;sw=attack.w;
 hi=echo.w;bow=bed.y;
 vec2 p=(vec2(id)+.5-info.xy*.5)*pix;
 grain=tex(p*vec2(.682,.682)+.541);
 bleed=tex(p*.191+.3112);
 cut=fray(p)+.025*grain.y+.023*grain.x;
 int count=3;
 vec3 c=vec3(0.);
 for(int s=0;s<count;s++){
  float offset=(float(s)-1.)*.00352;
  t=info.z+offset; beat=info.w+offset*2.3;
  // Keep cuts between sheets sample-exact.
  if(floor(beat/32.)!=floor(info.w/32.)){t=info.z;beat=info.w;}
  br=mod(max(beat,0.),32.);
  tr=thud();
  c+=picture(p);
 }
 c=patina(c/float(count),p);
 c*=sm(-.014,.067,info.w);
 uvec3 z=uvec3(clamp(c*255.+.5,vec3(0.),vec3(255.)));
 col[id.x+id.y*uint(info.x)]=z.r|(z.g<<8u)|(z.b<<16u)|4278190080u;
}
