from pathlib import Path
import numpy as np
from scipy import signal
x = np.fromfile(Path(__file__).with_name('clip.f32'),dtype='f').reshape(-1,2).mean(1)
sr=44100
def filt(f,g):return signal.sosfiltfilt(signal.butter(4,[f,g],fs=sr,btype='bandpass',output='sos'),x)
def sec(b):return .424+(544+b)/2.3
bands=[filt(*f) for f in [(25,55),(55,95),(95,184),(200,400),(400,800),(1200,3700),(4000,16000)]]
def db(a):return 10*np.log10(1e-10+np.mean(a*a))
def samples(z,b,left=0.,dur=.104):
 i0=round((sec(b)-290+left)*sr)
 return z[i0:i0+round(dur*sr)]
for b in range(160,192):
 print(f'{b} {sec(b):.3f}', ' '.join('%3.0f'%db(samples(y,b)) for y in bands), ' '.join('%3.0f'%db(samples(bands[0],b,k*.043,.043)) for k in range(10)))
for b in range(192,224):
 print(f'{b} {sec(b):.3f}',' '.join('%3.0f'%db(samples(y,b)) for y in bands),' '.join('%3.0f'%db(samples(bands[4],b,k*.043,.043)) for k in range(10)))

