"""Run python -u work/ch7release/pack.py after both silent 4K inputs are finished.

Only this directory receives files. Run again with --verify to inspect the staged
movies without re-encoding. All chapter positions are absolute 60 fps frames.
"""
import argparse
import contextlib
import os
import subprocess as sp
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from media import (HERE, FIRST, MUSIC, FPS, SCALE, SPF, check, decoded, hashes,
                   sound, correlate_audio, compact, run, soundtrack, require)

END = 33417                     # First frame after VII. This is the sole end setting.
VI, VII = 23399, 28408
PREVIOUS = (6704,11712,14216,20060)
LEAD = VI+4320                  # Uses an existing IDR, about 11.48 seconds before VII.
REUSE = 4440                    # Closed GOPs at the head of VI, if identical.
INPUT = HERE.parent/'ch7'
OLD = HERE.parent/'ch6'
MASTERS = (INPUT/'VI-v2-master.mp4',INPUT/'VII-master.mp4')
SILENTS = ('VI-v2-compact.mp4','VII-compact.mp4')
TITLES = ('VI. Unvoiced (v2)','VII. Theophany')
STEMS = ('Darkstar-VI-Unvoiced-v2','Darkstar-VII-Theophany')
FULL = 'Darkstar-I-II-III-IV-V-VI-VII.mp4'
BRIDGE = 'Darkstar-VI-to-VII.mp4'
CLOCK = ('-video_track_timescale',SCALE,'-movie_timescale',4410000,
         '-avoid_negative_ts','disabled','-movflags','+faststart')
TAGS = ('-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv')


def segment(i):
    return (VI,VII) if i==0 else (VII,END)


def movie(folder,i,large):
    return folder/(STEMS[i]+('-4K' if large else '')+'.mp4')


def mux(inputs,out,title,start,end,existing=None):
    # A single sample-clocked stereo stream for each playback interval.
    audio=existing or MUSIC
    ac=['-c:a','copy'] if existing else soundtrack(start,end)
    run(*inputs,'-i',audio,'-map','0:v:0','-map','1:a:0','-map_metadata','-1',
        '-map_chapters','-1','-c:v','copy',*ac,*CLOCK,*TAGS,
        '-metadata','title=Darkstar  /  '+title,
        '-metadata','comment=Music by Taishi - Darkstar',out)


def demux(source,target,keep=None,delta=0):
    opts=[]
    if keep is not None: opts+=['-frames:v',keep]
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


def make_six(folder,original):
    n=VII-VI
    target=folder/SILENTS[0]
    prev=OLD/'VI-compact.mp4'
    master=OLD/'VI-master.mp4'
    if prev.is_file() and master.is_file():
        try:
            # Headers can be repacked when the 4K master itself is joined.
            # Compare actual coded picture slices before reusing any smaller frames.
            require(hashes(master,'slices',REUSE)==original.result()[:REUSE],
                    'Earlier 4K frames changed')
            check(prev,n,1920,silent=True,cuts=(LEAD-VI,REUSE))
            prefix=folder/'vi-prefix.mp4'
            tail=folder/'vi-tail.mp4'
            demux(prev,prefix,keep=REUSE)
            print(f'VI retains {REUSE} verified frames. Resizing {n-REUSE} revised frames.')
            compact(MASTERS[0],tail,start=REUSE)
            args=concatenate(folder,'six',((prefix,REUSE),(tail,n-REUSE)))
            run(*args,'-map','0:v:0','-an','-map_metadata','-1','-c:v','copy',*CLOCK,*TAGS,target)
            check(target,n,1920,silent=True,cuts=(LEAD-VI,REUSE))
            require(hashes(target,'slices')==hashes(prev,'slices',REUSE)+hashes(tail,'slices'),
                    'VI compact splice changed picture slices')
            require(decoded(target,REUSE-6,18)==decoded(prev,REUSE-6,6)+decoded(tail,0,12),
                    'VI compact splice decoded differently')
            return
        except (RuntimeError,sp.CalledProcessError) as exc:
            print(f'Using the entire revised VI master ({exc}).')
    compact(MASTERS[0],target)


def big_release(folder,i,original):
    start,end=segment(i)
    big=movie(folder,i,True)
    mux(['-i',MASTERS[i]],big,TITLES[i],start,end)
    check(big,end-start,3840)
    require(hashes(big,'slices')==original.result(),f'{big}: 4K picture mismatch')
    if i==0:
        require(decoded(big,REUSE-6,18)==decoded(MASTERS[0],REUSE-6,18),
                'The VI 4K standalone changed decoded pictures at the internal edit')


def small_release(folder,i):
    start,end=segment(i)
    small=movie(folder,i,False)
    big=movie(folder,i,True)
    mux(['-i',folder/SILENTS[i]],small,TITLES[i],start,end,big)
    validate_pair(folder,i)


def validate_pair(folder,i):
    start,end=segment(i)
    big=movie(folder,i,True)
    small=movie(folder,i,False)
    check(small,end-start,1920,cuts=(LEAD-VI,) if i==0 else ())
    a=hashes(big,'audio')
    require(len(a)>2 and a==hashes(small,'audio'),f'{small}: AAC streams differ')
    require(hashes(small,'slices')==hashes(folder/SILENTS[i],'slices'),f'{small}: picture mismatch')


def assemble(folder):
    parts=((folder/'head.mp4',VI),(folder/SILENTS[0],VII-VI),(folder/SILENTS[1],END-VII))
    args=concatenate(folder,'chapters',parts)
    mux(args,folder/FULL,'I + II + III + IV + V + VI + VII',0,END)


def review_reel(folder):
    mux(['-ss',f'{LEAD/FPS:.9f}','-i',folder/FULL],folder/BRIDGE,
        'VI to VII. Theophany',LEAD,END)


def checkpoints(start,end):
    return [start+38,*[start+(end-start)*j//6 for j in range(1,6)],end-2*FPS,end-40]


def audio_test(folder,ref):
    first=checkpoints(VI,VII)
    second=checkpoints(VII,END)
    correlate_audio(movie(folder,0,False),ref,VI,VII-VI,first)
    correlate_audio(movie(folder,1,False),ref,VII,END-VII,second)
    correlate_audio(folder/FULL,ref,0,END,[FPS,*PREVIOUS,VI,*first,VII,*second])
    correlate_audio(folder/BRIDGE,ref,LEAD,END-LEAD,[LEAD+42,VII-60,VII,*second])


def pictures(folder,head):
    six,seven=(folder/s for s in SILENTS)
    full,bridge=folder/FULL,folder/BRIDGE
    check(full,END,1920,cuts=(*PREVIOUS,VI,LEAD,VII))
    check(bridge,END-LEAD,1920,cuts=(VII-LEAD,))
    expected=head+hashes(six,'slices')+hashes(seven,'slices')
    require(len(expected)==END and hashes(full,'slices')==expected,
            'The full film differs from I-V, VI v2 or VII')
    require(hashes(bridge,'slices')==expected[LEAD:],'Review reel changed pictures')
    for f in PREVIOUS:
        require(decoded(full,f-6,13)==decoded(FIRST,f-6,13),f'Changed earlier join at {f}')
    for f,pre,post,local in [(VI,FIRST,six,VI),(VII,six,seven,VII-VI)]:
        goal=decoded(pre,local-12,12)+decoded(post,0,12)
        require(decoded(full,f-12,24)==goal,f'Changed 24 decoded pictures around join {f}')
        if f==VII:
            require(decoded(bridge,VII-LEAD-12,24)==goal,'Review join decoded differently')
    require(decoded(bridge,0,12)==decoded(six,LEAD-VI,12),'Review opening mismatch')
    last=decoded(seven,END-VII-15,15)
    for path,start in ((full,0),(bridge,LEAD)):
        require(decoded(path,END-start-15,15)==last,'Final decoded images differ')
    print('Verified every AVC picture slice, both chapter joins, earlier joins and final frames.')


def main(verify_only=False):
    for path in (FIRST,MUSIC,*MASTERS):
        if not path.is_file(): raise FileNotFoundError(path)
    check(FIRST,VI,1920,cuts=PREVIOUS)
    for i,master in enumerate(MASTERS):
        start,end=segment(i)
        check(master,end-start,3840,silent=True)
        print(f'{TITLES[i]} [{start},{end}), samples [{start*SPF},{end*SPF})')
    # Overlap the standalone tracks, head extraction and hash checks with the
    # single longest operation, the full 3840 to 1920 Lanczos pass on VII.
    stage=contextlib.nullcontext(HERE) if verify_only else tempfile.TemporaryDirectory(prefix='transit-',dir=HERE)
    with stage as tmp, ThreadPoolExecutor(max_workers=5) as pool:
        folder=Path(tmp)
        head_hash=pool.submit(hashes,FIRST,'slices')
        ref=pool.submit(sound,MUSIC,END*SPF)
        originals=[pool.submit(hashes,m,'slices') for m in MASTERS]
        if verify_only:
            for i in range(2):
                start,end=segment(i)
                big=movie(folder,i,True)
                check(big,end-start,3840)
                require(hashes(big,'slices')==originals[i].result(),'4K mismatch')
                validate_pair(folder,i)
        else:
            print('Making the two compact reels and 4K standalones.')
            seven=pool.submit(compact,MASTERS[1],folder/SILENTS[1])
            demuxed=pool.submit(demux,FIRST,folder/'head.mp4')
            six=pool.submit(make_six,folder,originals[0])
            big=[pool.submit(big_release,folder,i,originals[i]) for i in range(2)]
            six.result()
            big[0].result()
            small6=pool.submit(small_release,folder,0)
            seven.result()
            demuxed.result()
            joined=pool.submit(assemble,folder)
            big[1].result()
            small7=pool.submit(small_release,folder,1)
            joined.result()
            print(f'Making the VI to VII reel, lead-in {(VII-LEAD)/FPS:.6f} s.')
            review_reel(folder)
            small6.result()
            small7.result()
        print('Checking timestamps, frame identity and audio alignment.')
        audio=pool.submit(audio_test,folder,ref.result())
        pictures(folder,head_hash.result())
        audio.result()
        if not verify_only:
            for src in [folder/k for k in (*SILENTS,FULL,BRIDGE)]+[
                    movie(folder,i,h) for i in range(2) for h in (False,True)]:
                os.replace(src,HERE/src.name)
                print('Staged',HERE/src.name)
    print(f'PASS. VI v2 {(VII-VI)/FPS:.6f}s, VII {(END-VII)/FPS:.6f}s, full {END/FPS:.6f}s, review {(END-LEAD)/FPS:.6f}s.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true',help='Check existing stages without encoding')
    main(parser.parse_args().verify)
