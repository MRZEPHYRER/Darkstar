// Parallel cuts are related by their phase, like a stack of drifting oscillators.
// Interleaved engraved wedges flare into the edge of the frame.
vec3 aureole7(vec2 p,float d,float a){
 float r=length(p-ctr);
 float nib=chalk();
 float flake=talc();
 float salience=sm(-.09,.18,d+.25*sin(3.*a-.125*v7)+.21*cos(4.*a+.157*v7)+.17*cut);
 float broad=ga(3.76*d);
 float sharp=ga(13.2*d);
 float stamp=cos(a*2.-.095*v7)+.52*sin(3.*a+.17*v7)+.35*cut;
 float fan=sm(-.36,.69,stamp);
 float damp=.32+.53*nib+.15*high;
 vec3 paper7=snow(p);
 vec3 charcoal=darkstock(p);
 float glow=sm(-.33,.19,(.82*burn+.16*drive+.224*salience-.75)+.37*broad-.11*fan+.13*cut);
 vec3 c=mix(charcoal,night7,.16+.45*broad+.16*salience);
 c=mix(c,cobalt,sat(.28*broad+.044*damp+.139*fan+.17*sharp));
 c=mix(c,paper7,glow);
 float fog7=noise(p*4.+vec2(.024*v7,-.13*v7));
 c=mix(c,ice,flake*sm(.08,.72,fog7)*(.148+.57*salience));
 float drift=.062*v7+.15*sin(.11*v7)+.212*d;
 float n=sin(a*9.+drift)+.67*cos(17.*a-.1*v7)+.227*cut;
 float channel=sm(-.11,.48,n);
 float uv=a+.009*d+.021*sm(47.,62.,v7)*sin(4.*a-v7*.17);
 float intensity=.58+.22*base7+.20*tones[9].z;
 // A second uneven edge is punched out by the inner sheets.
 float l0=log(max(r,.024));
 float chisel0=.39+.61*sm(.47,.012,abs(d));
 float plume=sm(.05,.89,fan+.29*channel-.07);
 float swell=sm(-.032,.146,d)*sm(.68,.032,d);
 for(int i=0;i<3;i++){
  float x=float(i);
  float xi=uv+.012*(x-1.)*l0-.024*v7*(1.-x)-.063*sin(.107*v7+2.*x);
  float freq=54.+x*63.;
  float phase0=xi*freq;
  float index=floor(phase0);
  float cut0=h(vec2(index,41.17+x));
  float bark=h(vec2(index,7.378+x));
  float length0=.064+(.19+.529*channel+.413*fan)*(.06+.94*pow(cut0,1.93));
  length0*=1.+.41*base7+.27*drive;
  float taper=sm(length0+.03,length0*.08,d+.023*cut);
  float slat=sm(.089,.405,bark);
  float sh=sm(.52,.23,abs(fract(phase0)-.5));
  float scratches=hatch(xi,4.05*freq,.105,1./max(.31,r));
  float key=sm(.144,.89,cut0);
  float fade=taper*slat*sm(-.04,.012,d);
  float shade0=.18+.73*pow(1.-abs(2.*fract(phase0)-1.),2.);
  vec3 blade=mix(cobalt,linen,.19+.586*key);
  blade=mix(blade,foil(p),sm(.932,.991,bark));
  c=mix(c,blade,fade*sh*shade0*(.56+.41*plume)*intensity);
  c=mix(c,ice,fade*scratches*.46);
  c=mix(c,foil(p),fade*line((fract(phase0)-.5)*r/freq,.00063)*sm(.776,.998,bark));
  float tip=line(d-length0*.83,.00117)*sh*sm(.48,.82,bark);
  c=mix(c,ice,tip*.69);
 }
 float rim0=sm(.428,.006,abs(d));
 float rays=sm(.35,.88,cos(14.*a+.162*v7)+.31*cos(29.*a-.07*v7)+.26*cut);
 float extension=sm(.95,.0,abs(d))*sm(-.027,.074,d);
 float shaft=hatch(uv,93.,.112,.96/max(.31,r));
 c=mix(c,linen,rays*extension*(.31+.45*shaft)*(.46+.54*fan)*(.56+.31*nib+.46*base7));
 c=mix(c,linen,broad*(.21+.31*fan)*damp);
 c=mix(c,linen,sharp*(.30+.44*channel)*(.46+.53*plume));
 c=mix(c,ultra,swell*salience*.24);
 float depth0=sm(.046,-.06,d);
 float tooth=teeth((a+.004*v7)*.7,d,117.,.31);
 c=mix(c,leaf,tooth*sat(.19+.35*nib+.38*fan)*rim0);
 return c;
}
vec3 shellScore7(vec3 c,vec2 p,float d,float a){
 float ink0=chalk();
 float phase0=disc.w+.082*v7;
 float streak=sin(3.*a-phase0)+.73*cos(a*4.+.172*v7);
 float trail=sm(-.51,.86,streak);
 float inset=show7(56.,63.,122.,129.);
 float drift7=.063+.073*base7+.069*drive+.046*sin(.19*v7);
 float printed=sm(.0,-.14,d);
 float fiber=sm(-.108,.075,d)*sm(.34,.024,d);
 float metal=.0;
 float blue7=.0;
 float blind=.0;
 for(int j=0;j<7;j++){
  float i=float(j)-3.;
  float axis=a+phase0*.11+i*2.39;
  float shift=i*.0237+.021*cos(a*3.+i+.127*v7)+i*.009*sin(a-.193*v7);
  float plane=shift+drift7*sin(axis)*cos(a*.0+i+.193*v7);
  float z=d-plane+.002*cut;
  float band=ga(31.*z);
  float shade0=sm(-.45,.634,cos(3.*axis+.122*v7)+.51*cut);
  metal=max(metal,line(z,.00102+.00111*shade0)*(.29+.704*shade0));
  blind=max(blind,band*shade0);
  blue7=max(blue7,relief(z-.003*v7,146.,.145,1.)*band*(.364+.61*shade0));
 }
 c=mix(c,cobalt,blind*.49);
 c=mix(c,ice,blue7*.77);
 c=mix(c,mix(leaf,linen,trail),metal);
 float relief0=relief(d-.002*v7,98.,.238,1.);
 c=mix(c,midnight,fiber*relief0*(.27+.47*trail));
 return c;
}
vec3 inner7(vec3 c,vec2 p,float d,float a,float profile){
 float flake=talc();
 float lit=sm(-.025,.124,abs(d));
 float pen=chalk();
 float sign0=sm(-.26,.446,sin(3.*a+.167*v7)+.24*cut);
 float phase0=d+.046*sin(3.*a-.134*v7)+.012*cut;
 float comb=relief(phase0-.014*v7,86.,.114,1.);
 float inset=ga((d+.041)*17.);
 float mist=sm(.31,.002,abs(d+.16));
 vec3 k=mix(K,darkstock(p),.54);
 k=mix(k,night7,(.10+.31*sign0+.21*pen)*mist);
 k=mix(k,cobalt,inset*.32*sign0);
 k=mix(k,ultra,comb*mist*(.1+.37*sign0)*(.29+.61*pen));
 k=mix(k,ice,flake*(.066+.24*mist));
 float cover=torn(d,.009);
 c=mix(c,k,cover);
 c=mix(c,leaf,line(d+.009,.00084)*(.42+.46*sign0));
 c=mix(c,linen,line(d,.00273));
 c=mix(c,foil(p),line(d+.00047,.00168));
 return c;
}
