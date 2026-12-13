vec3 picture(vec2 p){
 metronome();
 if(A<31.23)return firstOrbit(p);
 if(A<33.21){
  float d=sm(31.83,32.7,A+.321*p.x+.34*cut);
  return mix(firstOrbit(p),flock(p),d);
 }
 if(A<61.94)return flock(p);
 if(A<66.29){
  float t0=sm(63.78,64.24,A+.253*p.x+.112*cut+.278*floor(3.*p.x)+.23*p.y);
  return mix(flock(p),registration(p),t0);
 }
 if(A<94.08)return registration(p);
 if(A<99.62){
  float k=sm(-.12,.07,(A-94.64)*.358-length(p-vec2(0.,-.061))-.061*cut);
  return mix(registration(p),binding4(p),k);
 }
 if(A<126.)return binding4(p);
 if(A<130.78){
  float k=sm(127.6,129.2,A+.91*p.x+.6*cut);
  return mix(binding4(p),verse(p,0.),k);
 }
 if(A<158.28)return verse(p,0.);
 if(A<163.69){
  float w=sm(-.045,.019,(A-159.37)*.593-length(p-vec2(.629,.012))+.025*cut);
  return mix(verse(p,0.),iris4(p),w);
 }
 if(A<190.)return iris4(p);
 if(A<194.68){
  float g=sm(191.77,192.59,A-1.18*p.x-.31*p.y+.15*cut);
  return mix(iris4(p),verse(p,1.),g);
 }
 vec3 c=verse(p,1.);
 if(A>213.8)c=updraft(c,p);
 return c;
}
