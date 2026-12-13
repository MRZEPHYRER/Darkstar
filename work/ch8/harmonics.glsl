// The same curvature returns in the air and below the waist. Intervals widen with
// distance from the voice. Print the troughs in blue-black to keep the swell legible.
vec3 harmonics8(vec3 c,vec2 p,float s,float d){
 float u=span8(.0,2.16,22.,30.);
 float middle=span8(34.,43.,56.,65.);
 float spread=span8(63.,79.,127.,135.);
 float storm=span8(90.,105.,126.,129.5);
 float end=span8(162.,176.,187.,192.);
 float strength=sat(.74*u+.58*middle+.79*spread+.44*storm+.77*end);
 if(strength<.001)return c;
 float height=limb8.z;
 float grain8=pulp8();
 float length0=clock8;
 float advance=tones[5].x;
 float tug=1.-exp(-.848*advance);
 float tension=.22*sin(.105*length0+.64)+.34*cos(2.42*s+.112*length0);
 float k=1.+.29*sin(1.66*s+.206*length0);
 float x=s+.526*sin(.116*length0)+.19*cos(.221*length0);
 float taper=sm(-.067,.104,d);
 float shadow=sm(.013,-.376,d);
 float light=sm(.022,.41,tension+.31+.18*cut);
 float aperture=sm(.319,.066,length(p-girl8.xy));
 float wedge=sm(.04,.82,abs(s-.22*sin(.28*length0)));
 float swell=sm(.137,.011,abs(d));
 float arc0=d-.09-.057*sin(s*3.4-.296*b8)-.016*cut;
 float roll=from8(85.,97.)-from8(109.,126.);
 float field=0.,glow=0.,reed=0.,dark0=0.;
 for(int i=0;i<4;i++){
  float j=float(i);
  float phase0=.66*j+.197*length0;
  float rank=(.101+.081*j+.011*j*j);
  float w0=sin(2.063*s-.187*length0+.398*j);
  float w1=sin(s*2.81-.233*length0-.454*j);
  float distance0=(roll*.53+.31)*wedge*.216;
  float axis=d-rank*k-.072*w0+.139*w1+.003*cut+.022*sin(s*4.6+.126*length0);
  axis+=spread*distance0+.041*j*tension;
  float path=sin(3.74*s+.14*length0+.76*j);
  float brush=sm(-.061,.7,path+.23*cut+.119);
  float broad=.019+.042*brush+.05*storm;
  float panel=sm(broad,.0,abs(axis));
  float line0=relief(axis-.0125*b8,84.+9.*j,.116,1.);
  field=max(field,panel*(.14+.73*line0)*(.36+.64*brush));
  glow=max(glow,panel*sm(-.044,.044,axis)*(.51+.49*brush));
  reed=max(reed,line(axis,.00113+.0009*brush)*(.29+.71*brush));
  dark0=max(dark0,sm(.067,.0,abs(axis+broad*.56))*(.3+.69*brush));
 }
 float tint8=sat(honey*.83+.21*roll+.16*storm);
 vec3 a8=mix(ultra,vec3(.93,.597,.181),tint8);
 vec3 gold0=mix(au8(p),sunlight8,.37+.38*grain8);
 float mult=taper*strength;
 c=mix(c,indigo8,mult*dark0*.641);
 c=mix(c,a8,mult*glow*.48);
 c=mix(c,linen,mult*field*.96);
 c=mix(c,gold0,mult*reed);
 // Each change of harmony releases a single ascending impression on the horizon.
 float wake=d-.737*tug+(.096+.17*spread)*sin(2.62*s-.142*b8)*tug;
 float imprint=ga(12.*wake)*sm(.02,.381,advance)*sm(5.7,.83,advance);
 c=mix(c,light>.471?linen:a8,imprint*strength*(.15+.34*relief(wake,93.,.151,1.)));
 c=mix(c,gold0,line(wake,.00154)*strength*sm(6.,2.,advance)*sm(.01,.22,advance));
 // The gold ascends, steel recedes. Preserve a quiet pocket by the head.
 float crown=sin(.152*length0+.26*sin(1.57*s)+3.61*x);
 float turn=sin(.18*length0-.7*s+3.63*x);
 float beam=sm(-.11,.69,crown+.6*turn+.37*cut);
 float peak=sm(.051,.447,d)*sm(.97,.47,d);
 float shaft=relief(s+.043*d-.016*length0,96.,.113,1.);
 vec3 blanket=mix(midnight,deep8,.51*grain8);
 c=mix(c,blanket,peak*mult*(.36+.38*shaft)*beam*(1.-.71*aperture));
 float glint=sm(-.02,.74,-turn+.33*cut+.22*grain.y)*(.16+.72*tint8);
 c=mix(c,a8,glint*mult*peak*(.37+.28*shaft));
 float inked=d+.119+.073*sin(3.87*s-.33*b8)+.05*cos(5.36*s+.119*length0);
 float shine=ga(8.*inked);
 float highlight=relief(inked+.011*length0,129.,.119,1.);
 c=mix(c,ultra,shine*shadow*strength*(.21+.42*highlight));
 c=mix(c,gold0,line(inked,.00091)*shadow*strength*.76);
 return c;
}
// The star takes the shape of the skirt. At the last held chord the whole lower
// register is incised into one continuous fan of gold and cobalt.
vec3 firmament8(vec3 c,vec2 p,float d){
 float join=span8(78.,91.,129.,136.);
 if(join<.001)return c;
 vec2 start=girl8.xy+rot(vec2(.0,.154*girl8.z),sizes.z-girl8.w);
 vec2 q=p-start;
 float r=length(q);
 float a=atan(q.x,q.y);
 float axis=a+.36*pow(r,1.13)*sin(.162*b8)+.153*r*sin(3.*a+.24*b8);
 float crease=sin(5.*axis-.166*b8)+.38*cos(11.*axis-.19*b8);
 float width=sm(.01,.239,q.y);
 float cloth=sm(.016,-.069,d)*sm(.0,.101,r)*join;
 float lyric=span8(92.,96.,102.,108.);
 float last=span8(109.,121.,127.91,129.);
 float amp=.338+.58*lyric+.63*last;
 float u=axis+.213*r*sin(.227*b8)+.004*cut;
 float n=max(r,.10);
 float ripple=relief(u,59.,.114,1./n);
 float panel=hatch(u,11.,.134,1./n);
 float drape=sm(-.283,.806,crease+.33*cut);
 float dark=sm(.019,.442,abs(a))*.49;
 float rays=sm(.22,.84,h(vec2(floor(u*68.),4.706)));
 vec3 g0=mix(au8(p),sunlight8,.24*panel);
 vec3 veil=mix(cobalt,indigo8,drape);
 float film=sm(.13,.88,width+.33*abs(a));
 c=mix(c,deep8,(1.-drape)*cloth*.45);
 c=mix(c,veil,cloth*drape*film*(.226+.36*ripple));
 c=mix(c,g0,sat(amp*cloth*drape*(.22+.26*panel+.47*ripple)*film));
 c=mix(c,linen,cloth*rays*film*ripple*amp*.68);
 c=mix(c,g0,cloth*sm(.107,.002,cell(4.2*u))*film*(.19+.42*drape));
 return c;
}
vec3 resolve8(vec3 c,vec2 p,float d,float ang){
 float end=from8(174.,190.86);
 if(end<.001)return c;
 float dust=pulp8();
 float g=sm(-.17,.577,.36*sin(7.*ang-.14*b8)+.34*cos(4.*ang+.133*b8)+.42*cut+.29);
 float sweep=from8(181.4,192.);
 float u=d+.057*sin(4.*ang+.19*b8);
 float curl=sm(.461,.014,abs(u-.075));
 float fan=hatch(ang+.0023*b8,101.,.112,1./max(.16,length(p-pole8)));
 float fire=sm(.25,.0,abs(u+.02))*(.34+.66*dust);
 float outward=sm(-.019,.072,d);
 float halo=sm(.54,.006,abs(d));
 float hot=sm(-.026,.153,d)*sm(.89,.083,d);
 vec3 flame=mix(leaf,sunlight8,.231+.47*dust);
 float emission=sat(end*(.34+.61*g)*(.35+.59*fan)*curl);
 c=mix(c,flame,emission);
 c=mix(c,linen,hot*end*(.159+.61*g));
 c=mix(c,flame,fire*end*relief(u-.021*b8,87.,.183,1.)*.74);
 float burst=sweep*(.35+.617*dust+.26*g);
 c=mix(c,snow(p),outward*sat(burst)*.864);
 float surge=d+.076*sweep+.01*cut;
 c=mix(c,leaf,line(surge,.00127)*sweep);
 c+=sunlight8*ga(14.*surge)*sweep*.126;
 return c;
}
