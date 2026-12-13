import numpy as np
from pathlib import Path
from scipy.signal import stft
from PIL import Image,ImageDraw
a=np.fromfile('tail.f32','f').reshape(-1,2)
fs=44100
x=a.mean(axis=1)
start=28179900/fs
end=start+len(x)/fs
t=start+np.arange(len(x))/fs
if __name__=='__main__':
 print(start,end, len(x),60*end)
 for th in [-25,-40,-60,-80,-100,-120]:
  print(th,t[np.where(abs(a).max(axis=1)>10**(th/20))[0][-1]])
 area=Image.new("RGB",(1780,4*348),'#131620');d=ImageDraw.Draw(area)
 f,ts,z=stft(x,fs,nperseg=2048,noverlap=1960,nfft=4096)
 for j in range(4):
  h=348*j
  b0=(.424+(1472+8*j)/2.3)
  Ix=((b0+np.arange(1740)/500-start)*fs/88).astype(int)
  Iz=np.r_[np.linspace(13000,1200,140),np.linspace(1200,0,168)].astype(float)
  cz=z[(Iz*4096/fs).astype(int)[:,None],Ix[None]]
  cv=np.clip((20*np.log10(abs(cz)+1e-7)+70)/52,0,1)
  im=Image.fromarray((255*np.stack([cv**.73,cv**1.45,cv**.91],axis=-1)).astype('uint8'))
  area.paste(im,(0,h))
  for k in range(16):
   u=round(500*k/4.6)
   d.text((u,h+310),f'{b0+k/4.6:.4f}')
   d.text((u,h+326),f'{8*j+.5*k:.1f}')
   d.line([(u,h),(u,h+305)],fill='#505055')
 area.save("notes.png")

