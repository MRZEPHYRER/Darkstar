"""Timing, picture identity and score alignment for chapter VI. Run this again after pack.py."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess as sp
import numpy as np

HERE = Path(__file__).resolve().parent
OUTPUTS = HERE.parents[1] / 'outputs'
FIRST = OUTPUTS / 'Darkstar-I-II-III-IV-V-v2.mp4'
MASTER = HERE / 'VI-master.mp4'
COMPACT = HERE / 'VI-compact.mp4'
MUSIC = Path(r'C:\CloudMusic\Taishi - Darkstar.mp3')
FILES = tuple(HERE/name for name in ('Darkstar-VI-Unvoiced-4K.mp4', 'Darkstar-VI-Unvoiced.mp4', 'Darkstar-I-II-III-IV-V-VI.mp4'))
CUT, END, FPS, RATE, SCALE = 23399, 28408, 60, 44100, 15360
PRIOR_CUTS = (6704,11712,14216,20060)
STEP, SPF = SCALE//FPS, RATE//FPS
FF = ['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-xerror']

def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)

def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_data_hash',
                                      'sha256','-of','json',str(path)]))['streams']

def count(path):
    return int(next(s['nb_frames'] for s in probe(path) if s['codec_type']=='video'))

def check(path,n,width,silent=False,joined=False):
    streams = probe(path)
    expected = ['video'] if silent else ['video','audio']
    require([s['codec_type'] for s in streams]==expected, f'{path}: expected {expected}')
    v = streams[0]
    require((v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['color_space'])==
            ('h264',width,width*804//1920,'yuv420p','bt709'),f'{path}: video format or color tags')
    require(int(v['nb_frames'])==n and int(v['start_pts'])==0 and Fraction(v['avg_frame_rate'])==FPS
            and Fraction(v['time_base'])==Fraction(1,SCALE) and int(v['duration_ts'])==n*STEP,
            f'{path}: expected {n} x 1/{FPS} second, found {v["nb_frames"]} frames, {v["duration"]} s')
    table = sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                 'packet=pts,dts,duration,flags','-of','csv=p=0',str(path)],text=True)
    rows = [line.split(',') for line in table.splitlines() if line]
    require(len(rows)==n and 'K' in rows[0][3],f'{path}: packet count or missing first keyframe')
    shift = -int(rows[0][1])
    require(sorted(int(row[0]) for row in rows)==list(range(0,n*STEP,STEP)),f'{path}: PTS gap')
    require(all(int(row[1])==i*STEP-shift and int(row[2])==STEP for i,row in enumerate(rows)),
            f'{path}: DTS gap or non-uniform duration')
    if joined:
        for boundary in (*PRIOR_CUTS,CUT):
            require('K' in rows[boundary][3] and int(rows[boundary][0])==boundary*STEP,
                    f'chapter boundary at frame {boundary} is off-grid')
    if not silent:
        a=streams[1]
        require(a['codec_name']=='aac' and a['channels']==2 and int(a['sample_rate'])==RATE
                and int(a['start_pts'])==0 and a['time_base']=='1/44100' and int(a['duration_ts'])==n*SPF,
                f'{path}: expected exact stereo AAC duration {n*SPF} samples, got {a["duration_ts"]}')
    # Only pictures are copied from I–V. The old soundtrack is discarded.
    if not silent and path != FIRST:
        # The duration alone can hide alternating 1023/1025-sample packet deltas.
        samples = sp.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries',
                    'packet=pts,duration','-of','csv=p=0',str(path)],text=True)
        packets = [tuple(map(int,line.split(',')[:2])) for line in samples.splitlines() if line]
        expected = [(p,min(1024,n*SPF-p)) for p in range(-1024,n*SPF,1024)]
        require(packets == expected, f'{path}: AAC packet boundaries differ from source sample clock')
    print(f'{path.name}: {n} frames, exact PTS/DTS, {n/FPS:.6f} s, {path.stat().st_size/1e6:.2f} MB',flush=True)
    return shift,v['extradata_hash']

def hashes(path,mode):
    args=['-map','0:a:0' if mode=='audio' else '0:v:0','-c','copy']
    if mode=='slices':
        # Initial H.264 parameter sets can move on concat. Compare all picture bytes only.
        args+=['-bsf:v','h264_mp4toannexb,filter_units=pass_types=1-5']
    table=sp.check_output([*FF,'-i',str(path),*args,'-f','framehash','-hash','sha256','-'],text=True)
    rows=[r for r in table.splitlines() if r and not r.startswith('#')]
    if mode=='audio':
        # Include timestamps, priming, padding and packet side data.
        return [r for r in table.splitlines() if r.startswith(('#extradata','#tb'))]+rows
    return [r.split(',')[5].strip() for r in rows]

def decoded(path,start,n):
    data=sp.check_output([*FF,'-ss',f'{start/FPS:.9f}','-i',str(path),'-map','0:v:0',
                          '-frames:v',str(n),'-f','framehash','-hash','sha256','-'],text=True)
    rows=[r.split(',')[5].strip() for r in data.splitlines() if r and not r.startswith('#')]
    require(len(rows)==n,f'{path}: missing decoded frames from {start}')
    return rows

def sound(path,samples):
    raw=sp.check_output([*FF,'-i',str(path),'-map','0:a:0','-af',f'atrim=end_sample={samples}',
                         '-ar',str(RATE),'-ac','1','-f','f32le','-'])
    y=np.frombuffer(raw,dtype='<f4')
    require(len(y)==samples,f'{path}: short decoded audio')
    return y

def correlate_audio(file,ref,start,n,centers):
    audio=sound(file,n*SPF)
    half=min(RATE//2,len(audio)//4)
    nfft=1<<(4*half-1).bit_length()
    for f in sorted(set(centers)):
        center=max(half,min(len(audio)-half,(f-start)*SPF))
        lo=center-half
        x=ref[start*SPF+lo:start*SPF+lo+2*half].astype('d')
        y=audio[lo:lo+2*half].astype('d')
        a=np.fft.rfft(x,nfft)
        b=np.fft.rfft(y,nfft)
        cc=np.fft.irfft(a*b.conj(),nfft)
        lag=(int(cc.argmax())+nfft//2)%nfft-nfft//2
        corr=float(np.corrcoef(x,y)[0,1])
        print(f'  {file.name} @ {(start*SPF+center)/RATE:.6f} s: lag={lag} samples  r={corr:.6f}',flush=True)
        require(abs(lag)<=1 and corr>.97,f'{file.name}: soundtrack check failed at {f/FPS} s')

def verify(files=FILES, master=MASTER, compact=COMPACT):
    big,small,full=files
    n=count(master)
    end=CUT+n
    require(end==END,f'Chapter VI ends at frame {end}, expected {END}')
    check(big,n,3840)
    check(small,n,1920)
    check(full,end,1920,joined=True)
    a=hashes(big,'audio')
    require(len(a)>2 and a==hashes(small,'audio'),'standalone AAC packet or timing mismatch')
    print('Standalone AAC SHA-256 matches, including priming and end padding.',flush=True)
    for base,out in ((master,big),(compact,small)):
        frames=hashes(base,'video')
        require(len(frames)==n and hashes(out,'video')==frames,f'{out}: standalone video stream altered')
    head,tail=hashes(FIRST,'slices'),hashes(compact,'slices')
    require(len(head)==CUT and len(tail)==n and hashes(full,'slices')==head+tail,
            'combined film changed one or more coded picture slices')
    for boundary in PRIOR_CUTS:
        require(decoded(full,boundary-7,15)==decoded(FIRST,boundary-7,15),
                f'combined film changed decoded images near frame {boundary}')
    look=min(15,n)
    require(decoded(full,CUT-7,7+look)==decoded(FIRST,CUT-7,7)+decoded(compact,0,look),
            'decoded images at the join differ')
    require(decoded(full,end-look,look)==decoded(compact,n-look,look),'decoded final images differ')
    print('All picture payloads and decoded seam / tail images match their source frames.',flush=True)
    ref=sound(MUSIC,end*SPF)
    points=[CUT+31, *[CUT+n*k//6 for k in range(1,6)], end-2*FPS, end-40]
    correlate_audio(small,ref,CUT,n,points)
    correlate_audio(full,ref,0,end,[60,*PRIOR_CUTS,CUT,*points])
    print(f'PASS. Frames [{CUT}, {end}), chapter {n/FPS:.6f} s, combined {end/FPS:.6f} s.',flush=True)

if __name__=='__main__':
    verify()
