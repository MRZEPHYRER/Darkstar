"""Run python -u -B work/ch9release/pack.py once the IX master is complete.

Only this directory receives files. Run again with --verify to inspect the staged
movies without re-encoding. All chapter positions are absolute 60 fps frames.
"""
import argparse
import contextlib
import os
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from media import (HERE, FIRST, MUSIC, FPS, SCALE, SPF, SOURCE_SAMPLES, check,
                   decoded, hashes, music_reference, correlate_audio, compact,
                   run, soundtrack, require)

END = (SOURCE_SAMPLES+SPF-1)//SPF  # 39622. Absolute exclusive end.
CUT = 38425                       # First IX frame at 10:40.416667.
LEAD = 37846                      # Nearest IDR to ten seconds before IX in VIII v2.
PREVIOUS = (6704,11712,14216,20060,23399,28408,33417)
MASTER = HERE.parent/'ch9'/'IX-master.mp4'
SILENT = 'IX-compact.mp4'
BIG = 'Darkstar-IX-Echo-4K.mp4'
SMALL = 'Darkstar-IX-Echo.mp4'
FULL = 'Darkstar-I-IX.mp4'
BRIDGE = 'Darkstar-VIII-to-IX.mp4'
TITLE = 'IX. Echo'
CLOCK = ('-video_track_timescale',SCALE,'-movie_timescale',4410000,
         '-avoid_negative_ts','disabled','-movflags','+faststart')
TAGS = ('-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv')


def mux(inputs,out,title,start,end,existing=None):
    # A single sample-clocked stereo stream for each playback interval.
    audio=existing or MUSIC
    ac=['-c:a','copy'] if existing else soundtrack(start,end)
    run(*inputs,'-i',audio,'-map','0:v:0','-map','1:a:0','-map_metadata','-1',
        '-map_chapters','-1','-c:v','copy',*ac,*CLOCK,*TAGS,
        '-metadata','title=Darkstar  /  '+title,
        '-metadata','comment=Music by Taishi - Darkstar',out)


def demux(source,target,delta=0):
    opts=[]
    if delta: opts+=['-bsf:v',f'setts=dts=DTS+({delta})']
    run('-i',source,'-map','0:v:0','-an','-map_metadata','-1','-map_chapters','-1',
        *opts,'-c:v','copy',*CLOCK,target)


def concatenate(folder,name,parts):
    # All paths are staged file names. Preserve the exact decoder lead and
    # insert parameter sets at IDRs when the AVC headers differ.
    manifest=folder/(name+'.ffconcat')
    lines=['ffconcat version 1.0']
    shift=None
    headers=set()
    for j,(src,n) in enumerate(parts):
        require(src.parent==folder,'Concat file not staged')
        delay,sps=check(src,n,1920,silent=True)
        if shift is None: shift=delay
        if shift!=delay:
            aligned=folder/f'{name}-{j}-aligned.mp4'
            demux(src,aligned,delta=delay-shift)
            src=aligned
            delay,sps=check(src,n,1920,silent=True)
            require(shift==delay,'AVC reorder lead mismatch')
        headers.add(sps)
        lines.extend((f'file {src.name}',f'duration {n/FPS:.9f}'))
    manifest.write_text('\n'.join(lines)+'\n',encoding='ascii')
    return ['-f','concat','-auto_convert',int(len(headers)>1),'-i',manifest]


def verify_big(folder,original):
    big=folder/BIG
    check(big,END-CUT,3840)
    require(hashes(big,'slices')==original.result(),'The 4K picture slices changed during mux')


def verify_small(folder):
    big,small=folder/BIG,folder/SMALL
    check(small,END-CUT,1920)
    a=hashes(big,'audio')
    require(len(a)>2 and a==hashes(small,'audio'),'Standalone AAC differs at the two resolutions')
    compact_slices=hashes(folder/SILENT,'slices')
    require(len(compact_slices)==END-CUT and hashes(small,'slices')==compact_slices,
            'Standalone compact video differs from source')
    return compact_slices


def verify_pictures(folder,head,tail):
    full,bridge=folder/FULL,folder/BRIDGE
    check(full,END,1920,cuts=(*PREVIOUS,LEAD,CUT))
    check(bridge,END-LEAD,1920,cuts=(CUT-LEAD,))
    expected=head+tail
    require(len(expected)==END and hashes(full,'slices')==expected,
            'Joined video differs from I-VIII v2 and IX source pictures')
    require(hashes(bridge,'slices')==expected[LEAD:],'Preview changed coded pictures')
    for f in PREVIOUS:
        require(decoded(full,f-6,13)==decoded(FIRST,f-6,13),f'Changed earlier join at {f}')
    before=decoded(FIRST,CUT-12,12)
    after=decoded(folder/SILENT,0,12)
    end=decoded(folder/SILENT,END-CUT-15,15)
    for path,start in ((full,0),(bridge,LEAD)):
        require(decoded(path,CUT-start-12,24)==before+after,
                f'{path.name}: Decoded frames differ near the VIII to IX transition')
        require(decoded(path,END-start-15,15)==end,f'{path.name}: Final frames differ')
    require(decoded(bridge,0,12)==decoded(FIRST,LEAD,12),'Review opening mismatch')
    print('AVC slices and decoded chapter joins, preview opening and final frames match.')


def verify_music(folder,ref):
    # Every two seconds through the vocal calls, then the last audible syllable.
    markers=[CUT+38,*range(CUT+120,round(654*FPS),120),round(654.45*FPS)]
    correlate_audio(folder/SMALL,ref,CUT,END-CUT,markers)
    correlate_audio(folder/FULL,ref,0,END,[FPS,*PREVIOUS,36756,LEAD,CUT,*markers])
    correlate_audio(folder/BRIDGE,ref,LEAD,END-LEAD,[LEAD+45,CUT-FPS,CUT,*markers])


def assemble(folder):
    parts=((folder/'head.mp4',CUT),(folder/SILENT,END-CUT))
    args=concatenate(folder,'chapters',parts)
    mux(args,folder/FULL,'I - IX',0,END)
    print(f'Preparing the review reel with {(CUT-LEAD)/FPS:.6f} s of VIII v2.')
    mux(['-ss',f'{LEAD/FPS:.9f}','-i',folder/FULL],folder/BRIDGE,
        'VIII to IX. Echo',LEAD,END)


def standalone(folder,original,verify_only):
    if not verify_only:
        mux(['-i',MASTER],folder/BIG,TITLE,CUT,END)
    verify_big(folder,original)


def main(verify_only=False):
    for path in (FIRST,MUSIC,MASTER):
        if not path.is_file(): raise FileNotFoundError(path)
    require(0<LEAD<CUT<END,'Invalid chapter interval')
    check(FIRST,CUT,1920,cuts=(*PREVIOUS,LEAD))
    check(MASTER,END-CUT,3840,silent=True)
    print(f'{TITLE} [{CUT},{END}), samples [{CUT*SPF},{END*SPF})')
    stage=contextlib.nullcontext(HERE) if verify_only else tempfile.TemporaryDirectory(prefix='transit-',dir=HERE)
    with stage as tmp, ThreadPoolExecutor(max_workers=6) as pool:
        folder=Path(tmp)
        if not verify_only:
            print('Resizing the new chapter and extracting the approved I-VIII v2 pictures.')
            scaled=pool.submit(compact,MASTER,folder/SILENT)
            demuxed=pool.submit(demux,FIRST,folder/'head.mp4')
        original=pool.submit(hashes,MASTER,'slices')
        big=pool.submit(standalone,folder,original,verify_only)
        head=pool.submit(hashes,FIRST,'slices')
        ref=pool.submit(music_reference,END)
        if not verify_only:
            scaled.result()
            demuxed.result()
            joined=pool.submit(assemble,folder)
        big.result()
        if not verify_only:
            mux(['-i',folder/SILENT],folder/SMALL,TITLE,CUT,END,folder/BIG)
        tail=verify_small(folder)
        if not verify_only:
            joined.result()
        print('Checking frame identity, packet timing, chapter joins and audio alignment.')
        audio=pool.submit(verify_music,folder,ref.result())
        verify_pictures(folder,head.result(),tail)
        audio.result()
        if not verify_only:
            for name in (SILENT,BIG,SMALL,FULL,BRIDGE):
                os.replace(folder/name,HERE/name)
                print('Staged',HERE/name)
    print(f'PASS. IX {(END-CUT)/FPS:.6f}s, full {END/FPS:.6f}s, review {(END-LEAD)/FPS:.6f}s.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true',help='Check existing stages without encoding')
    main(parser.parse_args().verify)
