"""Convert audio to mono 16 kHz WAV for speech recognition."""
import argparse
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg and add it to PATH.")
    if not args.source.is_file():
        parser.error("Source file does not exist.")
    if args.output.suffix.lower() != ".wav":
        parser.error("Expected a .wav output file.")
    options = "-map 0:a:0 -ac 1 -ar 16000 -c:a pcm_s16le".split()
    return subprocess.call([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
        "-i", str(args.source.resolve()), *options, str(args.output.resolve())
    ])


if __name__ == "__main__":
    raise SystemExit(main())
