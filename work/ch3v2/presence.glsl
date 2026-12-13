// 4. A counterform too large to take in at once.
// The little floating imprint is now also the die from which the dark field is cut.
float overprint;
vec3 presence(vec3 c,vec2 p,vec2 q,vec2 v){
 float age=B-80.;
 float take=sm(79.73,85.43,B);
 float another=sm(84.2,91.8,B);
 float bloom=sm(86.,94.,B);
 float exhale=sm(92.,96.2,B);
 float appear=sm(79.81,80.84,B);
 float n=sm(.18,.58,cut*.8+grain.y+bleed.y*.38);
 float chip=scurf(p);
 float press=.47+.44*volume.z;
 float weight=sm(79.88,82.9,B);
 float l=.11*weight+.176*another+.21*bloom+.13*exhale;
 float rad=.04*appear+.087*take+.085*another+.313*bloom+.369*exhale;
 vec2 pole=v+vec2(.011*weight+.09*another,rad+.034+.044*take-.07*another-.169*bloom-.038*exhale+.0108*ga((B-88.)*.886));
 float r=length(pole);
 float a=atan(pole.y,pole.x);
 float m=r-rad;
 // A flight of partial, blind embossed impressions reach the cut before the ink.
 float c0=sm(-.16,.21,cut+grain.z*.29);
 float belt=sm(-.014,.023,m)*sm(.27,.027,m);
 float spoon=.6+.4*sin(3.*a+.32*age+16.*r);
 float ink0=hatch(m+.006*cut+.007*age+.014*sin(3.*a+.17*age),82.,.123,1.26);
 float fine=hatch(m-.002*age+.0031*cut,132.,.093,1.18);
 float broken=sm(-.28,.13,sin(5.*a+1.51*m-.28*age)+cut);
 float peripheral=line(m-.023-.007*sin(.24*age),.00097)+line(m-.047-.022*bloom,.00076)*broken;
 c=mix(c,ind,weight*belt*(ink0*.57*spoon+fine*.3)*c0);
 c=mix(c,foil(p),min(1.,peripheral)*weight*(.3+.61*spoon));
 float f=sm(.12,.0,abs(m));
 c=mix(c,K,chip*f*weight*.45);
 // A long soft ink cut. At the neck the shape repeats the two smaller silhouettes.
 float drop=.18*(1.-weight)+.168-.028*another+.60*bloom;
 vec2 robe=rot(v-vec2(.055*another,drop),-.03-.28*take+.73*another);
 float y=robe.y;
 float root=sm(-.01,.245,y);
 float h0=(-.68+.26*sin(.31*age))*y*y+.175*y*sin(y*5.21-.18*age);
 float ll=-.016-.17*root-.38*y+.053*sin(13.*y)*root;
 float rr=.013+.122*sm(.0,.55,y)+.31*y+.046*sin(9.*y-.26*age)*root;
 float x=robe.x-h0;
 float cut1=max(max(ll-x,x-rr),-y+.026*x+1.3*x*x);
 float field=min(m,cut1);
 float f1=1.-sm(-.054,.032,field);
 float track=torn(field,.015);
 overprint=track*appear;
 float rr0=sm(.028,-.101,field);
 float pinch=sm(.001,.135,y)*sm(.022,-.011,cut1);
 float sweep=(x-.41*ll-.27*rr+.006*cut);
 float hair=hatch(sweep+.0032*age,98.,.118,1.26);
 float trailing=sm(-.15,.032,sweep)*sm(.06,-.01,sweep);
 float crescent=line(sweep+.023+.021*sin(y*4.1+.32*age),.00164);
 float pen=line(sweep-.056-.046*sin(3.*y),.00091);
 float rev=sm(-.338,.0,m)*sm(.022,-.043,m);
 float ochre=line(m,.00155);
 vec3 black=graphite(p);
 black=mix(black,ind,rev*.52);
 black=mix(black,ice,ink0*rev*(.14+.33*spoon)*c0);
 black=mix(black,paper,hair*trailing*pinch*(.17+.28*c0));
 black=mix(black,ice,scurf(p)*.41*(1.-rr0));
 black=mix(black,foil(p),pinch*min(1.,crescent+pen*.61));
 c=mix(c,black,track*appear);
 c=mix(c,foil(p),ochre*appear);
 c=mix(c,foil(p),line(cut1+.012,.00085)*sm(.0,.14,y)*weight*.56);
 return c;
}
