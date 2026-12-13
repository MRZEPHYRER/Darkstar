"""Darkstar / printing stock. Procedural 3-channel data for GLSL, no external source images.

R handmade laid paper; G uneven ink transfer; B cut grain.
Sample with a repeating, mipmapped linear UNORM texture. Each channel has
an approximate 0.50 mean and 0.15 RMS contrast (read as data, not colour).
"""
from pathlib import Path
import argparse
import time

import cv2
import numpy as np
from PIL import Image

N = 3072
HOME = Path(__file__).resolve().parent
RNG = np.random.default_rng(142071)
Y, X = np.indices((N, N), dtype=np.float32)
cv2.setNumThreads(5)


def standard(a):
    a = a.astype(np.float32, copy=False)
    return (a - a.mean()) / max(a.std(), 1.e-6)


def noise(w, h=None):
    # Lattices wrap logically rather than being blended at the boundaries.
    h = h or w
    ny, nx = max(3, round(N/h)), max(3, round(N/w))
    values = RNG.standard_normal((ny, nx), dtype=np.float32)
    result = cv2.remap(values, X*(nx/N), Y*(ny/N), cv2.INTER_CUBIC,
                       borderMode=cv2.BORDER_WRAP)
    return standard(result)


def warp(a, dx, dy):
    return cv2.remap(a, X+dx, Y+dy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP)


def smooth(a, sigma):
    p = max(2, int(np.ceil(3*sigma)))
    b = cv2.copyMakeBorder(a, p, p, p, p, cv2.BORDER_WRAP)
    b = cv2.GaussianBlur(b, (2*p+1, 2*p+1), sigma)
    return b[p:-p, p:-p]


def edge(a):
    # Low directional relief of a raking light on the fibres.
    return standard(.7*(a - np.roll(a, 1, axis=0)) + .3*(a - np.roll(a, 1, axis=1)))


def fibrils(count, length, curl, thickness):
    # Draw short, tapered, compound-curved filaments. Use 1/16 pixel coordinates.
    # Duplicate every stroke crossing a boundary at the opposite edge.
    image = np.zeros((N, N), np.uint8)
    nseg = 9 if length > 22 else 6
    arclen = np.linspace(-.5, .5, nseg, dtype=np.float32)[None, :]
    shape = (count, 1)
    ang = RNG.uniform(-np.pi, np.pi, shape)
    x0, y0 = (RNG.uniform(0, N, shape) for _ in range(2))
    size = length*np.clip(RNG.lognormal(-.12, .5, shape), .25, 3.)
    bend = (np.square(arclen) * RNG.normal(0, curl, shape)
            + np.sin(arclen*RNG.uniform(3, 12, shape)+RNG.uniform(0, np.pi, shape))
            * RNG.normal(0, curl*.078, shape))
    step = size * arclen
    bow = size * bend
    xs = x0+np.cos(ang)*step-np.sin(ang)*bow
    ys = y0+np.sin(ang)*step+np.cos(ang)*bow
    xy = np.rint(np.stack((xs, ys), axis=2)*16).astype(np.int32)
    low, high = xy.min(axis=1), xy.max(axis=1)
    border, mx = 5*16, N*16
    for i in (0, 1, -1):
        for j in (0, 1, -1):
            offset = np.array([i, j], np.int32)*mx
            mask = ((high+offset >= -border) & (low+offset < mx+border)).all(axis=1)
            pts = xy[mask]+offset
            if not len(pts):
                continue
            # The centre of the strand carries more opacity than its two ends.
            cv2.polylines(image, list(pts), False, 91, thickness, cv2.LINE_AA, shift=4)
            cv2.polylines(image, list(np.ascontiguousarray(pts[:, 1:-1])), False, 165,
                          thickness, cv2.LINE_AA, shift=4)
    return standard(image)


def paper():
    # Uneven dried pulp. Broad mottle, short fuzzy flocks and dispersed long bast.
    pulp = .4*noise(131) + .38*noise(46) + .43*noise(17) + .53*noise(6.1) + .40*noise(2.8)
    wet = noise(85)*.75 + noise(22)*.38
    folds = noise(35) + .34*noise(14) + .135*noise(6)
    folds = warp(folds, 2.8*noise(20), 2.8*noise(21))
    folds = standard(np.exp(-8*np.abs(folds)))
    tufts = .55*fibrils(118000, 8.6, .68, 1)+.30*fibrils(46000, 14, .48, 2)
    strands = fibrils(30800, 28., .46, 1)+.56*fibrils(5500, 56., .35, 1)
    strands = warp(strands, noise(10)*.42, noise(11)*.42)
    tuftlight = .50*tufts + .87*edge(tufts)
    longlight = .46*strands + .92*edge(strands)
    a = (.50*standard(pulp) + .24*edge(pulp) + .15*folds + .08*edge(folds)
         + (.83+.22*np.tanh(wet))*(.58*tuftlight+.52*longlight)
         + .36*noise(1.7) + .24*noise(1))
    return standard(a)


def ink():
    # Print ink pools unevenly, its broken edges leaving pinholes and white flecks.
    mottle = .56*noise(94)+.48*noise(36)+.41*noise(13)+.38*noise(4.8)
    scuffs = .50*noise(14, 5.5)+.53*noise(6, 2.3)+.45*noise(2.75)
    scuffs = warp(scuffs, noise(8, 10)*1.1, noise(10, 7)*.84)
    tooth = noise(1.48)
    pits = standard(.28*mottle+.54*scuffs+.61*tooth+.38*noise(1))
    holes = np.clip((pits-1.54)*1.84, 0, 1)
    holes = standard(smooth(holes, .42))
    flake = standard(np.clip((.61*mottle + .60*scuffs+.24*tooth-1.9)*3, 0, 1))
    fleck = fibrils(19550, 8.0, .40, 1)
    return standard(.55*mottle+.36*scuffs+.33*tooth+.35*holes+.15*flake
                    +.20*noise(1)+.14*fleck)


def cutgrain():
    # Fine cuts almost parallel to the hand. Longer grooves break into intermittent,
    # shorter strokes as pressure changes. Wandering is nonuniform but tileable.
    dy = 2.55*noise(165, 112)+.76*noise(62, 51)+.31*noise(30, 23)
    flow = warp(noise(130, 1.4), 0, dy)
    mid = warp(.60*noise(38,1.7)+.58*noise(18,1.24), 0, dy+.26*noise(25, 31))
    bristles = warp(.62*noise(9,1.1)+.45*noise(5,1.4), 0, dy*.63)
    broken = .46*noise(7,3)+.39*noise(2.6,1.7)+.54*noise(1.0)
    pressure = .61*noise(95,49)+.40*noise(54,14)+.40*noise(11,6)
    scratch = standard(.57*flow+.73*mid+.26*bristles+.24*broken+.22*pressure)
    scratch = standard(np.clip((scratch-1.58)*2, 0, 1))
    body = (.30*flow+.50*mid+.64*bristles+.24*scratch)*(.92+.42*np.tanh(pressure))
    return standard(body+.23*pressure+.51*broken+.27*noise(1))


def encode(a):
    # Softly limit rare peaks so a few marks can still approach paper white or full black.
    a = standard(np.tanh(a*.36))
    return np.rint(np.clip(.5 + .15*a, 0, 1)*255).astype(np.uint8)


def make(proof):
    start=time.perf_counter()
    data = np.empty((N, N, 3), np.uint8)
    for i, fn in enumerate((paper, ink, cutgrain)):
        b = encode(fn())
        data[...,i] = b
        horiz = np.mean(np.abs(b[:,0].astype(float)-b[:,-1]))
        vert = np.mean(np.abs(b[0,:].astype(float)-b[-1,:]))
        hmean = np.mean(np.abs(np.diff(b.astype(np.float32), axis=1)))
        vmean = np.mean(np.abs(np.diff(b.astype(np.float32), axis=0)))
        print(f"{fn.__name__}: mean={b.mean()/255:.5f}, std={b.std()/255:.5f}, "
              f"edges/typical = {horiz/hmean:.3f} x {vert/vmean:.3f}, "
              f"time={time.perf_counter()-start:.1f}s", flush=True)
    Image.fromarray(data).save(HOME/'plate.png', compress_level=3)
    if proof:
        tile = np.roll(data, (321,261), (0,1))[:660,:535]
        packed = np.concatenate([tile[...,i] for i in range(3)], axis=1)
        Image.fromarray(packed).save(HOME/'grain-check.png')
    print('Saved plate.png', flush=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--proof', action='store_true')
    make(parser.parse_args().proof)
