"""Screen the climax, optical decay and last vocal on their own. Reuse every picture."""
import subprocess as sp
from pack import CUT,END,SMALL,mux
from media import HERE,OUTPUTS,FPS,SPF,MUSIC,check,require,hashes,sound,correlate_audio,decoded
src=HERE/SMALL
if not src.exists(): src=OUTPUTS/SMALL
keyframes=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                    'packet=pts_time,flags','-of','csv=p=0',str(src)],text=True)
start=min([round(float(r.split(',')[0])*FPS) for r in keyframes.splitlines() if 'K' in r],key=lambda i:abs(i-42*FPS))
turn=36756
require(10*FPS<=turn-CUT-start<=16*FPS,'Check IDR at the peak')
out=HERE/'Darkstar-VIII-Afterglow-v2.mp4'
mux(['-ss',f'{start/FPS:.9f}','-i',src],out,'VIII. Plenitude (v2) - excerpt',CUT+start,END)
check(out,END-CUT-start,1920)
require(hashes(out,'slices')==hashes(src,'slices')[start:],'Excerpt video changed')
require(decoded(out,0,15)==decoded(src,start,15),'First frames changed')
ref=sound(MUSIC,END*SPF)
correlate_audio(out,ref,CUT+start,END-CUT-start,[CUT+start+40,turn,turn+39,37314,37698,END-48])
print(f'Excerpt starts at {(CUT+start)/FPS:.5f}s. Release at {(turn-CUT-start)/FPS:.5f}s.')

