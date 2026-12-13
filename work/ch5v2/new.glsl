// V / second print. On the first attack the page turns white.
// The pin stays exactly where IV left it. The note paths are drawn separately.
vec2 C5;
float theta5;
float gap5,body5,lean5;
void variables(){
 movement();
 vec4 orbit=tones[4]+(beat-info.w)*tones[5];
 vec3 body=tones[6].xyz+(beat-info.w)*tones[7].xyz;
 C5=orbit.xy;
 R=orbit.z;
 theta5=orbit.w;
 gap5=body.x; body5=body.y; lean5=body.z;
}
vec2 radial5(float a){return vec2(cos(a),sin(a));}
vec3 ink5(vec2 p,float d,float bearing){
 float wash=sm(-.22,.17,cut+.43*grain.y+.29*bleed.x);
 float mottled=grit(p);
 float signal=phase5(9.,24.,28.,39.);
 float chorus=phase5(27.,33.,56.,66.);
 float inversion=ramp(49.,65.);
 float cross5=phase5(56.,65.,74.,82.);
 float spin=.113*V+.019*script;
 float m=sin(bearing*2.-spin)+.35*cos(6.*bearing+spin*.84)+.27*cut;
 float roll=sm(-.21,.81,m);
 float r=length(p-C5);
 float metal=.15*ga((V-80.05)*.9)+.15*ga((V-88.05)*.85);
 // A pale sheet, with the dry side of the previous plate in the corners.
 vec3 sheet=snow(p);
 float swept=r-.47-.017*V+.204*sin(bearing*2.-V*.11)-.36*cut;
 float edge=sm(-.23,.19,swept+.94*inversion);
 float back=sm(-.12,.21,d-.23-.18*sin(3.*bearing+.083*V)-.14*cut+.04*bleed.x);
 vec3 blue=mix(midnight,ultra,.31+.46*wash+.14*sin(2.58*bearing-.163*V));
 blue=mix(blue,K,.57*sm(.42,.77,d+.21*cut));
 blue=mix(blue,ice,mottled*back*.38);
 blue=mix(blue,linen,relief(d+.041*sin(3.*bearing-.13*V),97.,.112,1.)*.21);
 sheet=mix(sheet,blue,back*min(1.,edge*signal+cross5*.87));
 // The outside of the star. The first strokes wrap into a ring of integer grooves.
 float live=sm(-.09,.72,(V-1.6)*.085-d*1.82);
 float orbit=.093+.118*roll+.10*chorus+.076*metal;
 float halo=sm(orbit+.072,.0,d+.023*cut);
 float cap=sm(.81,.0,d+.04*cut);
 float comb=relief(d-.0028*script,84.,.13+.081*halo,1.);
 float inlay=relief(d,51.,.083,1.);
 float fingers=teeth(bearing*R,d,108.,.099+.12*roll);
 float occlude=sm(.126,.004,d)*(.32+.63*roll);
 sheet=mix(sheet,mix(cobalt,midnight,.24+.56*wash),halo*live*(.16+.55*roll+.23*chorus));
 sheet=mix(sheet,K,comb*live*halo*(.4+.39*roll));
 sheet=mix(sheet,ind,inlay*live*cap*(.15+.35*roll));
 sheet=mix(sheet,linen,live*.87*occlude);
 sheet=mix(sheet,foil(p),fingers*live*.78);
 sheet=mix(sheet,linen,sm(.034,.0,d)*.72);
 // On the first vocal the black disc occludes the strokes passing behind it.
 float wear=sm(-.185,.075,d+.048*cut);
 vec3 star=darkstock(p)*.86;
 star=mix(star,midnight,.62*wear+.25*roll*wear);
 star=mix(star,ultra,wear*roll*wash*.31);
 star=mix(star,ice,mottled*(.08+.36*wear));
 float within=sm(.074,.33,R);
 float ridge=sm(-.162,.0,d)*within;
 float amp=.04+.21*roll+.23*cross5;
 star=mix(star,ice,relief(d+.005*cos(2.*bearing-.071*V),89.,.101,1.)*ridge*amp);
 star=mix(star,mix(leaf,ice,roll),line(d+.015,.00073)*within*(.41+.5*wash));
 // A travelling strand of reflected light makes the growth of the rim visible.
 float path=(bearing+.7-.158*V);
 float seam0=sm(-.24,.79,cos(path)+.17*cut);
 float etched=sm(.17,.81,sin(path*3.+.10*V));
 float trace=sm(.02,.83,1.-abs(d+.104+.069*roll)*6.)*sm(.043,.163,r);
 star=mix(star,cobalt,trace*within*seam0*(.11+.19*wash));
 star=mix(star,ice,relief(d+.018*sin(path),68.,.11,1.)*seam0*trace*within*.36);
 vec3 col5=mix(sheet,star,torn(d,.0036));
 col5=mix(col5,foil(p),line(d-.022-.031*seam0,.00118)*live*(.2+.8*etched));
 col5=mix(col5,ice,line(d-.029-.03*seam0,.00079)*live*(.57+.35*wash));
 col5=mix(col5,ice,line(d-.061-.036*seam0,.00078)*live*roll*.75);
 col5=mix(col5,linen,line(d,.00265));
 col5=mix(col5,foil(p),line(d,.00154));
 col5=mix(col5,leaf,ember(p-C5,.0097)*(1.-ramp(1.3,9.)));
 return col5;
}
vec3 written5(vec3 c,vec2 p,float sd,vec2 hand){
 vec2 uv=vec2(p.x*info.y/info.x,p.y)+.5;
 vec4 color=textureLod(sampler2D(strokes,smp),uv,0.);
 if(color.a<.0002)return c;
 vec3 channel0=color.rgb/max(.003,color.a);
 float young=channel0.r;
 float inner=sm(-.003,.003,-sd);
 float contrast=sm(.36,.59,dot(c,vec3(.24,.66,.10)));
 float wash=sm(-.17,.23,cut+.44*bleed.y+.31*grain.y);
 vec3 outside=mix(linen,K,contrast);
 vec3 normal=mix(outside,linen,inner);
 vec3 blue=mix(mix(ultra,ice,.26),cobalt,contrast);
 vec3 ink=mix(normal,blue,channel0.g*.94);
 ink=mix(ink,foil(p),channel0.b);
 float flow=phase5(63.6,65.,86.,101.);
 float visible=1.-(1.-flow)*inner*(1.-ramp(85.,99.))*.96;
 float shield=sm(.07,.5,abs(sd));
 float face=ramp(92.,107.);
 float distance0=length(p-hand);
 float border=(1.-ramp(93.,102.))*ramp(20.,27.);
 float clean=mix(1.,sm(body5*.73,body5*1.62,distance0),border);
 float opacity=color.a*(.93+.051*wash+.035*grain.x)*visible*clean;
 opacity*=1.-face*(.24+.73*(1.-shield));
 opacity*=1.-.81*ramp(122.,128.);
 opacity*=1.-.39*flow*inner*(1.-young);
 return mix(c,ink,opacity);
}
vec3 ceremony(vec3 c,vec2 p,float sd,vec2 hand){
 float arrive=ramp(19.28,21.43);
 float into=ramp(94.,102.4);
 float gone=ramp(100.7,103.45);
 if(V<19.28||V>103.45)return c;
 vec2 ray=radial5(theta5);
 vec2 lock=C5+R*ray;
 float side=1.-ramp(76.,82.);
 vec2 line5=rot(p-lock,-theta5);
 float ratio=line5.x/(gap5<0.?min(-.0001,gap5):max(.0001,gap5));
 float bend=.53*sin(.29*V)+.28*sin(.49*V);
 float wave=line5.y-gap5*bend*sin(PI*sat(ratio))*.5;
 float gate=sm(0.,.033,ratio)*sm(1.,.954,ratio)*sm(.001,.023,abs(gap5));
 float opacity=arrive*(1.-into);
 c=twine(c,p,wave,.00143,gate*opacity);
 c=mix(c,K,line(wave+.003,.00067)*gate*opacity*side*.74);
 float radius=.0077+.0062*side;
 c=mix(c,K,inky(length(p-lock)-radius)*opacity);
 c=mix(c,leaf,line(length(p-lock)-radius,.00142)*opacity);
 c=mix(c,leaf,ember(p-lock,.00374)*opacity);
 vec2 local=rot(p-hand,-lean5)*vec2(-1.,1.)+tips.xy*body5/sizes.x;
 // A solitary gesture in counterprint. Change the colour only where she crosses the limb.
 float inv=sm(-.002,.002,-sd);
 vec3 ink=mix(K,linen,inv);
 vec3 blue=mix(ice,midnight,inv);
 float reveal=sm(-.07,.061,(V-19.8)*.093-length(hand-p)+.074*cut);
 float cradle=phase5(61.,66.,78.,80.);
 float clear=sm(.127,.017,length(hand+vec2(.04,0.)-p));
 c=mix(c,linen,cradle*clear*.77);
 c=impression(c,local,0.,body5,ink,blue,reveal*(1.-gone));
 return c;
}
vec3 picture(vec2 p){
 variables();
 vec2 r=p-C5;
 vec2 q=rot(p-P,-turn5);
 float d=length(r)-R;
 float angle0=atan(q.x,R-q.y);
 float sd=d-awaken*scale5*paperCut(q.x/scale5);
 vec3 c=K;
 if(V<94.)c=ink5(p,d,atan(r.y,r.x));
 if(V>82.){
  vec3 old=engraving(p,q,d,sd,angle0);
  c=mix(c,old,ramp(82.,94.));
 }
 vec2 eye=P+rot(scale5*vec2(-.01132,.06295),turn5);
 vec2 hand=C5+radial5(theta5)*(R+gap5);
 hand=mix(hand,eye,ramp(96.,103.));
 c=consonants(c,p,hand,sd,atan(r.y,r.x));
 c=written5(c,p,sd,hand);
 c=ceremony(c,p,sd,hand);
 if(V>94.)c=visage(c,p,q,d,sd);
 if(V>111.8)c=endpaper(c,p,sd);
 return c;
}
