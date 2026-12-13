"""Darkstar I-IX, v3. Only two new closed AVC ranges. Default builds both sizes.

python -u -B work/v3Pack/pack.py
python -u -B work/v3Pack/pack.py --inspect      # v2 baseline, read only
Optional --small-only or --4k-only. Never overwrite a staged or released film.
"""
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
from pathlib import Path
from struct import pack,unpack_from
import argparse,hashlib,shutil,subprocess as sp,sys,tempfile

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
OUT=WORK.parent/'outputs'
sys.path.insert(0,str(WORK/'revPack'))
from scale import SETTINGS,require,signature,valid
from assemble import (avc,params,header,child,boxes,chunks,u,box,packets,
                      verify_clock,layout,decode,transfer,check_packets)

END=39622
SECTIONS=[(19136,20060,WORK/'v3Hand/IV-master.mp4'),(39265,END,WORK/'v3End/IX-master.mp4')]
CUTS=(19136,20060,39265)
WIDTHS=(1920,3840)
def filename(version,width):
    return f'Darkstar-I-IX-v{version}'+('-4K' if width==3840 else '')+'.mp4'

def check_idr(packet,when):
    require(packet.pts==when*256 and packet.key,f'Expected sync sample at {when}')
    with packet.src.open('rb') as f:
        f.seek(packet.pos)
        data=f.read(packet.size)
    i=0
    while i<len(data):
        n=unpack_from('>I',data,i)[0]
        require(0<n<=len(data)-i-4,'Malformed AVC access unit')
        tag=data[i+4]&31
        if tag in (1,5):
            require(tag==5,f'Non-IDR picture at {when}')
            return
        i+=n+4
    raise ValueError(f'No first slice at {when}')

def baseline(width):
    source=OUT/filename(2,width)
    media=valid(source,END,width,silent=False)
    require(len(media)==2 and media[1]['codec_name']=='aac','Missing reference music')
    v,a=packets(source)
    verify_clock(v,END)
    for f in CUTS:check_idr(v[f],f)
    for lo,hi in zip((0,*CUTS),(*CUTS,END)):
        require(sorted(p.pts for p in v[lo:hi])==list(range(lo*256,hi*256,256)),f'Open GOP at {lo}')
    require([(p.pts,p.dts,p.duration) for p in a]==[(i,i,min(1024,END*735-i)) for i in range(-1024,END*735,1024)],
            'Unexpected AAC edit timing')
    print(f'{width} v2: closed IDRs at {CUTS}, {len(v)} frames, {len(a)} AAC packets',flush=True)
    return source,v,a

def compact(master,n,dest):
    valid(master,n,3840)
    print(f'Downscaling {master.name}: {n} frames',flush=True)
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-threads','8','-filter_threads','6',
            '-i',str(master),*SETTINGS,'-n',str(dest)],check=True)
    valid(dest,n,1920)
    return dest

def substitute(width,source,v,sections):
    prefixes={}
    for lo,hi,path in sections:
        valid(path,hi-lo,width)
        part,audio=packets(path)
        require(not audio,'Expected silent replacement')
        verify_clock(part,hi-lo)
        check_idr(part[0],0)
        ps=params(path)
        if width==3840:
            # The third parameter set in v2 is used by frame 6594 only.
            require(ps==params(source)[:2],'Expected original 4K master SPS/PPS')
            extra=b''
        else:
            # Matching the approved 1920 edit, insert this print's own
            # parameter sets at IDRs while leaving all encoded slices intact.
            with path.open('rb') as f:
                f.seek(part[0].pos+4)
                embedded=f.read(1)[0]&31==7
            extra=b'' if embedded else b''.join(u(len(q))+q for q in ps)
            prefixes[path]=extra
        v[lo:hi]=[p._replace(pts=p.pts+lo*256,dts=p.dts+lo*256,size=p.size+len(extra)*p.key) for p in part]
        print(f'{width} replacing [{lo},{hi}) from {path.name}',flush=True)
    verify_clock(v,END)
    require(sum(p.src==source for p in v)==END-sum(hi-lo for lo,hi,_ in sections),'Changed frame count')
    return prefixes

def reindex(source,v,a):
    # The v2 writer put every sample in its own chunk and already used co64.
    # Keep its color, aspect, timing, metadata, AVC config, AAC config and edits.
    ftyp,moov=header(source)
    seq,offsets,length=layout(v,a)
    ctts=[(sum(1 for _ in group),delta) for delta,group in groupby(p.pts-p.dts for p in v)]
    sync=[i+1 for i,p in enumerate(v) if p.key]
    def revise(track,k,base):
        mdia=child(track,b'mdia')
        minf=child(mdia,b'minf')
        stbl=child(minf,b'stbl')
        require(child(stbl,b'stsc')==u(0,1,1,1,1),'Unexpected v2 chunk layout')
        off=offsets[k]
        tables={b'co64':(b'co64',u(0,len(off))+pack('>'+str(len(off))+'Q',*(base+j for j in off)))}
        if k==0:
            tables.update({
                b'stss':(b'stss',u(0,len(sync),*sync)),
                b'ctts':(b'ctts',u(0,len(ctts))+b''.join(u(*g) for g in ctts)),
                b'stsz':(b'stsz',u(0,0,len(v),*(p.size for p in v)))})
        require(set(tables).issubset(t for t,_ in boxes(stbl)),'Missing v2 sample tables')
        minf=chunks(minf,{b'stbl':(b'stbl',chunks(stbl,tables))})
        return chunks(track,{b'mdia':(b'mdia',chunks(mdia,{b'minf':(b'minf',minf)}))})
    def build(base):
        tracks=iter([0,1])
        payload=b''.join(box(t,revise(d,next(tracks),base) if t==b'trak' else d) for t,d in boxes(moov))
        return box(b'ftyp',ftyp)+box(b'moov',payload)+u(1)+b'mdat'+pack('>Q',length+16)
    head=build(len(build(0)))
    return head,seq,length

def inspect(width):
    source,v,a=baseline(width)
    head,seq,length=reindex(source,v,a)
    require(length+len(head)==source.stat().st_size,'Layout size mismatch')
    with source.open('rb') as f:require(head==f.read(len(head)),'Reconstructed v2 index differs')
    end=len(head)
    for packet in seq:
        require(packet.pos==end,'Unexpected source data offset')
        end+=packet.size
    print(f'{width} v2 complete sample index, offsets and header match byte for byte',flush=True)

def check_joins(result,base,sections,width):
    hand=sections[0][2]
    tail=sections[1][2]
    pairs=[(19136,base,19136,hand,0),(20060,hand,924,base,20060),(39265,base,39265,tail,0)]
    def join(item):
        f,left,before,right,after=item
        expected=decode(left,before-8,8)+decode(right,after,8)
        require(decode(result,f-8,16)==expected,f'Seam decode failed at {f}')
        require(decode(result,f,5)==expected[8:13],f'IDR seek failed at {f}')
        print(f'{width} continuous decode and IDR seek confirmed at {f}',flush=True)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(join,pairs))
    require(decode(result,0,5)==decode(base,0,5),'Opening changed')
    require(decode(result,END-8,8)==decode(tail,END-39265-8,8),'Closing frame mismatch')
    # Check the edits themselves, including the 05:24 hand, independently of the seams.
    for lo,hi,path in sections:
        at=324*60 if lo==19136 else (lo+hi)//2
        require(decode(result,at,6)==decode(path,at-lo,6),f'Mid-edit mismatch at {at}')

def produce(width,tmp):
    dest=HERE/filename(3,width)
    base=OUT/filename(2,width)
    inputs=[base,*[p for _,_,p in SECTIONS]]
    snap={p:signature(p) for p in inputs}
    sections=SECTIONS
    with ThreadPoolExecutor(2) as pool:
        original=pool.submit(baseline,width)
        if width==1920:
            sections=[(lo,hi,compact(p,hi-lo,tmp/(p.stem+'-1920.mp4'))) for lo,hi,p in SECTIONS]
        source,v,a=original.result()
    prefixes=substitute(width,source,v,sections)
    head,sequence,length=reindex(source,v,a)
    require(shutil.disk_usage(tmp).free>length+len(head),'Insufficient space for the assembled film')
    result=tmp/dest.name
    with result.open('xb',buffering=4*1024**2) as f:
        f.write(head)
        digests=transfer(sequence,prefixes,f)
    require(result.stat().st_size==length+len(head),'Incomplete output')
    print(f'{dest.name}: {result.stat().st_size/1e9:.3f} GB, verifying...',flush=True)
    with ThreadPoolExecutor(2) as pool:
        audit=pool.submit(check_packets,result,width,v,a,digests)
        check_joins(result,source,sections,width)
        audit.result()
    require(snap=={p:signature(p) for p in inputs},'Input changed during assembly')
    require(not dest.exists() and not (OUT/dest.name).exists(),'A v3 target already exists')
    result.rename(dest)
    print(f'PASS {dest}. 38341 unchanged video packets, all original AAC packets.',flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inspect',action='store_true',help='Read and check v2 sources only')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--4k-only',dest='native',action='store_true')
    group.add_argument('--small-only',action='store_true')
    args=parser.parse_args()
    widths=[3840] if args.native else [1920] if args.small_only else WIDTHS
    if args.inspect:
        for width in widths:inspect(width)
        return
    for w in widths:
        for root in (HERE,OUT):
            target=root/filename(3,w)
            require(not target.exists(),f'Already exists: {target}')
    for lo,hi,path in SECTIONS:valid(path,hi-lo,3840)
    for width in widths:
        with tempfile.TemporaryDirectory(prefix='v3-stage-',dir=HERE) as tmp:
            produce(width,Path(tmp))
if __name__=='__main__':main()

