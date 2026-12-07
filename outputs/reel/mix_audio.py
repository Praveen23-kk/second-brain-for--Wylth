# -*- coding: utf-8 -*-
"""Lay line-by-line voice clips on the reel's timeline, add sound effects and
music, and join the result to the silent video.

    python mix_audio.py reel-v3-silent.mp4 reel-v3-scratch-voice.mp4
    python mix_audio.py reel-v3-silent.mp4 out.mp4 --no-music

Voice clips are read from ./audio/vo_NN.wav (made by make_scratch_voice.ps1, or
your own recordings saved under the same names: 44.1 kHz, 16-bit, mono).
"""
import os
import re
import subprocess
import sys
import wave

import numpy as np

from sound_design import DUR, SR, bed, finish

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE_RMS_DB = -20.0

# clip id -> (start second, end of the slot it must fit in)
SLOTS = {
    "01": (0.25, 4.0), "02": (4.0, 6.0), "03": (6.0, 9.0), "04": (9.0, 12.5),
    "05": (12.5, 15.0), "06": (15.0, 19.0), "07": (19.0, 22.5), "08": (22.5, 26.0),
    "09": (26.0, 29.0), "10": (29.0, 34.0), "12": (34.0, 35.5), "13": (35.5, 39.5),
}


def read_wav(path):
    with wave.open(path, "rb") as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2, path + ": need 44.1 kHz 16-bit"
        data = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype("float32") / 32768.0
        if w.getnchannels() == 2:
            data = data.reshape(-1, 2).mean(axis=1)
    return data


def write_wav(path, track):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(track, -1, 1) * 32767).astype("<i2").tobytes())


def trim(x, thresh=0.01):
    idx = np.nonzero(np.abs(x) > thresh)[0]
    if len(idx) == 0:
        return x
    return x[max(0, idx[0] - 400): idx[-1] + 2000]


def level(x, rms_db=VOICE_RMS_DB):
    """Bring speech to a steady level, then cap the peaks."""
    loud = x[np.abs(x) > 0.02]
    rms = float(np.sqrt(np.mean(loud ** 2))) if len(loud) else 1e-6
    x = x * (10 ** (rms_db / 20.0) / max(rms, 1e-6))
    peak = float(np.abs(x).max())
    return x * (0.9 / peak) if peak > 0.9 else x


def mux(video_in, wav_path, video_out, dur=DUR):
    """Join sound to picture, then measure the result instead of trusting the exit code."""
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    r = subprocess.run([ffmpeg, "-y", "-i", video_in, "-i", wav_path, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", video_out], capture_output=True)
    if r.returncode:
        print(r.stderr.decode("utf-8", "replace")[-1500:])
        return r.returncode
    probe = subprocess.run([ffmpeg, "-hide_banner", "-i", video_out, "-map", "0:a", "-af",
                            "volumedetect", "-f", "null", "-"], capture_output=True)
    text = probe.stderr.decode("utf-8", "replace")
    # ffmpeg prints n_samples more than once; the first can read 0, so take the largest.
    counts = [int(x) for x in re.findall(r"n_samples: (\d+)", text)]
    seconds = max(counts) / SR if counts else 0.0
    vols = re.findall(r"(mean|max)_volume: (-?[\d.]+) dB", text)
    print("Wrote %s: %.1f s of sound, %s" % (video_out, seconds,
                                             ", ".join("%s %s dB" % v for v in vols[-2:])))
    if seconds < dur - 0.5:
        print("PROBLEM: the sound track is shorter than the reel. Do not send this file.")
        return 1
    return 0


SCRIPT_CUTS = [0.0, 3.9, 5.9, 8.9, 12.4, 14.9, 18.9, 22.4, 25.9, 28.9, 33.9, 35.4, 39.4, 42.0]
CLIP_IDS = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "12", "13"]


def main_timed(video_in, video_out, timing_path, with_music=True):
    """Mix for a reel that was re-timed to a real voice (see make_timing.py)."""
    import json
    data = json.load(open(timing_path, encoding="utf-8"))
    cuts, dur = data["cuts"], data["cuts"][-1]

    def tmap(t):                                           # script time -> video time
        i = max(k for k in range(len(SCRIPT_CUTS) - 1) if t >= SCRIPT_CUTS[k])
        f = (cuts[i + 1] - cuts[i]) / (SCRIPT_CUTS[i + 1] - SCRIPT_CUTS[i])
        return cuts[i] + (t - SCRIPT_CUTS[i]) * f

    voice = np.zeros(int(SR * dur), "float32")
    for cid, (start, _length) in zip(CLIP_IDS, data["lines"]):
        x = level(trim(read_wav(os.path.join(HERE, data["clips"], "vo_%s.wav" % cid))))
        i0 = int(start * SR)
        n = min(len(x), len(voice) - i0)
        voice[i0: i0 + n] += x[:n]
    timing = {"map": tmap, "turn": tmap(12.5), "close": tmap(39.4), "dur": dur}
    track = finish(voice + bed(voice, with_music, "paper", timing))
    wav_path = os.path.join(HERE, "audio", "mix-timed.wav")
    write_wav(wav_path, track)
    return mux(video_in, wav_path, video_out, dur)


def style_for(video_path):
    """The cut-paper reel (v3) has its own sound cues; everything else uses the motion cues."""
    return "paper" if "v3" in os.path.basename(video_path) else "motion"


def main(video_in, video_out, with_music=True):
    voice = np.zeros(int(SR * DUR), "float32")
    report = []
    for cid, (start, end) in SLOTS.items():
        x = level(trim(read_wav(os.path.join(HERE, "audio", "vo_%s.wav" % cid))))
        i0 = int(start * SR)
        n = min(len(x), len(voice) - i0)
        voice[i0: i0 + n] += x[:n]
        length = len(x) / SR
        report.append((cid, start, length, end - start, start + length - end))
    print("clip  start  length  slot")
    for cid, start, length, slot, over in report:
        flag = "  <-- runs %.2fs past its slot" % over if over > 0.05 else ""
        print("%s    %5.2f  %5.2f  %5.2f%s" % (cid, start, length, slot, flag))
    track = finish(voice + bed(voice, with_music, style_for(video_in)))
    wav_path = os.path.join(HERE, "audio", "mix.wav")
    write_wav(wav_path, track)
    return mux(video_in, wav_path, video_out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    music_on = "--no-music" not in sys.argv
    if len(args) == 3:                                     # video in, video out, timing.json
        raise SystemExit(main_timed(args[0], args[1], args[2], music_on))
    raise SystemExit(main(args[0], args[1], music_on))
