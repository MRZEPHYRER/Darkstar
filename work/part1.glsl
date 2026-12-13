// I. Seed. A porous core prints itself through a tide of burin cuts.
vec3 seed(vec2 p){
 float u=br/32.;
 float ks=hit(0.,1.86)+hit(20.,1.65)+.9*hit(22.,2.22)+hit(28.,1.8);
 float wake=stepper(.12,12.);
 float lean=.135*sin(.203*t);
 vec2 q=rot(p-vec2(-.11*stepper(2.,18.)+.04*stepper(21.,6.),-.02*sin(t*.63)),lean);
 float burst=crack*.78+sw*.22;
 q.x+=fold(q,.054*burst);
 float r=length(q),a=atan(q.y,q.x);
 float amp=.016+.028*bow+.012*low;
 float r0=.018+.034*ks+.021*stepper(0.,4.)+.029*stepper(12.,12.)-.063*stepper(28.,4.);
 float field=r+cut*.008;
 vec3 c=K+Pr*.23*haze(p)*wake;
 float rad=.118+.285*sm(0.,29.,br)+.024*echo.x;
 float wave=sin(4.*a+1.14*t+8.*r)*.022+sin(2.*a-t*.42)*.031+sin(6.*a-.7*t)*.008;
 float dr=r-rad+(wave+cut*.082)*wake;
 float ink=sm(-.12,.03,dr)*sm(.29,.01,dr);
 float outburst=ks*ga((r-r0-.08)*6.);
 c+=vec3(.21,.171,.11)*outburst;
 float trail=ga((r-r0-.041-.115*(1.-burst))*31.)*sm(.19,.49,sin(a*3.-br*.61));
 c=mix(c,ice,trail*burst*sm(-.18,.33,grain.z+bleed.y));
 c=mix(c,Pr*1.12,(.48+.53*bow)*ink*wake);
 // Hand-etched currents approach the blank centre from opposed shoulders.
 float elbow=sin(a*2.+.41*t+3.*r);
 float bank=sm(-.15,.74,elbow+.34*cut);
 float comb=rul((dr+.128*r+wave*.54)*108.-t*.59,.171+.073*bleed.z,pix*117.);
 float dry=sm(-.14,.3,grain.z*.32+bleed.y+cut*.81+.11);
 c=mix(c,mix(fog,ice,dry),comb*bank*ink*dry*(.67+.23*hi)*wake);
 float face=rad*.84+wave*.52;
 float spray=sm(.07,.45,grain.y*.85+bleed.y*.35+.18*cut+.17*ink);
 c=mix(c,ice,(bank*.65+.12)*spray*ink*wake);
 // First pressure front: expanding broken rings, with successively shorter strokes.
 for(int i=0;i<4;i++){
  float j=float(i),sig=br-(i==0?0.:(i==1?12.:(i==2?20.:28.)));
  float rr=r0+.07+j*.007+.45*(1.-exp(-.33*max(0.,sig)));
  float d=field-rr;
  float appear=ev(sig,.21);
  float partial=sm(-.98,.48,sin(a*3.+j*6.1+t*.96)+.25*cut);
  c=mix(c,ice,line(d,.00066+.00055*ks)*appear*(.37+.63*partial));
  c=mix(c,leaf,line(d+.012,.00063)*appear*partial);
 }
 float opening=sm(23.,32.,br);
 float rip=sm(.06,-.014,abs(q.x+cut*.011)-(.004+.007*hi))*sm(.55,.05,abs(q.y));
 c+=vec3(.095,.083,.056)*rip*(.5+ks+sw);
 float pin=line(q.x+.0009*grain.x+sin(q.y*8.+t*2.)*.0015*(1.+sw*3.),.00067)*sm(.59,.33,abs(q.y));
 float len=.015+.39*stepper(1.8,19.)+.06*ks;
 c=mix(c,foil(p),pin*sm(len+.006,len,abs(q.y))*(.8+.2*crack));
 float vent=chisel(q+vec2(.0004*grain.z,.0),len*.68,.0012+.006*ks+.003*sw,.0);
 c=mix(c,linen,vent);
 c=mix(c,foil(p),line(field-r0*1.81,.00076)*(.75+.24*cos(a+br*.19)));
 c=mix(c,linen,ember(q,r0));
 float moon=r0*(.83-.59*ks+.22*opening);
 c=mix(c,K,ember(q+vec2(.34*r0*cos(t*.52),.12*r0),moon)*wake);
 c=mix(c,foil(p),ember(q,.0037+.005*ks));
 // Fleeting chisel impressions across the register.
 float row=floor((q.y+1.)*42.);
 float pick=h(vec2(row,floor(phase.w*34.)+44.));
 float nick=sm(.0009+pix,.0006-pix,abs(fract((q.y+1.)*42.)-.5)/42.);
 float k=sm(.13,.115,abs(q.x-(pick-.7)*1.61));
 c=mix(c,paper,nick*k*burst*sm(.72,.74,pick));
 c=mix(c,leaf,shoal(rot(q,-.36),16.,.048,.56)*wake*(.37+.6*hi)*ga(dr*3.3));
 float y=p.y+.013*sin(p.x*9.+t)*opening;
 c=mix(c,leaf,line(y,.00083)*sm(opening*1.26,opening*1.26-.22,abs(p.x))*opening);
 return c;
}
// II. Breath. A copper string makes a ribbon of engraved laminae visible.
vec3 currents(vec2 p){
 float u=br/32.;
 float impulse=.63*tr+.83*hit(12.,2.2)+.26*hit(16.,3.6)+.61*hit(1.96,2.2)+.45*ev(t-15.95,6.)+.33*ev(t-16.40,6.);
 float force=.063*impulse+.026*echo.w+.059*bow;
 float a= -.05+.18*sin(u*5.6);
 vec2 q=rot(p,a);
 q.x+=fold(q,.068*sw);
 float x=q.x,y=q.y;
 float reach=.16+.91*stepper(.25,8.)-.47*stepper(24.,7.);
 float throat=.029+.074*stepper(2.,6.)+.097*stepper(11.,11.);
 float po=(.54*sin(.39*t)+.27*cos(.67*t))*sm(0.,3.,br)-.067*sm(3.,0.,br);
 float ripple=sin(25.*x-4.2*t)*ga((x-po)*4.)*(.009+.011*crack);
 float base=sin(3.06*x-br*.176)*throat*.84+ripple;
 float s=y-base;
 vec3 c=mix(K,Pr,.34*haze(p));
 vec3 tint=mix(ice,paper,stepper(9.,20.));
 for(int j=0;j<3;j++){
  float k=float(j);
  float phi=t*.46+1.62*k;
  float wave=x*3.64+phi;
  float offset=(.47+.5*sin(x*4.1-phi*1.35+.5));
  float amp=(.012+.11*reach+force)*(.25+.94*offset);
  float belt=s+(.094*reach+.027*echo.x)*sin(wave)+.05*reach*sin(1.66*x+1.15*t+k*2.1);
  float d=belt/(amp+.002);
  float med=sm(1.14,.7,abs(d));
  float scribe=(d*.77+.072*sin(x*8.4-t+4.*d+k)+.05*sin(13.*x+phi))*15.+.25*t+k+cut*.28;
  float wt=sm(.44,.18,abs(d)*.25+.11*grain.z);
  float cutlines=rul(scribe,.178+grain.y*.108,pix*12./amp);
  float envv=sm(1.2,.49,abs(x+.2*cos(phi)))*med;
  c=mix(c,mix(Pr,ind,offset),med*.59);
  c=mix(c,tint,cutlines*envv*(.26+.51*wt)*(.68+.3*offset));
  c=mix(c,ice,line(abs(belt)-amp,.00075)*(.55+.28*echo.w));
  float ridge=belt-amp*.92+cut*.006;
  c=mix(c,linen,line(ridge,.001)*(.6+.28*sw));
  c=mix(c,leaf,sm(.19,.46,grain.z+bleed.y*.27)*ga(41.*ridge)*.95);
 }
 float cf=sm(.2,.9,reach);
 float prime=s+.06*reach*sin(x*5.+.32*t);
 c=mix(c,foil(q),line(prime,.0014+.001*impulse));
 c=mix(c,linen,line(prime-.003,.00061)*cf);
 float n=5.+floor(phase.z*15.);
 float rec=exp(-abs(x-po)*3.3);
 float vane=.22*ga((x-po)*5.);
 float site=floor((x+2.)*25.);
 float tick=h(vec2(site,n));
 float stab=cell((x+2.)*25.)*.04;
 float tall=.018+tick*.16+impulse*.083;
 float sharp=sm(.00097+pix,.00086-pix,stab)*sm(tall,tall-.002,abs(prime));
 c=mix(c,paper,sharp*sm(.73,.78,tick)*(.33*hi+.64*crack));
 vec2 pend=vec2(x-po,prime);
 c=mix(c,foil(q),chisel(pend,.09+.19*echo.x+.09*sw,.0038+.0022*low,.0));
 c=mix(c,mix(leaf,paper,grain.x+.4),ember(pend,.012+.009*impulse));
 c=mix(c,K,ember(pend,.006+.003*impulse));
 c=mix(c,linen,shoal(vec2(x,prime),24.,.052,.91)*ga(prime*4.)*(.35+.56*hi));
 // A diagonal hard edge prefigures the next sheet.
 float lip=q.y+.24*x+.45-.2*stepper(18.,14.)+cut*.097;
 c=mix(c,ind,(1.-sm(-.02,.02,lip))*.59*stepper(6.,22.));
 c=mix(c,paper,inky(lip+.027)*stepper(13.,16.)*.84);
 return c;
}
// III. Palisade. The instrument consists of the gaps between the sheets.
float blows(float s){
 return ev(s-31.29,6.)+ev(s-31.50,7.)+ev(s-31.91,6.)+ev(s-32.15,7.)+ev(s-32.45,9.)+ev(s-32.65,5.);
}
vec3 plates(vec2 p){
 float u=br/32., knock=blows(t);
 float lift=stepper(1.,12.)-stepper(18.,12.);
 float bend=sin(.16*br);
 vec2 q=rot(p,-.055-.20*sin(u*PI)+.048*tr);
 q.y+=fold(q.yx,.064*sw);
 float x=q.x+.52-.84*u+.067*sin(t*.92)+.15*stepper(8.,.85);
 float y=q.y;
 float edge=-.25+.21*lift+.108*cos(2.9*x+u*TAU)+cut*.090+.02*sin(4.*x+t);
 float d=y-edge;
 float v=sm(.01,.34,d)*(.39+.17*grain.z+.4*haze(p));
 vec3 c=mix(paper,ind,sm(-.03,.012,d));
 c=mix(c,K,sm(.04,.26,d)*.95);
 float oval=length(vec2((x-.15)*.76,y+.036))-.327-.043*tr-.061*knock+cut*.019;
 c=mix(c,Pr,inky(oval));
 c=mix(c,ice,line(oval,.0009));
 float score=sin(x*5.+.22*br)*.036;
 for(int j=0;j<2;j++){
  float k=float(j);
  float n=(j==0?14.:7.);
  float r=x*n+.5*k;
  float ix=floor(r),f=fract(r);
  float bl=h(vec2(ix,k+.94)),bl2=h(vec2(ix+.28,k+2.));
  float impulse=.0;
  float tempo=t-31.29;
  float index=ix+3.;
  impulse=ev(tempo-index*.213-.13*step(1.5,index),4.)*sm(6.,5.,index)*sm(-1.,0.,index);
  float rubber=sin(br*.37+ix*.53+k*1.34)+.55*cos(br*.7+6.2*bl);
  float amp=.115+.39*bl;
  float lim=.112+.15*k+.12*sin(3.3*x+.2*t);
  float bot=-.42+(.26+.27*lift)*(.54*bl+.54)+rubber*.108+.25*impulse+.092*knock*(bl*2.-1.)+.048*tap*bl+.02*grain.y;
  float side= j==0 ? y-bot : -y-bot+.095;
  side+=cut*.055+.05*(f-.5)*(bl2-.5);
  float slack=sm(0.,.8,bl2);
  float w=j==0?.32+slack*.173:.51;
  float s=(abs(f-.5)-w)/n+.002*grain.x;
  if(j==1){side=mix(side,-y+.29+.096*cos(x*4.75+t*.47)+cut*.098,.75);}
  float part=inky(max(side,s));
  vec3 ink=j==0?mix(fog,linen,bl2):mix(K,ind,bl);
  float sub=sm(.28,.44,f+.3*grain.z);
  float coarse=sm(.1,.39,noise(q*vec2(134.,7.))*.3+grain.z+cut);
  float scratch=rul((f+.042*cut)*12.+.26*sin(17.*y)+.08*grain.z,.17,pix*n*10.);
  ink=mix(ink,j==0?ind:ice,coarse*scratch*(.42+.4*bl));
  ink=mix(ink,Pr,.32*sm(.08,.55,-side)*sub);
  c=mix(c,ink,part*(j==0?.95:.91));
  float split=f-.13-.31*bl;
  c=mix(c,foil(p),line(split/n,.00067)*sm(.08,.078,side)*(.04+.88*sm(.55,.56,bl)));
  c=mix(c,linen,line(side,.0016*knock+.00075)*inky(s)*(.61+.3*crack));
  if(j==0)c=mix(c,linen,part*impulse);
 }
 // Cut away the struck-out impression of a moving ellipse.
 float ring=length(vec2(x-.082,.98*y));
 float pen=.135+.094*lift+.050*knock+.023*tr;
 float ed=ring-pen+.011*cut;
 float rv=atan(y,x-.082);
 vec3 inv=mix(Pr,K,sm(-.04,.0,ed));
 float ripple=sin(rv*5.+t)*.008+.005*cut;
 inv=mix(inv,fog,rul((ed+ripple)*98.-.38*br,.13,pix*90.)*sm(-.21,0.,ed)*sm(.27,.66,sin(rv+.78*t)));
 c=mix(c,inv,inky(ed));
 c=mix(c,foil(p),line(ed,.0014));
 float cleft=y-.042*cos(x*6.+t*.69)-.072*knock;
 c=mix(c,linen,line(cleft,.00112)*sm(.12,-.02,ed));
 c=mix(c,foil(p),ember(vec2(x-.082,cleft),.009+.024*knock+.008*tap));
 c=mix(c,paper,shoal(q,14.,.064,1.05)*sm(.17,.42,d)*(.35+hi*.58));
 return c;
}
// IV. Engraved membranes fold onto each other. The calm before the crack.
vec3 mouth(vec2 p){
 float u=br/32.;
 float twitch=ev(t-46.30,7.)+ev(t-46.54,7.)+ev(t-47.19,7.)+ev(t-47.37,7.);
 float pinch=stepper(21.,10.);
 float flow=sm(.0,13.,br);
 float bloom=1.-pinch;
 float spread=.42+.36*flow-.24*pinch;
 float qx=.25*cos(u*PI+.39)-.16*sin(u*TAU);
 vec2 q=rot(p-vec2(qx,.06*sin(u*TAU)),.47-.63*u+.019*tr);
 q.x+=fold(q,.025*crack);
 float x=q.x,y=q.y;
 float lens=sm(spread,.018,abs(x));
 float crackle=.021*sin(x*12.+t+.45*sin(t))+.011*sin(4.*x+t*.46);
 float axis=crackle*.79*bloom+.088*bloom*sin(2.1*x+.21*t);
 float dist=y-axis;
 float width=(.018+.24*flow+.049*tr+.065*twitch)*lens*bloom;
 float open=abs(dist)-width;
 vec3 c=mix(K,Pr,haze(p)*.28);
 vec2 a=vec2(x,dist);
 float z=sign(dist);
 float etch=(.012*cut+.003*grain.z);
 float sea=open+.11*sin(3.*x-.13*br+z*.7)+.035*sin(6.*x+z*2.3+.37*t)+cut*.095;
 float edge=open+.006*cut+.001*grain.x;
 float shell=ga((open-.075)*5.)*(.77+.19*z);
 c=mix(c,ind,shell*bloom);
 // sweeps of concentric cuts at the opposing lips
 float run=open+.043*sin(3.7*x-.45*t+7.*open)*sm(-.015,.18,open)+.037*sin(7.*open+z*.23*t+x*2.)+cut*.004;
 float fil=rul(run*87.+z*.2*br,.245+.099*grain.z,pix*94.);
 float matte=sm(.05,.21,sea+bleed.y*.075+.5*etch);
 float erode=sm(-.25,.16,grain.z+cut*.86+bleed.y*.51);
 vec3 ink=mix(ice,paper,.5+.5*x);
 c=mix(c,ink,fil*(.2+.8*erode)*(.91-.75*matte)*sm(.6,.12,open)*bloom);
 c=mix(c,mix(ind,paper,erode),sm(.29,.43,grain.y+.10*bleed.x)*sm(.32,.0,abs(sea))*bloom);
 c=mix(c,K,inky(edge));
 c=mix(c,foil(p),line(edge,.001)*bloom*sm(spread+.17,spread,abs(x)));
 float aside=1.-ga((br-11.66)*1.22);
 float tear=sm(0.,.49,x)*(.12+.094*sin(.81*t))*aside*bloom;
 float drift=.39*sin((br-11.6)*.228)*flow*bloom;
 float inner=length(vec2(x-drift,dist+.107*aside*bloom));
 float ring=inner-(.186+.051*aside)*flow*bloom-.029*tr;
 float cellu=atan(dist+.107*aside*bloom,x-drift);
 float sr=abs(dist)-width+.027+.014*cut-tear+aside*.021*sin(7.*x+.38*t);
 c=mix(c,mix(paper,ice,sat(2.*inner+.2*bleed.y)),inky(sr));
 c=mix(c,K,inky(max(ring+.008*cut,sr)));
 float incise=abs(sin(cellu*56.+t*.46));
 c=mix(c,ind,inky(sr)*sm(.4,.6,incise)*sm(.0,.022,ring)*sm(.2,.025,ring)*(.68-.64*aside));
 float focus=.29*t;
 float m=inner+.015*cut;
 c=mix(c,foil(p),line(sr,.00067)*bloom*aside*.82);
 c=mix(c,foil(p),line(m-.105*bloom-.025*tr,.001)*(.67+.29*sin(cellu*2.+focus))*bloom);
 c=mix(c,leaf,line(dist,.0008+.0006*low)*sm(.94,.055,abs(x))*sm(32.,28.,br));
 c=mix(c,linen,ember(a-vec2(.27*sin((br-11.6)*.228)*flow*bloom,.0),.008+.013*tr+.004*tap)*sm(32.,31.6,br));
 float glow=ga(dist*41.)*ga(x*2.);
 c+=vec3(.21,.154,.087)*glow*(.38+tap+.51*tr)*bloom;
 return c;
}
