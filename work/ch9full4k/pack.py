"""4K I–IX. Re-index the native AVC samples and single approved AAC soundtrack.

Run python -B work/ch9full4k/pack.py after the compact film is staged. This
writes just one new movie, in this directory. --prefix tests the I–VIII edit
with a temporary file. --verify audits an existing 4K movie.
"""
import sys, os, mmap, json, subprocess as sp, hashlib, argparse, tempfile
from struct import pack,unpack_from
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from itertools import groupby
from pathlib import Path
from collections import namedtuple

import pcm
from references import OUT,WORK,REF,BIG,CUTS
from media import require

HERE=Path(__file__).resolve().parent
END=39622
PATCH=6594
ENDPOINTS=[*CUTS,END]
PARTS=[*BIG,WORK/'ch9/IX-master.mp4']
TITLE='Darkstar-I-IX-4K.mp4'
SOUND='Darkstar-I-IX.mp4'
def find(p):
    return p if p.is_file() else OUT/p.name
def u(*a):
    return pack('>'+str(len(a))+'I',*a)
def box(kind,data):
    return u(len(data)+8)+kind+data
def boxes(blob):
    i=0
    while i<len(blob):
        n,t=unpack_from('>I4s',blob,i)
        require(8<=n<=len(blob)-i,'Bad MP4 box '+str(t))
        yield t,blob[i+8:i+n]
        i+=n
def child(data,*path):
    for key in path:
        data=next(x for t,x in boxes(data) if t==key)
    return data
def chunks(data,edits):
    return b''.join(box(*edits[t]) if t in edits else box(t,d) for t,d in boxes(data))
def header(path):
    with path.open('rb') as f:
        hd={}
        while len(hd)<2:
            n,t=unpack_from('>I4s',f.read(8))
            require(n>=8,'Unexpected source header')
            if t not in [b'ftyp',b'moov']:
                f.seek(n-8,1)
                continue
            hd[t]=f.read(n-8)
    return hd[b'ftyp'],hd[b'moov']
def avc(path):
    _,moov=header(path)
    stsd=child(moov,b'trak',b'mdia',b'minf',b'stbl',b'stsd')
    avc1=child(stsd[8:],b'avc1')
    return avc1[:78],avc1[78:]
def description(n,size):
    base,children=avc(PARTS[0])
    d=child(children,b'avcC')
    expected=b'\x01\x64\x00\x34\xff\xe1\x00\x2d'+pcm.SPS+b'\x01\x00\x04\x68\xeb\x8f\x2c'
    require(d.startswith(expected),'SPS/PPS mismatch')
    # Both picture parameter sets are in avcC. Keep avc1 sample syntax.
    ext=expected[:-7]+b'\x02'+expected[-6:]+pack('>H',len(pcm.PPS))+pcm.PPS+d[len(expected):]
    bitrate=round(size*8*60/n)
    children=chunks(children,{b'avcC':(b'avcC',ext),b'btrt':(b'btrt',u(15_000_000,max(120_000_000,bitrate),bitrate))})
    return u(0,1)+box(b'avc1',base+children)

Packet=namedtuple('Packet','src pos size pts dts duration key')
def packets(source):
    rows=sp.check_output(['ffprobe','-v','error','-show_entries','packet=stream_index,pts,dts,duration,size,pos,flags','-of','csv=p=0',str(source)],text=True)
    vv,aa=[],[]
    for line in rows.splitlines():
        if not line:continue
        f=line.split(',')
        j,pts,dts,dur,size,pos=map(int,f[:6])
        (vv,aa)[j].append(Packet(source,pos,size,pts,dts,dur,'K' in f[6]))
    return vv,aa

def verify_clock(v,n):
    require(len(v)==n and v[0].key and v[0].pts==0,'IDR or sample count error')
    require(all(z.dts==(i-3)*256 and z.duration==256 for i,z in enumerate(v)),'Incorrect DTS or sample duration')
    require(sorted(z.pts for z in v)==list(range(0,n*256,256)),'PTS discontinuity')

def section(i):
    source=PARTS[i]
    start,end=ENDPOINTS[i:i+2]
    v,_=packets(source)
    n=end-start
    require(child(avc(source)[1],b'avcC')==child(avc(PARTS[0])[1],b'avcC'),'Different AVC headers '+str(source))
    verify_clock(v,6704 if i==0 else n)
    if i==0:
        v=v[:PATCH]
        verify_clock(v,PATCH)
        picture=pcm.frame(source,PATCH)
        encoded=b''.join(u(len(nal))+nal for nal in pcm.picture(picture))
        v.append(Packet(None,0,len(encoded),PATCH*256,(PATCH-3)*256,256,True))
    else:
        encoded=None
    result=[z._replace(pts=z.pts+start*256,dts=z.dts+start*256) for z in v]
    print(f'{start:5d}..{end:5d} {source.name}',flush=True)
    return result,encoded

def layout(v,a):
    # A one-sample chunk table preserves exact interleaving. DTS is compared
    # in rational units to avoid any rounding on the sample clock.
    all_packets=sorted([(x.dts*44100,0,j,x) for j,x in enumerate(v)]+
                       [(x.dts*15360,1,j,x) for j,x in enumerate(a)])
    offsets=[[],[]]
    sequence=[]
    offset=0
    for _,track,_,p in all_packets:
        offsets[track].append(offset)
        sequence.append(p)
        offset+=p.size
    return sequence,offsets,offset

def template(ref,v,a):
    ftyp,moov=header(ref)
    seq,offsets,length=layout(v,a)
    desc=description(len(v),sum(p.size for p in v))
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
        require(set(tables).issubset(t for t,_ in boxes(stbl)),'Unexpected compact MP4 structure')
        minf=chunks(minf,{b'stbl':(b'stbl',chunks(stbl,tables))})
        edits={b'mdia':(b'mdia',chunks(mdia,{b'minf':(b'minf',minf)}))}
        if k==0:
            tkhd=child(track,b'tkhd')
            edits[b'tkhd']=(b'tkhd',tkhd[:-8]+u(3840<<16,1608<<16))
        return chunks(track,edits)
    def build(base):
        tracks=iter([0,1])
        data=b''.join(box(t,revise(d,next(tracks),base) if t==b'trak' else d) for t,d in boxes(moov))
        return box(b'ftyp',ftyp)+box(b'moov',data)+u(1)+b'mdat'+pack('>Q',length+16)
    head=build(len(build(0)))
    return head,seq

def transfer(seq,sources,encoded,target=None):
    digests=[]
    for p in seq:
        data=encoded if p.src is None else sources[p.src][p.pos:p.pos+p.size]
        require(len(data)==p.size,'Short MP4 sample')
        digests.append(hashlib.sha256(data).digest())
        if target is not None:target.write(data)
    return digests

def decode(source,at,n,hw=False):
    cmd=['ffmpeg','-nostdin','-v','error','-xerror','-threads','4']
    if hw: cmd+=['-hwaccel','cuda']
    data=sp.check_output([*cmd,'-ss',f'{at/60:.9f}','-i',str(source),'-map','0:v:0',
                          '-frames:v',str(n),'-pix_fmt','yuv420p','-f','framehash','-hash','sha256','-'],text=True)
    hashes=[s.split(',')[5].strip() for s in data.splitlines() if s and not s.startswith('#')]
    require(len(hashes)==n,'Short decode')
    return hashes

def seam(i,file):
    at=ENDPOINTS[i]
    before=decode(PARTS[i-1],at-ENDPOINTS[i-1]-5,5)
    after=decode(PARTS[i],0,5)
    require(decode(file,at-5,10)==before+after,f'Decoded seam mismatch at {at}')
    if i==1:
        require(decode(file,at-5,10,True)==before+after,'CUDA decode mismatch at inserted I_PCM')
        require(decode(file,at-1,6)==before[-1:]+after,'Direct IDR seek failed')
    print(f'4K decoded join at {at} matches',flush=True)

def mapped(stack,path):
    return stack.enter_context(mmap.mmap(stack.enter_context(path.open('rb')).fileno(),0,access=mmap.ACCESS_READ))
def compare(path,v,a,hashes):
    streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
    video,sound=streams
    require((video['width'],video['height'],video['avg_frame_rate'],video['time_base'],video['color_space'],video['profile'])==
            (3840,1608,'60/1','1/15360','bt709','High'),'Unexpected 4K format')
    require(sound['codec_name']=='aac' and sound['sample_rate']=='44100' and sound['channels']==2 and int(sound['duration_ts'])==len(v)*735,'Unexpected audio')
    actual_v,actual_a=packets(path)
    verify_clock(actual_v,len(v))
    require([z[2:] for z in v]==[z[2:] for z in actual_v],'Video timestamps or IDRs changed')
    require([z[2:] for z in a]==[z[2:] for z in actual_a],'AAC timestamps changed')
    seq,_,_=layout(actual_v,actual_a)
    with ExitStack() as stack:
        require(transfer(seq,{path:mapped(stack,path)},None)==hashes,'Packet bytes changed')
    print(f'All {len(v)} AVC and {len(a)} AAC samples, hashes and timestamps verified.',flush=True)
def run(path,ref,total,verify=False):
    n=ENDPOINTS[total]
    with ThreadPoolExecutor(max_workers=3) as pool:
        src=pool.submit(packets,ref)
        parts=list(pool.map(section,range(total)))
        compact,a=src.result()
    verify_clock(compact,n)
    v=sum((z[0] for z in parts),[])
    verify_clock(v,n)
    require(all(v[k].key and v[k].pts==256*k for k in ENDPOINTS[:total]),'IDRs off grid')
    head,seq=template(ref,v,a)
    with ExitStack() as stack:
        sources={f:mapped(stack,f) for f in PARTS[:total]+[ref]}
        output=None
        if not verify:
            output=stack.enter_context(path.open('xb',buffering=4*1024**2))
            output.write(head)
        hashes=transfer(seq,sources,parts[0][1],output)
    print(f'{path.name} {path.stat().st_size/1e9:.3f} GB. Verifying all samples and joins.',flush=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        encoded=pool.submit(compare,path,v,a,hashes)
        list(pool.map(lambda k:seam(k,path),range(1,total)))
        require(decode(path,0,4)==decode(PARTS[0],0,4),'Start mismatch')
        require(decode(path,n-5,5)==decode(PARTS[total-1],n-ENDPOINTS[total-1]-5,5),'End mismatch')
        encoded.result()
    print(f'PASS: {n} frames, {n/60:.6f}s. Original YUV including frame 6594 preserved.',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--prefix',action='store_true')
    args=parser.parse_args()
    target=HERE/TITLE
    ref=find(WORK/'ch9release'/SOUND)
    if args.verify:
        run(find(target),ref,len(PARTS),True)
    else:
        if not args.prefix and target.exists():
            raise FileExistsError(f'{target} already exists. Use --verify to check it.')
        with tempfile.TemporaryDirectory(prefix='stage-',dir=HERE) as temporary:
            path=Path(temporary)/TITLE
            if args.prefix:
                run(path,REF,len(PARTS)-1)
            else:
                run(path,ref,len(PARTS))
                path.rename(target)
                print(target)

