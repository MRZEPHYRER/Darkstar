// A second inking, on the same paper. Two posed vector cuts are held in the atlas.
// Red is ink density, green is the filament laid into the dress, blue is a reverse cut.
vec3 impression(vec3 c, vec2 p, float sheet,float size, vec3 ink,vec3 veil, float opacity){
 if(opacity<.001)return c;
 vec2 q=p/size;
 if(abs(q.x)>.89||q.y<-.596||q.y>1.17)return c;
 float rough=sm(.19,.64,q.y)*.8+.21*sm(-.12,-.16,q.y);
 float sliver=sm(.1,.51,abs(q.x))*sm(-.26,.0,q.y);
 float bleed0=(.0038+.009*rough+.004*sliver);
 float fibre=dot(grain,vec3(.23,.48,.18));
 vec2 ruffle=vec2(cut+fibre+.31*bleed.x,.52*cut-.83*fibre+.28*bleed.z);
 q+=ruffle*bleed0;
 vec2 uv=vec2(.5,304./896.)+q/1.792;
 uv.y=(uv.y+sheet)*.5;
 vec2 dp=vec2(.31,.155)*pix/(1.792*size);
 vec3 mask=textureLod(sampler2D(prints,smp),uv+dp,0.).rgb;
 mask+=textureLod(sampler2D(prints,smp),uv-dp,0.).rgb;
 vec2 dm=vec2(dp.x,-dp.y);
 mask+=textureLod(sampler2D(prints,smp),uv+dm,0.).rgb;
 mask+=textureLod(sampler2D(prints,smp),uv-dm,0.).rgb;
 mask*=.25;
 float a=sat(1.115*mask.r-.05);
 float wear=sm(.23,.5,grain.y*.75+bleed.y*.45+.37*grain.x);
 float shade=sm(.90,.76,mask.r)*.12;
 vec3 body=mix(ink,veil,shade+.035+.32*wear*rough+.1*cut);
 body=mix(body,veil,mask.b*.89);
 body=mix(body,foil(q*.25),mask.g*.95);
 return mix(c,body,opacity*a);
}
