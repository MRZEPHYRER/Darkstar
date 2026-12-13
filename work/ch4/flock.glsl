// 2. In the up-beat one shape is liberated from the plate. The rest leave in canon.
vec3 flock(vec2 p){
 float u=A-32.;
 float launch=ease(32.,39.5);
 float roll=ease(40.,48.);
 float dip=ease(45.,47.84)-ease(47.9,50.4);
 float soar=ease(48.,59.);
 float coda=ease(56.,63.97);
 float pivot=.128*sin(.187*u)-.061*roll+.21*coda;
 vec2 q=rot(p,pivot);
 float x=q.x;
 float arc=length(q-vec2(-.19-.74*launch-.74*roll,.13-.28*roll))-mix(.562,.716,launch);
 float edge=arc+.008*cut;
 float dark=sm(.001,-.001,edge);
 float x0=q.x-.51*soar;
 float y0=-.08+.216*sin(x*2.2-.157*u)+.061*sin(x*4.13-.242*u);
 float y=q.y-y0;
 float phase0=.17*u;
 float swell=sm(-.43,-.017,y)*sm(.38,.017,y);
 float cut0=y+.18*cut+.042*sin(7.*x+phase0);
 float top=sm(-.023,.016,cut0-.62+.80*roll-.13*soar+.36*coda);
 float black=max(dark,top);
 vec3 c=mix(snow(q),graphite(p),black);
 vec3 ink=mix(K,linen,black);
 float s=sm(.24,.0,abs(arc));
 float stripes=relief(arc+.031*sin(9.*x+phase0)-.005*run,79.,.172,1.18);
 c=mix(c,ink,stripes*s*.49);
 c=mix(c,foil(p),line(arc,.00146));
 float d=y+.038*sin(x*4.37+phase0+3.2*y);
 float tint=sm(-.41,.22,cut+grain.x*.21);
 float engraved=relief(d-.008*u,93.,.124+.061*tint,1.09);
 float veil=sm(.41,.0,abs(d+.038))*sm(.0,.14,abs(x+.2));
 c=mix(c,ink,veil*(.061+.55*engraved)*(.43+.57*tint));
 c=mix(c,ink,speckles(p,.73)*(.28+.48*drum)*swell);
 // Folded wings follow three currents. Each row is two beats out of phase.
 for(int j=0;j<3;j++){
  float layer=float(j);
  float v=(4.1+layer*1.77);
  float dx=.12*u+.05*layer+.018*run;
  float id=floor((x-dx)*v+.5);
  float h0=h(vec2(id+33.1,layer+.7));
  float pos=id/v+dx;
  float raised=.105*sin(3.5*pos-.22*u+layer*1.6);
  float offset=(layer-1.)*.25+.128*(h0-.5)+raised;
  float height=-.08+.216*sin(pos*2.2-.157*u)+.061*sin(pos*4.13-.242*u)+offset+.137*dip+.18*sin(.26*u+.97*layer+1.5*pos)*soar;
  vec2 r=vec2(x-pos,q.y-height);
  float omega=1.215*u+.79*layer+h0*2.89+.19*drum;
  float sc=(.037+.058*h0)/(1.+.44*layer);
  float open=ease(31.9+layer*2.,38.+layer*3.)*sm(1.15,.38,abs(pos-.21*layer))*ease(63.9,56.1)*(.99-.46*dip);
  c=swift(c,r,sc,.29*sin(pos*2.75-.175*u+layer),omega,ink,c,foil(p),open);
 }
 vec2 carrier=vec2(-.318-.82*launch-.43*roll,-.047+.296*launch);
 c=impression(c,q-carrier,0.,sizes.x,mix(K,linen,black),mix(paper,K,black),ease(44.,39.));
 float ax=mix(-.318+tips.x+.136,.39,launch)-.58*roll+.65*soar-.36*coda;
 float ay=mix(-.047+tips.y-.049,.157-.34*roll+.233*soar,launch)+.096*dip+.131*coda;
 
 vec2 b=q-vec2(ax,ay);
 float curve=ay+.18*sin(phase0)*(x-ax)+.21*sin(2.6*(x-ax))*(.32+.56*launch);
 float wire=q.y-curve;
 c=twine(c,p,wire,.00109+.00048*drum,.88);
 c=ringNote(c,b,u,.68,.127+.139*roll);
 float pitchBird=.204+.406*sin(phase0)-.42*dip+.34*coda;
 float size=.12+.067*launch+.097*roll+.263*soar+.107*coda;
 c=swift(c,b,size,pitchBird,1.68*32.+.35+1.21*u-.091*drum,ink,mix(linen,K,black),foil(p),1.);
 return c;
}
