vec3 picture(vec2 p){
 calibrate6();
 if(N>=184.)return silence6(p);
 vec2 q=p;
 if(N>60.&&N<128.)q+=misregister(p)*(.108*abrasion+.052*peel);
 vec2 r=q-centre6;
 float d=length(r)-radius6;
 float phi=atan(r.y,r.x);
 vec3 c=plate6(q,d,phi);
 c=thuds6(c,q,d,phi);
 c=apogee6(c,p,d,phi);
 c=strokes6(c,p,d);
 c=scratch6(c,q,d);
 if(N<129.)c=cord6(c,mix(q,p,in6(66.,72.)));
 c=palmPrint6(c,q,d);
 c=little6(c,p,d);
 c=stamp6(c,mix(q,p,in6(66.,72.)),d);
 c=cut6(c,p,d,phi);
 if(N<5.1){
  // Register the whole old circle to the moving tangent. At the first
  // frame use the same coordinates and the same WGPU pass as Beyond V2.
  movement();
  vec2 last=P+rot(p-peg6,turn5-PI*.5-bearing6)*(R/radius6);
  vec3 earlier=fifthPlate(mix(p,last,in6(-.02,.42)));
  c=mix(earlier,c,sm(.16,2.95,N-.36*abs(p.x+.1)+.14*cut));
 }
 return c;
}
