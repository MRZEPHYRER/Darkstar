"""Breath cues for Darkstar VI. Absolute seconds in the source song.
The first four groups have a second, drier take in the coda exactly 576
beats later. Positive flux is measured using the common 1.2-8.2 kHz bands.
The three backing groups are partly masked by a sustained voice. Their
estimated starts and lengths are constrained by the repeating phrase.
"""
from pathlib import Path
import subprocess, csv
import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d
root=Path(__file__).resolve().parent
sr=44100
tempo=138/60
start=.424+896/tempo
def read(t0,length,name):
    file=root/name
    if not file.exists():
        subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',r'C:/CloudMusic/Taishi - Darkstar.mp3','-vn','-t',str(length),'-ac','2','-ar',str(sr),'-c:a','pcm_f32le','-f','f32le','-y',str(file)],check=True)
    return np.fromfile(file,'<f4').reshape(-1,2).mean(1)
def bandpass(y,lo,hi):
    return signal.sosfilt(signal.butter(5,[lo,hi],btype='bandpass',fs=sr,output='sos'),y)
def envelope(y):
    bands=[]
    for lo,hi in [(1200,3600),(3600,8200)]:
        f=bandpass(y,lo,hi)
        e=np.mean(f[:len(f)//44*44].reshape(-1,44)**2,axis=1)
        bands.append(10*np.log10(gaussian_filter1d(e,7)+1e-15))
    return np.mean(bands,axis=0)
def segment(env,beat):
    center=round((start-389+beat/tempo)*sr/44)
    return env[center-100:center+350]
def pattern(group):
    return group*8+4+np.array([0,1,2,2.5,3 if group%2 else 3.5])
def main():
    song=read(389,55,'x.f32')
    tail=read(629,31,'tail.f32')
    shift=round((576/tempo-240)*sr)
    coda=tail[shift:]
    mix=envelope(song)
    dry=envelope(coda)
    cues=[]
    for g in range(7):
        for i,b in enumerate(pattern(g)):
            ref=segment(dry,b%32)
            live=segment(mix,b)
            # Onset = rising front, first 5 dB before the vocal crest.
            # Half-beat pairs are cut at the consonant between vowels.
            def start_offset(e):
                gate=np.max(e[99:172])-5.6
                index=np.argmax(np.diff(e[58:125]))+58
                near=np.flatnonzero(e[62:129]>=gate)
                val=near[0]+62 if len(near) else 100
                return np.clip(min(max(index-3,val),index+10)-100,-37,18)
            off=start_offset(ref)
            if g>=4:
                off=off*.64+start_offset(live)*.36
            pause=pattern(g)[i+1]-b if i<4 else 1.
            if pause==.5:
                end=np.argmin(ref[253:319])+153
            else:
                candidates=np.flatnonzero(ref[251:393]<np.median(ref[120:206])-7.)
                end=(151+candidates[0] if len(candidates) else 248)
                end=min(266,end)
            raw=np.mean(ref[115:226])
            level=np.clip(10**((raw+24.6)/16),.40,1.)
            if g>=4:
                # Lower contrast in the two-part texture. Preserve the
                # fading last response rather than following the louder lead.
                level*=([.85,.74,.59][g-4])*(1.-.1*max(0,b-52))
            stamp=start+b/tempo
            cues.append([stamp+off*44/sr,stamp+end*44/sr,level,g+1,b])
    for cur,nxt in zip(cues,cues[1:]): cur[1]=min(cur[1],nxt[0]-.003)
    with (root/'voice.csv').open('w',newline='',encoding='ascii') as f:
        w=csv.writer(f)
        w.writerow(['time','end','strength','group'])
        for t,e,k,g,b in cues:
            w.writerow([f'{t:.6f}',f'{e:.6f}',f'{k:.4f}',g])
            print('%d %4.1f %9.5f-%9.5f %5.3f (%+.1f ms)'%(g,b,t,e,k,(t-start-b/tempo)*1000))
    assert len(cues)==35 and all(.10<e-t<.35 and 0<k<=1 for t,e,k,g,b in cues)
if __name__=='__main__':main()

