"""Chapter I + II: a closed-GOP stream-copy splice on the original audio timeline.
From the project root run: python work/ch2join/join.py
"""
from pathlib import Path
import argparse, json, os, subprocess as sp, tempfile
from fractions import Fraction
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
FIRST=ROOT/'outputs/Darkstar-I-Silver-v2.mp4'
SECOND=ROOT/'work/ch2/bridge-and-II.mp4'
MUSIC=Path(r'C:\CloudMusic\Taishi - Darkstar.mp3')
FPS, RATE, SCALE=60,44100,15360
STEP=SCALE//FPS
CUT, TOTAL=6595,11712
END=TOTAL*RATE//FPS
LAST=round(.018*RATE)
FF=['ffmpeg','-hide_banner','-loglevel','error','-xerror','-nostdin','-y']

def ff(*args, read=False):
    cmd=[*FF,*map(str,args)]
    if read: return sp.check_output(cmd)
    sp.run(cmd,check=True)

def require(cond,msg):
    if not cond: raise RuntimeError(msg)

def meta(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_data_hash','sha256','-of','json',str(file)]))['streams']

def packet_check(path,n,expected_delay=None):
    s=next(v for v in meta(path) if v['codec_type']=='video')
    require((s['codec_name'],s['width'],s['height'],s['pix_fmt'])==('h264',1920,804,'yuv420p'),(path,s))
    require(Fraction(s['avg_frame_rate'])==FPS and Fraction(s['time_base'])==Fraction(1,SCALE),(path,s))
    require(int(s['nb_frames'])==n and int(s['duration_ts'])==n*STEP,(path,s))
    rows=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,dts,duration,flags','-of','json',str(path)]))['packets']
    require(len(rows)==n and 'K' in rows[0]['flags'],'wrong packet count or first packet not IDR')
    delay=-int(rows[0]['dts'])
    require(sorted(int(q['pts']) for q in rows)==list(range(0,n*STEP,STEP)),'non-continuous presentation timestamps')
    require(all(int(q['dts'])==i*STEP-delay and int(q['duration'])==STEP for i,q in enumerate(rows)),'non-continuous decode timestamps')
    require(expected_delay is None or expected_delay==delay,('wrong reorder delay',delay,expected_delay))
    if n==TOTAL:
        require('K' in rows[CUT]['flags'] and int(rows[CUT]['pts'])==CUT*STEP,'bridge is not at exact presentation frame')
    print(path.name, n, 'packets, exact CFR 60 PTS/DTS, reorder delay',delay/STEP,flush=True)
    return delay,s.get('extradata_hash')

def hashes(file,start,n):
    rows=ff('-ss',f'{start/FPS:.9f}','-i',file,'-map','0:v:0','-frames:v',n,'-f','framehash','-hash','sha256','-',read=True).decode().splitlines()
    values=[line.split(',')[5].strip() for line in rows if line and not line.startswith('#')]
    require(len(values)==n,('frame slice',file,start,n))
    return values

def verify_sound(video):
    s=next(x for x in meta(video) if x['codec_type']=='audio')
    require(s['codec_name']=='aac' and s['channels']==2 and int(s['sample_rate'])==RATE and int(s['start_pts'])==0,(video,s))
    require(int(s['duration_ts'])==END and Fraction(s['time_base'])==Fraction(1,RATE),(video,s))
    def sound(path):
        return np.frombuffer(ff('-i',path,'-map','0:a:0','-t','195.2','-ac','1','-ar',RATE,'-f','f32le','-',read=True),'<f4')
    orig,decoded=sound(MUSIC),sound(video)
    for f in (60,CUT,6704,TOTAL-40):
        mid=f*RATE//FPS
        sl=slice(mid-RATE//2,mid+RATE//2)
        x,y=orig[sl].astype('d'),decoded[sl].astype('d')
        cross=np.fft.irfft(np.fft.rfft(x,131072)*np.fft.rfft(y,131072).conj(),131072)
        delay=(int(cross.argmax())+65536)%131072-65536
        corr=np.corrcoef(x,y)[0,1]
        print(f'Audio {f/FPS:.6f} s: lag {delay} samples, correlation {corr:.6f}',flush=True)
        require(abs(delay)<=1 and corr>.97,'Audio discontinuity or timing error')

def run(second, target):
    for f in FIRST,second,MUSIC:
        if not f.is_file(): raise FileNotFoundError(f)
    with tempfile.TemporaryDirectory(dir=HERE,prefix='splice-') as folder:
        t=Path(folder)
        head,tail,mux=t/'head.mp4',t/'tail.mp4',t/'combined.mp4'
        def demux(src,dst,count=None,shift=0):
            params=['-frames:v',str(count)] if count else []
            if shift: params+=['-bsf:v',f'setts=dts=DTS+({shift})']
            ff('-i',src,'-map','0:v:0','-map_metadata','-1','-c:v','copy',*params,
               '-video_track_timescale',SCALE,'-movie_timescale',SCALE,'-avoid_negative_ts','disabled',dst)
        # The actual I v2 starts a fresh GOP on packet 6595. The PTS set of the
        # first 6595 decode-order packets is exactly 0..6594, checked below.
        demux(FIRST,head,CUT)
        demux(second,tail)
        d1,sps1=packet_check(head,CUT)
        d2,sps2=packet_check(tail,TOTAL-CUT)
        if d1!=d2:
            aligned=t/'tail-dts.mp4'
            demux(tail,aligned,shift=d2-d1)
            tail=aligned
            _,sps2=packet_check(tail,TOTAL-CUT,d1)
        manifest=t/'chapters.ffconcat'
        manifest.write_text('ffconcat version 1.0\nfile head.mp4\nduration %.9f\nfile %s\n'%(CUT/FPS,tail.name),encoding='ascii')
        # Keep original AVC packet bytes when SPS/PPS agree. Otherwise let the
        # demuxer inject the proper headers at each IDR without transcoding.
        convert='0' if sps1 and sps1==sps2 else '1'
        print('SPS/PPS match:',convert=='0',flush=True)
        ff('-f','concat','-auto_convert',convert,'-i',manifest,'-i',MUSIC,
           '-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1',
           '-c:v','copy','-video_track_timescale',SCALE,'-avoid_negative_ts','disabled',
           '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
           '-af',f'atrim=end_sample={END},asetpts=N/SR/TB,afade=t=out:ss={END-LAST}:ns={LAST}',
           '-ar',RATE,'-ac','2','-c:a','aac','-b:a','320k',
           '-metadata','title=Darkstar   /   I + II','-metadata','comment=Music by Taishi - Darkstar | 00:00.000 - 03:15.200',
           '-movflags','+faststart',mux)
        packet_check(mux,TOTAL,d1)
        boundary=hashes(FIRST,CUT-7,7)+hashes(second,0,15)
        require(hashes(mux,CUT-7,22)==boundary,'decoded frames at join differ from inputs')
        require(hashes(mux,TOTAL-12,12)==hashes(second,TOTAL-CUT-12,12),'last decoded frames differ')
        print('Boundary and final decoded frame SHA-256 matched both inputs',flush=True)
        verify_sound(mux)
        os.replace(mux, target)
        print('PASS:',target,target.stat().st_size,flush=True)

if __name__=='__main__':
    pars=argparse.ArgumentParser(description=__doc__)
    pars.add_argument('--bridge',type=Path,default=SECOND,help='override second input for a local test, outputs test-joined.mp4')
    a=pars.parse_args()
    run(a.bridge.resolve(),HERE/('Darkstar-I-II.mp4' if a.bridge.resolve()==SECOND else 'test-joined.mp4'))
