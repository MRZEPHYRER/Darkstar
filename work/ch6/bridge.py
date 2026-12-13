"""A continuous review reel from the final eyelid and gold thread in V v2 through the end of VI."""
from verify import HERE, CUT, END, SCALE, RATE, FPS, MUSIC, SPF, FILES, check, require, decoded, sound, correlate_audio, hashes
from pack import run,soundtrack
# Existing IDR at song time 382.333333 s. 459 frames to the new chapter.
start=22940
out=HERE/'Darkstar-V-to-VI.mp4'
def build():
 full=FILES[2]
 run('-ss',f'{start/FPS:.9f}','-i',full,'-i',MUSIC,'-map','0:v:0','-map','1:a:0',
     '-map_metadata','-1','-map_chapters','-1','-c:v','copy',*soundtrack(start,END),
     '-avoid_negative_ts','disabled','-video_track_timescale',SCALE,'-movie_timescale',4410000,
     '-metadata','title=Darkstar / V to VI. Unvoiced',
     '-metadata','comment=Music by Taishi - Darkstar | VI starts at 00:07.650',
     '-movflags','+faststart',out)
 check(out,END-start,1920)
 require(hashes(out,'slices')==hashes(full,'slices')[start:],'Review pictures differ')
 for n in (start,CUT-10,END-20):
  require(decoded(out,n-start,20)==decoded(full,n,20),'Review frames differ')
 ref=sound(MUSIC,END*SPF)
 correlate_audio(out,ref,start,END-start,[start+48,CUT,CUT+151,CUT+(END-CUT)//3,CUT+2*(END-CUT)//3,END-2*FPS,END-50])
 print('Verified complete picture sequence, cut and song. Lead-in',(CUT-start)/FPS,'s')
if __name__=='__main__':build()
