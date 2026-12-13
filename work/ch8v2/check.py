"""Quick picture-only review: python work/ch8v2/check.py [path/to/VIII.mp4]"""
import argparse
import subprocess
import numpy as np

FIRST, END, FPS, FILES=33417,38425,60,[None,'work/ch8v2/Darkstar-VIII-Plenitude-v2.mp4']

N = END - FIRST
W, H = 192, 80
# Global score grid, 6 phrases of 32 beats. The cut itself is frame-aligned.
beat = np.rint((.424 + (1280 + np.arange(193)) * 60 / 138) * FPS).astype(int) - FIRST
beat[0], beat[-1] = 0, N


def stamp(i):
    t = (FIRST + i) / FPS
    return f'{int(t // 60):02d}:{t % 60:06.3f}'


def runs(mask):
    """Return half-open ranges."""
    return np.flatnonzero(np.diff(np.r_[False, mask, False])).reshape(-1, 2)


def brief(items):
    if len(items) > 10:
        return ', '.join(items[:10]) + f' ... ({len(items)} total)'
    return ', '.join(items) or 'none'


def decode(path):
    cmd = ['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-i', path, '-map', '0:v:0',
           '-an', '-vf', f'scale={W}:{H}:flags=area,format=gray', '-fps_mode', 'passthrough',
           '-frames:v', str(N + 1), '-f', 'rawvideo', '-']
    raw = subprocess.check_output(cmd)
    if len(raw) != N * H * W:
        raise SystemExit(f'Expected {N} frames, decoded {len(raw)//(W*H)} (read cap {N+1}).')
    return np.frombuffer(raw, np.uint8).reshape(N, H, W)


def flicker(tiles):
    # Coherent bright/dark reversals, including transitions spread over a few frames.
    # This is a rough screen for broad flashes; it cannot certify safety.
    direction = np.zeros(N, dtype=int)
    for lag in (1, 3, 5):
        delta = tiles[lag:] - tiles[:-lag]
        area = (delta >= 32).mean(1) - (delta <= -32).mean(1)
        use = (np.abs(area) >= .25) & (direction[lag:] == 0)
        direction[lag:][use] = np.sign(area[use])
    ids = np.flatnonzero(direction)
    if not len(ids):
        return []
    turns = ids[np.r_[True, np.diff(direction[ids]) != 0]]
    flags = np.zeros(N, bool)
    for a, b in zip(turns, turns[6:]):  # seven alternating edges within 1 s
        if b - a < FPS:
            flags[a:b+1] = True
    return runs(flags)


def review(frames):
    y = frames.mean((1, 2))
    tiles = frames.reshape(N, H//8, 8, W//8, 8).mean((2, 4), dtype=np.float32).reshape(N, -1)
    d = np.zeros(N)
    for i in range(1, N, 240):
        x = frames[i-1:i+240].astype(np.int16)
        d[i:i+240] = np.abs(np.diff(x, axis=0)).mean((1, 2))
    print(f'{N} frames, {FPS} fps | song time | Y and frame MAE on 0-255 scale')
    print('MAE median / p95 / peak: %.2f / %.2f / %.2f at %s' %
          (*np.percentile(d[1:], [50, 95, 100]), stamp(d.argmax())))
    bars = np.array([(y[a:b].mean(), d[a:b].mean()) for a, b in zip(beat[::4], beat[4::4])])
    print('32 beats each | 8 successive four-beat means: Y / motion')
    for k, row in enumerate(bars.reshape(-1, 8, 2)):
        print(f'{k+1} {stamp(beat[32*k])}  ' + ' '.join(f'{v:3.0f}' for v in row[:, 0])
              + '  / ' + ' '.join(f'{v:4.1f}' for v in row[:, 1]))
    print('Joins: Y before->after (0.25s means), motion before/peak(+/-2f)/after')
    for k, i in enumerate(beat[32:-1:32], 1):
        print(f'{k}>{k+1} {stamp(i)}  {y[i-15:i].mean():5.1f}->{y[i:i+15].mean():5.1f}'
              f'  {d[i-15:i-2].mean():4.1f}/{d[i-2:i+3].max():4.1f}/{d[i+3:i+16].mean():4.1f}')

    win = np.lib.stride_tricks.sliding_window_view
    local = np.median(win(np.pad(d, 30, mode='reflect'), 61), axis=1)
    jumps = []
    for a, b in runs((d > np.maximum(13, 4.5 * local)) | (d > 65)):
        i = a + d[a:b].argmax()
        tag = '*' if np.min(np.abs(beat[::32] - i)) <= 2 else ''
        jumps.append(f'{stamp(i)}({d[i]:.1f}){tag}')
    print('Jump candidates (* phrase cut):', brief(jumps))

    # Require quiet frame differences AND no gradual drift across the hold.
    still = (win(d[1:], 45).max(1) < .65) & (np.abs(tiles[45:] - tiles[:-45]).mean(1) < .35)
    coverage = np.convolve(still.astype(int), np.ones(46, int)) > 0
    holds = [f'{stamp(a)}-{stamp(b-1)}' for a, b in runs(coverage)]
    print('Near-freeze >=0.75s:', brief(holds))
    flashes = [f'{stamp(a)}-{stamp(b)}' for a, b in flicker(tiles)]
    print('Broad flash candidates (heuristic only):', brief(flashes))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', nargs='?', default=str(FILES[1]), help='Standalone chapter VIII, with or without audio')
    review(decode(parser.parse_args().video))
