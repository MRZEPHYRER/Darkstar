"""Chapter I, second print. Only the ink recipes and the transfer curve change."""
def silver_plate(src):
    original=next(s for s in src.splitlines() if s.startswith('const vec3 K='))
    src=src.replace(original,'''
const vec3 K=vec3(.029), soot=vec3(.066), Pr=vec3(.114), ind=vec3(.211),
 fog=vec3(.509), ice=vec3(.806), paper=vec3(.932), linen=vec3(.982),
 gold=vec3(.862,.588,.205), leaf=vec3(1.,.817,.471);
vec3 silver(vec3 value){return vec3(dot(value,vec3(.2126,.7152,.0722)));}
''')
    # Paper, ink, grazed edges and speculars stay neutral throughout.
    src=src.replace('vec3(1.,.96,.91)*(gn', 'vec3(.98)*(gn')
    src=src.replace('vec3(.26,.21,.15)*g', 'vec3(.219)*g')
    # In the eclipse only the filament gets the second pass. The rim is a silver cut.
    a=src.index('vec3 eclipse(')
    b=src.index('vec3 vellum(')
    plate=src[a:b].replace('foil(p)','silver(foil(p))').replace('c,leaf,line(ring1','c,silver(leaf),line(ring1')
    plate=plate.replace('silver(foil(p)),cord*','foil(p),cord*')
    src=src[:a]+plate+src[b:]
    # Keep the cloud behind the sun silver, reserve gold for a narrow band of the print.
    src=src.replace('vec3(.46,.28,.112)*charge','mix(vec3(.305),vec3(.460,.280,.112),(.13+.42*rise)*ga(d*36.))*charge')
    src=src.replace('mix(ice,leaf,rise*.61)','mix(ice,leaf,rise*.32)')
    src=src.replace(' c*=sm(-.014,.067,info.w);','''
 // Slightly harder midtones. Preserve the toe and the paper grain in the shoulder.
 float grey=dot(c,vec3(.2126,.7152,.0722));
 float v=clamp(grey,0.,1.);
 float y=v+.24*v*(1.-v)*(2.*v-1.)+.014*sm(.09,.46,v)*sm(.89,.55,v);
 // First colour on the third beat of phrase V, frame 3417. Only foil carries chroma.
 float amt=0.;
 if(info.z>=56.944){
  amt=.62+.18*sm(56.946,57.34,info.z);
  amt-=.10*sm(69.9,70.5,info.z);
  amt+=.16*sm(103.,109.9,info.z);
 }
 c=vec3(y)+(c-vec3(grey))*amt;
 c*=sm(-.014,.067,info.w);''')
    return src
