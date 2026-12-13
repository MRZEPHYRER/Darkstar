// A single star held at its last frame position, now the decimal.
layout(set=0,binding=7) uniform texture2D inkplate;
vec3 typeOut(vec3 before, vec2 p){
 float t0=info.z-654.78;
 float approach=sm(.005,.576,t0);
 float release=sm(4.447,5.359,t0);
 float v=length(p)*1608.;
 float pin=1.-sm(5.85+3.5*approach,7.12+3.5*approach,v);
 float a=sm(.13,.960,t0-.44*abs(p.x))*(1.-sm(4.534,5.195,t0+.34*abs(p.x)));
 float b=sm(.50,1.221,t0-.21*abs(p.x))*(1.-sm(4.271,5.030,t0));
 vec2 uv=p*vec2(1608./3840.,1.)+.5;
 vec3 lettering=textureLod(sampler2D(inkplate,smp),uv,0.).rgb;
 float level=lettering.r*a*.948+lettering.b*b*.911+lettering.g*mix(a,b,step(0.,p.y))*.671;
 vec3 result=vec3(.006,.007,.009)*(1.-release)+level*vec3(.990,.992,1.);
 result+=vec3(1.,.998,.976)*(pin+.104*ga(v*.056)*(1.-approach))*(1.-sm(5.018,5.410,t0));
 return mix(before,result,approach);
}
