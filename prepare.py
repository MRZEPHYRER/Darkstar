"""Rebuild the local analysis inputs and print stock from the original recording."""
import argparse
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parent / "work"


def run(script):
    path = WORK / script
    print(f"Running {script}", flush=True)
    subprocess.run([sys.executable, "-B", path], cwd=path.parent, check=True)


def decode(song, target, *trim, mono=False):
    path = WORK / target
    if path.is_file():
        return
    print(f"Decoding {target}", flush=True)
    format_args = ["-ar", "22050", "-ac", "1"] if mono else ["-ar", "44100", "-ac", "2"]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", song,
                    *trim, "-vn", *format_args, "-f", "f32le", path], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("music", type=Path, help="Path to the full Taishi - Darkstar MP3")
    parser.add_argument("--first-only", action="store_true", help="Only prepare chapter I")
    args = parser.parse_args()
    song = args.music.resolve(strict=True)
    if not (WORK / "stock/plate.png").exists():
        run("stock/make_stock.py")
    decode(song, "music.f32", "-t", "116", mono=True)
    run("sound.py")
    if args.first_only:
        return

    # I–VIII share filter history, so each mono stream starts at time zero.
    for n, seconds in enumerate((201, 242, 345, 403, 485, 562, 647), 2):
        decode(song, f"ch{n}/music.f32", "-t", str(seconds), mono=True)
    for n, start, length in [(6, 386, 105), (7, 469, 96), (8, 554, 106)]:
        decode(song, f"ch{n}timing/ch{n}.f32", "-ss", str(start), "-t", str(length))
    decode(song, "ch6voice/x.f32", "-ss", "389", "-t", "55")
    decode(song, "ch6voice/tail.f32", "-ss", "629", "-t", "31")
    decode(song, "ch9timing/tail.f32", "-af", "atrim=start_sample=28179900")
    decode(song, "revIV/clip.f32", "-af", "atrim=start_sample=12789000:end_sample=14817600")

    for script in ("ch5timing/notes.py", "ch6timing/a.py", "ch6timing/cues.py",
                   "ch6voice/voice.py", "ch7timing/cues.py", "ch8timing/export.py",
                   "ch9timing/export.py"):
        run(script)
    for chapter in ("ch2", "ch3", "ch4", "ch5", "ch5v2", "ch6", "ch7", "ch8",
                    "ch8v2", "ch9", "revIV"):
        run(f"{chapter}/score.py")
    run("rev56/orbit.py")


if __name__ == "__main__":
    main()
