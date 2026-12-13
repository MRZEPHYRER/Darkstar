// Theophany. Paper-space cuts are independent from the moving relief.
float v7,slot,part,age7,base7,hit7,tick,la7,drive,fracture,burn,reed,bleach,chant,stutter;
vec4 disc,body7,mask7;
vec2 ctr;
float rad;
vec3 shade7=vec3(.029,.036,.059),night7=vec3(.031,.063,.25);
float rise7(float a,float b){return sm(a,b,v7);}
float show7(float a,float b,float d,float e){return rise7(a,b)*rise7(e,d);}
vec2 ray7(float a){return vec2(cos(a),sin(a));}
float talc(){return sm(.187,.49,.93*grain.y+.69*bleed.y+.27*grain.x+.31*cut);}
float chalk(){return sm(-.238,.292,cut+.24*bleed.x+.18*grain.y);}
void conduct7(){
 v7=max(0.,beat-1088.);
 float dt=beat-info.w;
 disc=tones[0]+tones[1]*dt;
 body7=tones[2]+tones[3]*dt;
 mask7=tones[4]+tones[5]*dt;
 ctr=disc.xy;rad=disc.z;
 base7=tones[6].x;hit7=tones[6].y;la7=tones[6].z;tick=tones[6].w;
 slot=tones[8].x;drive=tones[8].y;age7=tones[8].z;part=tones[8].w;
 float high0=tones[9].z;
 // The attack passes through the fields in stages. No displacement of the camera.
 float wake=.74*ga((v7-1.08)*3.3)+.55*ga((v7-3.37)*2.8)+.65*ga((v7-14.87)*2.61);
 wake+=.48*ga((v7-25.67)*2.2)+.81*ga((v7-30.36)*4.2)+.51*ga((v7-53.75)*3.2);
 stutter=sat(.89*base7+wake+.25*volume.x);
 fracture=.023+.079*high0+.038*tones[9].w+.895*stutter;
 fracture*=.81+.19*sin(.423*v7);
 fracture*=1.-.88*show7(59.7,67.,109.,125.6);
 fracture+=rise7(107.,128.)*(.08+.56*rise7(115.,128.));
 burn=show7(18.,30.,35.,46.)*.815+show7(51.,61.7,64.,74.)*.79+.728*show7(82.,94.2,101.,112.);
 chant=show7(57.6,66.,130.,138.);
 reed=1.-rise7(58.4,64.7);
 bleach=0.;
 if(slot>0.){
  burn=0.;chant=0.;reed=1.;
  if(slot==3.||slot==4.||slot==11.||slot==12.){chant=1.;reed=0.;}
  float wall=exp(-3.5*age7);
  fracture=.071+.083*high0+.623*hit7+.65*tick+.247*wall;
  fracture+=drive*(.656+.13*sin(9.03*age7+part)+.16*volume.x);
  if(slot>16.5&&drive<.5)fracture=.029+.177*la7;
  if(slot>28.5)fracture=.019*la7;
  if(slot==7.||slot==3.||slot==9.||slot==14.)burn=.92;
  if(slot==12.||slot==4.)burn=.25;
  bleach=drive*sm(15.1,20.,slot);
  if(slot==27.){bleach=0.;fracture=0.;}
 }
 fracture=clamp(fracture,0.,1.48);
}
float strip7(float u,float density,float seed){
 float lane=floor(u*density);
 float ink=h(vec2(lane,seed));
 return (ink-.5)*sm(.51,.82,h(vec2(lane,seed+.297)));
}
vec2 slips7(vec2 p){
 float k=fracture*sm(.016,.37,fracture);
 float broken=drive;
 float m=slot>0.?slot:floor(v7*.25);
 float turn0=.062*sin(m*4.3)+.294*sm(.16,.73,broken)*sin(2.77*m);
 vec2 q=rot(p,turn0);
 float span=22.+9.*cos(m);
 float id=floor(q.y*span+.51);
 float latch=h(vec2(id,m+34.77));
 float tick0=floor(v7*(1.78+drive*1.65));
 float sep=sm(.147,.817,k)*sm(.26,.69,latch);
 float sign0=sign(latch-.61);
 float offset=sign0*.111*(latch+.35)*sep;
 float u=q.y+.03*(id+1.)+.018*sin(.67*v7+id);
 float smear=strip7(u,116.,m+.207)+.63*strip7(q.y,307.,tick0*.13)+.18*strip7(q.y,611.,m);
 float coarse=strip7(q.y,42.,m+.03);
 float drag=strip7(q.y,11.,m+.613);
 float slice7=.087*coarse+.196*drag+.074*smear;
 // Etching stays readable between faults. Leave part of the register untouched.
 float area=sm(.03,.28,abs(p.y+.194*sin(.61*v7+.98*p.x+.2*part)));
 float horizontal=(slice7*k+offset)*mix(.21,.86,area);
 if(slot<=.5)horizontal*=.65*sm(.0,.41,abs(length(p-ctr)));
 else if(drive>.5)horizontal*=.28;
 else horizontal*=.61;
 float vertical=strip7(q.x,70.,2.618+m)*.076*k*sm(.74,1.42,k);
 float clump=sm(.08,.97,k)*h(vec2(floor(q.y*69.),m))*sm(.23,.62,latch);
 q+=vec2(horizontal,vertical);
 float tiles=sm(.38,1.3,k)*sm(.36,.80,clump+.17*abs(drag));
 vec2 cell7=vec2(59.,110.);
 q=mix(q,(floor(q*cell7)+.5)/cell7,tiles);
 vec2 shifted=rot(q,-turn0);
 return shifted;
}
vec3 shell7(vec3 c,vec2 q,float d,float alpha){
 vec4 w=textureLod(sampler2D(choir,smp),q*vec2(info.y/info.x,1.)+.5,0.);
 vec3 rgb=w.rgb/max(w.a,.005);
 float y=dot(c,vec3(.24,.67,.09));
 vec3 pat=mix(linen,K,sm(.31,.71,y));
 vec3 z=mix(pat,mix(ultra,night7,sm(.36,.79,y)),rgb.g);
 z=mix(z,foil(q),rgb.b);
 return mix(c,z,sat(w.a*alpha*(.84+.16*chalk())));
}
// Fractures in one colour separation expose a second, offset impression.
vec3 shear7(vec3 c,vec2 p,vec2 q,float d,float y0){
 float force=fracture;
 if(force<.06)return c;
 float time7=floor(v7*3.33);
 float v=h(vec2(floor(p.y*88.),time7+.731));
 float selected=sm(.63,.91,v);
 float drift=abs(q.x-p.x);
 float scar=sm(.016,.097,drift)*sm(.21,1.04,force);
 float w=.011+.054*h(vec2(floor(q.y*171.),1.));
 float islet=floor(q.x/w+v*2.13);
 float sample7=h(vec2(islet,floor(p.y*171.)+time7));
 float hole=sm(.881,.99,sample7)*sm(.36,1.04,force);
 float grey=dot(c,vec3(.25,.62,.13));
 float scan=hatch(q.y+.014*floor(q.x*7.),192.,.185,1.);
 vec3 foil7=mix(ultra,leaf,sm(.80,.94,v));
 float exposed=sat(.17+scan*.39+.43*grey);
 float stolen=sm(.39,.62,grey+.29*cut);
 float slit=sm(.219,.0,abs(d))*sm(.11,1.28,force)*selected*.67;
 c=mix(c,mix(foil7,ice,scan*.17),slit*.76);
 c=mix(c,foil7*exposed,scar*(.25+.246*scan));
 c=mix(c,mix(ice,night7,stolen),hole*sat(.29*scar+.89*selected+.28*drive));
 float speck=teeth(p.x-.67*p.y+.002*time7,p.y-.34*cos(v7*.74),109.,.234);
 c=mix(c,leaf,speck*scar*.77);
 float spread=sm(.22,.93,force)*sm(.027,.129,drift+.021*v);
 float lint=h(vec2(floor(p.y*240.),time7+.314));
 c=mix(c,mix(night7,linen,sm(.63,.95,lint)),spread*sm(.31,.94,lint)*.55);
 return c;
}
