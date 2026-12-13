"""Use the same packet-index writer as the approved I-IX print.

Only offset, keyframe and sample timing tables need new indices. Keep the
original avcC including the first chapter I_PCM bridge, every old packet from
I, III and VIII, and every original AAC access unit. The six replacement
compact AVC sections carry their own NVENC parameter sets at each IDR.
"""
import os,sys,shutil,hashlib,tempfile
from pathlib import Path
from contextlib import ExitStack
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
from struct import pack,unpack_from
from scale import (HERE,WORK,OUTPUTS,MASTERS,SMALL,ORDER,BOUNDS,SECTION,N,valid,
                   require,signature,current)
sys.path.insert(0,str(WORK))
sys.path.insert(0,str(WORK/'ch9full4k'))
from ch9full4k.pack import (u,box,child,chunks,boxes,header,avc,packets,verify_clock,
                          layout,decode,mapped)
END=BOUNDS[-1]
SOURCE={w:OUTPUTS/('Darkstar-I-IX'+('-4K' if w==3840 else '')+'.mp4') for w in (1920,3840)}
NAMES={w:'Darkstar-I-IX-v2'+('-4K' if w==3840 else '')+'.mp4' for w in SOURCE}

def params(path):
    data=child(avc(path)[1],b'avcC')
    require(data[0]==1 and data[4]&3==3,'Expected length-prefixed AVC')
    i=6
    result=[]
    for typ in (7,8):
        n=data[i-1]&31 if typ==7 else data[i-1]
        for _ in range(n):
            length=unpack_from('>H',data,i)[0]
            nal=data[i+2:i+2+length]
            require(nal[0]&31==typ,'Malformed AVC parameter set')
            result.append(nal)
            i+=2+length
        i+=1
    return result

def chapter(k,path,width):
    valid(path,N[k],width,silent=False)
    v,_=packets(path)
    verify_clock(v,N[k])
    ps=params(path)
    prefix=b''
    if width==3840:
        require(ps==params(SOURCE[3840])[:2],f'{k} not encoded with the approved 4K settings')
    else:
        # The original compact starts with an older bitrate in its SPS.
        # Each later IDR repeats its active sets, matching the approved edit.
        with path.open('rb') as f:
            f.seek(v[0].pos+4)
            if f.read(1)[0]&31!=7:
                prefix=b''.join(u(len(nal))+nal for nal in ps)
    first=SECTION[k][0]
    pts=first*256
    return [p._replace(pts=p.pts+pts,dts=p.dts+pts,size=p.size+len(prefix)*p.key) for p in v],prefix

def index(width,revised):
    with ThreadPoolExecutor(4) as pool:
        origin=pool.submit(packets,SOURCE[width])
        music=origin if width==1920 else pool.submit(packets,SOURCE[1920])
        new={k:pool.submit(chapter,k,path,width) for k,path in revised.items()}
        v,_=origin.result()
        _,a=music.result()
        verify_clock(v,END)
        prefixes={}
        for k in ORDER:
            lo,hi=SECTION[k]
            require(v[lo].key and v[lo].pts==lo*256 and
                    sorted(p.pts for p in v[lo:hi])==list(range(lo*256,hi*256,256)),
                    f'Open GOP in original at {k}')
            if k in revised:
                replacement,prefix=new[k].result()
                v[lo:hi]=replacement
                if prefix:prefixes[revised[k]]=prefix
            print(f'{width} {k} [{lo},{hi})',revised.get(k,'approved frames'),flush=True)
    verify_clock(v,END)
    require(all(v[cut].key and v[cut].pts==cut*256 for cut in BOUNDS[:-1]+[6595]),'IDR drift')
    require([(z.pts,z.dts,z.duration) for z in a]==[(t,t,min(1024,END*735-t))
            for t in range(-1024,END*735,1024)],'Invalid approved AAC clock')
    return v,a,prefixes

def movie_index(width,v,a):
    ftyp,moov=header(SOURCE[1920])
    _,original=header(SOURCE[width])
    desc=child(original,b'trak',b'mdia',b'minf',b'stbl',b'stsd')
    seq,offsets,length=layout(v,a)
    ctts=[(sum(1 for _ in g),k) for k,g in groupby(z.pts-z.dts for z in v)]
    stss=[i+1 for i,z in enumerate(v) if z.key]
    def revise(track,k,base):
        mdia=child(track,b'mdia')
        minf=child(mdia,b'minf')
        stbl=child(minf,b'stbl')
        off=offsets[k]
        tables={b'stsc':(b'stsc',u(0,1,1,1,1)),b'stco':(b'co64',u(0,len(off))+pack('>'+str(len(off))+'Q',*(base+j for j in off)))}
        if k==0:
            tables.update({
                b'stsd':(b'stsd',desc),
                b'stss':(b'stss',u(0,len(stss),*stss)),
                b'ctts':(b'ctts',u(0,len(ctts))+b''.join(u(*g) for g in ctts)),
                b'stsz':(b'stsz',u(0,0,len(v),*(p.size for p in v)))
            })
        require(set(tables).issubset(t for t,_ in boxes(stbl)),'Unexpected MP4 structure')
        minf=chunks(minf,{b'stbl':(b'stbl',chunks(stbl,tables))})
        edits={b'mdia':(b'mdia',chunks(mdia,{b'minf':(b'minf',minf)}))}
        if k==0:edits[b'tkhd']=(b'tkhd',child(original,b'trak',b'tkhd'))
        return chunks(track,edits)
    def build(base):
        tracks=iter([0,1])
        data=b''.join(box(t,revise(d,next(tracks),base) if t==b'trak' else d) for t,d in boxes(moov))
        return box(b'ftyp',ftyp)+box(b'moov',data)+u(1)+b'mdat'+pack('>Q',length+16)
    head=build(len(build(0)))
    return head,seq,length

def transfer(seq,prefixes,out=None):
    with ExitStack() as stack:
        sources={f:mapped(stack,f) for f in set(p.src for p in seq)}
        hashes=[]
        for p in seq:
            extra=prefixes.get(p.src,b'') if p.key else b''
            data=extra+sources[p.src][p.pos:p.pos+p.size-len(extra)]
            require(len(data)==p.size,'Short packet')
            hashes.append(hashlib.sha256(data).digest())
            if out is not None:out.write(data)
    return hashes

def check_packets(path,width,v,a,hashes):
    streams=valid(path,END,width,silent=False)
    require(len(streams)==2,'Unexpected extra streams')
    sound=streams[1]
    require(sound['codec_name']=='aac' and sound['sample_rate']=='44100' and sound['channels']==2 and
            int(sound['duration_ts'])==END*735 and sound['time_base']=='1/44100' and
            int(sound['start_pts'])==0,'AAC stream format or duration changed')
    actual_v,actual_a=packets(path)
    verify_clock(actual_v,END)
    require([z[2:] for z in v]==[z[2:] for z in actual_v],'Changed AVC packet timestamps')
    require([z[2:] for z in a]==[z[2:] for z in actual_a],'Changed AAC packet timestamps')
    seq,_,_=layout(actual_v,actual_a)
    require(transfer(seq,{})==hashes,'Encoded sample verification failed')
    print(f'{width} all {len(v)} AVC + {len(a)} AAC hashes, timestamps and IDRs verified.',flush=True)

def check_joins(path,width,revised):
    def original(index,start,n):
        k=ORDER[index]
        if k in revised:return decode(revised[k],start,n)
        return decode(SOURCE[width],BOUNDS[index]+start,n)
    def check(i):
        t=BOUNDS[i]
        expected=original(i-1,N[ORDER[i-1]]-5,5)+original(i,0,5)
        require(decode(path,t-5,10)==expected,f'Decoded seam at {t} failed')
        require(decode(path,t,3)==expected[5:8],f'Direct seek at {t} failed')
        print(f'{width} decoded join and direct seek OK at frame {t}',flush=True)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(check,range(1,len(ORDER))))
    require(decode(path,0,5)==original(0,0,5),'First frames do not match')
    require(decode(path,6590,10)==decode(SOURCE[width],6590,10),'First bridge mismatch')
    require(decode(path,END-5,5)==original(-1,N['IX']-5,5),'Last frames do not match')

def assemble(width,path,revised,verify=False):
    inputs=set(revised.values())|{SOURCE[width],SOURCE[1920]}
    snapshot={f:signature(f) for f in inputs}
    v,a,prefixes=index(width,revised)
    head,seq,length=movie_index(width,v,a)
    if not verify:
        require(shutil.disk_usage(HERE).free>length+len(head),'Insufficient space for staged film')
        with path.open('xb',buffering=4*1024**2) as target:
            target.write(head)
            digests=transfer(seq,prefixes,target)
    else:digests=transfer(seq,prefixes)
    require(path.stat().st_size==length+len(head),'Truncated movie')
    print(f'{path.name} {path.stat().st_size/1e9:.3f} GB, checking joins + packets ...',flush=True)
    with ThreadPoolExecutor(2) as pool:
        check=pool.submit(check_packets,path,width,v,a,digests)
        check_joins(path,width,revised)
        check.result()
    require(snapshot=={f:signature(f) for f in inputs},'Source changed during assembly')
    print(f'PASS {width}: {END} frames, {END/60:.6f}s, unchanged music, I, III and VIII.',flush=True)

def release(width,verify):
    target=HERE/NAMES[width]
    revised=MASTERS if width==3840 else SMALL
    if width==1920:
        stale=[k for k in revised if not current(k)]
        require(not stale,'Missing or stale compact prints. Run --scale '+' '.join(stale))
    if verify:
        assemble(width,target if target.exists() else OUTPUTS/target.name,revised,True)
        return
    with tempfile.TemporaryDirectory(prefix='master-',dir=HERE) as tmp:
        file=Path(tmp)/target.name
        assemble(width,file,revised)
        os.replace(file,target)
        print(target,flush=True)

