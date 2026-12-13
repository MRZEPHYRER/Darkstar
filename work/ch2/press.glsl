// II. Signal. Beat counts are absolute offsets from the end of the penumbra.
float B,G,Tongue,Prick,Bell,Gold,Pressure,Chop;
float lead(float x,float d){return sm(x,x+d,B);}
float mark(float x,float d,float speed){return sm(0.,d,x)*exp(-max(0.,x-d)*speed);}
float focusStroke(float d,float w,float feather){return sm(w+feather,w-feather,abs(d));}
float ring(vec2 p,float r,float pen){
 return line(length(p)-r+.002*cut,pen);
}
float rasp(float x,float n,float width,float aa){
 return rul(x*n,width+.083*grain.z,aa*n*pix);
}
float fleck(vec2 p,float gate){
 return sm(.21,.51,grain.y+.31*bleed.y+gate*.26+.27*cut);
}
float segment(vec2 p,vec2 a,vec2 b){
 vec2 d=b-a;
 return length(p-a-d*sat(dot(p-a,d)/(dot(d,d)+.0000001)));
}
float plumeBit(vec2 p,float w,float breadth,float style){
 float v=p.y/w;
 float u=p.x/w+.19*sin(v*2.+style)*style;
 return inky((max(abs(u)-breadth*(1.-v*v)*(.79+.49*v),abs(v)-1.))*w+grain.x*.0012);
}
vec3 graphite(vec2 p){
 return mix(Pr,K,.88-.15*haze(p)+cut*.17);
}
void pulseScore(){
 B=beat-256.;
 G=mod(max(0.,B),16.);
 float brassy=ev(G,1.)+.65*ev(G-6.,1.5)+.82*ev(G-8.,1.14);
 if(B<32.)brassy+=.58*ev(B-28.,1.84);
 else brassy+=.94*ev(B-60.,1.08);
 Tongue=brassy;
 Prick=sm(.55,.89,reed.w);
 Bell=ev(mod(max(0.,B),8.)-4.,1.67);
 Gold=sm(.37,.97,reed.x);
 float gap=mod(B,2.);
 float kick=mark(gap,.221,3.37)*sm(192.,171.,B);
 Pressure=kick*(.47+.58*choir.x);
 Chop=sm(.38,.99,reed.z);
}
// A ring of silver punching through the print on the glass overtone
vec3 needle(vec3 c,vec2 p,float elapsed,float power){
 float att=ev(elapsed,.94)*power;
 float f=1.-exp(-1.78*max(elapsed,0.));
 float r=length(p),z=r-(.012+.203*f);
 float a=atan(p.y,p.x);
 c=mix(c,foil(p),line(z,.00175+.0018*att)*att);
 c=mix(c,linen,line(z+.011,.0008)*att*.76);
 float pin=rul(60.*(a/TAU+.5)+.3*t,.14,pix*12.)*sm(.009,.014,z)*sm(.036,.015,z);
 c=mix(c,ice,pin*sm(.08,.84,cos(3.*a-t))*att);
 c=mix(c,linen,ember(p,.008+.01*att)*att);
 return c;
}
