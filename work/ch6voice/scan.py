import numpy as np
from PIL import Image,ImageDraw
from scipy import signal
sr=44100
t0=389.989217
rate=2.3
x=np.fromfile('x.f32','f').reshape(-1,2)
m=x.mean(axis=1); s=x[:,0]-x[:,1]
def spec(a,b,y=m,fmin=120,fmax=5200,width=1536,height=460):
    centers=((t0-389+(a+(b-a)*np.arange(width)/width)/rate)*sr).astype(int)
    n=2048
    bins=np.round(np.geomspace(fmax,fmin,height)/sr*n).astype(int)
    w=np.hanning(n)
    z=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y,n)[centers-n//2]*w[None,:],axis=1)).T[bins]
    z=20*np.log10(np.maximum(z,1e-8))
    z=np.clip((z+24)/54,0,1)
    c=np.zeros((*z.shape,3),'uint8')
    c[:,:,0]=np.round(255*z**1.5)
    c[:,:,1]=np.round(255*z**2.5)
    c[:,:,2]=np.round(255*(z*.5+z**4*.5))
    im=Image.fromarray(c)
    d=ImageDraw.Draw(im)
    for j in range(int(a*2),int(b*2)):
      px=(j*.5-a)/(b-a)*width
      d.line((px,0,px,height),fill=(25,81,110) if j%2==0 else (21,33,54))
      d.text((px+1,height-12),str(j*.5))
      d.text((px+1,2),'%.2f'%(t0+j*.5/rate))
    for f in [125,250,500,1000,2000,4000]:
      py=(np.log(fmax)-np.log(f))/(np.log(fmax)-np.log(fmin))*height
      d.text((0,py),str(f))
    return im
if __name__=='__main__':
 for a in [0,32,64]:
   im=Image.new('RGB',(1536,920))
   for j in range(2): im.paste(spec(a+j*16,a+(j+1)*16),(0,j*460))
   im.save(str(a)+'.png')
