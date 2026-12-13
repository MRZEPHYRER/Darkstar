"""Measure the picked notes of Darkstar V from the mono analysis copy.

Run from the project root: python -B work/ch5timing/notes.py
Input: work/ch5/music.f32, 22050 Hz mono little-endian float, absolute song time.
The CSV is a visual cue table, not a MIDI transcription. Timbre and voice
overlap. Pitch is estimated from rising harmonic components across four
statements of the phrase. Strength describes the individual recorded attack.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter1d, maximum_filter1d

ROOT=Path(__file__).resolve().parent
FS=22050
START=.424 + 768 / 2.3
BEAT=60/138
GRID=START+np.arange(512)*BEAT/4
Y=np.fromfile(ROOT.parent/'ch5/music.f32',dtype='<f4')
assert Y.size >= round((START+128*BEAT+.06)*FS)

def novelty():
    # Overlapping 23 ms Hann windows. Positive spectral flux tracks pluck
    # transients even in the middle of long vowels. The 32-sample hop is 1.45 ms.
    n,hop=512,32
    i0=round((START-.06)*FS)
    i1=round((START+128*BEAT+.06)*FS)
    y=Y[i0-n//2:i1+n//2]
    x=np.lib.stride_tricks.sliding_window_view(y,n)[::hop]
    freq=np.fft.rfftfreq(n,1/FS)
    mag=abs(np.fft.rfft(x*np.hanning(n).astype('f'),axis=1))/n
    flux=np.maximum(0,mag[4:]-mag[:-4])
    seconds=(i0+hop*np.arange(4,len(x)))/FS
    def band(lo,hi):
        channel=flux[:,(freq>=lo)&(freq<=hi)].sum(1)
        return gaussian_filter1d(channel,2.4)
    return seconds,band(1500,10000),band(380,5400)

def peak_indices(t,y,expected,radius):
    step=t[1]-t[0]
    j=np.rint((expected-t[0])/step).astype(int)
    w=j[:,None]+np.arange(-round(radius/step),round(radius/step)+1)
    return w[np.arange(len(j)),y[w].argmax(1)]

def robust_scale(x):
    lo,hi=np.percentile(x,[3,97])
    return np.clip((x-lo)/(hi-lo),0,1)

def attacks():
    t,h,m=novelty()
    # Compare candidate subdivisions in eight 16-beat windows, separately.
    # The 8 and 12 per beat bins are harmonics of the principal 4 per beat line.
    beats=(t-START)/BEAT
    bins=np.array([1,2,3,4,6,8,12])
    ph=np.exp(2j*np.pi*beats[:,None]*bins)
    for k in range(0,128,16):
        j=(beats>=k)&(beats<k+16)
        coherence=abs(np.average(ph[j],axis=0,weights=h[j]))
        print('beat',k,'subdivision',bins[np.argmax(coherence)],'coherence',coherence.round(3))
    ix=peak_indices(t,h,GRID,.022)
    iy=peak_indices(t,m,GRID,.012)
    off=peak_indices(t,h,GRID+BEAT/8,.009)
    print('timing offset ms [min, median, max]',np.percentile((t[ix]-GRID)*1000,[0,50,100]).round(3))
    print('median off/on flux',round(np.median(h[off])/np.median(h[ix]),3))
    print('onsets within 8 ms',np.sum(abs(t[ix]-GRID)<.008))
    assert np.all(abs(t[ix]-GRID)<.008)
    # Local contrast compensates for the broad-band energy of sibilants.
    def power(y,peaks):
        base=np.median(y[peaks[:,None]+np.arange(-30,-9)],axis=1)
        return np.maximum(y[peaks]-.76*base,1e-7)
    strength=.64*robust_scale(np.log(power(h,ix)))+.36*robust_scale(np.log(power(m,iy)))
    # Reserve a small floor for quiet notes so no curve disappears.
    return t[ix],.12+.88*strength

def relative_pitch():
    nfft=8192
    f=np.fft.rfftfreq(nfft,1/FS)
    def spectrum(offset,sec):
        n=round(FS*sec)
        j=np.rint((GRID+offset)*FS).astype(int)[:,None]+np.arange(n)
        return abs(np.fft.rfft(Y[j]*np.hanning(n),n=nfft,axis=1))/n
    before=spectrum(-.080,.071)
    early=spectrum(.004,.071)
    late=spectrum(.027,.077)
    rise=np.maximum(0,.66*early+.34*late-.84*before)
    # Relative salience of the fundamental and first 11 overtones of each
    # chromatic pitch. No fixed pattern of pitches is copied into the CSV.
    mids=np.arange(58,85)
    freq=440*2**((mids-69)/12)
    h=np.arange(1,13)
    bins=np.rint(freq[:,None]*h/f[1]).astype(int)
    whitened=rise*np.clip((f/1100)**.6,.5,1.6)
    broadened=maximum_filter1d(whitened,9,axis=1)
    partials=broadened[:,np.minimum(len(f)-1,bins)]*(bins<len(f))
    partials=np.minimum(1.6,partials/np.median(partials.max((1,2))))
    raw=(partials@(h**-.4))*(.65+partials[:,:,0]**.72)
    # Repeated arpeggio strongly correlates at a lag of 128 notes. Suppress
    # vocals or sustained parts that only mask one occurrence of a note.
    local=raw/raw.mean(1)[:,None]
    q=local.reshape(4,128,-1)
    pooled=.6*np.median(q,axis=0)+.4*q.mean(axis=0)
    salience=.83*np.tile(pooled,(4,1))+.17*local
    # Ambiguous octaves share weight rather than producing a spurious leap.
    probs=(salience/salience.max(1)[:,None])**6
    probs/=probs.sum(1)[:,None]
    key=probs@mids
    print('median pitch-class estimates for 128-note cycle')
    print(mids[pooled.argmax(1)].reshape(-1,16))
    return (key-mids[0])/(mids[-1]-mids[0])

if __name__=='__main__':
    times,velocity=attacks()
    pitch=relative_pitch()
    data=np.column_stack([times,pitch,velocity])
    assert data.shape==(512,3) and np.isfinite(data).all()
    assert np.all(np.diff(times)>0) and np.all((data[:,1:]>=0)&(data[:,1:]<=1))
    print('min, median, max',np.round(np.percentile(data,[0,50,100],axis=0),6))
    np.savetxt(ROOT/'notes.csv',data,fmt='%.7f',delimiter=',',header='time,pitch,strength',comments='')
