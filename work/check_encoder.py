from pathlib import Path
import subprocess as sp,sys
base=['ffmpeg','-v','error','-y']
source='../outputs/Darkstar-I-Silver-v2-4K.mp4'
def test(filters,params,idx):
 name=f'temp-{idx}.mp4'
 sp.run(base+['-ss','16','-i',source,'-an','-vf',filters,'-frames:v','85','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','17','-b:v','0','-profile:v','high','-bf','3','-g','120']+params+[name],check=True)
 ret=sp.check_output(base+['-i',name,'-vf','signalstats,metadata=mode=print:file=-','-frames:v','25','-f','null','NUL'],text=True)
 print(filters,params,set(v for v in ret.splitlines() if 'VAVG' in v or 'UAVG' in v),flush=True)
 Path(name).unlink()
if __name__=='__main__':
 for n,(f,p) in enumerate([('format=nv12',[]),('format=yuv420p',[]),('format=nv12',['-bf','0']),('format=yuv420p',['-preset','p4'])]):
  test('lutyuv=u=128:v=128,'+f,p,n)
