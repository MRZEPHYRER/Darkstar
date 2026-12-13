"""Darkstar I-IX v2. Copy the approved edit and replace only the six new chapters.

python -u -B work/revPack/pack.py --wait
python -u -B work/revPack/pack.py --scale II IV
python -u -B work/revPack/pack.py --pack
"""
import argparse,sys
sys.dont_write_bytecode=True
from scale import FOLDERS,scale

def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--scale',nargs='*',metavar='CHAPTER',help='Scale only. Default all six.')
    mode.add_argument('--pack',action='store_true',help='Use existing scaled prints.')
    mode.add_argument('--verify',action='store_true',help='Check staged or published movies.')
    p.add_argument('--wait',action='store_true',help='Wait for masters arriving in any order.')
    p.add_argument('--jobs',type=int,choices=[1,2],default=1,help='Concurrent NVENC reductions.')
    width=p.add_mutually_exclusive_group()
    width.add_argument('--small-only',action='store_true',help='Assemble only the 1920 film.')
    width.add_argument('--4k-only',action='store_true',dest='big_only',help='Assemble only the native film.')
    args=p.parse_args()
    if args.wait and (args.verify or args.pack):p.error('Use --wait with --scale or on its own.')
    keys=args.scale or list(FOLDERS)
    if any(k not in FOLDERS for k in keys):p.error('Expected chapters '+', '.join(FOLDERS))
    if args.scale is not None or not (args.pack or args.verify or args.big_only):
        scale(list(dict.fromkeys(keys)),args.wait,args.jobs)
    if args.scale is not None:return
    from assemble import release
    if not args.big_only:release(1920,args.verify)
    if not args.small_only:release(3840,args.verify)

if __name__=='__main__':main()

