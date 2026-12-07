# -*- coding: utf-8 -*-
"""Render the Wylth reel from outputs/reel-script-v2.md.

Every frame is drawn with Pillow at 2x size and scaled down, then piped to the
ffmpeg binary that ships with the imageio-ffmpeg package. No other tools needed.

    python render_reel.py --video reel-silent.mp4
    python render_reel.py --sheet sheet.png 0.5 4.8 7.5      (preview frames)

All names, amounts and scores drawn here are invented sample data.
"""
import argparse
import math
import os
import subprocess
from contextlib import contextmanager

from PIL import Image, ImageDraw, ImageFont

W, H, FPS, S = 1080, 1920, 30, 2
DUR = 42.0
NAME = "K. Praveen Kumar"  # put your name here to show "Made by <name>" on the end card

FONT_DIR = r"C:\Windows\Fonts"
FONT_FILES = {"r": "segoeui.ttf", "b": "segoeuib.ttf", "l": "segoeuil.ttf", "sl": "segoeuisl.ttf"}

BG = (10, 14, 22)
CARD = (21, 26, 38)
CARD2 = (30, 36, 50)
LINE = (46, 54, 70)
EDGE = (70, 78, 96)
WHITE = (244, 246, 250)
SOFT = (205, 210, 222)
GREY = (150, 159, 174)
DIM = (96, 105, 120)
RED = (255, 84, 84)
ACC = (76, 217, 160)
BLUE = (38, 110, 235)

RUNNING_CAPTION = "Illustrative mock-up · sample data · not an official Wylth ad"

_fonts = {}


def font(kind, size):
    key = (kind, max(2, int(round(size * S))))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(os.path.join(FONT_DIR, FONT_FILES[kind]), key[1])
    return _fonts[key]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, a, b):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return clamp((t - a) / (b - a))


def ease(x):
    return 1 - (1 - x) ** 3


def eio(x):
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def mix(c1, c2, a):
    """Colour c1 at opacity a over colour c2."""
    return tuple(int(round(c2[i] + (c1[i] - c2[i]) * a)) for i in range(3))


class Canvas:
    """Thin wrapper so scenes work in 1080x1920 units and can fade as a group."""

    def __init__(self, base):
        self.img = base.copy()
        self.d = ImageDraw.Draw(self.img)
        self.a = 1.0

    @contextmanager
    def alpha(self, a):
        old = self.a
        self.a = old * clamp(a)
        try:
            yield
        finally:
            self.a = old

    def col(self, c):
        return mix(c, BG, self.a)

    def rrect(self, x0, y0, x1, y1, r, fill=None, outline=None, width=1):
        if x1 - x0 < 1 or y1 - y0 < 1 or self.a <= 0.004:
            return
        r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
        self.d.rounded_rectangle(
            [x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S,
            fill=self.col(fill) if fill else None,
            outline=self.col(outline) if outline else None,
            width=max(1, int(round(width * S))))

    def circle(self, cx, cy, r, fill=None, outline=None, width=1):
        if r < 0.5 or self.a <= 0.004:
            return
        self.d.ellipse(
            [(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
            fill=self.col(fill) if fill else None,
            outline=self.col(outline) if outline else None,
            width=max(1, int(round(width * S))))

    def line(self, pts, fill, width=2):
        if self.a <= 0.004:
            return
        self.d.line([(x * S, y * S) for x, y in pts], fill=self.col(fill),
                    width=max(1, int(round(width * S))), joint="curve")

    def text(self, x, y, s, f, fill, anchor="la"):
        if self.a <= 0.004:
            return
        self.d.text((x * S, y * S), s, font=f, fill=self.col(fill), anchor=anchor)

    def tw(self, s, f):
        return self.d.textlength(s, font=f) / S

    def fit(self, s, kind, size, maxw):
        while size > 10 and self.tw(s, font(kind, size)) > maxw:
            size -= 1
        return font(kind, size)


def make_base(tint=(9, 13, 24)):
    """Dark background with a soft glow behind the scene area, lightly dithered."""
    import numpy as np
    rng = np.random.default_rng(7)
    hh, ww = H * S, W * S
    yy, xx = np.mgrid[0:hh, 0:ww].astype("float32")
    d = np.sqrt(((xx - ww / 2) / (ww * 0.95)) ** 2 + ((yy - hh * 0.40) / (hh * 0.62)) ** 2)
    g = np.clip(1 - d, 0, 1) ** 2
    arr = np.empty((hh, ww, 3), "float32")
    for i, add in enumerate(tint):
        arr[..., i] = BG[i] + add * g
    arr += rng.uniform(-0.6, 0.6, arr.shape).astype("float32")
    return Image.fromarray(np.clip(arr, 0, 255).astype("uint8"), "RGB")


# ---------------------------------------------------------------- phone parts

PH = (260, 320, 820, 1220)


def phone_frame(c, sc=1.0, o=(540, 640), screen=(14, 18, 28)):
    def X(x):
        return o[0] + (x - o[0]) * sc

    def Y(y):
        return o[1] + (y - o[1]) * sc

    x0, y0, x1, y1 = PH
    c.rrect(X(x0), Y(y0), X(x1), Y(y1), 64 * sc, fill=(26, 31, 43), outline=EDGE, width=3)
    c.rrect(X(x0 + 14), Y(y0 + 14), X(x1 - 14), Y(y1 - 14), 52 * sc, fill=screen)
    c.rrect(X(480), Y(y0 + 30), X(600), Y(y0 + 58), 14 * sc, fill=(26, 31, 43))
    return X, Y


def lock_screen(c, sc=1.0, pulse=0.0, bump=0.0):
    X, Y = phone_frame(c, sc)
    c.text(X(540), Y(470), "9:41", font("l", 120 * sc), WHITE, "mm")
    c.text(X(540), Y(562), "Monday", font("r", 30 * sc), GREY, "mm")
    ny = 640 + bump
    note = (38, 44, 60)
    if pulse > 0:
        g = 34 * pulse
        with c.alpha(1 - pulse * 0.75):
            c.rrect(X(290 - g), Y(ny - g), X(790 + g), Y(ny + 180 + g), (26 + g) * sc,
                    outline=RED, width=3)
    c.rrect(X(290), Y(ny), X(790), Y(ny + 180), 26 * sc, fill=note,
            outline=mix(RED, EDGE, clamp(pulse * 1.4)), width=2 + 2 * pulse)
    c.rrect(X(314), Y(ny + 22), X(358), Y(ny + 66), 12 * sc, fill=RED)
    c.text(X(336), Y(ny + 43), "₹", font("b", 28 * sc), WHITE, "mm")
    c.text(X(374), Y(ny + 44), "FUND ALERT", font("b", 21 * sc), GREY, "lm")
    c.text(X(766), Y(ny + 44), "now", font("r", 21 * sc), DIM, "rm")
    c.text(X(314), Y(ny + 104), "Redemption request received", font("b", 29 * sc), WHITE, "lm")
    c.text(X(314), Y(ny + 146), "Client A · ₹18,40,000", font("r", 28 * sc), SOFT, "lm")
    c.rrect(X(470), Y(1180), X(610), Y(1188), 4 * sc, fill=(92, 100, 116))


# --------------------------------------------------------------------- scenes

def scene_hook(c, t):
    """Shots 1-2, 0:00-0:06. Lit notification from the first frame, then a push in."""
    if t < 4:
        lock_screen(c, 1.0, bump=-10 * (1 - ease(prog(t, 0, 0.3))))
    else:
        u = t - 4
        lock_screen(c, lerp(1.0, 1.06, eio(prog(u, 0, 2.0))),
                    pulse=math.sin(math.pi * prog(u, 0.45, 1.25)))


def notif_chip(c):
    c.rrect(610, 340, 990, 432, 22, fill=(38, 44, 60), outline=EDGE, width=2)
    c.circle(646, 386, 10, fill=RED)
    c.text(672, 372, "Redemption request", font("b", 23), WHITE, "lm")
    c.text(672, 403, "Client A · ₹18,40,000", font("r", 21), GREY, "lm")


def calendar(c, month, sy=1.0):
    x0, y0, x1, y1 = 300, 580, 780, 1110
    paper = (198, 203, 212)

    def Y(y):
        return y0 + (y - y0) * sy

    c.rrect(x0, Y(y0), x1, Y(y1), 36 * sy, fill=paper)
    c.rrect(x0, Y(y0), x1, Y(y0 + 132), 36 * sy, fill=RED)
    c.rrect(x0, Y(y0 + 66), x1, Y(y0 + 132), 0, fill=RED)
    if sy > 0.7:
        c.text(540, Y(y0 + 68), month, font("b", 50), WHITE, "mm")
        for r in range(5):
            for q in range(7):
                c.circle(x0 + 60 + q * 60, Y(y0 + 196 + r * 66), 9, fill=(120, 128, 142))
    for rx in (x0 + 120, x1 - 120):
        c.rrect(rx - 9, y0 - 26, rx + 9, y0 + 26, 9, fill=(120, 128, 144))


def scene_weeks(c, u):
    """Shot 3, 0:06-0:09. The notification shrinks away; a calendar flips backwards."""
    if u < 0.45:
        p = eio(prog(u, 0, 0.45))
        with c.alpha(1 - p):
            lock_screen(c, lerp(1.06, 0.78, p))
    with c.alpha(prog(u, 0.25, 0.6)):
        notif_chip(c)
    months = ["DECEMBER", "NOVEMBER", "OCTOBER"]
    idx, sy = 0, 1.0
    for k, f in enumerate((1.05, 1.95)):
        if u >= f + 0.3:
            idx = k + 1
        elif u >= f + 0.15:
            idx, sy = k + 1, (u - f - 0.15) / 0.15
        elif u >= f:
            idx, sy = k, 1 - (u - f) / 0.15
    with c.alpha(prog(u, 0.3, 0.6)):
        calendar(c, months[idx], max(0.04, sy))


STMT = [("SIP · Oct · not received", (150, 470)),
        ("SIP · Nov · not received", (400, 760)),
        ("Withdrawal · ₹2,00,000", (200, 1050))]
JOIN_X, JOIN_Y = 290, (620, 710, 800)


def stmt_row(c, x, y, text, tone, rule):
    c.text(x, y, text, font("r", 36), mix(WHITE, GREY, tone), "lm")
    with c.alpha(rule):
        c.line([(x, y + 34), (x + 520, y + 34)], (40, 48, 62), 2)


def scene_signs(c, u):
    """Shot 4, 0:09-0:12.5. Three plain statement lines, far apart, nothing highlighted."""
    for (text, (x, y)), start in zip(STMT, (0.15, 0.6, 1.5)):
        with c.alpha(prog(u, start, start + 0.45)):
            stmt_row(c, x, y, text, 0.0, 1.0)


def scene_join(c, u):
    """Shot 5, 0:12.5-0:15. The lines come together, a line joins them, 'Wylth' types on."""
    p = eio(prog(u, 0.0, 0.7))
    for (text, (x, y)), ty in zip(STMT, JOIN_Y):
        stmt_row(c, lerp(x, JOIN_X, p), lerp(y, ty, p), text, p, 1 - p)
    q = eio(prog(u, 0.6, 1.15))
    dx = JOIN_X - 38
    if q > 0:
        c.line([(dx, JOIN_Y[0]), (dx, lerp(JOIN_Y[0], JOIN_Y[2], q))], ACC, 5)
    for ty, s in zip(JOIN_Y, (0.55, 0.8, 1.05)):
        c.circle(dx, ty, 11 * ease(prog(u, s, s + 0.2)), fill=ACC)
    word = "Wylth"
    f = font("b", 132)
    n = int(clamp((u - 0.1) / 0.1 + 1, 0, len(word)))
    x0 = 540 - c.tw(word, f) / 2
    if n:
        c.text(x0, 410, word[:n], f, WHITE, "lm")
    if u < 1.6 and int(u * 4) % 2 == 0:
        cx = x0 + c.tw(word[:n], f) + 8
        c.rrect(cx, 350, cx + 8, 445, 3, fill=ACC)


def list_card(c, rows, subtitle="this week"):
    """rows: dicts with name, y, and optionally hl, score, bar, reason."""
    c.rrect(150, 390, 930, 1210, 34, fill=CARD, outline=LINE, width=2)
    c.text(195, 450, "Clients by churn risk", font("b", 36), WHITE, "lm")
    c.text(885, 452, subtitle, font("r", 24), DIM, "rm")
    c.line([(180, 500), (900, 500)], LINE, 2)
    for r in sorted(rows, key=lambda r: r.get("hl", 0)):
        y, hl = r["y"], r.get("hl", 0)
        if hl > 0:
            c.rrect(168, y - 48, 912, y + 48, 20, fill=mix((66, 27, 36), CARD, hl),
                    outline=mix(RED, CARD, hl * 0.7), width=2)
        c.circle(222, y, 29, fill=mix((96, 38, 46), (44, 52, 68), hl))
        c.text(222, y - 1, r["name"][-1], font("b", 26), mix(WHITE, GREY, hl), "mm")
        if r.get("reason") and hl > 0.5:
            c.text(270, y - 17, r["name"], font("b", 33), WHITE, "lm")
            c.text(270, y + 24, r["reason"], font("r", 26), (255, 158, 158), "lm")
        else:
            c.text(270, y, r["name"], font("b" if hl > 0.5 else "r", 34), mix(WHITE, SOFT, hl), "lm")
        if hl > 0 and "score" in r:
            with c.alpha(hl):
                bx0, bx1 = (600, 790) if r.get("reason") else (520, 790)
                c.rrect(bx0, y - 7, bx1, y + 7, 7, fill=(46, 54, 70))
                fillw = (bx1 - bx0) * r.get("bar", 0) / 100.0
                if fillw > 14:
                    c.rrect(bx0, y - 7, bx0 + fillw, y + 7, 7, fill=RED)
                c.text(888, y - 2, str(int(round(r["score"]))), font("b", 46), RED, "rm")
        elif hl <= 0:
            c.text(886, y - 3, "›", font("r", 40), DIM, "rm")


def row_y(i):
    return 562 + i * 105


def scene_list(c, u):
    """Shot 6, 0:15-0:19. The list re-sorts; Client A rises to the top with 82 in red."""
    p = eio(prog(u, 0.9, 1.7))
    hl = prog(u, 1.5, 1.9)
    val = 82 * ease(prog(u, 1.7, 2.6))
    rows = []
    for i, n in enumerate("BCD"):
        rows.append({"name": "Client " + n, "y": lerp(row_y(i), row_y(i + 1), p)})
    rows.append({"name": "Client A", "y": lerp(row_y(3), row_y(0), p), "hl": hl,
                 "score": val, "bar": val})
    rows.append({"name": "Client E", "y": row_y(4)})
    rows.append({"name": "Client F", "y": row_y(5)})
    with c.alpha(prog(u, 0, 0.25)):
        list_card(c, rows)


def scene_reason(c, u):
    """Shot 7 first half, 0:19-0:20.9. Client A's row opened, with the reason."""
    with c.alpha(prog(u, 0, 0.2)):
        c.rrect(150, 430, 930, 1180, 34, fill=CARD, outline=LINE, width=2)
        c.circle(242, 520, 40, fill=(96, 38, 46))
        c.text(242, 519, "A", font("b", 36), WHITE, "mm")
        c.text(304, 520, "Client A", font("b", 46), WHITE, "lm")
        c.line([(180, 592), (900, 592)], LINE, 2)
        val = 82 * ease(prog(u, 0.05, 0.6))
        c.text(540, 652, "Risk", font("r", 34), GREY, "mm")
        c.text(540, 772, str(int(round(val))), font("b", 170), RED, "mm")
        c.rrect(230, 878, 850, 894, 8, fill=(46, 54, 70))
        if val > 3:
            c.rrect(230, 878, 230 + 620 * val / 100, 894, 8, fill=RED)
        c.text(230, 924, "0", font("r", 24), DIM, "lm")
        c.text(850, 924, "100", font("r", 24), DIM, "rm")
    with c.alpha(prog(u, 0.55, 0.8)):
        c.text(230, 992, "Reason", font("r", 28), GREY, "lm")
        c.text(230, 1042, "2 SIPs missed", font("b", 44), WHITE, "lm")
    with c.alpha(prog(u, 0.95, 1.2)):
        c.circle(241, 1120, 9, fill=ACC)
        c.text(264, 1119, "Updated this week", font("r", 30), SOFT, "lm")


def scene_dial(c, u):
    """Shot 7 second half, 0:20.9-0:22.5. An ordinary phone dial screen."""
    with c.alpha(prog(u, 0, 0.15)):
        phone_frame(c, 1.0, screen=(12, 30, 26))
        for k in range(2):
            ph = (u * 0.8 + k * 0.5) % 1.0
            with c.alpha((1 - ph) * 0.7):
                c.circle(540, 590, 84 + 70 * ph, outline=ACC, width=3)
        c.circle(540, 590, 84, fill=(30, 66, 56), outline=ACC, width=3)
        c.text(540, 588, "A", font("b", 80), WHITE, "mm")
        dots = "…" if int(u * 3) % 2 == 0 else ""
        f = font("b", 44)
        x0 = 540 - c.tw("Calling Client A…", f) / 2
        c.text(x0, 760, "Calling Client A" + dots, f, WHITE, "lm")
        c.text(540, 818, "mobile", font("r", 26), GREY, "mm")
        c.circle(540, 1070, 54, fill=RED)
        c.rrect(512, 1062, 568, 1078, 8, fill=WHITE)


SLIPS = [("Client 1", "SIP", (255, 470)), ("Client 2", "Purchase", (540, 470)),
         ("Client 3", "Switch", (825, 470)), ("Client 4", "SIP", (397, 640)),
         ("Client 5", "Redeem", (683, 640))]


def slip(c, cx, cy, sc, who, kind):
    w, h = 230 * sc, 124 * sc
    c.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 20 * sc, fill=CARD2, outline=EDGE, width=2)
    if sc > 0.45:
        c.text(cx - w / 2 + 22 * sc, cy - 27 * sc, who, font("r", 22 * sc), GREY, "lm")
        c.text(cx - w / 2 + 22 * sc, cy + 19 * sc, kind, font("b", 34 * sc), WHITE, "lm")


def scene_cart(c, u):
    """Shot 8, 0:22.5-0:26. Five order slips fly into one cart."""
    a_in = prog(u, 0, 0.25)
    landed = sum(1 for i in range(5) if u >= 0.7 + i * 0.32 + 0.5)
    done = prog(u, 2.6, 2.9)
    cart = mix(ACC, (214, 220, 232), done)
    with c.alpha(a_in):
        c.line([(332, 892), (384, 892), (410, 950)], cart, 7)
        c.line([(410, 950), (690, 950), (660, 1062), (440, 1062), (410, 950)], cart, 7)
        for wx in (462, 638):
            c.circle(wx, 1106, 20, outline=cart, width=7)
        for i in range(landed):
            c.rrect(442 + i * 46, 972, 478 + i * 46, 1040, 8, fill=mix(ACC, SOFT, done))
        for i, (who, kind, (sx, sy)) in enumerate(SLIPS):
            s0 = 0.7 + i * 0.32
            p = eio(prog(u, s0, s0 + 0.5))
            if p >= 1:
                continue
            with c.alpha(1 - prog(p, 0.8, 1.0)):
                slip(c, lerp(sx, 550, p), lerp(sy, 1000, p) - 70 * math.sin(math.pi * p),
                     lerp(1.0, 0.28, p), who, kind)
        if landed:
            label = "%d client%s · 1 cart" % (landed, "" if landed == 1 else "s")
            c.text(540, 1196, label, font("b", 46), mix(ACC, WHITE, done), "mm")
    k = ease(prog(u, 2.7, 3.0))
    if k > 0:
        c.circle(748, 918, 38 * k, fill=ACC)
        if k > 0.6:
            c.line([(730, 919), (743, 933), (768, 904)], (8, 40, 28), 7)


def scene_brand(c, u):
    """Shot 9, 0:26-0:29. The app label flips to 'Your Firm', then the app opens."""
    scr = (16, 21, 36)
    tints = [(58, 70, 96), (74, 62, 98), (50, 84, 92), (88, 72, 62), (60, 84, 72), (84, 62, 84)]
    with c.alpha(prog(u, 0, 0.2)):
        phone_frame(c, 1.0, screen=scr)
        k = 0
        for ry in (470, 640, 810, 980):
            for cx in (380, 540, 700):
                if (cx, ry) == (540, 640):
                    continue
                c.rrect(cx - 52, ry - 52, cx + 52, ry + 52, 26, fill=tints[k % 6])
                c.rrect(cx - 32, ry + 72, cx + 32, ry + 82, 5, fill=(52, 60, 78))
                k += 1
        flip = prog(u, 0.8, 1.2)
        ring = 0.5 + 0.5 * math.sin(u * 7)
        with c.alpha(prog(u, 0.15, 0.4) * (0.45 + 0.55 * ring)):
            c.rrect(476, 576, 604, 704, 34, outline=ACC, width=4)
        c.rrect(488, 588, 592, 692, 26, fill=mix(BLUE, (70, 84, 112), eio(flip)))
        if flip < 0.5:
            with c.alpha(1 - flip * 2):
                c.text(540, 639, "SP", font("b", 40), WHITE, "mm")
                c.text(540, 718 - 12 * flip * 2, "Some Platform", font("r", 21), GREY, "mm")
        else:
            with c.alpha(flip * 2 - 1):
                c.text(540, 639, "YF", font("b", 40), WHITE, "mm")
                c.text(540, 730 - 12 * (flip * 2 - 1), "Your Firm", font("b", 23), WHITE, "mm")
        p = eio(prog(u, 1.65, 2.15))
        if p > 0:
            c.rrect(lerp(488, 274, p), lerp(588, 334, p), lerp(592, 806, p), lerp(692, 1206, p),
                    lerp(26, 52, p), fill=mix((16, 44, 112), BLUE, p))
            with c.alpha(prog(u, 2.1, 2.4)):
                c.circle(540, 660, 74, fill=WHITE)
                c.text(540, 658, "YF", font("b", 58), BLUE, "mm")
                c.text(540, 812, "Your Firm", font("b", 68), WHITE, "mm")
                c.rrect(440, 900, 640, 908, 4, fill=(40, 70, 150))
                c.rrect(440, 900, 440 + 200 * prog(u, 2.2, 3.0), 908, 4, fill=WHITE)


def scene_promise(c, u):
    """Shots 10-12, 0:29-0:35.5. Three lines of text. The card is the caption here."""
    dim = eio(prog(u, 5.0, 5.3))
    up = -70 * dim
    tone = lerp(1.0, 0.38, dim)
    a1 = prog(u, 0.0, 0.3)
    with c.alpha(a1 * tone):
        c.text(540, 700 + up + 14 * (1 - ease(a1)), "Wylth's promise:", font("sl", 54), SOFT, "mm")
    a2 = prog(u, 2.0, 2.3)
    with c.alpha(a2 * tone):
        f = c.fit("No mutual fund distribution", "b", 62, 900)
        dy = up + 14 * (1 - ease(a2))
        c.text(540, 812 + dy, "No mutual fund distribution", f, WHITE, "mm")
        c.text(540, 896 + dy, "business of its own.", f, WHITE, "mm")
    a3 = prog(u, 5.0, 5.25)
    if a3 > 0:
        size = lerp(92, 80, ease(a3))
        with c.alpha(a3):
            c.text(540, 1070, "The clients are yours.", c.fit("The clients are yours.", "b", size, 940), ACC, "mm")
            c.rrect(540 - 150 * ease(prog(u, 5.2, 5.6)), 1140, 540 + 150 * ease(prog(u, 5.2, 5.6)), 1146, 3, fill=ACC)


def scene_next(c, u):
    """Shot 13, 0:35.5-0:39.5. The list again, with a different client flagged."""
    val = 76 * ease(prog(u, 0.3, 1.1))
    pulse = 0.85 + 0.15 * math.sin(u * 5)
    rows = [{"name": "Client D", "y": row_y(0), "hl": pulse, "score": val, "bar": val,
             "reason": "Reason: large withdrawal"}]
    for i, n in enumerate("BCEFG"):
        rows.append({"name": "Client " + n, "y": row_y(i + 1)})
    with c.alpha(prog(u, 0, 0.25)):
        list_card(c, rows)


def scene_end(c, u):
    """Shot 14, 0:39.5-0:42. End card."""
    with c.alpha(prog(u, 0, 0.3)):
        c.text(540, 800, "wylth.com", font("b", 116), WHITE, "mm")
        c.rrect(440, 884, 640, 890, 3, fill=ACC)
        if NAME:
            c.text(540, 980, "Made by " + NAME, font("b", 40), SOFT, "mm")
            c.text(540, 1040, "AI Implementation Intern assignment", font("r", 34), GREY, "mm")
        else:
            c.text(540, 980, "Made for the Wylth", font("r", 38), SOFT, "mm")
            c.text(540, 1036, "AI Implementation Intern assignment", font("r", 38), SOFT, "mm")
        c.text(540, 1150, "Not an official Wylth ad", font("r", 30), GREY, "mm")


# ----------------------------------------------------------------- atmosphere
# Motion ideas below (constant camera drift, whip transitions with motion blur,
# "an impact is a burst, a shake and a flash", short captions timed word by word,
# Instagram safe area) follow the style notes in the open-source
# claude-animation-skills repo by Artem Novitckii (MIT). No code from it is used.

SAFE = (100, 220, 980, 1500)      # Instagram safe area
CAP_Y = 1335                      # centre of the caption band (about 1250-1420)

PAIN_TINT = (30, 9, 14)           # red glow while the problem is on screen
HOPE_TINT = (5, 22, 24)           # teal glow once Wylth appears

_PARTS = [((i * 0.6180339) % 1.0, (i * 0.3819660 + 0.17) % 1.0, 2 + (i * 7 % 5), 12 + (i * 13 % 23))
          for i in range(34)]


def make_bases():
    return make_base(PAIN_TINT), make_base(HOPE_TINT)


def base_for(t, bases):
    """The background glow follows the story: red for the pain, teal from the turn."""
    pain, hope = bases
    k = eio(prog(t, 12.4, 13.4))
    if k <= 0:
        return pain
    if k >= 1:
        return hope
    return Image.blend(pain, hope, k)


def particles(c, t):
    """Slow dust drifting upward so no frame is ever completely still."""
    for fx, fy, r, sp in _PARTS:
        y = (fy * H - sp * t) % H
        x = fx * W + 14 * math.sin(t * 0.5 + fx * 9)
        with c.alpha(0.09 + 0.012 * r):
            c.circle(x, y, r, fill=(150, 170, 210))


# time, centre x, centre y, colour, reach
BURSTS = [(4.92, 540, 730, RED, 330), (17.55, 800, 562, RED, 170),
          (25.22, 748, 918, ACC, 190), (34.02, 540, 1070, ACC, 420)]


def bursts(c, t):
    for s, cx, cy, col, reach in BURSTS:
        if not (s <= t < s + 0.6):
            continue
        p = (t - s) / 0.6
        e = ease(p)
        with c.alpha((1 - p) ** 1.5):
            c.circle(cx, cy, reach * 0.55 * e, outline=col, width=4)
            for k in range(16):
                ang = k * math.tau / 16 + 0.3
                rr = reach * (0.35 + 0.65 * ((k * 37) % 10) / 10.0) * e
                c.circle(cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.8, 6 * (1 - p) + 1.5, fill=col)


# ------------------------------------------------------------------- camera

SHOTS = [0.0, 6.0, 9.0, 12.5, 15.0, 19.0, 20.9, 22.5, 26.0, 29.0, 35.5, 39.5, DUR]
WHIPS = {9.0: 1, 15.0: -1, 19.0: 1, 20.9: -1, 22.5: 1, 26.0: -1, 29.0: 1, 35.5: -1, 39.5: 1}
WHIP = 0.13
# start, pixels, seconds, cycles per second (kept under half the frame rate)
SHAKES = [(0.06, 9, 0.55, 11.0), (4.92, 14, 0.45, 12.0), (17.55, 7, 0.35, 11.0), (34.02, 9, 0.4, 12.0)]
# start, colour, strength, seconds
FLASHES = [(4.92, RED, 0.22, 0.4), (12.62, ACC, 0.13, 0.6), (17.55, RED, 0.08, 0.3),
           (25.22, ACC, 0.10, 0.5), (34.02, ACC, 0.18, 0.6)]


def tilt_matrix(deg, cx, cy, f=2400.0):
    """Lean the picture back, as if looking down at a phone lying on a desk."""
    import cv2
    import numpy as np
    th = math.radians(deg)

    def proj(x, y):
        z = -(y - cy) * math.sin(th)
        s = f / (f + z)
        return [cx + (x - cx) * s, cy + (y - cy) * math.cos(th) * s]

    src = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    dst = np.float32([proj(x, y) for x, y in src])
    return cv2.getPerspectiveTransform(src, dst).astype("float64")


def camera(arr, t):
    """Slow push-in and drift on every shot, shakes on impacts, whips between shots."""
    import cv2
    import numpy as np
    i = max(k for k in range(len(SHOTS) - 1) if t >= SHOTS[k])
    p = (t - SHOTS[i]) / (SHOTS[i + 1] - SHOTS[i])
    zoom = 1.014 + 0.034 * p
    dx = 5.0 * math.sin(t * 0.9 + 0.4) + 2.0 * math.sin(t * 2.3)
    dy = 4.0 * math.sin(t * 0.7 + 1.3) + 1.5 * math.sin(t * 1.9 + 2.0)
    for s, amp, dur, hz in SHAKES:
        if s <= t < s + dur:
            d = (1 - (t - s) / dur) ** 2
            dx += amp * d * math.sin(math.tau * hz * (t - s))
            dy += amp * 0.35 * d * math.cos(math.tau * hz * 0.8 * (t - s))
    blur = 0
    for b, direction in WHIPS.items():
        if b - WHIP <= t < b:
            q = (t - (b - WHIP)) / WHIP
            dx += -direction * 1150 * q * q
            blur = max(blur, int(190 * q))
        elif b <= t < b + WHIP:
            q = 1 - (t - b) / WHIP
            dx += direction * 1150 * q * q
            blur = max(blur, int(190 * q))
    cx, cy = W / 2, 800.0
    m = np.array([[zoom, 0, cx - zoom * cx + dx], [0, zoom, cy - zoom * cy + dy], [0, 0, 1]], "float64")
    if t < 1.3:
        m = m @ tilt_matrix(15.0 * (1 - ease(prog(t, 0.0, 1.3))), cx, 770.0)
    out = cv2.warpPerspective(arr, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if blur > 2:
        out = cv2.blur(out, (blur | 1, 1), borderType=cv2.BORDER_REPLICATE)
    return out


def bloom(arr):
    """Soft glow around the brightest things on screen."""
    import cv2
    import numpy as np
    small = cv2.resize(arr, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype("float32")
    hi = cv2.GaussianBlur(np.clip(small - 192.0, 0, None), (0, 0), 7)
    up = cv2.resize(hi, (W, H), interpolation=cv2.INTER_LINEAR)
    return np.clip(arr.astype("float32") + up * 1.0, 0, 255).astype("uint8")


def flash(arr, t):
    import numpy as np
    for s, col, strength, dur in FLASHES:
        if s <= t < s + dur:
            a = strength * (1 - (t - s) / dur) ** 2
            arr = (arr.astype("float32") * (1 - a) + np.array(col, "float32") * a).astype("uint8")
    return arr


# ------------------------------------------------------------------- captions
# One short phrase at a time, in the caption band, each word popping in.
# (start, end, size, [(text, colour, time or None)], seconds between words)

PHRASES = [
    (0.0, 4.0, 88, [("You found out", WHITE, -1), ("too late.", RED, -1)], 0),
    (4.0, 4.9, 80, [("Redemption request.", WHITE, None)], 0.14),
    (4.9, 6.0, 96, [("No warning.", RED, None)], 0.16),
    (6.0, 9.0, 66, [("The signs were there", WHITE, None), ("for weeks.", RED, None)], 0.2),
    (9.0, 10.0, 84, [("Missed SIPs.", WHITE, None)], 0.2),
    (10.0, 11.0, 80, [("A big withdrawal.", WHITE, None)], 0.18),
    (11.0, 12.5, 70, [("Nobody joined the dots.", WHITE, None)], 0.18),
    (12.5, 15.0, 78, [("Wylth", ACC, 12.55), ("joins the dots.", WHITE, None)], 0.2),
    (15.0, 19.0, 70, [("Churn risk score:", WHITE, None), ("0–100", RED, 16.8)], 0.22),
    (19.0, 19.9, 80, [("Updated weekly.", WHITE, None)], 0.2),
    (19.9, 20.9, 80, [("With the reason.", WHITE, None)], 0.18),
    (20.9, 22.5, 88, [("You call first.", ACC, None)], 0.2),
    (22.6, 24.3, 80, [("Several clients.", WHITE, None)], 0.3),
    (24.3, 25.2, 88, [("One cart.", WHITE, None)], 0.2),
    (25.2, 26.0, 96, [("Paperless.", ACC, None)], 0.2),
    (26.2, 27.7, 88, [("Your brand.", WHITE, None)], 0.25),
    (27.7, 29.0, 88, [("Your app.", ACC, None)], 0.25),
    (35.6, 37.3, 64, [("Next time, see it coming.", WHITE, None)], 0.2),
    (37.3, 39.5, 60, [("Request a demo → wylth.com", ACC, None)], 0.16),
]

_px_fonts = {}


def font_px(kind, px):
    key = (kind, max(8, int(round(px))))
    if key not in _px_fonts:
        _px_fonts[key] = ImageFont.truetype(os.path.join(FONT_DIR, FONT_FILES[kind]), key[1])
    return _px_fonts[key]


def captions(img, t):
    for t0, t1, size, segs, step in PHRASES:
        if not (t0 <= t < t1):
            continue
        words, k = [], 0
        for text, col, at in segs:
            for j, w in enumerate(text.split()):
                when = (at + j * step) if at is not None else t0 + 0.03 + k * step
                words.append((w, col, when))
                k += 1
        while size > 30:
            f = font_px("b", size)
            space = f.getlength(" ")
            widths = [f.getlength(w) for w, _, _ in words]
            total = sum(widths) + space * (len(words) - 1)
            if total <= 860:
                break
            size -= 2
        band = Image.new("RGBA", (W, 280), (0, 0, 0, 0))
        d = ImageDraw.Draw(band)
        x = (W - total) / 2
        for (w, col, when), wd in zip(words, widths):
            p = prog(t, when, when + 0.15)
            if p > 0:
                a = int(255 * min(1.0, p * 2.5))
                fw = font_px("b", size * (1 + 0.16 * (1 - ease(p))))
                d.text((x + wd / 2, 140 + 16 * (1 - ease(p))), w, font=fw, fill=col + (a,), anchor="mm",
                       stroke_width=max(3, int(size * 0.085)), stroke_fill=(5, 7, 12, a))
            x += wd + space
        img.paste(band, (0, CAP_Y - 140), band)


def scene(c, t):
    if t < 6.0:
        scene_hook(c, t)
    elif t < 9.0:
        scene_weeks(c, t - 6.0)
    elif t < 12.5:
        scene_signs(c, t - 9.0)
    elif t < 15.0:
        scene_join(c, t - 12.5)
    elif t < 19.0:
        scene_list(c, t - 15.0)
    elif t < 20.9:
        scene_reason(c, t - 19.0)
    elif t < 22.5:
        scene_dial(c, t - 20.9)
    elif t < 26.0:
        scene_cart(c, t - 22.5)
    elif t < 29.0:
        scene_brand(c, t - 26.0)
    elif t < 35.5:
        scene_promise(c, t - 29.0)
    elif t < 39.5:
        scene_next(c, t - 35.5)
    else:
        scene_end(c, t - 39.5)


def render(t, bases, safe=False):
    import numpy as np
    c = Canvas(base_for(t, bases))
    particles(c, t)
    scene(c, t)
    bursts(c, t)
    arr = np.asarray(c.img.reduce(S))
    arr = flash(bloom(camera(arr, t)), t)
    img = Image.fromarray(arr)
    captions(img, t)
    d = ImageDraw.Draw(img)
    if t < 39.5:
        d.text((W / 2, 252), RUNNING_CAPTION, font=font_px("r", 25), fill=(142, 152, 168), anchor="mm")
    if safe:
        d.rectangle(SAFE, outline=(255, 0, 0), width=3)
        d.line([(SAFE[0], 1250), (SAFE[2], 1250)], fill=(255, 200, 0), width=2)
        d.line([(SAFE[0], 1420), (SAFE[2], 1420)], fill=(255, 200, 0), width=2)
    return img


def write_video(path):
    import imageio_ffmpeg
    bases = make_bases()
    log = open(path + ".ffmpeg.log", "wb")
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264",
           "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=log, stderr=log)
    n = int(round(DUR * FPS))
    for i in range(n):
        p.stdin.write(render(i / FPS, bases).tobytes())
        if i % 150 == 0:
            print("frame %d / %d" % (i, n), flush=True)
    p.stdin.close()
    code = p.wait()
    log.close()
    print("ffmpeg exit code", code, flush=True)
    return code


def write_sheet(path, times, cols=5, tw=360, safe=False):
    bases = make_bases()
    th = tw * H // W
    rows = (len(times) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (60, 60, 60))
    for i, t in enumerate(times):
        sheet.paste(render(t, bases, safe).resize((tw - 4, th - 4), Image.LANCZOS),
                    ((i % cols) * tw + 2, (i // cols) * th + 2))
    sheet.save(path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--video")
    ap.add_argument("--sheet")
    ap.add_argument("--safe", action="store_true", help="draw the Instagram safe area on preview frames")
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--tw", type=int, default=360)
    ap.add_argument("times", nargs="*", type=float)
    args = ap.parse_args()
    if args.sheet:
        write_sheet(args.sheet, args.times, args.cols, args.tw, args.safe)
    if args.video:
        raise SystemExit(write_video(args.video))
