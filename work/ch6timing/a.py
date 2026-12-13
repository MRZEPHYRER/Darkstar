"""Prepare acoustic band envelopes for the marker table. Run in work/ch6timing."""
import numpy as np
from scipy.signal import sosfilt,butter,find_peaks
from scipy.ndimage import gaussian_filter1d
X=np.fromfile('ch6.f32','<f4').reshape(-1,2);start=.424+896/2.3
hz=44100
def beat(t):return (t-start)*2.3
def time(b):return start+b/2.3
def db(x):return np.maximum(10*np.log10(x+1.e-14),-120.)
def energy(a):
 return (a[:(len(a)//63)*63].reshape(-1,63,2)**2).mean(axis=(1,2))
def band(l,h):
 return energy(sosfilt(butter(4,(l,h),btype='bandpass',output='sos',fs=hz),X,axis=0))
e=energy(X)
t=386+(np.arange(len(e))+.5)/700
bands=[(25,92),(92,179),(179,381),(381,680),(680,1800),(1800,4300),(4300,9700),(9700,16000)]
env=np.column_stack([e]+[band(*a)for a in bands]+[energy(np.repeat((X[:,0]-X[:,1]).reshape(-1,1)*.5,2,1))])
sm=db(gaussian_filter1d(env,5,axis=0))
np.savez('bands.npz',env=env,t=t,bands=bands,sm=sm)
