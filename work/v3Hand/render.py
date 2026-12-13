"""Run the shared renderer inside this private variant without altering any shared files."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
work=here.parent
sys.path.insert(0,str(work))
sys.dont_write_bytecode=True
src=(work/'film.py').read_text('utf-8-sig')
for original,private in [
 ('ch4.plate','v3Hand.plate'),
 ('ch4/curves.npy','revIV/curves.npy'),
 ('ch4/loop.wgsl','revIV/loop.wgsl')]:
 assert src.count(original)==1
 src=src.replace(original,private)
if len(sys.argv)==1:
 sys.argv+=['--width','3840','--start','19136','--end','20060','--cq','17','--preset','p6','--output','v3Hand/IV-master.mp4']
sys.argv+=['--orbit']
exec(compile(src,str(work/'film.py'),'exec'),{'__file__':str(work/'film.py'),'__name__':'__main__'})
