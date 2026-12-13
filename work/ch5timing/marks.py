import json
from pathlib import Path
from v import bt
marks=[(bt(0),"arpeggio"),(348.213,"sibilant peak I"),(bt(32),"bass change / voice A"),(353.45,"vocal release"),(bt(48),"voice B"),(360.40,"vocal release"),(bt(64),"bass returns / instrumental expansion"),(369.14,"bright accent"),(372.62,"bright accent"),(376.04,"sibilant peak II"),(bt(96),"bass change / voice A'"),(381.28,"vocal release"),(bt(112),"voice B'"),(388.23,"vocal release"),(bt(128),"new texture / next chapter")]
data=dict(fps=60,start_frame=20060,end_frame_exclusive=23399,bpm=138,beat_grid_offset=bt(0),cue_points=[dict(source_s=round(s,5),local_s=round(s-20060/60,5),local_frame=round(s*60)-20060,description=d) for s,d in marks])
Path(__file__).with_name('markers.json').write_text(json.dumps(data,indent=2))
