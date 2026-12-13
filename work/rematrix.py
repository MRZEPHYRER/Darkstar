from pathlib import Path
src=Path('probe_encoder.py').read_text(encoding='utf-8-sig')
src=src[:src.index("opts=[")]+"""args[args.index('-i'):args.index('-i')]=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
opts=[[],['-vf',"format=yuv420p,lutyuv=u=128:v=128:enable='lt(n,3417)'"]]
"""+src[src.index('outs=['):]
Path('probe_reg.py').write_text(src,encoding='utf-8')
