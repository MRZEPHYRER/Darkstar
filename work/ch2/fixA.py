from pathlib import Path
p=Path('work/ch2/voice.glsl')
s=p.read_text(encoding='utf-8-sig').replace('vec2 q=p-center;','center=mix(center,vec2(-.096,.081),sm(25.,28.,B));\n vec2 q=p-center;').replace('vec2 q=rot(p-vec2(.24*cos(u*PI+.29),.045*sin(.4*b)),tilt);','vec2 anch=mix(vec2(-.096,.081),vec2(.24*cos(u*PI+.29),.045*sin(.4*b)),sm(1.,11.,b));\n vec2 q=rot(p-anch,tilt);').replace('+.039*sin(a*3.3+2.*r)*0.','')
p.write_text(s,encoding='utf-8')
