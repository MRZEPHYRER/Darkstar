// VIII. Coordinates in the moving tangent plane. The first frame picks up
// the exact centre, radius, shoulder and direction from the end of Theophany.
float b8,clock8,bodyStar,honey,wind8,push8,chord8,voice8,cut8,strobe8;
float waltz8,day8,pale8,air8,lace8,sea8,storm8,flutter8;
vec4 limb8,girl8;
vec2 pole8,right8,left8;
float from8(float x,float y){return sm(x,y,b8);}
float span8(float x,float y,float z,float u){return from8(x,y)*from8(u,z);}
vec2 dir8(float a){return vec2(cos(a),sin(a));}
float soft8(float d,float v){return ga(d/max(abs(v),.0001));}
float dust8(){return sm(.19,.47,.68*grain.y+.56*bleed.y+.33*grain.z+.23*cut);}
float pulp8(){return sm(-.247,.27,cut+.23*grain.y+.22*bleed.x);}
float edge8(vec2 p){return length(p-pole8)-limb8.z;}
vec3 indigo8=vec3(.034,.066,.228), deep8=vec3(.017,.019,.032);
vec3 sunlight8=vec3(1.0,.915,.713),bronze8=vec3(.582,.351,.108);
vec3 au8(vec2 p){
 return mix(bronze8,mix(leaf,sunlight8,.41),sm(-.29,.38,.14+cut+.463*grain.y+.343*bleed.x+.123*sin(13.*p.x+6.*p.y-b8*.67)));
}
void measure8(){
 b8=beat-1280.;
 float dt=beat-info.w;
 limb8=tones[0]+tones[1]*dt;
 girl8=tones[2]+tones[3]*dt;
 clock8=tones[4].x+dt;
 pole8=limb8.xy+rot(vec2(0.,limb8.z),limb8.w);
 right8=girl8.xy+rot(tips.xy*girl8.z,-girl8.w);
 left8=girl8.xy+rot(tips.zw*girl8.z,-girl8.w);
 bodyStar=tones[4].y;
 honey=sat(tones[4].z);
 wind8=tones[4].w;
 voice8=tones[7].y;
 air8=tones[8].w;
 chord8=sat(.66*tones[5].w+.48*exp(-1.83*tones[5].x));
 float attack0=tones[6].x+dt;
 push8=tones[6].y*sm(-.015,.12,attack0);
 waltz8=tones[6].w;
 // The short gated sample before the drop is the only time the entire page tears.
 cut8=span8(29.86,30.28,31.965,32.015);
 strobe8=span8(30.87,31.06,31.948,32.009);
 float st=mod(tones[9].y,4.);
 flutter8=.794+.192*cos(3.74*st);
 day8=span8(3.,11.,16.,26.)*.63+span8(30.,32.15,37.,43.87)*.87+span8(58.,66.,69.,79.)*.84;
 day8+=span8(82.,94.,97.,109.)*.58+span8(109.,120.,128.,142.)*.81+span8(158.,172.,179.,189.)*.83;
 pale8=span8(126.,128.,137.,154.);
 sea8=span8(24.,32.,59.,67.);
 lace8=span8(126.,131.,143.,154.);
 storm8=span8(13.,26.,27.4,30.)*.31+span8(32.,36.,61.,65.)*.28+span8(84.,106.,127.8,128.2)*.52
       +span8(171.,183.,190.,192.)*.52;
}
float break8(float x,float n,float seed){
 float i=floor(x*n);
 return (h(vec2(i,seed))-.5)*sm(.37,.79,h(vec2(i,12.67+seed)));
}
vec2 channel8(vec2 p){
 float attack0=exp(-3.76*tones[5].x);
 float pulse=(1.-pale8)*attack0*(.21+.34*sea8+.16*storm8);
 float split=strobe8;
 float slice=mix(floor(b8*11.),tones[9].y+21.,strobe8);
 float drift=break8(p.y,28.,slice)+.43*break8(p.y,144.,17.)+.19*break8(p.y,286.,slice);
 vec2 shift=vec2(.249*drift,.109*break8(p.x,91.,slice));
 float gentle=sm(.059,.415,length(p-girl8.xy));
 return p+shift*(split*(.82+.59*tones[9].x)+pulse*.22*gentle)+pulse*.012*gentle*sin(22.*p.x+.4*b8)*normalize(p-pole8+vec2(.000001));
}
