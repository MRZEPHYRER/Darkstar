"""Second print. Preserve the hands and gaze, but give the spine a fixed bearing."""
from ch8.plate import Atlas as Original, score, pose
from ch3v2.movement import sm

class Atlas(Original):
 @staticmethod
 def stance(v):
  p=pose(v)
  # Ease from VII, hold a plumb line, then incline once on the last release.
  hold=sm(.08,5.,v)*(1.-sm(183.,191.,v))
  p[0]*=1.-hold
  p[1]=p[1]*(1.-.28*hold)-5.*hold
  return p

