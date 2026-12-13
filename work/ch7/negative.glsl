// A return into the pupil on the second sentence of the unfiltered voice.
// Invert the paper inside the advancing wave, then close it on the gold point.
vec3 lens7(vec3 c,vec2 p){
 float presence=show7(79.,84.,114.,117.);
 if(presence<.001)return c;
 float grow=rise7(81.,98.);
 float contract=rise7(99.,116.);
 float turn=grow-contract;
 float scale=mask7.z;
 vec2 pupil=vec2(-.0425,-.009+.017*sin(.555*PI-.26)-.012*.555-.011*mask7.w);
 vec2 r=rot(p-ctr,-disc.w)-vec2(rad,0.)-mask7.xy-scale*pupil;
 float phi=atan(r.y,r.x);
 float radius=.0162*scale+.417*turn;
 float d=length(r)-radius;
 float amount=presence*sm(.0,.29,turn);
 float w=sm(-.25,.47,.43*cos(3.*phi+.28*v7)+cut);
 float counter=sm(.06,.41,turn)*amount;
 float silver0=sm(.417,.037,abs(d));
 float swathe=sm(.031,-.022,d+.014*cut);
 float grove=ga(d*12.)*relief(d+.009*v7,104.,.139,1.);
 float y=dot(c,vec3(.24,.67,.09));
 vec3 tissue=mix(snow(p),midnight,sm(.082,.319,y));
 tissue=mix(tissue,foil(p),sm(.49,.75,c.r-c.b));
 float stripe=relief(d-.019*v7+.029*sin(4.*phi+.077*v7),73.,.116,1.);
 tissue=mix(tissue,ultra,.32*stripe*silver0);
 float centre=sm(.041,.008,length(r));
 c=mix(c,tissue,swathe*counter*(.873+.127*w)*(1.-.409*centre));
 c=mix(c,midnight,grove*amount*.62);
 c=mix(c,foil(p),line(d,.00218)*presence);
 c=mix(c,leaf,amount*line(d-.007,.00086));
 c=mix(c,linen,teeth(phi*.59+.02*v7,d,111.,.146)*amount*silver0*(.17+.53*w));
 float echo0=d-.28*turn;
 c=mix(c,ice,sm(.064,.0,abs(echo0))*counter*relief(echo0,94.,.117,1.)*.54*w);
 c=mix(c,foil(p),line(echo0,.00091)*counter);
 return c;
}
