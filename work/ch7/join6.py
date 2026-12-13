"""Copy complete original GOPs and append the freshly exposed end of Unvoiced."""
from pathlib import Path
import subprocess as sp,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'ch6'))
from verify import FF,check,hashes,decoded,MASTER,require
a,b=here/'head.mp4',here/'vi-tail.mp4'
out=here/'VI-v2-master.mp4'
sp.run([*FF,'-y','-i',MASTER,'-map','0:v','-frames:v','4440','-c:v','copy','-an','-movie_timescale','15360',a],check=True)
d,s=check(a,4440,3840,silent=True)
e,x=check(b,569,3840,silent=True)
require(d==e,'DTS reorder depth changed')
f=here/'vi.ffconcat'
f.write_text('ffconcat version 1.0\nfile head.mp4\nduration 74\nfile vi-tail.mp4\n',encoding='ascii')
sp.run([*FF,'-y','-f','concat','-auto_convert',str(int(s!=x)),'-i',f,'-map','0:v','-c:v','copy','-an','-movie_timescale','15360','-video_track_timescale','15360','-movflags','faststart',out],check=True)
check(out,5009,3840,silent=True)
require(hashes(out,'slices')==hashes(MASTER,'slices')[:4440]+hashes(b,'slices'),'picture copy error')
require(decoded(out,4433,13)==decoded(MASTER,4433,7)+decoded(b,0,6),'splice error')
print('Old 4440 pictures and new 569 pictures checked')
a.unlink()

