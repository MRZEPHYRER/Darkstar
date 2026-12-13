"""Run python work/ch6/pack.py once the silent VI-master.mp4 is complete.
Only this folder receives outputs. The existing chapters and song are read-only.
"""
from pathlib import Path
import os
import subprocess as sp
import tempfile
from verify import HERE,FIRST,MASTER,COMPACT,MUSIC,FILES,CUT,END,FPS,RATE,SCALE,SPF,FF,check,count,verify,require

FADE_IN=round(.002*RATE)
FADE_OUT=round(.018*RATE)

def run(*args):
    sp.run([*FF,'-y',*map(str,args)],check=True)

def soundtrack(start,end):
    # Sample addressing is exact because 44100 / 60 == 735. Standalone and
    # continuous exports have different edit boundaries. No fade at the join.
    length=(end-start)*SPF
    filters=[f'atrim=start_sample={start*SPF}:end_sample={end*SPF}',f'asettb=1/{RATE}','asetpts=N']
    if start:
        filters.append(f'afade=t=in:ss=0:ns={FADE_IN}')
    filters.append(f'afade=t=out:ss={length-FADE_OUT}:ns={FADE_OUT}')
    return ['-af',','.join(filters),'-ar',RATE,'-ac','2','-c:a','aac','-b:a','320k']

def compact(master,target):
    run('-threads','8','-filter_threads','6','-i',master,'-map','0:v:0','-an',
        '-map_metadata','-1','-map_chapters','-1',
        '-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','h264_nvenc',
        '-preset','p6','-tune','hq','-rc','vbr','-b:v','10200k','-maxrate','19M',
        '-bufsize','24M','-spatial-aq','1','-aq-strength','7','-rc-lookahead','26',
        '-bf','3','-g','120','-profile:v','high','-colorspace','bt709',
        '-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
        '-video_track_timescale',SCALE,'-movie_timescale',SCALE,'-movflags','+faststart',target)

def standalone(source, dest, n, existing=None):
    # The second size reuses the already encoded standalone sound, bit-for-bit.
    audio=existing or MUSIC
    ac=['-c:a','copy'] if existing else soundtrack(CUT,CUT+n)
    run('-i',source,'-i',audio,'-map','0:v:0','-map','1:a:0','-map_metadata','-1',
        '-map_chapters','-1','-c:v','copy',*ac,'-avoid_negative_ts','disabled',
        '-video_track_timescale',SCALE,'-movie_timescale',4410000,
        '-metadata','title=Darkstar  /  VI. Unvoiced',
        '-metadata','comment=Music by Taishi - Darkstar | Chapter VI',
        '-movflags','+faststart',dest)

def join(folder,tail,n,dest):
    # Strip the old AAC entirely. Preserve I-V pictures without another video encode.
    head=folder/'head.mp4'
    def demux(src,target,delta=0):
        opts=['-bsf:v',f'setts=dts=DTS+({delta})'] if delta else []
        run('-i',src,'-map','0:v:0','-map_metadata','-1','-map_chapters','-1',
            '-c:v','copy',*opts,'-video_track_timescale',SCALE,'-movie_timescale',SCALE,
            '-avoid_negative_ts','disabled',target)
    demux(FIRST,head)
    d1,sps1=check(head,CUT,1920,silent=True)
    d2,sps2=check(tail,n,1920,silent=True)
    if d1!=d2:
        aligned=folder/'tail-aligned.mp4'
        demux(tail,aligned,d2-d1)
        tail=aligned
        d2,sps2=check(tail,n,1920,silent=True)
        require(d1==d2,'Decoder reorder delays differ')
    manifest=folder/'chapters.ffconcat'
    manifest.write_text(f'ffconcat version 1.0\nfile {head.name}\nduration {CUT/FPS:.9f}\nfile {tail.name}\n',encoding='ascii')
    # Preserve encoded AVC slices. Inject each segment's SPS/PPS if necessary.
    run('-f','concat','-auto_convert',int(sps1!=sps2),'-i',manifest,'-i',MUSIC,
        '-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1',
        '-c:v','copy',*soundtrack(0,CUT+n),'-video_track_timescale',SCALE,
        '-movie_timescale',SCALE,'-avoid_negative_ts','disabled',
        '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
        '-metadata','title=Darkstar  /  I + II + III + IV + V + VI',
        '-metadata','comment=Music by Taishi - Darkstar','-movflags','+faststart',dest)

def main():
    for path in (MASTER,FIRST,MUSIC):
        if not path.is_file():
            raise FileNotFoundError(path)
    n=count(MASTER)
    require(CUT+n==END,f'Expected {END-CUT} frames in VI, found {n}')
    check(MASTER,n,3840,silent=True)
    check(FIRST,CUT,1920)
    print(f'Chapter VI [{CUT}, {CUT+n}), source samples [{CUT*SPF}, {(CUT+n)*SPF}).',flush=True)
    with tempfile.TemporaryDirectory(prefix='unvoiced-transit-',dir=HERE) as tmp:
        folder=Path(tmp)
        big,small,full=staged=tuple(folder/f.name for f in FILES)
        silent=folder/COMPACT.name
        print('Downsampling the VI master to 1920x804...',flush=True)
        compact(MASTER,silent)
        print('Preparing the two standalone exports...',flush=True)
        standalone(MASTER,big,n)
        standalone(silent,small,n,existing=big)
        print('Joining I-V with VI over the continuous song...',flush=True)
        join(folder,silent,n,full)
        verify(staged,MASTER,silent)
        for src,dst in zip((silent,*staged),(COMPACT,*FILES)):
            os.replace(src,dst)
            print('Ready',dst,flush=True)

if __name__=='__main__':
    main()
