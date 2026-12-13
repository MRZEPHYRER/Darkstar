"""Confirm the chosen 4K cuts correspond to the approved compact I-VIII edit."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp, sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ch8v2'))
from media import hashes, require
OUT=Path(__file__).resolve().parents[2]/'outputs'
WORK=OUT.parent/'work'
CH=['I-Silver-v2','II-Signal','III-Human-v2','IV-Orbit','V-Beyond-v2','VI-Unvoiced-v2','VII-Theophany','VIII-Plenitude-v2']
CUTS=[0,6595,6704,11712,14216,20060,23399,28408,33417,38425]
REF=OUT/'Darkstar-I-II-III-IV-V-VI-VII-VIII-v2.mp4'
BIG=[OUT/('Darkstar-'+name+'-4K.mp4') for name in CH]
BIG.insert(1,WORK/'ch2/bridge109-4K.mp4')
SMALL=[OUT/('Darkstar-'+name+'.mp4') for name in CH]
SMALL.insert(1,WORK/'ch2/bridge-and-II.mp4')

def sample(f,at):
    args=['ffmpeg','-nostdin','-v','error','-xerror','-threads','4','-ss',f'{at/60:.9f}','-i',f,
          '-map','0:v:0','-frames:v','1','-vf','scale=1920:804:flags=lanczos+accurate_rnd,format=yuv420p,scale=384:160:flags=area,format=rgb24','-f','rawvideo','-']
    return np.frombuffer(sp.check_output(args),dtype='u1').astype('f')

def compare(i):
    a,b=CUTS[i:i+2]
    pic=hashes(SMALL[i],'slices',limit=b-a)
    d=[]
    similarity=[]
    for j in [0,(b-a)//3,2*(b-a)//3,b-a-1]:
        x,y=sample(REF,a+j),sample(BIG[i],j)
        d.append(float(np.mean(np.abs(x-y))))
        # Normalized structural agreement across resolutions. Near-black
        # frames can safely be identical even if the variance vanishes.
        similarity.append(float(np.corrcoef(x,y)[0,1]) if d[-1]>1 else 1.)
    print(BIG[i].name,'frames',a,b,'sample RGB differences',np.round(d,3),'min structure correlation',round(min(similarity),5),flush=True)
    return pic,similarity

if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        ref=pool.submit(hashes,REF,'slices')
        results=list(pool.map(compare,range(len(BIG))))
    for i,(pic,d) in enumerate(results):
        print('slice deviations',BIG[i].name,sum(x!=y for x,y in zip(pic,ref.result()[CUTS[i]:CUTS[i+1]])))
    require(sum((p[0] for p in results),[])==ref.result(),'Compact packets mismatch')
    require(min(min(r[1]) for r in results)>.97,'Check 4K structure vs compact source')
    # The two most finely etched passages have larger differences between
    # scales. Directly verify all AVC packets against the rendering masters.
    for path,render in zip(BIG[-2:],(WORK/'ch7/VII-master.mp4',WORK/'ch8v2/VIII-master.mp4')):
        require(hashes(path,'slices')==hashes(render,'slices'),f'Wrong 4K render for {path.name}')
        print(path.name,'AVC slices match',render)
    print('Approved edit and chosen compact sources match packet for packet. 4K samples match at all cuts and inside each chapter.')

