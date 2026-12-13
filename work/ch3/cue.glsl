vec3 picture(vec2 p){
 B=beat-448.;
 call=cantus.x;
 chord=cantus.y;
 breath=cantus.z;
 pulse=cantus.w;
 if(B<31.11)return overture(p);
 if(B<34.06){
  float g=sm(31.78,33.86,B+.40*abs(p.x)+.25*cut+.61*ga((p.x+.06)*3.)*sm(31.81,32.45,B));
  return mix(overture(p),diptych(p),g);
 }
 if(B<63.94)return diptych(p);
 if(B<68.7){
  float main=sm(63.968,68.37,B);
  float d=abs(p.x)-1.6*pow(max(0.,main),.51)+.09*p.y+.087*cut;
  float g=sm(.021,-.072,d)*sm(63.98,64.45,B);
  return mix(diptych(p),many(p),g);
 }
 return many(p);
}
