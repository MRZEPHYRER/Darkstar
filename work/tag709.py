from pathlib import Path
f=Path('film.py')
src=f.read_text(encoding='utf-8-sig')
i=src.index('  # Keep 4K')
j=src.index("  cmd[cmd.index('-y')]",i)
src=src[:i]+"""  # The raw NV12 is already BT.709. Tag both ends to prevent an implicit FFmpeg rematrix.
  cmd[cmd.index('-i'):cmd.index('-i')]=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
"""+src[j:]
f.write_text(src,encoding='utf-8')
