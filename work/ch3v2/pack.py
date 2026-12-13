"""Build III-v2 exports in work/ch3v2 after the silent III-master.mp4 is complete.

From the project root: python work/ch3v2/pack.py
All outputs stay in this directory. No source image or sound is changed.
"""
from pathlib import Path
import os
import subprocess as sp
import tempfile
from verify import HERE, FIRST, MASTER, COMPACT, OLD, NEW, CUT, COUNT, FPS, SCALE, FF, check, verify

def run(*args):
    sp.run([*FF,'-y',*map(str,args)],check=True)

def compact(master, target):
    # Same downsampling, encoder and rate control as the first print of chapter III.
    run('-threads','8','-filter_threads','6','-i',master,'-map','0:v:0','-an',
        '-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','h264_nvenc',
        '-preset','p6','-tune','hq','-rc','vbr','-b:v','10200k','-maxrate','19M',
        '-bufsize','24M','-spatial-aq','1','-aq-strength','7','-rc-lookahead','26',
        '-bf','3','-g','120','-profile:v','high','-colorspace','bt709',
        '-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
        '-video_track_timescale',SCALE,'-movie_timescale',SCALE,'-movflags','+faststart',target)

def standalone(source, old, dest):
    # Reuse the original standalone fades, AAC delay and end padding unchanged.
    run('-i',source,'-i',old,'-map','0:v:0','-map','1:a:0','-c','copy',
        '-map_metadata','-1','-map_chapters','-1','-avoid_negative_ts','disabled',
        '-video_track_timescale',SCALE,'-movie_timescale',4410000,
        '-metadata','title=Darkstar  /  III. Human',
        '-metadata','comment=Music by Taishi - Darkstar | Chapter III | 03:15.200 - 03:56.933',
        '-movflags','+faststart',dest)

def join(folder,tail,dest):
    # Keep the entire original I/II stream, including its 109-frame bridge.
    head=folder/'head.mp4'
    def demux(src, target, delta=0):
        opts=['-bsf:v',f'setts=dts=DTS+({delta})'] if delta else []
        run('-i',src,'-map','0:v:0','-map_metadata','-1','-map_chapters','-1',
            '-c:v','copy',*opts,'-video_track_timescale',SCALE,'-movie_timescale',SCALE,
            '-avoid_negative_ts','disabled',target)
    demux(FIRST,head)
    d1,sps1=check(head,CUT,1920,mute=True)
    d2,sps2=check(tail,COUNT,1920,mute=True)
    if d1!=d2:
        aligned=folder/'tail-aligned.mp4'
        demux(tail,aligned,d2-d1)
        tail=aligned
        d2,sps2=check(tail,COUNT,1920,mute=True)
        if d1!=d2:
            raise RuntimeError('Unable to align the two decoder delays')
    manifest=folder/'chapters.ffconcat'
    manifest.write_text(f'ffconcat version 1.0\nfile {head.name}\nduration {CUT/FPS:.9f}\nfile {tail.name}\n',encoding='ascii')
    # Inject H.264 parameter sets only when needed. Never join the separately
    # faded short soundtracks: copy the continuous sound from I-II-III v1.
    run('-f','concat','-auto_convert',int(sps1!=sps2),'-i',manifest,'-i',OLD[2],
        '-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1',
        '-c','copy','-video_track_timescale',SCALE,'-movie_timescale',SCALE,
        '-avoid_negative_ts','disabled','-colorspace','bt709','-color_primaries','bt709',
        '-color_trc','bt709','-color_range','tv','-metadata','title=Darkstar   /   I + II + III',
        '-metadata','comment=Music by Taishi - Darkstar','-movflags','+faststart',dest)

def main():
    for path in (MASTER,FIRST,*OLD):
        if not path.is_file():
            raise FileNotFoundError(path)
    check(MASTER,COUNT,3840,mute=True)
    with tempfile.TemporaryDirectory(prefix='v2-transit-',dir=HERE) as tmp:
        folder=Path(tmp)
        temp=tuple(folder/f.name for f in NEW)
        small=folder/COMPACT.name
        standalone(MASTER,OLD[0],temp[0])
        print('Rendering 1920x804 copy...',flush=True)
        compact(MASTER,small)
        standalone(small,OLD[1],temp[1])
        join(folder,small,temp[2])
        verify(temp,MASTER,small)
        for src,dst in zip((small,*temp),(COMPACT,*NEW)):
            os.replace(src,dst)
            print('Ready',dst,flush=True)

if __name__=='__main__':
    main()
