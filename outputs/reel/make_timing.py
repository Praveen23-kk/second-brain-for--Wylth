# -*- coding: utf-8 -*-
"""Measure the voice clips and work out where each scene of the reel must start.

    python make_timing.py audio-clone timing.json

The voice is the clock. Each scene lasts as long as its spoken line needs, plus a
short lead-in and a pause, and never less than 60% of its planned length (so the
animation inside it still has room to play). render_paper.py and mix_audio.py
then follow the file this writes.
"""
import json
import os
import sys

from mix_audio import CLIP_IDS, SCRIPT_CUTS, SR, read_wav, trim

HERE = os.path.dirname(os.path.abspath(__file__))
END_CARD = 2.6
LIMIT = 45.0          # the brief asks for 30 to 45 seconds


def build(lengths, tail):
    cuts, lines = [0.0], []
    for i, length in enumerate(lengths):
        lead = 0.30 if i == 0 else 0.12
        planned = SCRIPT_CUTS[i + 1] - SCRIPT_CUTS[i]
        scene = max(lead + length + tail, 0.6 * planned)
        lines.append([round(cuts[-1] + lead, 3), round(length, 3)])
        cuts.append(round(cuts[-1] + scene, 3))
    cuts.append(round(cuts[-1] + END_CARD, 3))
    return cuts, lines


def main(folder, out):
    lengths = [len(trim(read_wav(os.path.join(HERE, folder, "vo_%s.wav" % cid)))) / SR for cid in CLIP_IDS]
    for tail in (0.32, 0.22, 0.12):                        # tighten the pauses if it runs long
        cuts, lines = build(lengths, tail)
        if cuts[-1] <= LIMIT:
            break
    json.dump({"clips": folder, "cuts": cuts, "lines": lines}, open(os.path.join(HERE, out), "w"), indent=1)
    print("line  spoken  scene   (planned)")
    for i, cid in enumerate(CLIP_IDS):
        print("%s    %5.2f   %5.2f   (%.2f)" % (cid, lengths[i], cuts[i + 1] - cuts[i], SCRIPT_CUTS[i + 1] - SCRIPT_CUTS[i]))
    words = 97
    print("speech %.1f s (%.2f words a second) | pause after each line %.2f s | reel length %.1f s"
          % (sum(lengths), words / sum(lengths), tail, cuts[-1]))
    if cuts[-1] > LIMIT:
        print("TOO LONG: over %.0f s even with the shortest pauses. The voice needs to be faster." % LIMIT)
        return 1
    if cuts[-1] < 30:
        print("TOO SHORT: under 30 s.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
