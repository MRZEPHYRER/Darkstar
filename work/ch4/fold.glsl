// 4. Plate of a one-sided ribbon. The first specks of blue are printed on the reverse.
vec3 loop4(vec3 c,vec2 p,float alpha){
 vec2 uv=vec2(p.x*info.y/info.x,p.y)+.5;
 vec4 field=textureLod(sampler2D(silk4,smp),uv,0.);
 vec3 tone=field.rgb+(.036*cut+.047*grain.x)*field.a;
 vec3 bent=c*(1.-field.a)+tone;
 return mix(c,bent,alpha);
}
vec3 binding4(vec2 p){
 float u=A-96.;
 float lift=ease(95.6,100.);
 float space=ease(101.5,108.);
 float life=ease(109.,118.);
 float drag=ease(119.,127.);
 vec2 q=rot(p,-.044+.19*sin(.171*u));
 float r=length(q);
 float th=atan(q.y,q.x);
 float orbit=length(q-vec2(.092*sin(.18*u),.126*cos(.241*u)))-.193-.32*lift+.084*sin(.34*u)-.023*drum;
 float y=q.y+.056*sin(3.*q.x-.41*u);
 float d=orbit-.022*sin(6.*th-2.*y-.15*u)+.023*cut;
 float stipple=relief(d+.0062*u,83.,.137,1.17);
 float sector=sm(-.32,.54,sin(2.*th+.19*u)+cut*.61);
 float wash=sm(.27,.0,abs(d))*sector;
 vec3 c=darkstock(p);
 c=mix(c,midnight,.57*life*sm(.16,.71,r));
 c=mix(c,ind,wash*.64);
 c=mix(c,mix(ice,cobalt,life),stipple*wash*.78);
 c=mix(c,ice,scurf(p)*wash*.78);
 c=mix(c,foil(p),line(orbit,.00116)*(.27+.48*sector));
 float arc=q.y-q.x*.23*sin(.31*u);
 float n=sm(.041,.65,abs(q.x));
 c=mix(c,foil(p),line(arc,.00117)*.72);
 float fork=arc-q.x*(.18+.19*cos(.33*u));
 c=mix(c,ice,line(fork,.00084)*n*.72);
 float lint=speckles(p,.43);
 c=mix(c,paper,lint*(.34+.59*rasp));
 float band=r-.07-.073*space+.032*sin(.22*u);
 float thick=sm(.086,-.027,band);
 c=mix(c,linen,thick*(.25+.19*strike));
 c=ringNote(c,q,A,.87,.531+.15*space);
 c=loop4(c,p,.99);
 // The same gold rivet holding the loop. The printed surface slips through it.
 float pin=.031+.031*lift+.019*drum-.032*drag;
 c=mix(c,K,inky(r-pin));
 c=mix(c,foil(p),line(r-pin,.00154));
 c=mix(c,leaf,ember(p,.006+.019*drum+.006*press));
 float slide=1.04+.383*u+.043*drum;
 vec2 orbit0=vec2(.751*sin(slide),.308*sin(2.*slide+.17));
 float trail=sm(97.8,104.,A)*sm(124.6,120.,A);
 vec2 path0=p-orbit0;
 c=mix(c,K,circleline(path0,.023,.0049)*trail);
 c=mix(c,leaf,ember(path0,.015+.007*strike)*trail);
 c=mix(c,foil(p),circleline(path0,.022,.00106)*trail);
 return c;
}
