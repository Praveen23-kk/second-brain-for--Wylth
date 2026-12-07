# -*- coding: utf-8 -*-
"""Join ONE recorded voiceover take to the silent reel.

    python add_voice.py my-voice.m4a
    python add_voice.py my-voice.m4a --offset 0.4 --out reel-final.mp4
    python add_voice.py my-voice.m4a --no-music

The recording can be any common format (m4a, mp3, wav, aac, ogg): a phone voice
memo is fine. The script evens out the loudness, adds the sound effects and the
quiet music bed, and writes a new video. The silent file is never changed.

--offset is how many seconds into the reel your first word should start.
"""
import argparse
import os
import re
import subprocess
import sys

import imageio_ffmpeg
import numpy as np

from mix_audio import level, mux, read_wav, style_for, write_wav
from sound_design import DUR, SR, bed, finish

HERE = os.path.dirname(os.path.abspath(__file__))
LAST_WORD_BY = 39.5  # the end card starts here and has no voice


def duration(ffmpeg, path):
    out = subprocess.run([ffmpeg, "-hide_banner", "-i", path], capture_output=True).stderr.decode("utf-8", "replace")
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", out)
    return None if not m else int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("voice")
    ap.add_argument("--video", default=os.path.join(HERE, "reel-v3-silent.mp4"))
    ap.add_argument("--out", default=os.path.join(HERE, "reel-final.mp4"))
    ap.add_argument("--offset", type=float, default=0.25)
    ap.add_argument("--no-music", action="store_true")
    args = ap.parse_args()

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    length = duration(ffmpeg, args.voice)
    if length is None:
        print("Could not read the recording: " + args.voice)
        return 1
    ends = args.offset + length
    print("Recording length: %.1f s. With the offset it ends at %.1f s." % (length, ends))
    if ends > DUR:
        print("TOO LONG: the reel is %.0f s. The end of the recording would be cut off." % DUR)
    elif ends > LAST_WORD_BY + 0.3:
        print("NOTE: the last line should finish by %.1f s. This runs over the end card." % LAST_WORD_BY)
    elif length < 30:
        print("NOTE: this is short. The script takes about 38 s at a natural pace, so the "
              "words will run ahead of the pictures.")

    # 1. Decode the recording to plain 44.1 kHz mono so numpy can work on it.
    os.makedirs(os.path.join(HERE, "audio"), exist_ok=True)
    decoded = os.path.join(HERE, "audio", "voice-decoded.wav")
    r = subprocess.run([ffmpeg, "-y", "-i", args.voice, "-vn", "-ac", "1", "-ar", str(SR),
                        "-af", "highpass=f=70", "-c:a", "pcm_s16le", decoded], capture_output=True)
    if r.returncode:
        print(r.stderr.decode("utf-8", "replace")[-1500:])
        return r.returncode

    # 2. Even out the loudness and lay the voice on a 42-second track.
    take = level(read_wav(decoded))
    voice = np.zeros(int(SR * DUR), "float32")
    i0 = int(args.offset * SR)
    n = max(0, min(len(take), len(voice) - i0))
    voice[i0: i0 + n] += take[:n]

    # 3. Add effects and music (the music dips whenever the voice is speaking).
    mixed = os.path.join(HERE, "audio", "voice-mix.wav")
    write_wav(mixed, finish(voice + bed(voice, not args.no_music, style_for(args.video))))

    # 4. Join sound to picture and measure the result.
    return mux(args.video, mixed, args.out)


if __name__ == "__main__":
    sys.exit(main())
