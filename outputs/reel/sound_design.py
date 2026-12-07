# -*- coding: utf-8 -*-
"""Sound effects and a quiet music bed for the reel, all made in code with numpy.

Nothing here is a recording or a sample. Every sound is built from sine waves and
filtered noise, and placed on the timeline to match render_reel.py.

The approach (effects sit under the voice, music is a quiet underscore that ducks
when someone is speaking) follows the style notes in the open-source
claude-animation-skills repo by Artem Novitckii. No code or audio from it is used.
"""
import numpy as np

SR = 44100
DUR = 42.0
TAU = 2 * np.pi

WHIPS = [9.0, 15.0, 19.0, 20.9, 22.5, 26.0, 29.0, 35.5, 39.5]


def _t(seconds):
    return np.arange(int(SR * seconds)) / SR


def place(track, x, at, gain=1.0):
    i = int(at * SR)
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(track) - i)
    if n > 0:
        track[i:i + n] += x[:n] * gain


_place = place


def tone(freq, seconds, decay=6.0, harm=0.0, attack=0.004):
    t = _t(seconds)
    env = np.exp(-t * decay) * np.clip(t / attack, 0, 1)
    return (env * (np.sin(TAU * freq * t) + harm * np.sin(TAU * 2 * freq * t))).astype("float32")


def chime():
    """Two soft bell notes, like a phone notification."""
    out = np.zeros(int(SR * 0.9), "float32")
    place(out, tone(1318.5, 0.8, 7.0, 0.3), 0.0, 0.16)
    place(out, tone(1760.0, 0.75, 7.0, 0.3), 0.11, 0.16)
    return out


def buzz():
    """A phone vibrating on a desk: two short low pulses."""
    t = _t(0.5)
    gate = ((t < 0.18) | ((t > 0.26) & (t < 0.44))).astype("float32")
    gate = np.convolve(gate, np.ones(300) / 300, "same")
    return (np.tanh(3 * np.sin(TAU * 150 * t)) * gate * 0.5).astype("float32")


def thud():
    """A low hit for the impact moments."""
    t = _t(0.55)
    freq = 46 + 60 * np.exp(-t * 22)
    body = np.sin(TAU * np.cumsum(freq) / SR) * np.exp(-t * 8)
    body = body + 0.5 * np.sin(TAU * 185 * t) * np.exp(-t * 26)   # a knock that small speakers can play
    click = np.random.default_rng(3).standard_normal(len(t)) * np.exp(-t * 180) * 0.25
    return (body + click).astype("float32")


def whoosh(seconds=0.34):
    """Air moving past: band-limited noise that swells and dies."""
    n = int(SR * seconds)
    noise = np.random.default_rng(11).standard_normal(n + 600)
    low = np.convolve(noise, np.ones(22) / 22, "same")
    lower = np.convolve(noise, np.ones(260) / 260, "same")
    band = (low - lower)[300:300 + n]
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return (band * env * 2.2).astype("float32")


def bell_chord(freqs, seconds=1.8, decay=2.8):
    out = np.zeros(int(SR * seconds), "float32")
    for k, f in enumerate(freqs):
        place(out, tone(f, seconds, decay, 0.18, 0.01), 0.018 * k, 1.0 / len(freqs))
    return out


def ticks(seconds, per_second=14):
    out = np.zeros(int(SR * seconds), "float32")
    tick = tone(2400, 0.02, 260)
    for k in range(int(seconds * per_second)):
        place(out, tick, k / per_second, 0.5 + 0.5 * k / max(1, seconds * per_second))
    return out


def effects():
    """Every sound effect, placed to match the picture."""
    fx = np.zeros(int(SR * DUR), "float32")
    place(fx, chime(), 0.0, 1.0)                      # the notification arrives
    place(fx, buzz(), 0.06, 0.20)
    place(fx, thud(), 4.90, 0.55)                     # "No warning."
    for w in WHIPS:                                   # shot changes
        place(fx, whoosh(), w - 0.17, 0.20)
    place(fx, bell_chord([523.25, 659.25, 783.99]), 12.58, 0.26)   # Wylth appears
    place(fx, ticks(0.9), 16.70, 0.045)               # the score counts up
    place(fx, thud(), 17.53, 0.30)
    place(fx, ticks(0.5), 19.05, 0.04)
    for k, at in enumerate((23.70, 24.02, 24.34, 24.66, 24.98)):   # slips land in the cart
        place(fx, tone(560 + 70 * k, 0.16, 26, 0.2), at, 0.16)
    place(fx, bell_chord([783.99, 1046.5], 1.1, 5.0), 25.22, 0.20)  # tick
    place(fx, tone(880, 0.3, 14, 0.2), 26.9, 0.10)    # the label flips
    place(fx, bell_chord([261.63, 392.0, 523.25, 659.25], 2.6, 1.8), 34.0, 0.34)  # "The clients are yours."
    place(fx, thud(), 34.0, 0.32)
    place(fx, ticks(0.8), 35.8, 0.04)
    place(fx, tone(1046.5, 0.5, 9, 0.2), 37.3, 0.10)  # call to action
    return fx


PAPER_CUTS = [3.9, 5.9, 8.9, 12.4, 14.9, 18.9, 22.4, 25.9, 28.9, 33.9, 35.4, 39.4]


def pop_sound(freq=720.0):
    """A small soft pop for a paper shape arriving."""
    return tone(freq, 0.14, 34, 0.15)


def effects_paper(tmap=None, dur=DUR):
    """Sound effects for the cut-paper reel (render_paper.py): whooshes into cuts,
    stamp thuds, pops, counter ticks and a chime.

    tmap turns a time in the script into a time in the finished video, so the
    sounds follow the picture when the reel is re-timed to a real voice."""
    fx = np.zeros(int(SR * dur), "float32")
    tmap = tmap or (lambda x: x)

    def place(track, x, at, gain=1.0):                             # every cue goes through the map
        _place(track, x, tmap(at), gain)

    place(fx, chime(), 0.0, 1.0)                                    # the notification arrives
    place(fx, buzz(), 0.06, 0.20)
    for c in PAPER_CUTS:                                            # a whoosh into every cut
        _place(fx, whoosh(0.26), tmap(c) - 0.2, 0.15)
    for at in (4.9, 13.7, 25.3, 32.9, 34.45):                       # rubber stamps and the seal
        place(fx, thud(), at, 0.5)
    for at in (6.9, 7.8):                                           # calendar pages tearing off
        place(fx, whoosh(0.3), at, 0.11)
    for k, at in enumerate((9.15, 9.75, 10.35)):                    # notes pinned to the board
        place(fx, pop_sound(640 + 60 * k), at, 0.2)
    place(fx, pop_sound(420), 11.2, 0.2)                            # the question mark
    place(fx, bell_chord([523.25, 659.25, 783.99]), 12.52, 0.26)    # Wylth appears
    place(fx, ticks(0.95), 16.6, 0.045)                             # the needle climbs
    place(fx, thud(), 17.55, 0.26)
    place(fx, pop_sound(880), 19.35, 0.18)                          # two ticks
    place(fx, pop_sound(990), 20.15, 0.18)
    for at in (21.0, 21.45):                                        # a phone ringing
        place(fx, (tone(480, 0.3, 4, 0, 0.02) + tone(620, 0.3, 4, 0, 0.02)) * 0.5, at, 0.12)
    for k in range(5):                                              # tickets land in the cart
        place(fx, pop_sound(560 + 70 * k), 23.65 + 0.3 * k, 0.2)
    place(fx, pop_sound(780), 27.0, 0.16)                           # the icon turns over
    place(fx, bell_chord([783.99, 1046.5], 1.1, 5.0), 27.7, 0.18)   # the banner
    for at in (29.5, 30.7, 31.9):                                   # the promise, line by line
        place(fx, pop_sound(520), at, 0.14)
    for k in range(5):                                              # five clients
        place(fx, pop_sound(600 + 50 * k), 34.0 + 0.07 * k, 0.14)
    place(fx, bell_chord([261.63, 392.0, 523.25, 659.25], 2.4, 2.0), 34.45, 0.30)
    place(fx, ticks(0.8), 35.7, 0.04)                               # the score counts up
    place(fx, bell_chord([783.99, 1046.5], 1.2, 4.5), 37.3, 0.2)    # call to action
    return fx


def pad(freqs, seconds, attack=1.0, release=1.6):
    """A soft sustained chord: slightly detuned sines with a slow swell."""
    t = _t(seconds)
    out = np.zeros(len(t))
    for k, f in enumerate(freqs):
        wobble = 1 + 0.12 * np.sin(TAU * (0.11 + 0.03 * k) * t + k)
        out += (np.sin(TAU * f * t) + np.sin(TAU * f * 1.004 * t + 1.1)) * wobble / (1 + 0.35 * k)
    env = np.clip(t / attack, 0, 1) * np.clip((seconds - t) / release, 0, 1)
    return (out * env / len(freqs)).astype("float32")


def music(turn=12.5, close=39.3, dur=DUR):
    """Dark and still while the problem is on screen, warmer and moving from the turn.

    turn is when Wylth first appears, close is when the end card arrives."""
    m = np.zeros(int(SR * dur), "float32")
    place(m, pad([220.0, 261.63, 329.63, 164.81, 110.0], turn + 1.1, 1.5, 2.2), 0.0, 1.0)   # A minor drone
    chords = [
        [130.81, 196.00, 329.63],   # C
        [98.00, 196.00, 293.66],    # G
        [110.00, 164.81, 261.63],   # A minor
        [87.31, 174.61, 261.63],    # F
    ]
    step = 4.5
    k = 0
    while turn + k * step < close - 0.5:
        ch = chords[k % 4]
        place(m, pad([ch[0] * 2, ch[1] * 2, ch[2] * 2, ch[2], ch[0]], step + 1.8, 0.9, 1.8), turn + k * step, 0.95)
        k += 1
    beat = 60.0 / 92 / 2                                   # eighth notes at 92 bpm
    n = 0
    at = turn + 2.5
    while at < close - 0.7:                                # a light plucked pattern
        ch = chords[int((at - turn) / step) % 4]
        note = ch[(n * 2) % 3] * (4 if n % 4 == 3 else 2)
        place(m, tone(note, 0.5, 9.0, 0.12, 0.006), at, 0.30 if n % 4 == 0 else 0.20)
        at += beat
        n += 1
    place(m, pad([261.63, 392.00, 329.63, 523.25, 130.81], dur - close + 0.5, 0.6, 2.2), close, 0.9)   # resolve on C
    fade = int(SR * 1.8)
    m[-fade:] *= np.linspace(1, 0, fade) ** 1.5
    return m


def envelope(x, window=0.12):
    k = int(SR * window)
    return np.convolve(np.abs(x), np.ones(k) / k, "same")


def bed(voice=None, with_music=True, style="motion", timing=None):
    """Effects plus music, already balanced to sit under a voice at about -20 dB RMS.

    voice: the voice track on the same timeline, used to duck the music.
    timing: for a reel re-timed to a real voice, a dict with "map" (script time to
    video time), "turn", "close" and "dur".
    """
    if timing:
        fx = effects_paper(timing["map"], timing["dur"])
    else:
        fx = effects_paper() if style == "paper" else effects()
    out = fx * 0.5
    if with_music:
        m = music(timing["turn"], timing["close"], timing["dur"]) if timing else music()
        m = m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * 10 ** (-33 / 20.0)   # quiet: about -33 dB RMS
        if voice is not None:
            talking = np.clip(envelope(voice) * 14, 0, 1)
            m = m * (1.0 - 0.45 * talking)
        m = m * (1.0 - 0.5 * np.clip(envelope(fx) * 10, 0, 1))            # make room for effects too
        out = out + m
    return out.astype("float32")


def finish(track):
    """Keep the peaks under full scale by turning the whole track down if needed."""
    peak = float(np.abs(track).max())
    if peak > 0.97:
        track = track * (0.97 / peak)
    return track.astype("float32")
