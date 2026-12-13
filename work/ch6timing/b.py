"""Calibrated 138-bpm grid and spectral data for movement VI."""
import numpy as np
from scipy.signal import find_peaks
data=np.load('bands.npz')
sm,t,env=[data[k] for k in ['sm','t','env']]
start=.424+896/2.3
def time(b):return start+b/2.3
def beat(t):return (t-start)*2.3
def db(x):return np.maximum(10*np.log10(x+1.e-14),-120.)
