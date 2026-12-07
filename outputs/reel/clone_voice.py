# -*- coding: utf-8 -*-
"""Speak the reel's twelve lines in a cloned voice, one WAV per line.

Run this with the separate Chatterbox environment's Python, not the normal one:

    H:\\AI-tools\\chatterbox\\venv\\Scripts\\python.exe clone_voice.py voice-input\\reference.wav audio-clone

The reference clip must be a recording of the person whose voice is being cloned,
made by them and used with their consent. Chatterbox (Resemble AI, MIT licence)
marks everything it generates with an inaudible watermark.
"""
import os
import sys
import time

LINES = [
    ("01", "This is how you find out you've lost a client."),
    ("02", "A redemption request. No warning."),
    ("03", "But the signs were there for weeks."),
    ("04", "Missed SIPs. A big withdrawal. Nobody joined the dots."),
    ("05", "Wylth joins them for you."),
    ("06", "Its churn predictor rates client risk, zero to a hundred."),
    ("07", "Updated weekly, with the reason. So you call first."),
    ("08", "Then place several clients' orders from one cart. Paperless."),
    ("09", "Your clients see your brand, on your app."),
    ("10", "Wylth promises never to run its own mutual fund distribution business."),
    ("12", "The clients are yours."),
    ("13", "Next time, see it coming. Ask Wylth for a demo."),
]

# How the words are written for the voice model, where spelling misleads it.
# "Wylth" is spoken as "wealth": an assumption, not yet confirmed with the company.
SAY = {"Wylth": "Wealth", "SIPs": "sips"}


def main(reference, out_dir, only=None, model_name="turbo", seed=7):
    import torch
    import torchaudio as ta

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("device:", device, "| model:", model_name, flush=True)
    t0 = time.time()
    if model_name == "turbo":
        from chatterbox.tts_turbo import ChatterboxTurboTTS
        model = ChatterboxTurboTTS.from_pretrained(device=device)
    else:
        from chatterbox.tts import ChatterboxTTS
        model = ChatterboxTTS.from_pretrained(device=device)
    print("model loaded in %.0f s" % (time.time() - t0), flush=True)
    os.makedirs(out_dir, exist_ok=True)
    for cid, text in LINES:
        if only and cid not in only:
            continue
        for word, said in SAY.items():
            text = text.replace(word, said)
        torch.manual_seed(seed)
        t1 = time.time()
        wav = model.generate(text, audio_prompt_path=reference)
        path = os.path.join(out_dir, "raw_%s.wav" % cid)
        ta.save(path, wav.detach().cpu(), model.sr)
        print("%s  %.2f s of speech  (took %.0f s)  %s" % (cid, wav.shape[-1] / model.sr, time.time() - t1, text), flush=True)
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    flags = [x for x in a if x.startswith("--")]
    a = [x for x in a if not x.startswith("--")]
    only = None
    name, seed = "turbo", 7
    for f in flags:
        if f.startswith("--only="):
            only = f.split("=", 1)[1].split(",")
        if f.startswith("--model="):
            name = f.split("=", 1)[1]
        if f.startswith("--seed="):
            seed = int(f.split("=", 1)[1])
    sys.exit(main(a[0], a[1], only, name, seed))
