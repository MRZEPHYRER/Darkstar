"""Join I+II to III with a continuous soundtrack and optional MP4 chapter markers.

From the project root run python work/ch3join/join.py after rendering III-compact.mp4.
No source media is modified. The output is only installed after timestamp, frame,
marker and audio checks pass. An overriding --third writes test-joined.mp4 instead.
"""
from pathlib import Path
import argparse, json, os, subprocess as sp, tempfile
from fractions import Fraction
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
FIRST=ROOT/'outputs/Darkstar-I-II.mp4'
THIRD=ROOT/'work/ch3/III-compact.mp4'
MUSIC=Path(r'C:\CloudMusic\Taishi - Darkstar.mp3')
FPS, RATE, SCALE=60,44100,15360
STEP=SCALE//FPS
CH2, CUT=6704,11712
FADE=round(.018*RATE)
FF=['ffmpeg','-hide_banner','-loglevel','error','-xerror','-nostdin','-y']

def ff(*args, read=False):
    cmd=[*FF,*map(str,args)]
    if read: return sp.check_output(cmd)
    sp.run(cmd,check=True)

def require(cond,msg):
    if not cond: raise RuntimeError(msg)

def probe(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters',
                                        '-show_data_hash','sha256','-of','json',str(file)]))

def stream(file,kind):
    return next(v for v in probe(file)['streams'] if v['codec_type']==kind)

def packet_check(path,n,expected_delay=None,joined=False):
    s=stream(path,'video')
    require((s['codec_name'],s['width'],s['height'],s['pix_fmt'])==('h264',1920,804,'yuv420p'),(path,s))
    require(Fraction(s['avg_frame_rate'])==FPS and Fraction(s['time_base'])==Fraction(1,SCALE),(path,s))
    require(int(s['nb_frames'])==n and int(s['duration_ts'])==n*STEP,(path,s))
    rows=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                                      'packet=pts,dts,duration,flags','-of','json',str(path)]))['packets']
    require(len(rows)==n and 'K' in rows[0]['flags'],'wrong packet count or first packet not IDR')
    delay=-int(rows[0]['dts'])
    require(sorted(int(q['pts']) for q in rows)==list(range(0,n*STEP,STEP)),'non-continuous presentation timestamps')
    require(all(int(q['dts'])==i*STEP-delay and int(q['duration'])==STEP for i,q in enumerate(rows)),'non-continuous decode timestamps')
    require(expected_delay is None or expected_delay==delay,('wrong reorder delay',delay,expected_delay))
    if joined:
        require('K' in rows[CUT]['flags'] and int(rows[CUT]['pts'])==CUT*STEP,'III is not at exact presentation frame')
    print(path.name,n,'packets, exact CFR 60 PTS/DTS, reorder delay',delay/STEP,flush=True)
    return delay,s.get('extradata_hash')

def hashes(file,start,n):
    rows=ff('-ss',f'{start/FPS:.9f}','-i',file,'-map','0:v:0','-frames:v',n,
            '-f','framehash','-hash','sha256','-',read=True).decode().splitlines()
    values=[line.split(',')[5].strip() for line in rows if line and not line.startswith('#')]
    require(len(values)==n,('frame slice',file,start,n))
    return values

def verify_sound(video,total):
    end=total*RATE//FPS
    s=stream(video,'audio')
    require(s['codec_name']=='aac' and s['channels']==2 and int(s['sample_rate'])==RATE and int(s['start_pts'])==0,(video,s))
    require(int(s['duration_ts'])==end and Fraction(s['time_base'])==Fraction(1,RATE),(video,s))
    print('Audio samples',end,'duration',f'{end/RATE:.6f}',flush=True)
    def sound(path):
        return np.frombuffer(ff('-i',path,'-map','0:a:0','-af',f'atrim=end_sample={end}',
                                '-ac','1','-ar',RATE,'-f','f32le','-',read=True),'<f4')
    orig,decoded=sound(MUSIC),sound(video)
    require(len(orig)==len(decoded)==end,'decoded audio sample count mismatch')
    for f in (60,CH2,CUT,total-40):
        mid=f*RATE//FPS
        sl=slice(mid-RATE//2,mid+RATE//2)
        x,y=orig[sl].astype('d'),decoded[sl].astype('d')
        cross=np.fft.irfft(np.fft.rfft(x,131072)*np.fft.rfft(y,131072).conj(),131072)
        delay=(int(cross.argmax())+65536)%131072-65536
        corr=np.corrcoef(x,y)[0,1]
        print(f'Audio {f/FPS:.6f} s: lag {delay} samples, correlation {corr:.6f}',flush=True)
        require(abs(delay)<=1 and corr>.97,'Audio discontinuity or timing error')

def markers(total,title):
    return [(0,CH2,'I · 沉默的天体'),(CH2,CUT,'II · 信号'),(CUT,total,'III · '+title)]

def ffmeta(file,entries):
    lines=[';FFMETADATA1']
    for start,end,name in entries:
        clean=''.join(('\\' if c in '\\;#=' else '')+c for c in name.replace('\n',' ').replace('\r',' '))
        lines+=['[CHAPTER]',f'TIMEBASE=1/{FPS}',f'START={start}',f'END={end}',f'title={clean}']
    file.write_text('\n'.join(lines)+'\n',encoding='utf-8')

def check_markers(file,entries):
    probe_data=probe(file)
    streams=probe_data['streams']
    require([s['codec_type'] for s in streams if s['codec_type']!='data']==['video','audio'],'unexpected streams')
    chapters=probe_data['chapters']
    require(len(chapters)==len(entries),'wrong chapter count')
    for s,(start,end,title) in zip(chapters,entries):
        unit=Fraction(s['time_base'])
        # Exact checks use integer ticks rather than rounded text times.
        require(int(s['start'])*unit==Fraction(start,FPS),'chapter start mismatch')
        require(int(s['end'])*unit==Fraction(end,FPS),'chapter end mismatch')
        require(s['tags']['title']==title,'chapter title mismatch')
    print('Chapter markers:',[s['start_time'] for s in chapters],flush=True)

def run(third,target,title,with_chapters):
    for f in FIRST,third,MUSIC:
        if not f.is_file(): raise FileNotFoundError(f)
    tail_count=int(stream(third,'video')['nb_frames'])
    total=CUT+tail_count
    end=total*RATE//FPS
    entries=markers(total,title) if with_chapters else []
    with tempfile.TemporaryDirectory(dir=HERE,prefix='splice-') as folder:
        t=Path(folder)
        head,tail,mux=t/'head.mp4',t/'tail.mp4',t/'combined.mp4'
        def demux(src,dst,shift=0):
            params=['-bsf:v',f'setts=dts=DTS+({shift})'] if shift else []
            ff('-i',src,'-map','0:v:0','-map_metadata','-1','-map_chapters','-1','-c:v','copy',*params,
               '-video_track_timescale',SCALE,'-movie_timescale',SCALE,'-avoid_negative_ts','disabled',dst)
        demux(FIRST,head)
        demux(third,tail)
        d1,sps1=packet_check(head,CUT)
        d2,sps2=packet_check(tail,tail_count)
        if d1!=d2:
            aligned=t/'tail-dts.mp4'
            demux(tail,aligned,shift=d2-d1)
            tail=aligned
            _,sps2=packet_check(tail,tail_count,d1)
        manifest=t/'chapters.ffconcat'
        manifest.write_text('ffconcat version 1.0\nfile head.mp4\nduration %.9f\nfile %s\n'%(CUT/FPS,tail.name),encoding='ascii')
        # Keep original AVC packet bytes when SPS/PPS agree. Otherwise inject
        # stream-specific H.264 parameter sets at IDRs without transcoding.
        convert='0' if sps1 and sps1==sps2 else '1'
        print('SPS/PPS match:',convert=='0',flush=True)
        chapter_args=[]
        if entries:
            index=t/'chapters.ffmeta'
            ffmeta(index,entries)
            chapter_args=['-f','ffmetadata','-i',index]
        ff('-f','concat','-auto_convert',convert,'-i',manifest,'-i',MUSIC,*chapter_args,
           '-map','0:v:0','-map','1:a:0','-map_metadata:g','-1','-map_chapters','2' if entries else '-1',
           '-c:v','copy','-video_track_timescale',SCALE,'-movie_timescale',SCALE,'-avoid_negative_ts','disabled',
           '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
           '-af',f'atrim=end_sample={end},asetpts=N/SR/TB,afade=t=out:ss={end-FADE}:ns={FADE}',
           '-ar',RATE,'-ac','2','-c:a','aac','-b:a','320k',
           '-metadata','title=Darkstar   /   I + II + III','-metadata','comment=Music by Taishi - Darkstar',
           '-movflags','+faststart',mux)
        packet_check(mux,total,d1,joined=True)
        check_markers(mux,entries)
        boundary=hashes(FIRST,CUT-7,7)+hashes(third,0,15)
        require(hashes(mux,CUT-7,22)==boundary,'decoded frames at join differ from inputs')
        require(hashes(mux,CH2-7,22)==hashes(FIRST,CH2-7,22),'I/II boundary changed')
        require(hashes(mux,total-12,12)==hashes(third,tail_count-12,12),'last decoded frames differ')
        print('Both boundaries and final decoded frame SHA-256 matched inputs',flush=True)
        verify_sound(mux,total)
        os.replace(mux,target)
        print('PASS:',target,target.stat().st_size,flush=True)

if __name__=='__main__':
    pars=argparse.ArgumentParser(description=__doc__)
    pars.add_argument('--third',type=Path,default=THIRD,help='test with a substitute clip, outputs test-joined.mp4')
    pars.add_argument('--title3',default='人类',help='chapter III name, without the Roman numeral')
    pars.add_argument('--chapters',action='store_true',help='include native MP4 chapter markers')
    a=pars.parse_args()
    run(a.third.resolve(),HERE/('Darkstar-I-II-III.mp4' if a.third.resolve()==THIRD else 'test-joined.mp4'),a.title3,a.chapters)
