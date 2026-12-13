"""Audit the encoded Chapter I grade. Usage: python work/verify_grade.py outputs/NAME.mp4"""
from pathlib import Path
import sys
import argparse
import hashlib
import math
import json
import subprocess as sp

REF=Path(__file__).resolve().parents[1]/'outputs'/'Darkstar-I-Silence.mp4'
FF=['ffmpeg','-hide_banner','-v','error','-xerror','-nostdin']
def packets(p):
    text=sp.check_output([*FF,'-i',str(p),'-map','0:a:0','-c:a','copy','-f','framehash','-hash','sha256','-'],text=True)
    # Raw packet hash and timings, without muxer metadata or optional side-data.
    return [tuple(t.strip() for t in row.split(',')[1:6]) for row in text.splitlines() if row and row[0]!='#']

def scan(p):
    # Compare each decoded U/V sample against exactly 128. An infinite per-plane PSNR
    # is an exact match (even one off-by-one sample would give a finite value).
    filt='[0:v:0]split[orig][a];[a]lutyuv=u=128:v=128[gray];[orig][gray]psnr=stats_file=-[test]'
    text=sp.check_output([*FF,'-filter_complex_threads','5','-i',str(p),'-filter_complex',filt,'-map','[test]','-fps_mode','passthrough','-f','null','-'],text=True)
    out=[]
    for row in text.splitlines():
        fields=dict(k.split(':') for k in row.strip().split())
        assert int(fields['n'])==len(out)+1
        u,v=(float(fields['psnr_'+c]) for c in 'uv')
        out.append((255*10**(-u/20),255*10**(-v/20)))
    return out

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('video',type=Path)
    ap.add_argument('--cut',type=int,default=3417,help='first frame that may have color, zero-based')
    ap.add_argument('--reference',type=Path,default=REF)
    args=ap.parse_args()
    v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,pix_fmt,avg_frame_rate,nb_frames,duration','-of','json',str(args.video)]))['streams'][0]
    print(v,flush=True)
    if v['pix_fmt']!='yuv420p':raise ValueError('Expected 8-bit 4:2:0')
    a,b=packets(args.video),packets(args.reference)
    same=bool(a) and a==b
    print('audio AAC packet SHA256 and PTS/DTS/duration match',same,'packets',len(a),'reference',len(b),flush=True)
    if not same: print('equal raw AAC payloads', [q[-1] for q in a]==[q[-1] for q in b])
    frames=scan(args.video)
    print('decoded frames',len(frames))
    cut=args.cut
    if not 0<cut<len(frames): raise ValueError('cut outside clip')
    active=[i for i,d in enumerate(frames) if d!=(0.,0.)]
    before=[i for i in active if i<cut]
    after=[i for i in active if i>=cut]
    for s,e in [(0,cut),(cut,len(frames))]:
        pairs=frames[s:e]
        rms=[math.sqrt(sum(x[j]**2 for x in pairs)/len(pairs)) for j in range(2)]
        print(f'frames {s}..{e-1} U/V rms deviation from 128 = {rms[0]:.6f} / {rms[1]:.6f}, worst plane frame rms = {max(max(x) for x in pairs):.6f}')
    print('before: nonneutral frames',len(before),before[:6])
    print('after: frames with color',len(after),'first 0-based frame',after[0] if after else None,'time in seconds',round(after[0]/60,5) if after else None)
    ok=same and len(frames)==6704 and v['avg_frame_rate']=='60/1' and not before and bool(after)
    print('PASS' if ok else 'FAIL')
    return int(not ok)
if __name__=='__main__':
    sys.exit(main())
