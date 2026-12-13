"""Checks for the third-chapter revision. Run verify.py by itself to recheck staging."""
from __future__ import annotations
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess as sp

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'outputs'
FIRST = OUT / 'Darkstar-I-II.mp4'
MASTER = HERE / 'III-master.mp4'
COMPACT = HERE / 'III-compact.mp4'
OLD = (OUT / 'Darkstar-III-Human-4K.mp4', OUT / 'Darkstar-III-Human.mp4',
       OUT / 'Darkstar-I-II-III.mp4')
NEW = (HERE / 'Darkstar-III-Human-v2-4K.mp4', HERE / 'Darkstar-III-Human-v2.mp4',
       HERE / 'Darkstar-I-II-III-v2.mp4')
CUT, TOTAL, FPS, SCALE = 11712, 14216, 60, 15360
COUNT, STEP = TOTAL - CUT, SCALE // FPS
FF = ['ffmpeg', '-v', 'error', '-xerror', '-nostdin', '-hide_banner']

def need(ok, error):
    if not ok:
        raise RuntimeError(error)

def probe(path):
    doc = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_data_hash',
                                      'sha256', '-of', 'json', str(path)]))
    return doc['streams']

def check(path, n, width, mute=False, join=False):
    streams = probe(path)
    expected = ['video'] if mute else ['video','audio']
    need([s['codec_type'] for s in streams] == expected, f'Track layout: {path}')
    v = streams[0]
    need((v['codec_name'], v['width'],v['height'],v['pix_fmt'],v['color_space']) ==
         ('h264',width,width*804//1920,'yuv420p','bt709'), f'Format or color tags: {path}')
    need(int(v['nb_frames']) == n and int(v['start_pts']) == 0 and
         Fraction(v['avg_frame_rate']) == FPS and Fraction(v['time_base']) == Fraction(1,SCALE) and
         int(v['duration_ts']) == n*STEP, f'Frame count or length: {path}')
    table = sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                             'packet=pts,dts,duration,flags','-of','csv=p=0',str(path)], text=True)
    rows = [row.split(',') for row in table.splitlines() if row]
    need(len(rows)==n and 'K' in rows[0][3], f'No initial IDR or bad packet count: {path}')
    delay = -int(rows[0][1])
    need(sorted(int(row[0]) for row in rows) == list(range(0,n*STEP,STEP)), f'PTS gap: {path}')
    need(all(int(row[1])==i*STEP-delay and int(row[2])==STEP for i,row in enumerate(rows)),
         f'DTS gap or non-uniform duration: {path}')
    if join:
        need('K' in rows[CUT][3] and int(rows[CUT][0])==CUT*STEP, 'Chapter III entry is not exact')
    if not mute:
        a=streams[1]
        need(a['codec_name']=='aac' and a['channels']==2 and a['time_base']=='1/44100' and
             int(a['start_pts'])==0 and int(a['duration_ts'])==n*735, f'Soundtrack length: {path}')
    print(path.name, n, 'frames, exact 60 fps PTS/DTS,', f'{path.stat().st_size/1e6:.2f} MB',flush=True)
    return delay,v['extradata_hash']

def packet_hashes(path, mode):
    args=['-map','0:a:0' if mode=='audio' else '0:v:0','-c','copy']
    if mode=='slices':
        # AVC parameter sets may be rewritten on a concat. Isolate all coded picture bytes.
        args+=['-bsf:v','h264_mp4toannexb,filter_units=pass_types=1-5']
    data=sp.check_output([*FF,'-i',str(path),*args,'-f','framehash','-hash','sha256','-'],text=True)
    rows=[r for r in data.splitlines() if r and not r.startswith('#')]
    if mode=='audio':
        # Include packet timestamps, duration, all payload bytes, edit/skip side data,
        # time base and codec configuration. Compare against the corresponding v1 file.
        return [r for r in data.splitlines() if r.startswith(('#extradata','#tb'))] + rows
    return [r.split(',')[5].strip() for r in rows]

def decoded(path, start, count):
    data=sp.check_output([*FF,'-ss',f'{start/FPS:.9f}','-i',str(path),'-map','0:v:0',
                          '-frames:v',str(count),'-f','framehash','-hash','sha256','-'],text=True)
    rows=[r.split(',')[5].strip() for r in data.splitlines() if r and not r.startswith('#')]
    need(len(rows)==count, f'Missing decoded frames: {path}, start {start}')
    return rows

def verify(products=NEW, master=MASTER, compact=COMPACT):
    big,small,full=products
    for output,source,n,width in zip(products,OLD,(COUNT,COUNT,TOTAL),(3840,1920,1920)):
        check(output,n,width,join=(n==TOTAL))
        old_audio=packet_hashes(source,'audio')
        need(len(old_audio)>1000 and packet_hashes(output,'audio')==old_audio,
             f'AAC payload, timing or priming mismatch: {output}')
        print('AAC packet SHA256 and timings match',source.name,flush=True)
    for output,source in ((big,master),(small,compact)):
        packets=packet_hashes(source,'video')
        need(len(packets)==COUNT and packet_hashes(output,'video')==packets,
             f'Standalone AVC payload mismatch: {output}')
    head,tail=packet_hashes(FIRST,'slices'),packet_hashes(compact,'slices')
    need(len(head)==CUT and len(tail)==COUNT and packet_hashes(full,'slices')==head+tail,
         'Joined video has changed coded picture data')
    need(decoded(full,CUT-7,22)==decoded(FIRST,CUT-7,7)+decoded(compact,0,15),
         'Decoded transition differs from sources')
    need(decoded(full,TOTAL-12,12)==decoded(compact,COUNT-12,12),'Final decoded frames differ')
    print('PASS. Both standalones copied exactly. All 14216 joined picture hashes and decoded seam/tail match.',flush=True)

if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--reference',action='store_true',help='read-only diagnostic on the original three exports and their source clips')
    args=ap.parse_args()
    if args.reference:
        verify(OLD,HERE.parent/'ch3/III-master.mp4',HERE.parent/'ch3/III-compact.mp4')
    else:
        verify()
