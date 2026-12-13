// An animated swallow folded from the missing strip of the print.
// Distances are measured in paper heights, including at the fold reversal.
float side4(vec2 p,vec2 a,vec2 b){
 vec2 v=b-a;
 return (v.x*(p.y-a.y)-v.y*(p.x-a.x))*inversesqrt(dot(v,v)+.00000001);
}
float tri(vec2 p,vec2 a,vec2 b,vec2 c){
 float d0=side4(p,a,b);float d1=side4(p,b,c);float d2=side4(p,c,a);
 float sd=max(min(min(d0,d1),d2),-max(max(d0,d1),d2));
 return sm(-pix*.88,pix*.88,sd+.00085*grain.x)*sm(.0,.0018,abs(side4(a,b,c)));
}
float rule4(vec2 p, vec2 a, vec2 b,float u){
 vec2 v=b-a;
 return line(length(p-a-v*sat(dot(p-a,v)/(.0000001+dot(v,v)))),u);
}
vec3 swift(vec3 c,vec2 px,float size,float pitch,float wave,vec3 front,vec3 back,vec3 mark,float alpha){
 if(alpha<.003||abs(px.x)>1.4*size||abs(px.y)>1.4*size)return c;
 vec2 p=rot(px,pitch);
 vec3 base=c;
 float inner=sm(.14,.48,size);
 vec2 breast=vec2(.22,.014)*size;
 vec2 tip=vec2(.61,-.044)*size;
 vec2 neck=vec2(.27,-.075)*size;
 vec2 belly=vec2(-.28,.047)*size;
 vec2 keel=vec2(.05,.116)*size;
 vec2 base0=vec2(-.27,-.048)*size;
 float quill=.055*sin(wave+.4);
 vec2 tail1=vec2(-.81,.217+quill)*size;
 vec2 tail2=vec2(-.739,-.108+.67*quill)*size;
 for(int i=0;i<2;i++){
  float s=i==0?-1.:1.;
  vec2 root=vec2(-.03,.014)*size;
  vec2 end0=i==0?tail2:tail1;
  float tail=tri(p,end0,root,belly)*.95;
  tail=max(tail,tri(p,end0,root,base0));
  c=mix(c,i==0?mix(front,back,.31):front,tail);
  c=mix(c,mark,rule4(p,end0,root,.00115)*inner);
 }
 for(int j=0;j<2;j++){
  float s=j==0?-1.:1.;
  float omega=wave-.31*s;
  float dip=sin(omega);
  float flap=sin(omega-.76);
  float bank=j==0?.64:.9;
  vec2 elbow=vec2(.138+.114*s+.049*dip,.33*(-.96+.69*dip)*bank+.062*s)*size;
  vec2 finger=elbow+size*vec2(-.48-.17*s+.13*flap,(-.36+.548*flap)*bank+.126*s);
  vec2 outer=vec2(-.19-.068*s,.012)*size;
  vec2 ridge=elbow+vec2(-.193,.048-.068*dip)*size;
  float tip0=tri(p,breast,elbow,outer);
  float tip1=tri(p,outer,elbow,ridge);
  float tip2=tri(p,elbow,ridge,finger);
  float blade=tri(p,outer,ridge,finger);
  float wing=max(max(tip0,tip1),max(blade,tip2));
  vec3 tone=j==0?mix(front,back,.39):front;
  c=mix(c,tone,wing);
  float d=side4(p,elbow,finger);
  float hatch0=hatch(d+.001*cut+.002*sin(omega),110.,.18,1.);
  c=mix(c,mix(tone,back,.33+.22*hatch0),max(tip1*.91,blade));
  c=mix(c,mix(tone,back,.12+.19*sm(.17,.43,dip)),tip2);
  c=mix(c,mark,rule4(p,finger,outer,.00117)*inner*.92);
  c=mix(c,back,rule4(p,elbow,outer,.00089)*inner*.82);
  c=mix(c,mark,rule4(p,breast,elbow,.00110)*inner*.75);
 }
 float body0=max(max(tri(p,base0,tip,keel),tri(p,base0,keel,belly)),tri(p,base0,neck,tip));
 c=mix(c,front,body0);
 c=mix(c,mix(front,back,.32),tri(p,tip,belly,keel));
 c=mix(c,mark,rule4(p,belly,tip,.00118)*(.24+.76*inner));
 c=mix(c,mark,ember(p-size*vec2(.312,-.035),size*.014)*inner);
 return mix(base,c,alpha);
}
