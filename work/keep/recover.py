"""Store only MP4 headers, non-picture data and a map to existing H264 packets.
This program never deletes or overwrites a video. Run with --list or --restore.
"""
from pathlib import Path
import argparse,sys,json,hashlib,os,subprocess as sp,zipfile,mmap,tempfile,functools
from contextlib import ExitStack
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
# Only enumerated working prints and redundant, partial edit timelines.
OLD=[('ch3','III','III-Human'),('ch3v2','III','III-Human-v2'),('ch4','IV','IV-Orbit'),
     ('ch5','V','V-Beyond'),('ch5v2','V','V-Beyond-v2'),('ch6','VI','VI-Unvoiced'),
     ('ch7','VI-v2','VI-Unvoiced-v2'),('ch7','VII','VII-Theophany'),('ch8','VIII','VIII-Plenitude'),
     ('ch8v2','VIII','VIII-Plenitude-v2'),('ch9','IX','IX-Echo')]
chapters=['I','II','III','IV','V','VI','VII','VIII','IX']
bounds=[0,6704,11712,14216,20060,23399,28408,33417,38425,39622]
def assignments(group):
 if group=='old':
  for folder,n,out in OLD:
   for high in [True,False]:
    box=folder+('release' if not high and folder in ('ch7','ch8','ch9') else '')
    dst='work/'+box+'/'+n+('-master.mp4' if high else '-compact.mp4')
    src='outputs/Darkstar-'+out+('-4K.mp4' if high else '.mp4')
    yield dst,[(src,0,0,None)]
 if group=='revision':
  for n,folder in [('II','revCuts'),('IV','revIV'),('V','rev56'),('VI','rev56'),('VII','revCuts'),('IX','revEnd')]:
   for high in [True,False]:
    dst='work/'+(folder if high else 'revPack')+'/'+n+('-master.mp4' if high else '-compact.mp4')
    src='outputs/Darkstar-I-IX-v2'+('-4K.mp4' if high else '.mp4')
    yield dst,[(src,bounds[chapters.index(n)],0,None)]
 if group=='partial':
  for count,variant in [(3,False),(3,True),(4,False),(5,False),(5,True),(6,False),(7,False),(8,False)]:
   dst='outputs/Darkstar-'+'-'.join(chapters[:count])+('-v2' if variant else '')+'.mp4'
   segments=[('outputs/Darkstar-I-IX.mp4',0,0,bounds[count])]
   if not variant and count in (3,5,6,8):
    which={3:'III-Human',5:'V-Beyond',6:'VI-Unvoiced',8:'VIII-Plenitude'}[count]
    segments=[('outputs/Darkstar-I-IX.mp4',0,0,bounds[count-1]),('outputs/Darkstar-'+which+'.mp4',0,bounds[count-1],bounds[count])]
   yield dst,segments

def local(s):
 p=(ROOT/s).resolve()
 if ROOT not in p.parents or p.suffix!='.mp4':raise ValueError(s)
 return p
@functools.lru_cache(maxsize=48)
def packets(file):
 out=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pos,size','-of','csv=p=0',file],text=True)
 return [tuple(map(int,s.split(',')[:2])) for s in out.splitlines() if s.strip()]
def mapped(stack,p):
 return stack.enter_context(mmap.mmap(stack.enter_context(local(p).open('rb')).fileno(),0,access=mmap.ACCESS_READ))
def metadata(path):
 with zipfile.ZipFile(path) as z:return json.loads(z.read('index'))
def recover(path,write=False):
 with ExitStack() as st:
  z=st.enter_context(zipfile.ZipFile(path))
  info=json.loads(z.read('index'))
  video=local(info['path'])
  refs=[mapped(st,r) for r in info['ref']]
  extra=z.read('extra')
  temp=None
  if write:
   if video.exists():raise FileExistsError(video)
   d=Path(st.enter_context(tempfile.TemporaryDirectory(dir=video.parent)))
   temp=st.enter_context((d/video.name).open('xb',buffering=1048576))
  check=hashlib.sha256()
  for n,pos,l in info['map']:
   b=(extra if n<0 else refs[n])[pos:pos+l]
   check.update(b)
   if temp:temp.write(b)
  if check.hexdigest()!=info['sha256']:raise ValueError('SHA mismatch '+str(video))
  if temp:
   temp.close()
   os.utime(temp.name,ns=(info['mtime'],info['mtime']))
   Path(temp.name).rename(video)
  return info
def save(dst,segments):
 p=local(dst)
 if not p.is_file():return
 ns=packets(p)
 refs=[r[0] for r in segments]
 info=dict(path=dst,ref=refs,size=p.stat().st_size,mtime=p.stat().st_mtime_ns,map=[])
 offsets=info['map']
 extra=bytearray()
 with ExitStack() as stack:
  video=mapped(stack,dst)
  info['sha256']=hashlib.sha256(video).hexdigest()
  def retain(a,b):
   if b>a:
    offsets.append((-1,len(extra),b-a))
    extra.extend(video[a:b])
  cursor=0
  for j,(ref,start,a,b) in enumerate(segments):
   other=mapped(stack,ref)
   spans=packets(local(ref))
   for i,(l,pos) in enumerate(ns[a:b]):
    count,r=spans[i+start]
    if pos<cursor: raise ValueError('Packet order')
    retain(cursor,pos)
    common=min(l,count)
    shift=r+count-common
    if abs(l-count)<500 and video[pos+l-common:pos+l]==other[shift:r+count]:
     retain(pos,pos+l-common)
     offsets.append((j,shift,common))
    else:retain(pos,pos+l)
    cursor=pos+l
    if len(extra)>max(1_000_000,.12*len(video)):
     print('Nonduplicate, keep',dst);return
  retain(cursor,len(video))
 target=HERE/(dst.replace('/','_')+'.zip')
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=1) as z:
  z.writestr('index',json.dumps(info,separators=(',',':')))
  z.writestr('extra',bytes(extra),compress_type=zipfile.ZIP_STORED)
 recover(target)
 print('Reconstruction SHA256 verified',dst,info['size'],target.stat().st_size,flush=True)
 return {k:v for k,v in info.items() if k!='map'}
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--index',choices=['old','revision','partial'])
 p.add_argument('--restore',nargs='*')
 p.add_argument('--list',action='store_true')
 p.add_argument('--group',choices=['old','partial','revision'],help="Limit --list or --restore to one set of files")
 a=p.parse_args()
 if a.index:
  result=[v for dst,s in assignments(a.index) if (v:=save(dst,s))]
  (HERE/(a.index+'.json')).write_text(json.dumps(result,indent=2),encoding='utf8')
  print(len(result),'files, bytes',sum(o['size'] for o in result))
  return
 selected={v[0] for v in assignments(a.group)} if a.group else None
 for z in sorted(HERE.glob('*.mp4.zip')):
  path=metadata(z)['path']
  if selected is not None and path not in selected:continue
  if a.restore is not None and (not a.restore or path in a.restore):
   if not local(path).is_file():
    recover(z,True)
    print('Restored',path)
  else:print(path)
if __name__=='__main__':main()

