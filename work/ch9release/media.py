"""Chapter IX media operations. The music clock runs from the MP3's first decoded sample."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess as sp
import numpy as np

HERE = Path(__file__).resolve().parent
OUTPUTS = HERE.parents[1] / 'outputs'
FIRST = OUTPUTS / 'Darkstar-I-II-III-IV-V-VI-VII-VIII-v2.mp4'
MUSIC = Path(r'C:\CloudMusic\Taishi - Darkstar.mp3')
FPS, RATE, SCALE = 60, 44100, 15360
SPF = RATE//FPS
SOURCE_SAMPLES = 29121876
FF = ['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-xerror']

def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)

def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_data_hash',
                                      'sha256','-of','json',str(path)]))['streams']

def count(path):
    return int(next(s['nb_frames'] for s in probe(path) if s['codec_type']=='video'))

def check(path,n,width,silent=False,cuts=()):
    streams = probe(path)
    expected = ['video'] if silent else ['video','audio']
    require([s['codec_type'] for s in streams]==expected, f'{path}: expected {expected}')
    v = streams[0]
    require((v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['color_space'])==
            ('h264',width,width*804//1920,'yuv420p','bt709'),f'{path}: video format or color tags')
    base = Fraction(v['time_base'])
    step = Fraction(1,FPS)/base
    require(step.denominator==1 and (silent or base==Fraction(1,SCALE)),f'{path}: invalid time base {base}')
    step=int(step)
    require(int(v['nb_frames'])==n and int(v['start_pts'])==0 and Fraction(v['avg_frame_rate'])==FPS
            and int(v['duration_ts'])==n*step,
            f'{path}: expected {n} x 1/{FPS} second, found {v["nb_frames"]} frames, {v["duration"]} s')
    table = sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                 'packet=pts,dts,duration,flags','-of','csv=p=0',str(path)],text=True)
    rows = [line.split(',') for line in table.splitlines() if line]
    require(len(rows)==n and 'K' in rows[0][3],f'{path}: packet count or missing first keyframe')
    shift = -int(rows[0][1])
    require(sorted(int(row[0]) for row in rows)==list(range(0,n*step,step)),f'{path}: PTS gap')
    require(all(int(row[1])==i*step-shift and int(row[2])==step for i,row in enumerate(rows)),
            f'{path}: DTS gap or non-uniform duration')
    if cuts:
        for boundary in cuts:
            require('K' in rows[boundary][3] and int(rows[boundary][0])==boundary*step,
                    f'chapter boundary at frame {boundary} is off-grid')
    if not silent:
        a=streams[1]
        require(a['codec_name']=='aac' and a['channels']==2 and int(a['sample_rate'])==RATE
                and int(a['start_pts'])==0 and a['time_base']=='1/44100' and int(a['duration_ts'])==n*SPF,
                f'{path}: expected exact stereo AAC duration {n*SPF} samples, got {a["duration_ts"]}')
        # The duration alone can hide alternating 1023/1025-sample packet deltas.
        samples = sp.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries',
                    'packet=pts,duration','-of','csv=p=0',str(path)],text=True)
        packets = [tuple(map(int,line.split(',')[:2])) for line in samples.splitlines() if line]
        expected = [(p,min(1024,n*SPF-p)) for p in range(-1024,n*SPF,1024)]
        require(packets == expected, f'{path}: AAC packet boundaries differ from source sample clock')
    print(f'{path.name}: {n} frames, exact PTS/DTS, {n/FPS:.6f} s, {path.stat().st_size/1e6:.2f} MB',flush=True)
    return shift,v['extradata_hash']

def hashes(path,mode,limit=None):
    args=['-map','0:a:0' if mode=='audio' else '0:v:0','-c','copy']
    if mode=='slices':
        # Initial H.264 parameter sets can move on concat. Compare all picture bytes only.
        args+=['-bsf:v','h264_mp4toannexb,filter_units=pass_types=1-5']
    if limit is not None:
        args+=['-frames:v',str(limit)]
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

def music_reference(end):
    # Decode the entire original. The last 60 Hz picture straddles EOF.
    raw=sp.check_output([*FF,'-i',str(MUSIC),'-map','0:a:0','-ar',str(RATE),
                         '-ac','1','-f','f32le','-'])
    music=np.frombuffer(raw,dtype='<f4')
    require(len(music)==SOURCE_SAMPLES,f'Soundtrack length changed to {len(music)} samples')
    pad=end*SPF-len(music)
    require(0<=pad<SPF,f'Incompatible end frame with pad of {pad} samples')
    print(f'MP3 decoded to {len(music)} samples. Completing final picture with {pad} silent samples.')
    return np.pad(music,(0,pad))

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
    # No pitched content in the last 5 s. Cross-correlation of the low-level
    # source noise would be meaningless. Instead check for spurious tail sounds.
    require(float(np.max(np.abs(audio[-5*RATE:])))<.0005,f'{file.name}: unexpected signal in quiet tail')

FADE_IN=round(.002*RATE)

def run(*args):
    sp.run([*FF,'-y',*map(str,args)],check=True)

def soundtrack(start,end):
    # No end fade or respeed. Only the standalone and preview need a 2 ms
    # ramp from silence at their openings. The feature plays straight through.
    length=(end-start)*SPF
    require(0<=start*SPF<SOURCE_SAMPLES<=end*SPF<SOURCE_SAMPLES+SPF,'Invalid audio interval')
    filters=[f'atrim=start_sample={start*SPF}',f'asettb=1/{RATE}','asetpts=N']
    if start:
        filters.append(f'afade=t=in:ss=0:ns={FADE_IN}')
    filters.append(f'apad=whole_len={length}')
    return ['-af',','.join(filters),'-ar',RATE,'-ac','2','-c:a','aac','-b:a','320k']

def compact(master,target,start=0):
    run('-threads','8','-filter_threads','6','-ss',f'{start/FPS:.9f}','-i',master,'-map','0:v:0','-an',
        '-map_metadata','-1','-map_chapters','-1',
        '-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','h264_nvenc',
        '-preset','p6','-tune','hq','-rc','vbr','-b:v','10200k','-maxrate','19M',
        '-bufsize','24M','-spatial-aq','1','-aq-strength','7','-rc-lookahead','26',
        '-bf','3','-g','120','-profile:v','high','-colorspace','bt709',
        '-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
        '-video_track_timescale',SCALE,'-movie_timescale',SCALE,'-movflags','+faststart',target)

