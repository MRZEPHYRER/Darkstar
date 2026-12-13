"""A single AVC High IDR using standard H.264 I_PCM macroblocks.

The first chapter's last B frame before the inserted bridge references the
superseded ending. Copy its decoded 8-bit YUV planes exactly without changing
profile, SPS, size, format or the other frames. One slice per macroblock row.
"""
import subprocess as sp
from struct import pack
import re
import numpy as np

def ue(n):
    bits=f'{n+1:b}'
    return '0'*(len(bits)-1)+bits

def align(bits):
    return int(bits.ljust((len(bits)+7)//8*8,'0'),2).to_bytes((len(bits)+7)//8,'big')

def escaped(b):
    # All source samples are limited range. Escape start code patterns,
    # including any contiguous zeros in the variable-length slice header.
    b=re.sub(b'\x00\x00(?=[\x00-\x03])',b'\x00\x00\x03',b)
    if re.search(b'\x00\x00[\x00-\x02]',b):
        raise ValueError('Unexpected start-code pattern in I_PCM data')
    return b

# PPS 1 shares SPS 0 with the rest of the film. CAVLC, one slice group,
# deblocking_filter_control_present, no weighted prediction.
PPS=b'\x68'+align(ue(1)+ue(0)+'00'+ue(0)*3+'000'+ue(0)*3+'100'+'1')
SPS=bytes.fromhex('67640034ac2ca500f0032fe5c05a808080a000007d00003a981c00000300393870000007270e05de511f1c2996')
def frame(path,index):
    return sp.check_output(['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-xerror',
            '-ss',f'{index/60:.9f}','-i',str(path),'-map','0:v:0','-frames:v','1',
            '-pix_fmt','yuv420p','-f','rawvideo','-'])

def picture(data):
    # Pad the hidden last 8 rows to the same coded height as the existing SPS.
    def blocks(b,scale):
        m=16//scale
        p=np.frombuffer(b,dtype='u1').reshape(1608//scale,3840//scale)
        q=np.pad(p,((0,8//scale),(0,0)),mode='edge')
        return q.reshape(101,m,240,m).transpose(0,2,1,3).reshape(101,240,m*m)
    y=3840*1608
    c=y//4
    pixels=np.concatenate([blocks(data[:y],1),blocks(data[y:y+c],2),blocks(data[y+c:],2)],axis=2)
    # Each I_PCM run is byte-aligned after mb_type 25. No residuals or QP.
    marker=np.broadcast_to(np.frombuffer(align(ue(25)),dtype='u1'),(101,240,2))
    rows=np.concatenate([marker,pixels],axis=2)
    for r in range(101):
        # first_mb_in_slice, I slice, PPS=1, frame_num=0, idr_pic_id=1,
        # POC=0, allow prior output, no long-term reference, qp delta=0,
        # deblocking disabled. Both frame_num and POC use 8 bits in this SPS.
        header=ue(r*240)+ue(7)+ue(1)+'0'*8+ue(1)+'0'*8+'00'+ue(0)+ue(1)
        rbsp=align(header+ue(25))+rows[r,0,2:].tobytes()+rows[r,1:].tobytes()+b'\x80'
        nal=b'\x65'+escaped(rbsp)
        yield nal


