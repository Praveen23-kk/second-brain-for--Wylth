# -*- coding: utf-8 -*-
"""Reel v3: the same script as v2, drawn in a cut-paper style.

    python render_paper.py --video reel-v3-silent.mp4
    python render_paper.py --sheet sheet.png 0.5 4.95 13.0      (preview frames)

The look (flat textured paper shapes with soft shadows, a screwed-on headline
sign, rubber stamps, counters, one paper caption scrap per spoken word, a new
wall colour and a hard cut for every voice line) follows the written style notes
of the open-source paper-reel skill by Haider Farooq (MIT). That skill only runs
on macOS, so nothing from it is installed or copied here: this file is our own
renderer, using numpy, OpenCV and Pillow, and it has no mascot.

All names, amounts and scores drawn here are invented sample data.
"""
import argparse
import math
import os
import subprocess

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1080, 1920, 30, 42.0
NAME = "K. Praveen Kumar"
FD = r"C:\Windows\Fonts"
FONTS = {"head": "seguibl.ttf", "chip": "ROCKB.TTF", "body": "segoeuib.ttf", "reg": "segoeui.ttf",
         "hand": "segoeprb.ttf", "stamp": "impact.ttf"}

CREAM, CREAM2 = (244, 240, 230), (228, 221, 205)
NAVY, INK = (30, 44, 84), (26, 28, 38)
MUSTARD, RED, GREEN = (232, 184, 48), (208, 70, 58), (52, 150, 92)
SALMON, CHIPTXT = (217, 124, 94), (250, 242, 228)
WOOD, CORK, GREY = (96, 66, 42), (198, 162, 114), (150, 152, 148)
WALLS = {"dusk": (72, 68, 104), "brick": (146, 64, 58), "slate": (122, 142, 140), "cork": (118, 86, 58),
         "teal": (70, 138, 126), "navy": (43, 59, 96), "sand": (203, 180, 140), "warm": (199, 154, 91),
         "plum": (90, 58, 88), "stone": (60, 72, 84), "green": (58, 118, 86), "deep": (38, 92, 96)}

DISCLAIMER = "Illustrative mock-up · sample data · not an official Wylth ad"

# One scene per voice line, with a hard cut just before the line starts.
CUTS = [0.0, 3.9, 5.9, 8.9, 12.4, 14.9, 18.9, 22.4, 25.9, 28.9, 33.9, 35.4, 39.4, DUR]
# (speech start, speech length, the words spoken)
LINES = [
    (0.25, 3.1, "This is how you find out you've lost a client."),
    (4.0, 1.8, "A redemption request. No warning."),
    (6.0, 2.3, "But the signs were there for weeks."),
    (9.0, 3.3, "Missed SIPs. A big withdrawal. Nobody joined the dots."),
    (12.5, 1.7, "Wylth joins them for you."),
    (15.0, 3.6, "Its churn predictor rates client risk, zero to a hundred."),
    (19.0, 3.3, "Updated weekly, with the reason. So you call first."),
    (22.5, 3.1, "Then place several clients' orders from one cart. Paperless."),
    (26.0, 2.6, "Your clients see your brand, on your app."),
    (29.0, 4.2, "Wylth promises never to run its own mutual fund distribution business."),
    (34.0, 1.2, "The clients are yours."),
    (35.5, 3.6, "Next time, see it coming. Ask Wylth for a demo."),
]

F = None  # the frame being drawn, float32 H x W x 3

# When a real voice is used, the voice is the clock: NEWCUTS holds where each
# scene really starts, and every scene is stretched or squeezed to fit its line.
NEWCUTS = None
OUT_DUR = DUR


def load_timing(path):
    """Read timing.json (made by make_timing.py) and re-time the reel to it."""
    global NEWCUTS, OUT_DUR, LINES
    import json
    data = json.load(open(path, encoding="utf-8"))
    NEWCUTS = [float(x) for x in data["cuts"]]
    OUT_DUR = NEWCUTS[-1]
    lines = []
    for i, (start, length) in enumerate(data["lines"]):
        f = (CUTS[i + 1] - CUTS[i]) / (NEWCUTS[i + 1] - NEWCUTS[i])
        lines.append((CUTS[i] + (start - NEWCUTS[i]) * f, length * f, LINES[i][2]))
    LINES = lines


def to_script(T):
    """Turn a time in the finished video into a time in the original script."""
    if NEWCUTS is None:
        return T
    T = min(max(T, 0.0), OUT_DUR - 1e-6)
    i = max(k for k in range(len(NEWCUTS) - 1) if T >= NEWCUTS[k])
    f = (CUTS[i + 1] - CUTS[i]) / (NEWCUTS[i + 1] - NEWCUTS[i])
    return min(CUTS[i] + (T - NEWCUTS[i]) * f, CUTS[i + 1] - 1e-4)

# ------------------------------------------------------------------ paper kit

_rng = np.random.default_rng(5)


def _noise(h, w):
    out = np.zeros((h, w), np.float32)
    for cell, amp in ((64, 0.45), (18, 0.33), (4, 0.22)):
        small = _rng.random((h // cell + 2, w // cell + 2)).astype(np.float32)
        out += amp * cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)
    return out


TEX = 0.88 + 0.20 * _noise(H + 600, W + 600)                       # mottled paper
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_vig = 1 - 0.26 * np.clip(((_xx - W / 2) / (W * 0.78)) ** 2 + ((_yy - H * 0.45) / (H * 0.72)) ** 2, 0, 1)
POST = (_vig * (1 + 0.05 * (_rng.random((H, W)).astype(np.float32) - 0.5)))[..., None]
WALL_SHADE = (1.07 - 0.14 * _yy / H)[..., None]


def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ev(t, t0, d):
    return cl((t - t0) / d)


def eo(x):
    return 1 - (1 - x) ** 3


def pop(t, t0, d=0.3):
    """Back-eased pop: 0 before t0, overshoots, settles on 1."""
    x = ev(t, t0, d)
    if x <= 0:
        return 0.0
    c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def rr(x, y, w, h, r=18, n=6):
    r = min(r, w / 2, h / 2)
    pts = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return np.array(pts, np.float32)


def ell(cx, cy, rx, ry=None, n=44):
    ry = rx if ry is None else ry
    a = np.linspace(0, math.tau, n, endpoint=False)
    return np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], 1).astype(np.float32)


def P(*pts):
    return np.array(pts, np.float32)


def strip(p0, p1, th):
    """A straight paper strip from p0 to p1, th pixels thick."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / ln * th / 2, dx / ln * th / 2
    return P((p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny), (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny))


def band(cx, cy, r0, r1, a0, a1, n=28):
    """A slice of a ring, angles in degrees, 0 = right, clockwise on screen."""
    a = np.radians(np.linspace(a0, a1, n))
    outer = np.stack([cx + r1 * np.cos(a), cy + r1 * np.sin(a)], 1)
    inner = np.stack([cx + r0 * np.cos(a[::-1]), cy + r0 * np.sin(a[::-1])], 1)
    return np.concatenate([outer, inner]).astype(np.float32)


def star(cx, cy, r, points=4, inner=0.42, rot=0.0):
    pts = []
    for i in range(points * 2):
        a = rot + math.pi * i / points
        rad = r if i % 2 == 0 else r * inner
        pts.append((cx + rad * math.sin(a), cy - rad * math.cos(a)))
    return np.array(pts, np.float32)


def xf(pts, cx, cy, ang=0.0, s=1.0, dx=0.0, dy=0.0):
    """Rotate (radians, clockwise on screen) and scale about (cx, cy), then move."""
    c, sn = math.cos(ang), math.sin(ang)
    x, y = (pts[:, 0] - cx) * s, (pts[:, 1] - cy) * s
    return np.stack([cx + x * c - y * sn + dx, cy + x * sn + y * c + dy], 1).astype(np.float32)


def piece(pts, col, shadow=0.34, sdy=9, tex=True, rim=0.09, alpha=1.0):
    """One cut-out paper shape: soft drop shadow, mottled fill, thin light rim."""
    polys = pts if isinstance(pts, list) else [pts]
    allp = np.concatenate(polys)
    m = 30 if shadow else 3
    x0 = int(max(0, math.floor(allp[:, 0].min()) - m))
    y0 = int(max(0, math.floor(allp[:, 1].min()) - m))
    x1 = int(min(W, math.ceil(allp[:, 0].max()) + m))
    y1 = int(min(H, math.ceil(allp[:, 1].max()) + m + (sdy if shadow else 0)))
    if x1 - x0 < 2 or y1 - y0 < 2 or alpha <= 0.01:
        return
    mask = np.zeros((y1 - y0, x1 - x0), np.uint8)
    for p in polys:
        cv2.fillPoly(mask, [np.round((p - (x0, y0)) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    roi = F[y0:y1, x0:x1]
    h, w = mask.shape
    if shadow:
        sm = cv2.resize(mask, (max(1, w // 4), max(1, h // 4)), interpolation=cv2.INTER_AREA)
        sh = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 2.4), (w, h), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
        sh = np.roll(sh, sdy, 0)
        sh[:sdy] = 0
        roi *= (1 - shadow * alpha * sh)[..., None]
    a = (mask.astype(np.float32) * (alpha / 255.0))[..., None]
    fill = np.array(col, np.float32)[None, None, :]
    if tex:
        fill = fill * TEX[y0 + 150:y1 + 150, x0 + 150:x1 + 150, None]
    roi[:] = roi * (1 - a) + fill * a
    if rim:
        up = np.roll(mask, 2, 0)
        roi += (np.clip(mask.astype(np.float32) - up, 0, 255) * (alpha * rim))[..., None]


_fonts, _tcache = {}, {}


def _font(kind, size):
    key = (kind, int(size))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(os.path.join(FD, FONTS[kind]), int(size))
    return _fonts[key]


def _timg(s, kind, size):
    key = (s, kind, int(size))
    if key not in _tcache:
        f = _font(kind, size)
        l, t, r, b = f.getbbox(s)
        im = Image.new("L", (max(2, r - l) + 12, max(2, b - t) + 12), 0)
        ImageDraw.Draw(im).text((6 - l, 6 - t), s, font=f, fill=255)
        if len(_tcache) > 900:
            _tcache.clear()
        _tcache[key] = np.asarray(im, np.float32) / 255.0
    return _tcache[key]


def text_w(s, kind, size):
    return _timg(s, kind, size).shape[1] - 12


def fit(s, kind, size, maxw):
    while size > 14 and text_w(s, kind, size) > maxw:
        size -= 2
    return size


def blit(a, x0, y0, col, alpha=1.0):
    """Lay a greyscale shape (0..1) onto the frame in one colour."""
    h, w = a.shape
    x0, y0 = int(round(x0)), int(round(y0))
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = min(w, W - x0), min(h, H - y0)
    if sx1 <= sx0 or sy1 <= sy0 or alpha <= 0.01:
        return
    m = (a[sy0:sy1, sx0:sx1] * alpha)[..., None]
    roi = F[y0 + sy0:y0 + sy1, x0 + sx0:x0 + sx1]
    roi[:] = roi * (1 - m) + np.array(col, np.float32) * m


def _turn(a, rot, scale):
    h, w = a.shape
    mat = cv2.getRotationMatrix2D((w / 2, h / 2), -math.degrees(rot), scale)
    c, s = abs(mat[0, 0]), abs(mat[0, 1])
    nw, nh = int(h * s + w * c) + 2, int(h * c + w * s) + 2
    mat[0, 2] += nw / 2 - w / 2
    mat[1, 2] += nh / 2 - h / 2
    return cv2.warpAffine(a, mat, (nw, nh), flags=cv2.INTER_LINEAR)


def text(s, x, y, size, col, kind="head", anchor="mm", rot=0.0, alpha=1.0, scale=1.0):
    if scale <= 0.02 or alpha <= 0.01:
        return
    a = _timg(s, kind, size)
    base_w = a.shape[1]
    if rot or scale != 1.0:
        a = _turn(a, rot, scale)
    h, w = a.shape
    if anchor == "lm":
        x0 = x + (base_w * scale - w) / 2 - 6 * scale
    elif anchor == "rm":
        x0 = x - (base_w * scale + w) / 2 + 6 * scale
    else:
        x0 = x - w / 2
    blit(a, x0, y - h / 2, col, alpha)


_stamps = {}


def stamp(s, x, y, col, t, t0, rot=-0.08, size=84):
    """A rubber stamp that slams down at t0: double border, inky, slightly crooked."""
    x_ = ev(t, t0, 0.13)
    if x_ <= 0:
        return
    key = (s, size)
    if key not in _stamps:
        f = _font("stamp", size)
        l, tp, r, b = f.getbbox(s)
        tw, th = r - l, b - tp
        w, h = tw + size, th + int(size * 0.8)
        im = Image.new("L", (w + 12, h + 12), 0)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([6, 6, w + 5, h + 5], radius=int(size * 0.22), outline=255, width=max(5, size // 11))
        g = max(9, size // 7)
        d.rounded_rectangle([6 + g, 6 + g, w + 5 - g, h + 5 - g], radius=int(size * 0.14), outline=255, width=max(2, size // 28))
        d.text((6 + (w - tw) / 2 - l, 6 + (h - th) / 2 - tp), s, font=f, fill=255)
        a = np.asarray(im, np.float32) / 255.0
        ink = _noise(a.shape[0], a.shape[1])
        _stamps[key] = a * np.clip(0.45 + 1.1 * ink, 0, 1)        # patchy ink
    sc = 1 + 1.5 * (1 - eo(x_))
    wob = 0.0 if x_ >= 1 else 0.05 * math.sin(x_ * 20)
    a = _turn(_stamps[key], rot + wob, sc)
    blit(a, x - a.shape[1] / 2, y - a.shape[0] / 2, col, min(1.0, x_ * 3) * 0.9)


# -------------------------------------------------------------------- props

def wall(col):
    F[:] = np.array(col, np.float32)[None, None, :] * TEX[:H, :W, None] * WALL_SHADE


def floor(y, col=WOOD):
    piece(P((0, y), (W, y), (W, H), (0, H)), col, shadow=0.3, sdy=-8, rim=0)
    piece(P((0, y), (W, y), (W, y + 20), (0, y + 20)), tuple(int(c * 0.72) for c in col), shadow=0, rim=0.05)


def sign(head, kicker="THE PROBLEM", kcol=RED, light_wall=False):
    text(DISCLAIMER, 540, 238, 23, INK if light_wall else CREAM, "body" if light_wall else "reg", alpha=0.8)
    piece(rr(96, 256, 920, 146, 16), (22, 34, 60))
    piece(rr(78, 270, 920, 146, 16), CREAM)
    for sx, sy in ((104, 294), (972, 294), (104, 392), (972, 392)):
        piece(ell(sx, sy, 9), GREY, shadow=0.2, sdy=3)
        piece(strip((sx - 6, sy - 3), (sx + 6, sy + 3), 2.5), (92, 94, 92), shadow=0, rim=0, tex=False)
    text(kicker, 136, 301, 24, kcol, "head", "lm")
    text(head, 538, 362, fit(head, "head", 62, 800), NAVY, "head")


def clock(cx, cy, r, t, speed=1.0):
    piece(ell(cx, cy, r + 12), NAVY)
    piece(ell(cx, cy, r), CREAM, shadow=0)
    for k in range(12):
        a = k * math.tau / 12
        piece(ell(cx + (r - 13) * math.sin(a), cy - (r - 13) * math.cos(a), 4), NAVY, shadow=0, rim=0, tex=False)
    for ang, ln, th in ((t * speed * 0.35 + 1.0, r * 0.52, 9), (t * speed * 2.4, r * 0.78, 6)):
        piece(strip((cx, cy), (cx + ln * math.sin(ang), cy - ln * math.cos(ang)), th), INK, shadow=0.2, sdy=3, rim=0)
    piece(ell(cx, cy, 8), RED, shadow=0, rim=0)


def plant(x, y, t, s=1.0):
    for k, (ang, ln) in enumerate(((-0.75, 150), (-0.2, 190), (0.35, 170), (0.9, 135))):
        a = ang + 0.05 * math.sin(t * 1.6 + k)
        leaf = xf(ell(x, y - 70 * s - ln * s / 2, 26 * s, ln * s / 2), x, y - 70 * s, a)
        piece(leaf, (60, 132, 84) if k % 2 else (76, 152, 98))
    piece(P((x - 62 * s, y - 86 * s), (x + 62 * s, y - 86 * s), (x + 46 * s, y), (x - 46 * s, y)), (190, 104, 72))


def books(x, y):
    for k, (w, col) in enumerate(((190, (64, 98, 140)), (160, RED), (176, MUSTARD))):
        piece(rr(x + 8 * k, y - 46 * (k + 1), w, 44, 6), col)


def lamp(x, y):
    piece(strip((x, y), (x + 34, y - 250), 12), INK)
    piece(rr(x - 60, y - 16, 120, 18, 8), INK)
    piece(P((x - 46, y - 250), (x + 114, y - 250), (x + 150, y - 150), (x - 82, y - 150)), MUSTARD)
    piece(P((x - 82, y - 150), (x + 150, y - 150), (x + 330, y), (x - 240, y)), (255, 240, 190), shadow=0, tex=False, rim=0, alpha=0.11)


def bunting(y, t, n=9):
    cols = (RED, MUSTARD, CREAM, GREEN, SALMON)
    for i in range(n):
        x = 40 + i * (W - 80) / n
        sag = 34 * math.sin(math.pi * (i + 0.5) / n)
        sw = 0.10 * math.sin(t * 2.2 + i * 0.9)
        piece(xf(P((x, y + sag), (x + 96, y + sag), (x + 48, y + sag + 92)), x + 48, y + sag, sw), cols[i % 5], shadow=0.25, sdy=6)


def stars(t, spots, col=MUSTARD):
    for k, (x, y, r) in enumerate(spots):
        piece(star(x, y, r * (0.8 + 0.25 * math.sin(t * 3 + k * 1.7)), 4, 0.36, t * 0.3 + k), col, shadow=0.2, sdy=4)


def phone(x, y, w, h, screen=(40, 46, 66), ang=0.0):
    cx, cy = x + w / 2, y + h / 2
    piece(xf(rr(x, y, w, h, 50), cx, cy, ang), INK)
    piece(xf(rr(x + 18, y + 18, w - 36, h - 36, 36), cx, cy, ang), screen, shadow=0, rim=0.04)
    piece(xf(rr(cx - 50, y + 30, 100, 20, 10), cx, cy, ang), INK, shadow=0, rim=0)


def tick(x, y, r, col=GREEN, s=1.0):
    if s <= 0.02:
        return
    piece(ell(x, y, r * s), col)
    piece(strip((x - 0.45 * r * s, y + 0.02 * r * s), (x - 0.12 * r * s, y + 0.36 * r * s), 0.2 * r * s), CREAM, shadow=0, rim=0, tex=False)
    piece(strip((x - 0.15 * r * s, y + 0.38 * r * s), (x + 0.46 * r * s, y - 0.34 * r * s), 0.2 * r * s), CREAM, shadow=0, rim=0, tex=False)


def note(x, y, w, h, col, lines, rot=0.0, s=1.0, pin=RED):
    """A pinned paper note. lines = [(text, size, font, colour)], stacked and centred."""
    if s <= 0.02:
        return
    cx, cy = x + w / 2, y + h / 2
    piece(xf(rr(x, y, w, h, 8), cx, cy, rot, s), col)
    total = sum(sz * 1.25 for _, sz, _, _ in lines)
    yy = -total / 2
    for txt, sz, kind, c in lines:
        oy = (yy + sz * 0.62) * s
        text(txt, cx - oy * math.sin(rot), cy + oy * math.cos(rot), sz, c, kind, rot=rot, scale=s)
        yy += sz * 1.25
    if pin:
        px, py = cx + (h / 2 - 20) * s * math.sin(rot), cy - (h / 2 - 20) * s * math.cos(rot)
        piece(ell(px, py, 13 * s), pin, shadow=0.4, sdy=5)
        piece(ell(px - 4 * s, py - 4 * s, 4 * s), (255, 200, 190), shadow=0, rim=0, tex=False)


def chips(t):
    """Captions: one paper scrap per spoken word, popping in as the word is said."""
    cur = None
    for i, (s, d, words) in enumerate(LINES):
        if CUTS[i] <= t < CUTS[i + 1]:
            cur = (s, d, words.split())
    if cur is None:
        return
    s, d, words = cur
    when = [s + 0.02 + k * d / len(words) for k in range(len(words))]
    sents, group = [], []
    for k, w in enumerate(words):                         # one sentence on screen at a time
        group.append(k)
        if w[-1] in ".?!":
            sents.append(group)
            group = []
    if group:
        sents.append(group)
    sent = sents[0]
    for g in sents:
        if t >= when[g[0]]:
            sent = g
    for size, maxrows in ((58, 2), (50, 2), (46, 3), (40, 3)):   # shrink until it fits the band
        rows, x = [[]], 92
        for j, k in enumerate(sent):
            ww = text_w(words[k], "chip", size) + int(size * 0.6)
            if rows[-1] and x + ww > 988:
                rows.append([])
                x = 92
            rows[-1].append((k, x, ww))
            x += ww + int(size * 0.2)
        if len(rows) <= maxrows:
            break
    pitch = size * 1.56
    y0 = 1385 - pitch * (len(rows) - 1) / 2
    for r, row in enumerate(rows):
        for k, x, ww in row:
            p = pop(t, when[k], 0.22)
            if p <= 0:
                continue
            cx, cy, hh = x + ww / 2, y0 + r * pitch, size * 1.34
            rot = ((k * 37) % 7 - 3) * 0.011
            piece(xf(rr(x, cy - hh / 2, ww, hh, 12), cx, cy, rot, p), SALMON, shadow=0.36)
            text(words[k], cx, cy - 1, size, CHIPTXT, "chip", rot=rot, scale=p)


# -------------------------------------------------------------------- scenes
# Each scene has a still part (drawn once and reused) and a moving part.

def _notif(x, y, w, s=1.0, big=False):
    """The redemption notification card."""
    h = w * (0.40 if big else 0.44)
    cx, cy = x + w / 2, y + h / 2
    piece(xf(rr(x, y, w, h, 22), cx, cy, 0, s), CREAM)
    k = w / 370.0 * s
    piece(ell(cx - 150 * k, cy - 40 * k, 16 * k), RED, shadow=0, rim=0)
    text("FUND ALERT", cx - 122 * k, cy - 41 * k, 20 * k, GREY, "body", "lm")
    text("now", cx + 160 * k, cy - 41 * k, 19 * k, GREY, "reg", "rm")
    text("Redemption request received", cx - 166 * k, cy + 6 * k, 25 * k, NAVY, "body", "lm")
    text("Client A · ₹18,40,000", cx - 166 * k, cy + 46 * k, 23 * k, INK, "reg", "lm")


def s1_still():
    wall(WALLS["dusk"])
    floor(1150)
    sign("YOU FOUND OUT TOO LATE")
    lamp(96, 1150)


def s1(t):
    clock(900, 540, 54, t)
    plant(945, 1150, t, 0.7)
    buzz = 0.035 * math.sin(t * 58) * (1 - ev(t, 0.05, 0.6)) if t < 0.65 else 0.0
    phone(280, 480, 520, 670, ang=-0.03 + buzz)
    text("9:41", 540, 610, 96, CREAM, "reg")
    _notif(312, 700, 456, 0.92 + 0.08 * min(1.0, pop(t, -0.05, 0.3)))
    for k in range(3):                                   # vibration marks
        a = ev(t, 0.05 + 0.08 * k, 0.5)
        if 0 < a < 1:
            for side in (-1, 1):
                x = 540 + side * (286 + 26 * k + 40 * a)
                piece(strip((x, 700), (x + side * 10, 770), 10), MUSTARD, shadow=0, alpha=1 - a)


def s2_still():
    wall(WALLS["brick"])
    floor(1150)
    sign("NO WARNING")
    note(110, 462, 150, 150, CREAM, [("DEC", 34, "head", RED), ("7", 62, "head", NAVY)], rot=-0.04)


def s2(t):
    clock(900, 530, 52, t)
    plant(150, 1150, t, 0.7)
    _notif(150, 630, 780, 0.9 + 0.1 * min(1.0, pop(t, 3.9, 0.28)), big=True)
    stamp("NO WARNING", 610, 1050, RED, t, 4.9, rot=-0.08, size=108)


def s3_still():
    wall(WALLS["slate"])
    floor(1150)
    sign("THE SIGNS WERE THERE", "FOR WEEKS", light_wall=True)
    note(96, 520, 170, 150, MUSTARD, [], rot=-0.06)
    note(828, 880, 170, 150, SALMON, [], rot=0.07)
    piece(rr(296, 500, 488, 600, 20), NAVY)


def _cal_page(month, dy=0.0, ang=0.0, alpha=1.0):
    cx, cy = 540, 800 + dy
    piece(xf(rr(318, 524 + dy, 444, 552, 12), cx, cy, ang), CREAM, alpha=alpha)
    piece(xf(rr(318, 524 + dy, 444, 128, 12), cx, cy, ang), RED, shadow=0, alpha=alpha)
    if alpha > 0.5:
        text(month, cx - (212) * math.sin(ang) * 0 + 0, 588 + dy, 54, CREAM, "head", rot=ang)
        for r in range(5):
            for q in range(7):
                p = xf(P((356 + q * 61, 712 + r * 72 + dy)), cx, cy, ang)[0]
                piece(ell(p[0], p[1], 9), (150, 158, 170), shadow=0, rim=0, tex=False)


def s3(t):
    clock(880, 560, 60, t, speed=-7.0)                    # hands running backwards
    plant(140, 1150, t, 0.85)
    months = ["DECEMBER", "NOVEMBER", "OCTOBER"]
    flips = (6.9, 7.8)
    idx = sum(1 for f in flips if t >= f)
    _cal_page(months[idx])
    for k, f in enumerate(flips):                         # the torn page falls away
        a = ev(t, f, 0.55)
        if 0 < a < 1:
            _cal_page(months[k], dy=380 * a * a, ang=(0.5 if k else -0.45) * a, alpha=1 - a ** 3)
    for rx in (420, 660):
        piece(rr(rx - 10, 486, 20, 62, 10), GREY, shadow=0.25, sdy=4)


NOTES = [(118, 500, 400, 150, -0.05, "SIP · Oct", "not received", 9.15),
         (560, 730, 400, 150, 0.04, "SIP · Nov", "not received", 9.75),
         (180, 990, 450, 150, -0.03, "Withdrawal", "₹2,00,000", 10.35)]


def _board(wallcol):
    wall(wallcol)
    piece(rr(52, 446, 976, 800, 18), (120, 84, 52))
    piece(rr(72, 466, 936, 760, 10), CORK, shadow=0.2, sdy=-5)


def _pin(n):
    x, y, w, h, rot = n[:5]
    return x + w / 2 + (h / 2 - 20) * math.sin(rot), y + h / 2 - (h / 2 - 20) * math.cos(rot)


def _draw_notes(t=99.0):
    for x, y, w, h, rot, a, b, t0 in NOTES:
        note(x, y, w, h, CREAM, [(a, 44, "body", NAVY), (b, 36, "body", RED)], rot=rot, s=pop(t, t0, 0.28))


def s4_still():
    _board(WALLS["cork"])
    sign("NOBODY JOINED THE DOTS")
    note(700, 500, 150, 130, MUSTARD, [], rot=0.08)
    note(100, 760, 140, 130, SALMON, [], rot=-0.07)
    note(770, 1010, 150, 140, (150, 190, 170), [], rot=0.05)


def s4(t):
    _draw_notes(t)
    q = pop(t, 11.2, 0.3)
    if q > 0:
        piece(ell(800, 930, 62 * q), MUSTARD)
        text("?", 800, 928, 84, NAVY, "head", scale=q)


def s5_still():
    _board(WALLS["teal"])
    sign("WYLTH JOINS THE DOTS", "WITH WYLTH", GREEN)
    note(700, 500, 150, 130, MUSTARD, [], rot=0.08)
    note(100, 760, 140, 130, SALMON, [], rot=-0.07)
    _draw_notes()


def s5(t):
    pins = [_pin(n) for n in NOTES]
    prog_ = ev(t, 12.6, 0.9)
    for k in range(2):                                    # red yarn from pin to pin
        a = cl(prog_ * 2 - k)
        if a > 0:
            p0, p1 = pins[k], pins[k + 1]
            piece(strip(p0, (p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a), 8), RED, shadow=0.3, sdy=5)
    for px, py in pins:
        piece(ell(px, py, 13), RED, shadow=0.4, sdy=5)
    q = pop(t, 12.52, 0.3)
    if q > 0:
        piece(xf(rr(650, 1010, 330, 150, 18), 815, 1085, 0.04, q), NAVY)
        text("Wylth", 815, 1083, 84, CREAM, "head", rot=0.04, scale=q)
    stamp("JOINED", 330, 880, GREEN, t, 13.7, rot=-0.12, size=92)


def s6_still():
    wall(WALLS["navy"])
    sign("CHURN RISK SCORE", "WITH WYLTH", GREEN)
    piece(rr(120, 470, 840, 760, 30), CREAM)
    text("CLIENT A", 540, 540, 40, NAVY, "head")
    for a0, a1, col in ((180, 240, GREEN), (240, 300, MUSTARD), (300, 360, RED)):
        piece(band(540, 960, 210, 300, a0 + 1.2, a1 - 1.2), col, shadow=0.2, sdy=5)
    text("0", 258, 1010, 40, NAVY, "head")
    text("100", 826, 1010, 40, NAVY, "head")
    text("risk score, out of 100", 540, 1178, 32, GREY, "body")


def s6(t):
    stars(t, [(110, 480, 22), (990, 560, 18), (70, 1100, 16), (1010, 1120, 22)])
    val = 82 * eo(ev(t, 16.6, 0.95))
    ang = math.radians(180 + 180 * val / 100.0)
    tipx, tipy = 540 + 250 * math.cos(ang), 960 + 250 * math.sin(ang)
    piece(strip((540, 960), (tipx, tipy), 16), NAVY, shadow=0.3, sdy=6)
    piece(ell(540, 960, 30), NAVY)
    bump = 1 + 0.18 * (1 - ev(t, 17.55, 0.25)) if t >= 17.55 else 1.0
    text(str(int(round(val))), 540, 1085, 130, RED if val > 70 else NAVY, "head", scale=bump)


def s7_still():
    wall(WALLS["sand"])
    floor(1160)
    sign("YOU CALL FIRST", "WITH WYLTH", GREEN, light_wall=True)
    piece(xf(rr(120, 480, 840, 500, 24), 540, 730, -0.015), CREAM)
    text("Client A", 190, 556, 54, NAVY, "head", "lm")
    piece(rr(700, 520, 210, 76, 38), RED)
    text("Risk 82", 805, 557, 40, CREAM, "head")
    piece(strip((170, 620), (910, 610), 4), CREAM2, shadow=0, rim=0)


def s7(t):
    plant(930, 1160, t, 0.6)
    for k, (label, t0) in enumerate((("Updated this week", 19.35), ("Reason: 2 SIPs missed", 20.15))):
        q = pop(t, t0, 0.28)
        y = 720 + k * 130
        tick(215, y, 40, GREEN, q)
        if q > 0:
            text(label, 290, y - 2, 48, INK, "body", "lm", alpha=min(1.0, q))
    q = pop(t, 21.0, 0.3)
    if q > 0:
        for k in range(2):                                # ringing arcs
            ph = (t * 1.6 + k * 0.5) % 1.0
            piece(band(790, 1060, 120 + 70 * ph, 132 + 70 * ph, 290, 350), GREEN, shadow=0, alpha=(1 - ph) * q)
        piece(ell(790, 1060, 108 * q), GREEN)
        piece(xf(rr(740, 1040, 100, 40, 20), 790, 1060, -0.8, q), CREAM, shadow=0.2, sdy=4)
        piece(xf(rr(150, 1010, 500, 100, 20), 400, 1060, 0.02, q), NAVY)
        text("Calling Client A…", 400, 1058, 44, CREAM, "body", rot=0.02, scale=q)


TICKETS = [("SIP", 190, 560), ("Purchase", 430, 520), ("Switch", 690, 560), ("SIP", 300, 700), ("Redeem", 590, 690)]


def s8_still():
    wall(WALLS["warm"])
    floor(1150, (120, 88, 60))
    sign("ONE CART", "WITH WYLTH", GREEN, light_wall=True)


def s8(t):
    bunting(444, t)
    landed = 0
    for k, (label, sx, sy) in enumerate(TICKETS):
        t0 = 23.2 + 0.3 * k
        a = eo(ev(t, t0, 0.45))
        if a >= 1:
            landed += 1
            piece(xf(rr(0, 0, 150, 96, 10), 75, 48, (k - 2) * 0.09, 1, 390 + k * 58 - 75 + 75, 880 - 48), CREAM)
            continue
        q = pop(t, 22.5 + 0.08 * k, 0.25)
        if q <= 0:
            continue
        x = sx + (540 - sx) * a
        y = sy + (900 - sy) * a - 170 * math.sin(math.pi * a)
        sc = q * (1 - 0.35 * a)
        piece(xf(rr(x - 105, y - 60, 210, 120, 12), x, y, (k - 2) * 0.05 + a * 0.6, sc), CREAM)
        text("Client %d" % (k + 1), x, y - 22 * sc, 24, GREY, "body", rot=(k - 2) * 0.05 + a * 0.6, scale=sc)
        text(label, x, y + 18 * sc, 38, NAVY, "head", rot=(k - 2) * 0.05 + a * 0.6, scale=sc)
    piece(P((320, 900), (790, 900), (735, 1090), (375, 1090)), (52, 66, 104))       # the basket
    for k in range(4):
        piece(strip((415 + k * 80, 912), (430 + k * 70, 1078), 7), (36, 48, 82), shadow=0, rim=0)
    piece(strip((238, 846), (322, 906), 16), INK)
    piece(strip((214, 846), (262, 846), 16), INK, shadow=0.2)
    for wx in (430, 690):
        piece(ell(wx, 1122, 30), INK)
        piece(ell(wx, 1122, 11), GREY, shadow=0, rim=0)
    if landed:
        q = pop(t, 23.2 + 0.3 * (landed - 1) + 0.45, 0.22)
        piece(xf(rr(330, 1172, 420, 84, 18), 540, 1214, -0.02, 0.9 + 0.1 * q), NAVY)
        text("%d client%s · 1 cart" % (landed, "" if landed == 1 else "s"), 540, 1212, 44, MUSTARD, "head", rot=-0.02)
    stamp("PAPERLESS", 730, 660, GREEN, t, 25.3, rot=0.09, size=92)


def s9_still():
    wall(WALLS["plum"])
    floor(1170, (70, 44, 66))
    sign("YOUR BRAND, YOUR APP", "WITH WYLTH", GREEN)
    phone(330, 480, 420, 690, screen=(36, 48, 84))
    cols = [(120, 150, 190), SALMON, (110, 170, 150), (190, 150, 110), None, (150, 130, 180), (200, 120, 120), (120, 180, 200), (170, 190, 120)]
    for k, col in enumerate(cols):
        if col:
            piece(rr(382 + (k % 3) * 112, 590 + (k // 3) * 150, 92, 92, 22), col, shadow=0.25, sdy=5)


def s9(t):
    stars(t, [(190, 560, 24), (900, 600, 20), (170, 1010, 18), (910, 1060, 24)], CREAM)
    flip = ev(t, 27.0, 0.36)
    sy = abs(math.cos(math.pi * flip))                    # the icon turns over
    piece(xf(rr(494, 740, 92, 92, 22), 540, 786, 0, 1.0), INK, shadow=0, alpha=0.0)
    piece(xf(P((494, 740), (586, 740), (586, 832), (494, 832)), 540, 786, 0, 1.0) * (1, sy) + (0, 786 * (1 - sy)),
          MUSTARD if flip >= 0.5 else (120, 128, 150), shadow=0.25, sdy=5)
    if sy > 0.35:
        text("YF" if flip >= 0.5 else "SP", 540, 786, 40 * sy, NAVY if flip >= 0.5 else CREAM, "head")
    label = "Your Firm" if flip >= 0.5 else "Some Platform"
    q = 0.6 + 0.4 * sy
    piece(xf(rr(540 - 105, 850, 210, 44, 12), 540, 872, 0, q), CREAM, shadow=0.25, sdy=4)
    text(label, 540, 871, 26, NAVY if flip >= 0.5 else GREY, "body", scale=q)
    q = pop(t, 27.7, 0.34)
    if q > 0:                                             # a banner in the distributor's name
        piece(xf(rr(360, 960, 360, 150, 16), 540, 1035, -0.03, q), MUSTARD)
        text("YOUR FIRM", 540, 1033, 56, NAVY, "head", rot=-0.03, scale=q)
        stars(t, [(300, 930, 26 * q), (790, 1010, 22 * q), (770, 620, 18 * q)], CREAM)


def s10_still():
    wall(WALLS["stone"])
    floor(1180)
    sign("WYLTH'S PROMISE", "WITH WYLTH", GREEN)
    piece(xf(rr(130, 470, 820, 690, 20), 540, 815, 0.012), MUSTARD)
    piece(xf(rr(152, 492, 776, 646, 14), 540, 815, 0.012), CREAM, shadow=0.15, sdy=3)
    text("PROMISE", 540, 560, 34, GREY, "head", rot=0.012)
    piece(strip((400, 596), (680, 599), 4), MUSTARD, shadow=0, rim=0)


def s10(t):
    for k, (line, t0) in enumerate((("No mutual fund", 29.5), ("distribution business", 30.7), ("of its own.", 31.9))):
        q = pop(t, t0, 0.3)
        text(line, 540, 690 + k * 100, 62, NAVY, "head", rot=0.012, scale=q)
    a = ev(t, 32.2, 0.7)
    if a > 0:                                             # a signature draws itself
        pts = [(250 + 220 * u, 1060 - 26 * math.sin(u * 13) * (1 - u * 0.5) - 14 * u) for u in np.linspace(0, a, int(4 + 40 * a))]
        for p0, p1 in zip(pts[:-1], pts[1:]):
            piece(strip(p0, p1, 5), NAVY, shadow=0, rim=0, tex=False)
    q = pop(t, 32.9, 0.26)
    if q > 0:                                             # a wax seal
        piece(star(790, 1040, 86 * q, 14, 0.86, 0.1), RED)
        piece(ell(790, 1040, 58 * q), (178, 54, 46), shadow=0, rim=0.05)
        text("W", 790, 1038, 60, CREAM, "head", scale=q)


def s11_still():
    wall(WALLS["green"])
    sign("THE CLIENTS ARE YOURS", "WITH WYLTH", GREEN)


def s11(t):
    q = pop(t, 34.0, 0.35)
    for k in range(12):                                   # paper rays
        a = k * math.tau / 12 + 0.1 * math.sin(t * 2)
        piece(xf(P((540, 800), (500, 420), (580, 420)), 540, 800, a, 0.6 + 0.4 * q), (86, 150, 110), shadow=0.12, sdy=4)
    for k, ch in enumerate("ABCDE"):
        s = pop(t, 34.0 + 0.07 * k, 0.3)
        x, y = 220 + k * 160, 760 - 70 * math.sin(math.pi * k / 4)
        if s > 0:
            piece(ell(x, y, 68 * s), CREAM)
            text(ch, x, y - 2, 64, NAVY, "head", scale=s)
    stamp("YOURS", 540, 1030, MUSTARD, t, 34.45, rot=-0.07, size=170)


def s12_still():
    wall(WALLS["deep"])
    sign("NEXT TIME, SEE IT COMING", "WITH WYLTH", GREEN)
    piece(rr(120, 470, 840, 480, 26), CREAM)
    text("Clients by churn risk", 180, 532, 40, NAVY, "head", "lm")
    piece(rr(150, 580, 780, 118, 20), (250, 216, 208), shadow=0.15, sdy=3)
    text("Client D", 190, 620, 42, NAVY, "head", "lm")
    text("Reason: large withdrawal", 190, 668, 28, RED, "body", "lm")
    for k, ch in enumerate("BCE"):
        y = 760 + k * 66
        text("Client " + ch, 190, y, 36, GREY, "body", "lm")
        piece(strip((180, y + 34), (900, y + 34), 3), CREAM2, shadow=0, rim=0)


def s12(t):
    stars(t, [(80, 500, 20), (1000, 480, 18), (1010, 1000, 22)])
    val = 76 * eo(ev(t, 35.7, 0.8))
    piece(rr(770, 596, 140, 86, 43), RED, shadow=0.2, sdy=4)
    text(str(int(round(val))), 840, 638, 52, CREAM, "head")
    q = pop(t, 37.3, 0.32)
    if q > 0:
        piece(xf(rr(150, 1000, 780, 190, 24), 540, 1095, -0.02, q), MUSTARD)
        text("Request a demo", 540, 1062, 62, NAVY, "head", rot=-0.02, scale=q)
        text("wylth.com", 540, 1136, 46, NAVY, "body", rot=-0.02, scale=q)


def s13_still():
    wall(WALLS["navy"])
    piece(xf(rr(130, 560, 820, 660, 30), 540, 890, -0.012), CREAM)
    text("wylth.com", 540, 740, 112, NAVY, "head", rot=-0.012)
    piece(strip((390, 826), (690, 822), 10), MUSTARD, shadow=0.15, sdy=3)
    if NAME:
        text("Made by " + NAME, 540, 930, 46, NAVY, "body", rot=-0.012)
        text("AI Implementation Intern assignment", 540, 1000, 34, INK, "reg", rot=-0.012)
    else:
        text("AI Implementation Intern assignment", 540, 960, 38, NAVY, "body", rot=-0.012)
    text("Not an official Wylth ad", 540, 1120, 30, GREY, "body", rot=-0.012)


def s13(t):
    stars(t, [(150, 480, 30), (930, 500, 24), (960, 1290, 28), (130, 1300, 22), (540, 380, 20)])


SCENES = [(s1_still, s1), (s2_still, s2), (s3_still, s3), (s4_still, s4), (s5_still, s5), (s6_still, s6),
          (s7_still, s7), (s8_still, s8), (s9_still, s9), (s10_still, s10), (s11_still, s11),
          (s12_still, s12), (s13_still, s13)]

_still = {"i": -1, "img": None}


def render(t, safe=False):
    global F
    i = max(k for k in range(len(SCENES)) if t >= CUTS[k])
    if _still["i"] != i:                                  # draw the still part once per scene
        F = np.zeros((H, W, 3), np.float32)
        SCENES[i][0]()
        _still["i"], _still["img"] = i, F.copy()
    F = _still["img"].copy()
    SCENES[i][1](t)
    chips(t)
    out = np.clip(F * POST, 0, 255).astype(np.uint8)
    since = t - CUTS[i]
    if i > 0 and since < 0.12:                            # a small punch-in on every cut
        s = 1 + 0.04 * (1 - eo(since / 0.12))
        m = np.array([[s, 0, W / 2 * (1 - s)], [0, s, H * 0.42 * (1 - s)]], np.float64)
        out = cv2.warpAffine(out, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if safe:
        cv2.rectangle(out, (100, 220), (980, 1500), (255, 0, 0), 3)
    return out


def write_video(path):
    import imageio_ffmpeg
    log = open(path + ".ffmpeg.log", "wb")
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264",
           "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=log, stderr=log)
    n = int(round(OUT_DUR * FPS))
    for k in range(n):
        p.stdin.write(render(to_script(k / FPS)).tobytes())
        if k % 150 == 0:
            print("frame %d / %d" % (k, n), flush=True)
    p.stdin.close()
    code = p.wait()
    log.close()
    print("ffmpeg exit code", code, flush=True)
    return code


def write_sheet(path, times, cols=6, tw=300, safe=False):
    th = tw * H // W
    rows = (len(times) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (60, 60, 60))
    for k, t in enumerate(times):
        im = Image.fromarray(render(to_script(t), safe)).resize((tw - 4, th - 4), Image.LANCZOS)
        sheet.paste(im, ((k % cols) * tw + 2, (k // cols) * th + 2))
    sheet.save(path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--video")
    ap.add_argument("--sheet")
    ap.add_argument("--safe", action="store_true")
    ap.add_argument("--timing", help="timing.json: follow a real voice instead of the planned timings")
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--tw", type=int, default=300)
    ap.add_argument("times", nargs="*", type=float)
    args = ap.parse_args()
    if args.timing:
        load_timing(args.timing)
    if args.sheet:
        write_sheet(args.sheet, args.times, args.cols, args.tw, args.safe)
    if args.video:
        raise SystemExit(write_video(args.video))
