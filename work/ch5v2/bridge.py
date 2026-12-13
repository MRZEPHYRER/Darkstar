"""A continuous review reel from the last vocal of IV through the end of V."""
from verify import HERE, CUT, END, SCALE, RATE, FPS, MUSIC, SPF, FILES, check, require, decoded, sound, correlate_audio, hashes
from pack import run,soundtrack
start=19616
out=HERE/'Darkstar-IV-to-V-v2.mp4'
def build():
 full=FILES[2]
 run('-ss',f'{start/FPS:.9f}','-i',full,'-i',MUSIC,'-map','0:v:0','-map','1:a:0',
     '-map_metadata','-1','-map_chapters','-1','-c:v','copy',*soundtrack(start,END),
     '-avoid_negative_ts','disabled','-video_track_timescale',SCALE,'-movie_timescale',4410000,
     '-metadata','title=Darkstar / IV to V. Beyond (v2)',
     '-metadata','comment=Music by Taishi - Darkstar | V starts at 00:07.400',
     '-movflags','+faststart',out)
 check(out,END-start,1920)
 require(hashes(out,'slices')==hashes(full,'slices')[start:],'Review pictures differ')
 for n in (start,CUT-10,END-20):
  require(decoded(out,n-start,20)==decoded(full,n,20),'Review frames differ')
 ref=sound(MUSIC,END*SPF)
 correlate_audio(out,ref,start,END-start,[start+48,CUT,CUT+835,22148,22357,END-50])
 print('Verified complete picture sequence, cut and song. Lead-in',(CUT-start)/FPS,'s')
if __name__=='__main__':build()
