"""Build one silent print per revised chapter, independently of final assembly."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,os,time,subprocess as sp,tempfile

HERE=Path(__file__).resolve().parent
WORK=HERE.parent
OUTPUTS=WORK.parent/'outputs'
ORDER=['I','II','III','IV','V','VI','VII','VIII','IX']
BOUNDS=[0,6704,11712,14216,20060,23399,28408,33417,38425,39622]
SECTION={k:(a,b) for k,a,b in zip(ORDER,BOUNDS,BOUNDS[1:])}
N={k:b-a for k,(a,b) in SECTION.items()}
FOLDERS={'II':'revCuts','IV':'revIV','V':'rev56','VI':'rev56','VII':'revCuts','IX':'revEnd'}
MASTERS={k:WORK/folder/(k+'-master.mp4') for k,folder in FOLDERS.items()}
SMALL={k:HERE/(k+'-compact.mp4') for k in FOLDERS}
SETTINGS=['-map','0:v:0','-an','-map_metadata','-1','-map_chapters','-1',
    '-vf','scale=1920:804:flags=lanczos+accurate_rnd','-c:v','h264_nvenc',
    '-preset','p6','-tune','hq','-rc','vbr','-b:v','14200k','-maxrate','23M','-bufsize','30M',
    '-spatial-aq','1','-aq-strength','7','-rc-lookahead','26','-bf','3','-g','120',
    '-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
    '-color_range','tv','-video_track_timescale','15360','-movie_timescale','15360','-movflags','+faststart']

def require(flag,message):
    if not flag: raise RuntimeError(message)

def meta(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)],
                       stderr=sp.PIPE,timeout=30))['streams']

def valid(path,n,width,silent=True):
    streams=meta(path)
    v=streams[0]
    require(v['codec_type']=='video' and v['codec_name']=='h264' and v['width']==width and
        v['height']==width*804//1920 and v['color_space']=='bt709' and v['pix_fmt']=='yuv420p' and
        v['profile']=='High' and v['avg_frame_rate']=='60/1' and v['time_base']=='1/15360' and
        int(v['start_pts'])==0 and int(v['nb_frames'])==n and int(v['duration_ts'])==256*n,
        f'Invalid AVC format, length or timing in {path} (expected {n} frames at {width})')
    if silent: require(len(streams)==1,f'Not a silent master: {path}')
    return streams

def signature(path):
    s=path.stat()
    return [s.st_size,s.st_mtime_ns]

def stamp(k):
    return dict(master=signature(MASTERS[k]),small=signature(SMALL[k]),options=SETTINGS)

def current(k):
    try: return json.loads(SMALL[k].with_suffix('.json').read_text())==stamp(k)
    except (OSError,ValueError): return False

def render(k,source,target):
    valid(source,N[k],3840)
    print(f'[{k}] reducing {N[k]} frames to 1920x804',flush=True)
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-threads','8','-filter_threads','6','-i',
            str(source),*SETTINGS,'-n',str(target)],check=True)
    valid(target,N[k],1920)

def prepare(k):
    src,dest=MASTERS[k],SMALL[k]
    if current(k):return
    before=signature(src)
    with tempfile.TemporaryDirectory(dir=HERE,prefix=k+'-scale-') as tmp:
        tmp=Path(tmp)
        render(k,src,tmp/dest.name)
        require(before==signature(src),f'{src.name} changed during downscale. Rerun after rendering.')
        os.replace(tmp/dest.name,dest)
        (tmp/'src.json').write_text(json.dumps(stamp(k)),encoding='utf8')
        os.replace(tmp/'src.json',dest.with_suffix('.json'))
    print(f'[{k}] ready {dest.name}, {dest.stat().st_size/1e6:.1f} MB',flush=True)

def scale(keys,wait,jobs):
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        if not wait:
            list(pool.map(prepare,keys))
            return
        last={}
        active={}
        status=None
        while True:
            for k in list(active):
                if active[k].done():active.pop(k).result()
            waiting=[k for k in keys if k not in active and not current(k)]
            if not active and not waiting:break
            for k in waiting:
                if len(active)>=jobs:break
                p=MASTERS[k]
                try: size=signature(p)
                except OSError:continue
                if not size[0] or size!=last.get(k):
                    last[k]=size
                    continue
                try:valid(p,N[k],3840)
                except (OSError,sp.SubprocessError,KeyError,ValueError,RuntimeError):continue
                active[k]=pool.submit(prepare,k)
            todo=tuple(k for k in waiting if k not in active)
            if todo and status!=todo:print('Waiting for complete masters:',*todo,flush=True)
            status=todo
            time.sleep(2)
    print('All requested prints ready.',flush=True)

