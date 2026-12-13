// Unwind the outgoing eyelid and the incoming line with the same analytic stroke.
float chord56(vec2 r,float start56){
 float b=beat-896.;
 float x=r.x;
 float orig=r.y-.09*x-.22*x*x;
 vec2 path=vec2(-1.827,.416+.174*sin(b*.19));
 vec2 u=rot(r,-atan(path.y,path.x));
 float m=sat(u.x/length(path));
 float base=.216*sin(b*.264+.51)+.028*cos(4.32*m-b*.189);
 float taut=-u.y+sin(PI*m)*base;
 float phase=sm(.1,10.,b);
 float lift=sm(-3.8,.0,b);
 float drift=.038*sm(-3.75,.37,b)*sm(5.73,.29,b);
 float bow0=sin(PI*m)*sin(3.83*m-.58*b+.36);
 return mix(start56,mix(orig,taut,phase),lift)-bow0*drift;
}
vec3 signal56(vec3 c,vec2 p,float arc,float x){
 float b=beat-896.;
 if(b< -3.33||b>4.64||x>=-.02)return c;
 float gain=sm(-3.33,-.14,b)*sm(4.64,.34,b)*sm(-.02,-.34,x);
 float u=x+.023;
 float y=arc-.049*u*sin(4.12*x-.5*b);
 float wash=sm(.182,.0,abs(y));
 float wake=ga((x+.05+.31*b)*4.6);
 float ridge=relief(y+.009*b,96.,.093,1.);
 c=mix(c,mix(midnight,cobalt,.48+.18*cut),gain*wash*.19);
 c=mix(c,ice,gain*wash*ridge*(.21+.23*wake));
 c=mix(c,leaf,line(arc,.00146)*gain*(.54+.36*wake));
 return c+vec3(.23,.173,.096)*wake*ga(arc*61.)*gain;
}
