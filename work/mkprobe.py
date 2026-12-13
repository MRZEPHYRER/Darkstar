from pathlib import Path
src=Path('film.py').read_text(encoding='utf-8-sig').split('if a.output:')[0]
src+="""
for i in [0,25,26,45,721,1031,1183,3416,3417,3540,6390]:
 e=dev.create_command_encoder()
 frame(i,e)
 dispatch(e,convert,rnd(W,32),rnd(H,16))
 Q.submit([e.finish()])
 plane=np.frombuffer(Q.read_buffer(nv),np.uint8)[W*H*1:].astype('i2')
 rgb=np.frombuffer(Q.read_buffer(im),np.uint8).reshape(-1,4)
 print(i,'UV:',plane.min(),plane.max(),plane.mean(),'RGB differences',np.max(np.ptp(rgb[:,:3],axis=1)), 'most frequent',np.bincount(plane).argmax())
"""
Path('rawprobe.py').write_text(src,encoding='utf-8')
