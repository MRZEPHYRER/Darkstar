"""The old VI plate remains untouched. Continue the exposure beyond beat 184."""
from ch6.plate import score as previous,Atlas

def score(original,read):
 src=previous(original,read)
 i=src.index('vec3 silence6(')
 j=src.index('vec3 picture(',i)
 src=src[:i]+read('ch7/suspend.glsl')+'\n'+src[j:]
 src=src.replace('if(N>=184.)return silence6(p);','if(N>=184.)return hang6(p);')
 src=src.replace('in6(182.61,184.)*.89','in6(181.14,185.3)*.73')
 return src.replace(' c=cut6(c,p,d,phi);',' c=cut6(c,p,d,phi);\n if(N>180.2)c=mix(c,hang6(p),in6(180.2,184.));')

