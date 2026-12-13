// III. Two statements and their variations. The rise / fall of the five or
// six individual marks follows the measured leading partial in each attack.
float noteOn(int i,float cellNo){
 bool ask=mod(cellNo,2.)<.5;
 if(i==0)return 0.;
 if(i==1)return 1.;
 if(i==2)return 2.;
 if(i==3)return 2.5;
 if(i==4)return ask?3.5:3.;
 return 4.;
}
float tuning(int i,float cellNo){
 float n=mod(cellNo,4.);
 if(i==0)return 470.;
 if(i==1)return 701.;
 if(i==2)return mod(n,2.)<.5?528.:834.;
 if(i==3)return mod(n,2.)<.5?560.:(n<2.?787.:934.);
 if(i==4)return n==1.?701.:834.;
 return 624.;
}
float pitch(int i,float g){return log2(tuning(i,g)/631.);}
vec2 register0(int i,float g){
 float id=float(i);
 float num=mod(g,2.)<.5?5.:6.;
 float dx=(id-.5*(num-1.))/(num-1.);
 float x=1.29*dx+.134*sin(2.81*g+.23);
 float y=-.493*pitch(i,g)+.045*cos(id*1.6+.022+g*.65);
 return vec2(x,y);
}
float deck(vec2 p,float b){
 float axis=.25*sin(.323*b+.46)-.25*sin(.142*b+.64);
 float slope=.47*sin(.17*b-1.02);
 float f=p.x-axis+.12*cos(5.*p.y+.187*b)+p.y*slope;
 return f+.023*cut;
}
vec3 ground(vec2 p,float b){
 float d=deck(p,b);
 float cover=sm(.25,.92,abs(p.x+.266*sin(.227*b)));
 float offset=.21+.111*sin(.34*b);
 float lr=d-offset+.18*cut+.043*sin(5.*p.y+.11*b);
 vec3 c=mix(K,paper,sm(-.002,.002,lr));
 // registration of a soft, dry-painted wing under the moving cut
 c=mix(c,ind,inky(-d)*inky(lr+.04*cut));
 c=mix(c,ice,ga(lr*19.)*sm(.16,.42,grain.x+bleed.y*.45));
 float rib=rul((d+.016*sin(p.y*11.+b*.3)+.009*cut)*83.+t*.21,.183+.085*grain.y,pix*94.);
 c=mix(c,ice,rib*sm(.14,.0,abs(d-.026))*.65);
 vec2 q=p-vec2(-.882+.26*sin(.24*b),.61*cos(.13*b));
 float r=length(q);
 float edge=r-(.48+.152*cos(.19*b))+.0014*grain.x;
 c=mix(c,mix(soot,Pr,.24*haze(p)),inky(edge)*.97);
 c=mix(c,ice,line(edge,.00078)*.88);
 float etched=rul((r+.025*sin(5.*q.y+.3*b)+.009*cut)*95.,.138+.073*grain.z,pix*102.);
 c=mix(c,ice,etched*ga(7.*(edge+.114))*sm(.07,.36,cut+.6*grain.z+.11)*.79);
 float tint=sm(.24,.49,grain.y+.51*bleed.y+cut*.43);
 c=mix(c,ice,tint*ga(10.*(edge+.034))*.74);
 float arc=length(p-vec2(1.09+.136*cos(.37*b),.49*sin(.19*b)))-.57;
 c=mix(c,Pr,line(arc,.00085)*.85);
 c=mix(c,fog,rul(arc*76.+.21*b,.13,pix*82.)*sm(.32,.0,abs(arc+.077))*.35);
 return c;
}
vec3 die(vec2 p,vec3 c,vec2 loc,float stamp,float note,float age,float g,float opacity){
 if(age<-.042)return c;
 vec2 q=p-loc;
 if(dot(q,q)>.222)return c;
 float rise=sm(-.042,.091,age);
 float pop=mark(age+.036,.08,2.48);
 float r=.061+.021*(.42+note)+.016*cos(1.76*stamp+g*.67)+.057*pop;
 float last=sm(3.3,4.,stamp)*sm(.002,1.6,age);
 float blade=.54+.46*sm(.0,3.,age);
 float ang=.27+.21*g-.19*stamp+.15*sin(.36*age+stamp);
 vec2 v=rot(q,ang);
 float twist=sm(1.26,5.,age);
 float drop=.035*twist*sin(.87*age+stamp);
 v.x+=drop*ga(v.y*3.);
 float aspect=1.-.56*twist;
 vec2 a=vec2(v.x/aspect,v.y*aspect);
 float rho=length(a);
 float theta=atan(a.y,a.x);
 float live=age*.44+stamp*1.1;
 float torn=.012*cut+.0024*grain.y+.005*sin(theta*3.+age)*twist;
 float dist=rho-r+torn;
 float echo0=r+.23*(1.-exp(-1.24*max(age,0.)));
 float ttl=opacity*rise;
 float bloom=sm(1.2,.03,age);
 float hole=inky(dist);
 float wet=sm(.22,.52,grain.y+.32*bleed.z+cut*.32);
 float notch=sm(-.21,.43,sin(theta-live)*.47+cut);
 vec3 ink=mix(linen,K,sm(.1,.4,c.r));
 c=mix(c,ink,wet*ga(dist*26.)*.87*ttl);
 float d0=abs(length(q)-echo0);
 c=mix(c,foil(p),line(d0,.00141)*bloom*ttl);
 c=mix(c,ink,line(d0-.014,.00084)*notch*ttl*bloom);
 float striae=rul((dist+.005*sin(theta*4.+live))*99.,.168+.05*grain.z,pix*128.);
 c=mix(c,ink,striae*ga((dist-.034)*31.)*ttl*.52*notch);
 // A cut through two plates reveals paper where there was ink, and conversely.
 vec3 printCol=mix(linen,K,sm(.25,.39,c.r));
 vec3 counter=mix(K,paper,sm(.23,.48,c.r));
 c=mix(c,printCol,hole*ttl);
 vec2 inner=a-vec2(.016*cos(live),.019*sin(live));
 float od=length(inner)-r*.67;
 float flute=sm(-.02,.02,sin(theta+live+.71));
 c=mix(c,counter,inky(od)*ttl*(.91-.29*twist));
 c=mix(c,foil(p),line(od,.00133)*ttl);
 c=mix(c,foil(p),ember(q,.0056+.01*pop)*ttl);
 return c;
}
vec3 phrase(vec2 p,vec3 c,float b,float g,float power){
 float ask=mod(g,2.);
 float pass=sm(.12,4.87,b);
 float lift=sm(3.82,7.94,b);
 vec2 a=rot(p,.064*cos(g*2.21)+.13*lift*(ask*2.-1.));
 a.x+=.087*lift;
 float total=5.+ask;
 for(int j=0;j<6;j++){
  if(float(j)>=total)break;
  vec2 q=register0(j,g);
  float age=b-noteOn(j,g);
  if(j>0 && age>-.04){
   vec2 pre0=register0(j-1,g);
   vec2 d=q-pre0;
   float draw=sat((age+.057)*4.);
   float seg=sat(dot(a-pre0,d)/dot(d,d));
   vec2 nrm=normalize(vec2(-d.y,d.x));
   float distance0=dot(a-pre0,nrm)-.029*sin(PI*seg)*cos(.41*b+float(j));
   c=mix(c,foil(p),line(distance0,.00138)*sm(draw+.011,draw,seg)*power*sm(.06,.11,length(a-pre0))*sm(.028,.049,length(a-q))*step(.001,seg)*step(seg,.999));
  }
  c=die(a,c,q,float(j),pitch(j,g),age,g,power);
 }
 return c;
}
vec3 perforation(vec2 p){
 float b=B-64.;
 float g=floor(max(0.,b)/8.);
 float pos=max(0.,b)-g*8.;
 float shear=.024*sin(.19*b);
 vec2 q=rot(p,shear);
 vec3 c=ground(q,b);
 // The ink remaining from each permutation is visible before the next is printed.
 if(g>.5&&pos<2.1)c=phrase(q,c,pos+8.,g-1.,sm(2.1,0.,pos)*.49);
 if(b>=0.)c=phrase(q,c,pos,g,1.-.50*sm(5.,8.,pos));
 float tagY=.081*sin(.136*b)+.043*sin(3.52*p.x+.31*b);
 float tension=sm(0.,2.,b)*sm(5.1,7.62,pos);
 float tracer=p.y-tagY-.1*p.x;
 c=mix(c,foil(p),line(tracer,.00079)*tension);
 return c;
}
// IV. The same note holes are carried on great folded louvres. Score and paper
// move together. Each louvre has a flexible root and a free tip.
vec3 feather(vec2 p,vec3 c,float j,float g,float pos,float note,float age,float amp,float rev,float weight){
 float count=mod(g,2.)<.5?5.:6.;
 float x=(j/(count-1.)-.5);
 float local=.07*sin(.32*B+j)+.16*note;
 float theta=x*1.85+local+.31*rev+.12*sin(.45*pos+.41*j)-.77+.16*sin(.43*g);
 vec2 origin=vec2(-.48+.31*sin(.11*B),.32-.26*rev);
 vec2 q=rot(p-origin,-theta);
 float grow=sm(-.02,.44,age);
 float flick=mark(age+.025,.07,2.);
 float len=(.76+.60*(.42+note)+.16*rev+.094*flick+.16*amp)*grow;
 if(len<.002||weight<.002)return c;
 float along=q.x/len;
 float s=sat(along);
 float bend=.103*sin(s*PI)*(.77+.48*rev)+.19*sin(2.63*s)*cos(g+j*1.31+pos*.51)*s;
 float cross0=q.y-bend;
 float w=(.102+.031*amp+.024*flick+.055*rev)*sin(PI*pow(s,1.34))*(.7+.5*s);
 float edge=abs(cross0)-w+.013*cut*s+.0011*grain.z;
 float end0=max(-q.x,q.x-len);
 float layer=inky(max(edge,end0));
 float seam=cross0+.34*w*sin(s*3.44+g*.22);
 vec3 base=mix(Pr,K,s);
 vec3 paper0=mix(linen,ice,s*.62);
 vec3 colors=mix(base,paper0,inky(seam+.0011*grain.y));
 float fine=seam+.014*sin(q.x*7.+.74*j+.44*t);
 float brush=sm(-.13,.21,grain.y*.53+.088+cut);
 float grid=rul(117.*(fine+.006*cut+.07*w*sin(q.x*4.6+.12*t))-.12*B,.153+.088*grain.z,.0001+pix*131.);
 colors=mix(colors,mix(ice,Pr,inky(seam)),grid*brush*sm(.02,.05,abs(cross0))*.83);
 c=mix(c,colors,layer*weight);
 c=mix(c,foil(q),line(seam,.00127)*layer*weight);
 c=mix(c,fog,line(max(edge,end0),.00094)*weight);
 float loc=.781;
 float r=length(vec2(q.x-loc*len,cross0));
 float rr=(.026+.039*flick+.011*Chop)*sm(0.,.19,age);
 float eyelet=inky(r-rr+.0022*cut);
 c=mix(c,K,eyelet*weight);
 c=mix(c,foil(p),line(r-rr,.002)*grow*weight);
 c=mix(c,linen,inky(r-.0046-.012*flick)*grow*weight);
 c=mix(c,foil(p),line(r-.14+.11*exp(-2.*max(0.,age)),.0012)*weight*ev(age,1.8));
 return c;
}
vec3 wings(vec2 p){
 float b=B-96.;
 float g=floor(max(0.,b)/8.);
 float pos=max(b,0.)-8.*g;
 float big=sm(15.5,31.6,b);
 float flip=sin(.27*b);
 float high=sm(24.,32.,b);
 float side=sm(29.,32.,b);
 float boom=Pressure*sm(15.94,16.21,b);
 vec2 q=rot(p,.075*sin(.28*b)+.073*big);
 float bend=.14*sin(2.98*q.x+t*.45)+.061*sin(q.x*5.64+.17*B);
 float lip=q.y+.22*flip+.19*q.x+bend;
 float D=lip+cut*.163;
 vec3 c=mix(paper,soot,sm(-.01,.011,D));
 c=mix(c,Pr,sm(-.16,-.018,D)*sm(.26,.02,D)*.78);
 float incise=rul((lip+.044*sin(3.1*lip+6.1*q.x+.29*B)+.024*cut)*83.,.21,pix*96.);
 c=mix(c,ice,incise*ga(8.*lip)*.72);
 c=mix(c,linen,fleck(q,.19)*ga(14.*D));
 float orbit=length(q-vec2(-.48+.31*sin(.11*B),.32-.26*flip));
 float r0=.67+.21*cos(.4*b)+.061*boom;
 c=mix(c,K,sm(.8,.19,orbit)*.97);
 c=mix(c,foil(q),line(orbit-r0,.0011)*.96);
 c=mix(c,ice,line(orbit-r0-.009,.00089)*.73);
 float spread=sm(.42,1.1,orbit);
 vec2 cutq=q+vec2(fold(q,high*(.094*sw+.013*boom)),0.);
 // The last phrase remains a blind impression until the next is laid over it.
 for(int k=0;k<2;k++){
  float groupNo=g-1.+float(k);
  if(groupNo<0.)continue;
  float elapsed=pos+8.*(g-groupNo);
  float alpha=sm(12.8,7.03,elapsed)*(.98+.02*Chop);
  if(alpha<=.002)continue;
  for(int j=0;j<6;j++){
   if(j==5&&mod(groupNo,2.)<.5)break;
   float age=elapsed-noteOn(j,groupNo);
   c=feather(cutq,c,float(j),groupNo,elapsed,pitch(j,groupNo),age,boom+big*.66,flip,alpha);
  }
 }
 // Faint premonition of a response from the other side of the page.
 vec2 pivot=q-vec2(-.48+.31*sin(.11*B),.32-.26*flip);
 float rad=length(pivot);
 float a=atan(pivot.y,pivot.x);
 float tail=rad-.123-.022*boom;
 float pen=rul(78.*(tail+.022*sin(3.*a+.13*B+6.*rad)+.013*cut),.135+.07*grain.z,pix*85.);
 c=mix(c,ice,pen*ga(tail*7.)*.83);
 c=mix(c,K,inky(tail+.008*cut));
 c=mix(c,foil(p),line(tail,.00182));
 c=mix(c,leaf,ember(pivot,.008+.008*boom));
 float cutin=sm(.13,.7,big);
 float stripe=cos(.03*B)*q.x+.034*sin(6.*q.y+t*.62);
 float ro=length(q-vec2(1.39-.44*high,.39))-.71-.08*boom;
 c=mix(c,K,inky(ro+.019*cut)*cutin);
 c=mix(c,foil(p),line(ro,.00108)*cutin);
 float s=rul(98.*(ro+.012*cut+.013*sin(7.*q.y+.12*B)),.167+.08*grain.y,pix*115.);
 c=mix(c,paper,s*ga(7.*(ro+.09))*cutin*.69);
 c=mix(c,mix(K,paper,inky(ro)),shoal(p,16.,.12,.72)*ga(4.6*ro)*high);
 return c;
}
