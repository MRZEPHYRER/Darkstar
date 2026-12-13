from pathlib import Path
f=Path('film.py')
s=f.read_text(encoding='utf-8-sig')
a="  cmd[cmd.index('-metadata')" 
ix=s.index("  cmd[cmd.index('-y')]='-n'")
s=s[:ix]+"""  # Keep 4K monochrome chroma exact even on hardware with NVENC DC rounding.
  cmd[cmd.index('-c:v'):cmd.index('-colorspace')]=['-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast','-crf','16','-profile:v','high','-g','120','-bf','3','-threads:v','12']
"""+s[ix:]
f.write_text(s,encoding='utf-8')
