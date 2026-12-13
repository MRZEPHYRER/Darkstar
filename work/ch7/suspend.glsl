// The star recedes into the embossing. Its radius on the last frame is
// exactly the radius of the first plate of VII. No cut on the reverb.
vec3 hang6(vec2 p){
 float b=N-184.;
 float decay=sm(-2.,8.,b);
 float exhale=1.-exp(-.392*max(0.,b));
 float near7=sm(5.2,8.4,b);
 float radius=.326+.321*(1.-sm(-3.6,8.,b))+.076*(1.-exhale);
 vec2 k=p-vec2(-.052,.016)*(1.-decay);
 float r=length(k),a=atan(k.y,k.x);
 float d=r-radius;
 float arc=sin(3.*a-.12*b+.428*r)+.21*cos(8.*a+.168*b);
 float offset0=d+.023*arc*(1.-decay)+.006*cut;
 float lace=ga(offset0*5.7);
 float layer=relief(offset0-.012*b+.048*(1.-exhale),76.,.138,1.);
 float cloud=sm(-.29,.28,cut+.14*grain.y+.24*bleed.x+.24*arc);
 vec3 c=mix(vec3(.906),linen,.67*cloud+.26*decay);
 c=mix(c,mix(cobalt,snow(p),.56),lace*(.21+.44*cloud)*(1.-.39*decay));
 c=mix(c,midnight,lace*layer*(.12+.32*cloud));
 c=mix(c,ultra,sm(.54,.0,abs(offset0))*(.027+.063*cloud));
 c=mix(c,K,teeth(a*.82-.012*b,d,132.,.39*(1.-decay)+.089)*(.17+.33*cloud)*(1.-.68*decay));
 c=mix(c,foil(p),line(d,.00127)*(.67+.32*near7));
 c=mix(c,midnight,line(d+.004,.00087)*(.53+.23*cloud));
 float y=k.y-(.195+.047*sin(3.*k.x+.31*b))*k.x*(1.-decay)-.062*sin(k.x*3.8-.233*b)*decay;
 float gap=sm(.031,.058,abs(k.x)-.233*(1.-decay));
 c=mix(c,K,line(y,.00079)*gap*(.64+.22*cloud)*sm(-3.,2.,b));
 c=mix(c,foil(p),line(y-.002,.00121)*gap*sm(-3.,2.,b));
 c=mix(c,midnight,ember(k,.0104-.0027*exhale)*sm(-2.,1.,b));
 c=mix(c,leaf,ember(k,.005)*sm(-2.,1.,b));
 return c;
}
