"""Bubbs & Friends: character sing-along episodes (talk scenes, karaoke songs, find-it games)."""
import os, sys, math, random, functools, subprocess, re
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, lfilter
from PIL import Image, ImageDraw, ImageFilter
import config, render as R, audio as A, chars, voices as V

W, H, FPS, SR = 1920, 1080, 30, 48000
BUILD = f"{config.BUILD}/show"
NAVY = "#3a2e5a"
ORDER = ["pip", "bubbs", "momo", "tuck"]
XS = {"pip": 300, "bubbs": 740, "momo": 1180, "tuck": 1620}
CY, CWID = 800, 400
ALL = ["pip", "momo", "bubbs", "tuck"]
JOBS = None            # when a list: collect voice jobs instead of synthesising


# ------------------------------------------------------------------ voice access
def v_speak(who, text):
    if JOBS is not None:
        JOBS.append(("speak", who, text))
        return None
    return V.speak(who, text)


def v_sing(who, word, hz, durs):
    if JOBS is not None:
        JOBS.append(("sing", who, word, tuple(hz), tuple(durs)))
        return None
    return V.sing(who, word, list(hz), list(durs))


def v_dur(p):
    return 1.0 if p is None else V.dur(p)


def _job(j):
    (V.speak if j[0] == "speak" else V.sing)(*[list(a) if isinstance(a, tuple) else a for a in j[1:]])


# ------------------------------------------------------------------ music helpers
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def midi(name):
    return NOTE[name[:-1]] + 12 * (int(name[-1]) + 1)


def mhz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def parse_mel(s):
    out = []
    for tok in s.replace("|", " ").split():
        n, _, b = tok.partition(":")
        out.append((None if n == "r" else midi(n), float(b) if b else 1.0))
    return out


def chord_notes(name, tr):
    minor = name.endswith("m")
    root = NOTE[name[:-1] if minor else name] + tr
    return root % 12, [0, 3 if minor else 4, 7]


def _kick():
    t = np.arange(int(.16 * SR)) / SR
    return (np.sin(2 * np.pi * (48 * t + 70 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 22)).astype(np.float32)


def _shaker(seed=0):
    n = int(.05 * SR)
    nz = np.random.default_rng(seed).standard_normal(n).astype(np.float32)
    b, a = butter(2, 5000 / (SR / 2), "high")
    return (lfilter(b, a, nz) * np.exp(-np.arange(n) / SR * 70)).astype(np.float32)


@functools.lru_cache(None)
def hit_sfx(kind):
    """Short silly sound effects that land on the beat."""
    t = lambda d: np.arange(int(d * SR)) / SR
    if kind == "clap":
        return A.sfx_clap() * 1.3
    if kind == "stomp":
        x = t(.35)
        return (np.sin(2 * np.pi * (40 * x + 90 * (1 - np.exp(-x * 25)) / 25)) * np.exp(-x * 11) * 1.2).astype(np.float32)
    if kind == "boing":
        x = t(.55)
        f = 180 + 420 * np.exp(-x * 7)
        return (np.sin(2 * np.pi * np.cumsum(f * (1 + .18 * np.sin(2 * np.pi * 22 * x))) / SR) * np.exp(-x * 4.5) * .8).astype(np.float32)
    if kind == "honk":
        x = t(.32)
        y = np.sign(np.sin(2 * np.pi * 330 * x)) * .5 + np.sign(np.sin(2 * np.pi * 415 * x)) * .35
        b, a = butter(2, 2200 / (SR / 2))
        return (lfilter(b, a, y) * np.minimum(1, x / .01) * np.minimum(1, (.32 - x) / .05) * .55).astype(np.float32)
    if kind in ("slide", "tweet"):
        x = t(.5)
        f = 500 + 1300 * (x / .5) if kind == "tweet" else 1600 - 1200 * (x / .5)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * x / .5) * .45).astype(np.float32)
    if kind == "pop":
        x = t(.12)
        return (np.sin(2 * np.pi * np.cumsum(900 - 5000 * x) / SR) * np.exp(-x * 40) + np.random.default_rng(1).standard_normal(len(x)) * np.exp(-x * 90) * .5).astype(np.float32)
    if kind == "bonk":
        x = t(.3)
        return ((np.sin(2 * np.pi * np.cumsum(700 - 900 * x) / SR) + .4 * np.sin(2 * np.pi * 1870 * x)) * np.exp(-x * 16) * .7).astype(np.float32)
    if kind in ("tick", "tock"):
        return A.sfx_tok(kind == "tick") * .9
    if kind == "dong":
        x = t(1.4)
        return ((np.sin(2 * np.pi * 392 * x) + .5 * np.sin(2 * np.pi * 784 * 1.003 * x) + .3 * np.sin(2 * np.pi * 1176 * x)) * np.exp(-x * 2.5) * .5).astype(np.float32)
    raise KeyError(kind)


HIT_LABEL = {"clap": "clap!", "stomp": "stomp!", "boing": "boing!", "honk": "honk!", "slide": "wheee!", "tweet": "tweet!", "pop": "POP!",
             "bonk": "bonk!", "tick": "tick", "tock": "tock", "dong": "DONG!"}


def backing(nbars, beat, chord_at, soft=False, groove=False):
    buf = np.zeros(int(nbars * 4 * beat * SR) + SR * 3, np.float32)
    kick, shk = _kick(), _shaker()
    if groove:          # bouncy party beat: octave-jumping bass, off-beat stabs, big claps on 2 and 4
        clap = A.sfx_clap()
        for b in range(nbars):
            for half in (0, 1):
                root, iv = chord_at(b, half)
                t0 = (b * 4 + half * 2) * beat
                for k, (dt, iv2, g) in enumerate([(0, 0, .30), (.5, 12, .17), (1, 7, .24), (1.5, 12, .17)]):
                    A.add(buf, A.tone(mhz(36 + root + iv2), beat * .48, "bass"), t0 + dt * beat, g)
                for dt in (.5, 1.5):
                    for k in iv:
                        A.add(buf, A.tone(mhz(60 + root + k), .22, "mar"), t0 + dt * beat, .075)
                A.add(buf, kick, t0, .42)
                if half == 1:
                    A.add(buf, kick, t0 + 1.5 * beat, .2)
                A.add(buf, clap, t0 + beat, .16)
                for e in range(4):
                    A.add(buf, shk, t0 + e * beat / 2, .065 if e % 2 else .03)
        return buf
    for b in range(nbars):
        for half in (0, 1):
            root, iv = chord_at(b, half)
            t0 = (b * 4 + half * 2) * beat
            if soft:
                for k in iv:
                    A.add(buf, A.tone(mhz(48 + root + k), beat * 2.1, "pad"), t0, .05)
                for i, k in enumerate(iv + [12]):
                    A.add(buf, A.tone(mhz(60 + root + k), 1.2, "box"), t0 + i * beat / 2, .07)
                continue
            A.add(buf, A.tone(mhz(36 + root), beat * 1.6, "bass"), t0, .30)
            for k in iv:
                A.add(buf, A.tone(mhz(60 + root + k), .5, "mar"), t0 + beat, .085)
            A.add(buf, kick, t0, .34)
            A.add(buf, A.sfx_clap(), t0 + beat, .07)
            for e in range(4):
                A.add(buf, shk, t0 + e * beat / 2, .05 if e % 2 else .028)
    return buf


# ------------------------------------------------------------------ drawing helpers
def grad(c0, c1, h=H):
    a, b = np.array(R.rgb(c0), float), np.array(R.rgb(c1), float)
    g = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray(np.broadcast_to((a * (1 - g) + b * g).astype(np.uint8), (h, W, 3)).copy(), "RGB").convert("RGBA")


@functools.lru_cache(None)
def bg(name):
    S = 2
    night = name == "night"
    sky = {"night": ("#1d1b54", "#4a3f9c"), "playroom": ("#ffe9c9", "#ffd9a8"), "sunset": ("#ffb36b", "#ffe3b0")}.get(name, ("#69c8ff", "#d4f3ff"))
    im = grad(*sky)
    ov = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rnd = random.Random(name)
    E = lambda x0, y0, x1, y1, f: d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=f)
    RR = lambda x0, y0, x1, y1, r, f: d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=f)
    if name == "playroom":
        for i in range(12):   # wallpaper dots
            for j in range(4):
                E(80 + i * 160, 230 + j * 120, 104 + i * 160, 254 + j * 120, (255, 255, 255, 120))
        RR(1330, 220, 1730, 560, 30, (255, 255, 255, 255))      # window
        RR(1350, 240, 1710, 540, 20, (150, 215, 255, 255))
        d.line([(1530 * S, 240 * S), (1530 * S, 540 * S)], fill=(255, 255, 255, 255), width=14 * S)
        d.line([(1350 * S, 390 * S), (1710 * S, 390 * S)], fill=(255, 255, 255, 255), width=14 * S)
        RR(150, 250, 520, 520, 24, (255, 255, 255, 255))        # picture
        RR(170, 270, 500, 500, 16, (190, 235, 200, 255))
        E(280, 320, 390, 430, (255, 214, 64, 255))
        d.rectangle([0, 720 * S, W * S, H * S], fill=(232, 170, 110, 255))  # floor
        d.rectangle([0, 720 * S, W * S, 738 * S], fill=(255, 255, 255, 255))
        E(260, 850, 1660, 1130, (255, 120, 150, 255))           # rug
        E(330, 880, 1590, 1100, (255, 170, 190, 255))
    else:
        if night:
            for _ in range(150):
                x, y, r = rnd.randrange(W), rnd.randrange(int(H * .62)), rnd.choice([2, 2, 3, 4])
                E(x - r, y - r, x + r, y + r, (255, 255, 230, rnd.randrange(120, 255)))
            E(1560, 200, 1760, 400, (255, 244, 190, 255))
            E(1610, 180, 1790, 360, R.rgb(sky[0]) + (255,))
        else:
            E(1600, 190, 1800, 390, (255, 236, 130, 110))
            E(1630, 220, 1770, 360, (255, 224, 80, 255))
            for cx, cy in ((180, 300), (1050, 250), (1380, 420), (560, 400)):
                for k in range(4):
                    r = rnd.randrange(42, 74)
                    E(cx + k * 62 - r, cy - r + rnd.randrange(-14, 14), cx + k * 62 + r, cy + r, (255, 255, 255, 215))
        far, near = {"night": ("#2f6b5e", "#24594d"), "farm": ("#9fdc6a", "#74c64d"), "pond": ("#9be08a", "#6fcf74"),
                     "sunset": ("#8fd07a", "#62b85a"), "forest": ("#5fb85a", "#4aa34c")}.get(name, ("#a6e36f", "#79cf52"))
        if name == "beach":                                       # sea, sand and a palm tree
            d.rectangle([0, 560 * S, W * S, 780 * S], fill=(64, 170, 235, 255))
            d.rectangle([0, 560 * S, W * S, 600 * S], fill=(110, 200, 250, 255))
            for i in range(14):
                x = i * 150 + 30
                E(x, 640 + (i % 3) * 40, x + 110, 652 + (i % 3) * 40, (225, 245, 255, 220))
            E(-300, 720, 2220, 1600, (255, 222, 150, 255))
            E(-200, 760, 2120, 1600, (255, 232, 170, 255))
            RR(150, 330, 190, 800, 16, (176, 116, 70, 255))
            for a in range(6):
                ang = math.pi * (1.05 + a * .18)
                cx, cy = 170 + 150 * math.cos(ang), 330 + 70 * math.sin(ang) + 40
                E(cx - 120, cy - 34, cx + 120, cy + 34, (60, 170, 80, 255))
            for x, y, c in ((520, 940, (255, 140, 120)), (1420, 990, (255, 190, 90)), (1750, 900, (255, 160, 200))):
                for a in range(5):
                    E(x + 22 * math.cos(a * 1.257) - 16, y + 22 * math.sin(a * 1.257) - 16, x + 22 * math.cos(a * 1.257) + 16, y + 22 * math.sin(a * 1.257) + 16, c + (255,))
            im.alpha_composite(ov.resize((W, H), Image.LANCZOS))
            return im.convert("RGB")
        E(-300, 640, 1100, 1500, R.rgb(far) + (255,))
        E(700, 600, 2300, 1500, R.rgb(far) + (255,))
        if name == "forest":                                      # big round trees and mushrooms
            for i, (x, hh, r) in enumerate([(90, 330, 150), (420, 380, 170), (760, 300, 130), (1150, 360, 160), (1480, 320, 150), (1800, 380, 170)]):
                RR(x - 26, 700 - hh, x + 26, 760, 14, (150, 98, 60, 255))
                for k, (ox, oy, rr) in enumerate([(0, -40, r), (-r * .6, 10, r * .7), (r * .6, 10, r * .7)]):
                    g = (52 + k * 14, 150 + k * 12, 70, 255)
                    E(x + ox - rr, 700 - hh + oy - rr, x + ox + rr, 700 - hh + oy + rr, g)
        if name == "farm":
            RR(120, 400, 480, 700, 12, (214, 64, 64, 255))      # barn
            d.polygon([(100 * S, 410 * S), (300 * S, 270 * S), (500 * S, 410 * S)], fill=(170, 40, 46, 255))
            RR(240, 520, 360, 700, 10, (255, 255, 255, 255))
            RR(254, 534, 346, 700, 6, (150, 40, 44, 255))
            E(270, 330, 330, 390, (255, 255, 255, 255))
            for x in range(560, 1900, 90):                      # fence
                RR(x, 610, x + 26, 720, 8, (255, 255, 255, 255))
            RR(540, 640, 1920, 660, 6, (255, 255, 255, 255))
            RR(540, 685, 1920, 703, 6, (255, 255, 255, 255))
        if name == "road":
            for i, (x, hh, c) in enumerate([(90, 250, "#ff9aa2"), (330, 330, "#ffd97a"), (580, 220, "#b5ead7"), (1240, 300, "#c7ceea"), (1500, 240, "#ffb7b2")]):
                RR(x, 700 - hh, x + 210, 720, 14, R.rgb(c) + (255,))
                d.polygon([((x - 14) * S, (704 - hh) * S), ((x + 105) * S, (620 - hh) * S), ((x + 224) * S, (704 - hh) * S)], fill=(214, 90, 80, 255))
                for wy in range(730 - hh, 660, 80):
                    for wx in (x + 34, x + 124):
                        RR(wx, wy, wx + 52, wy + 52, 8, (255, 255, 255, 235))
        E(-200, 720, 2120, 1700, R.rgb(near) + (255,))
        if name == "road":
            d.rectangle([0, 560 * S, W * S, 700 * S], fill=(110, 112, 130, 255))
            for x in range(40, W, 200):
                RR(x, 622, x + 100, 638, 6, (255, 255, 255, 255))
        if name == "pond":
            E(520, 380, 1400, 640, (70, 150, 230, 255))
            E(545, 392, 1375, 624, (110, 190, 255, 255))
            for x, y in ((640, 440), (1180, 560), (900, 590)):
                E(x, y, x + 110, y + 14, (220, 240, 255, 200))
        if name == "forest":
            for x, y, c in ((260, 1010, (235, 70, 70)), (1010, 1040, (255, 150, 60)), (1690, 1000, (235, 70, 70))):
                RR(x - 14, y - 10, x + 14, y + 40, 8, (255, 245, 225, 255))
                d.pieslice([(x - 50) * S, (y - 44) * S, (x + 50) * S, (y + 30) * S], 180, 360, fill=c + (255,))
                for dx, dy2 in ((-22, -18), (10, -26), (26, -10)):
                    E(x + dx - 7, y + dy2 - 7, x + dx + 7, y + dy2 + 7, (255, 255, 255, 255))
        if not night:
            for _ in range(26):                                   # flowers
                x, y = rnd.randrange(40, W - 40), rnd.randrange(990, 1070)
                c = R.rgb(rnd.choice(["#ff7eb6", "#ffd23f", "#ffffff", "#ff8a5b", "#b28dff"]))
                for a in range(5):
                    E(x + 11 * math.cos(a * 1.257) - 8, y + 11 * math.sin(a * 1.257) - 8, x + 11 * math.cos(a * 1.257) + 8, y + 11 * math.sin(a * 1.257) + 8, c + (255,))
                E(x - 6, y - 6, x + 6, y + 6, (255, 200, 40, 255))
        if name == "rainbow":
            for i, c in enumerate(["#ff5e5e", "#ffa94d", "#ffe066", "#69db7c", "#4dabf7", "#b197fc"]):
                d.arc([(360 + i * 26) * S, (150 + i * 26) * S, (1560 - i * 26) * S, (1350 - i * 26) * S], 180, 360, fill=R.rgb(c) + (230,), width=27 * S)
            E(-200, 720, 2120, 1700, R.rgb(near) + (255,))
    im.alpha_composite(ov.resize((W, H), Image.LANCZOS))
    return im.convert("RGB")


@functools.lru_cache(None)
def pill(w, h, col="#ffffff", edge=None):
    S = 2
    im = Image.new("RGBA", ((w + 24) * S, (h + 28) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([12 * S, 18 * S, (w + 12) * S, (h + 18) * S], h // 2 * S, fill=(30, 20, 80, 50))
    d.rounded_rectangle([12 * S, 8 * S, (w + 12) * S, (h + 8) * S], h // 2 * S, fill=R.rgb(col) + (245,),
                        outline=R.rgb(edge) + (255,) if edge else None, width=7 * S if edge else 0)
    return R.Spr(im.resize((w + 24, h + 28), Image.LANCZOS))


@functools.lru_cache(None)
def balloon(col):
    S = 2
    im = Image.new("RGBA", (300 * S, 420 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = R.rgb(col)
    d.line([(150 * S, 290 * S), (140 * S, 340 * S), (160 * S, 380 * S), (150 * S, 415 * S)], fill=(120, 120, 140, 255), width=5 * S, joint="curve")
    d.ellipse([30 * S, 10 * S, 270 * S, 290 * S], fill=c + (255,), outline=tuple(R.darker(col)) + (255,), width=7 * S)
    d.polygon([(132 * S, 284 * S), (168 * S, 284 * S), (150 * S, 308 * S)], fill=tuple(R.darker(col)) + (255,))
    d.ellipse([75 * S, 50 * S, 135 * S, 130 * S], fill=(255, 255, 255, 150))
    return R.Spr(im.resize((300, 420), Image.LANCZOS))


@functools.lru_cache(None)
def card(sz):
    S = 2
    im = Image.new("RGBA", ((sz + 30) * S, (sz + 36) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([15 * S, 24 * S, (sz + 15) * S, (sz + 24) * S], 50 * S, fill=(30, 20, 80, 50))
    d.rounded_rectangle([15 * S, 10 * S, (sz + 15) * S, (sz + 10) * S], 50 * S, fill=(255, 255, 255, 245))
    return R.Spr(im.resize((sz + 30, sz + 36), Image.LANCZOS))


@functools.lru_cache(None)
def ring(sz):
    S = 2
    im = Image.new("RGBA", ((sz + 60) * S, (sz + 60) * S), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([10 * S, 10 * S, (sz + 50) * S, (sz + 50) * S], 64 * S, outline=(60, 200, 90, 255), width=18 * S)
    return R.Spr(im.resize((sz + 60, sz + 60), Image.LANCZOS))


def thing(code):
    """Sprite for an option / prop: emoji code, 't:TEXT', or 'b:#colour' balloon."""
    if code.startswith("t:"):
        return R.text(code[2:], 230, R.PAL[sum(map(ord, code)) % 10], "#ffffff", 10)
    if code.startswith("b:"):
        return balloon(code[2:])
    return R.emoji(code)


def put_fit(frame, spr, cx, cy, box, angle=0):
    k = box / max(spr.img.size)
    R.put(frame, spr, cx, cy, spr.img.width * k, angle)


@functools.lru_cache(None)
def rainbow_text(txt, size):
    parts = [R.text(ch, size, R.PAL[[0, 1, 2, 3, 4, 5, 6, 7, 9][i % 9]], "#ffffff", max(4, int(size * .08))).img if ch != " " else None for i, ch in enumerate(txt)]
    gap, lap = int(size * .28), int(size * .10)
    wt = sum((p.width - lap) if p else gap for p in parts) + lap
    hh = max(p.height for p in parts if p)
    out = Image.new("RGBA", (wt, hh), (0, 0, 0, 0))
    x = 0
    for p in parts:
        if p is None:
            x += gap
            continue
        out.alpha_composite(p, (x, (hh - p.height) // 2))
        x += p.width - lap
    return R.Spr(out)


def wrap(txt, n=44):
    if len(txt) <= n:
        return [txt]
    words, a = txt.split(), ""
    for i, w in enumerate(words):
        if len(a) + len(w) + 1 > len(txt) / 2 + 4:
            return [a.strip(), " ".join(words[i:])]
        a += w + " "
    return [txt]


# ------------------------------------------------------------------ segments
class Seg:
    bgname = "meadow"
    cast = ORDER

    def __init__(self):
        self.clips = []      # (t, path, who, gain)
        self.sfx = []        # (t, kind)
        self.music = None    # own backing (np array) or None -> shared bed
        self.t0 = 0.0
        self.hidden = {}

    def say(self, t, who, text, gain=1.0):
        p = v_speak(who, text)
        self.clips.append((t, p, who, gain))
        return v_dur(p)

    def mouth(self, who, t):
        e = ENV.get(who)
        if e is None:
            return 0
        f = int((self.t0 + t) * FPS)
        return int(e[f]) if 0 <= f < len(e) else 0

    def actor(self, frame, who, t, dy=0, angle=0, arms=0, scale=1.0, x=None, blink=None):
        T = self.t0 + t
        if blink is None:
            blink = 1 if (T + ORDER.index(who) * .83) % 3.7 < .13 else 0
        R.put(frame, chars.sprite(who, self.mouth(who, t), blink, arms), x if x is not None else XS[who], CY + dy, CWID * scale, angle)

    def base(self):
        return bg(self.bgname).copy()


PERS = {"pip": (7.5, 30), "bubbs": (4.2, 16), "momo": (5.2, 24), "tuck": (2.6, 9)}   # talking bounce rate, height


class Talk(Seg):
    """lines: (who, text[, prop])"""
    def __init__(self, bgname, lines, lead=.7, tail=.7):
        super().__init__()
        self.bgname, self.lines, t = bgname, [], lead
        for ln in lines:
            who, text = ln[0], ln[1]
            d = self.say(t, who, text)
            fx = ln[3] if len(ln) > 3 else None
            self.lines.append((t, t + d, who, text, ln[2] if len(ln) > 2 else None, fx))
            if len(ln) > 2 and ln[2]:
                self.sfx.append((t, "pop"))
            if fx and fx not in ("laugh", "jump"):
                self.sfx.append((t + .05, "hit:" + fx))
            if fx == "laugh":
                self.sfx.append((t + d * .5, "hit:boing"))
            t += d + .45
        self.dur = t + tail

    def draw(self, t):
        f = self.base()
        cur = next((l for l in self.lines if l[0] - .1 <= t < l[1] + .35), None)
        prop = None
        for l in self.lines:
            if l[4] and t >= l[0]:
                prop = l
        if prop:
            k = R.pop(t, prop[0], .4)
            if k > 0:
                put_fit(f, thing(prop[4]), 960, 400 + 10 * math.sin(t * 2.2), 330 * k)
        T = self.t0 + t
        for j, who in enumerate(self.cast):
            sp = cur and cur[2] == who
            rate, amp = PERS[who]
            ang, blink = 0.0, None
            if sp:
                ts = t - cur[0]
                dy = -abs(math.sin(ts * rate)) * amp * (2.6 if len(cur) > 5 and cur[5] == "jump" else 1)
                ang = {"momo": 6 * math.sin(ts * 5), "tuck": 4 * math.sin(ts * 2.6), "bubbs": 3 * math.sin(ts * 2.2), "pip": 5 * math.sin(ts * 9)}[who]
            else:
                if who == "pip":                       # can't keep still: little hops
                    ph = (T + j * 1.1) % 4.3
                    dy = -math.sin(ph / .45 * math.pi) * 34 if ph < .45 else 3 * math.sin(T * 3)
                elif who == "momo":                    # bunny hop now and then, gentle sway
                    ph = (T + 2.0) % 6.1
                    dy = -math.sin(ph / .5 * math.pi) * 28 if ph < .5 else 3 * math.sin(T * 1.6)
                    ang = 3 * math.sin(T * 1.3)
                elif who == "bubbs":                   # floats like a bubble
                    dy = 11 * math.sin(T * 1.3)
                    ang = 2 * math.sin(T * .9)
                else:                                  # Tuck: slow breathing, sometimes dozes off
                    dy = 3 * math.sin(T * .9)
                    if T % 23 < 1.8:
                        blink = 1
                        ang = -5
                if cur and len(cur) > 5 and cur[5] == "laugh":
                    dy = -abs(math.sin((t - cur[0]) * 9 + j)) * 18
            self.actor(f, who, t, dy, ang, arms=1 if sp and t - cur[0] < .7 else 0, scale=1.06 if sp else 1.0, blink=blink)
        if cur:
            who, lines = cur[2], wrap(cur[3])
            hh = 120 if len(lines) == 1 else 190
            R.put(f, pill(1560, hh, "#ffffff", chars.CAST.get(who, {"col": "#845ef7"})["col"]), 960, 70 + hh / 2)
            nm = R.text(chars.CAST.get(who, {"name": "Everyone"})["name"], 46, "#ffffff", chars.CAST.get(who, {"col": "#845ef7"})["col"], 10)
            R.put(f, nm, 300, 58)
            for i, s in enumerate(lines):
                R.put(f, R.text(s, 60, NAVY, max_w=1460), 960, 70 + hh / 2 + (i - (len(lines) - 1) / 2) * 72)
        return f


class Game(Seg):
    """Find-it question: options are thing() codes; show=(code, n) puts n items above for counting."""
    def __init__(self, bgname, q, options, answer, a, show=None):
        super().__init__()
        self.bgname, self.q, self.opts, self.ans, self.a, self.show = bgname, q, options, answer, a, show
        t = .6
        self.tq = t
        t += self.say(t, *q) + .3
        self.think = t
        for i in range(5):
            self.sfx.append((t + .3 + i * .6, "tok"))
        t += 3.4
        self.rev = t
        self.sfx += [(t, "cheer"), (t, "pop")]
        t += .5
        self.ta = t
        t += self.say(t, *a) + 1.0
        self.dur = t

    def draw(self, t):
        f = self.base()
        n = len(self.opts)
        xs = [960 + (i - (n - 1) / 2) * 430 for i in range(n)]
        oy = 420
        if self.show:
            code, cnt = self.show
            for i in range(cnt):
                k = R.pop(t, self.tq + .3 + i * .12, .3)
                if k > 0:
                    put_fit(f, thing(code), 960 + (i - (cnt - 1) / 2) * 150, 150, 130 * k)
            oy = 440
        else:
            who, lines = self.q[0], wrap(self.q[1])
            R.put(f, pill(1560, 120, "#ffffff", chars.CAST.get(who, {"col": "#845ef7"})["col"]), 960, 120)
            R.put(f, R.text(self.q[1], 60, NAVY, max_w=1460), 960, 120)
        for i, (x, code) in enumerate(zip(xs, self.opts)):
            k = R.pop(t, self.tq + .5 + i * .25, .35)
            if k <= 0:
                continue
            right = i == self.ans
            sc, ang = k, 0
            if self.think <= t < self.rev:
                ang = 5 * math.sin((t - self.think) * 6 + i * 2)
            if t >= self.rev:
                sc = (1.0 + .12 * R.pop(t, self.rev, .3)) * R.pulse(t, self.rev + .4, .08, .5) if right else .72
            sz = 300 if not self.show else 250
            R.put(f, card(sz), x, oy, (sz + 30) * sc)
            put_fit(f, thing(code), x, oy, (sz - 70) * sc, ang)
            if right and t >= self.rev:
                R.put(f, ring(sz), x, oy, (sz + 60) * sc)
        if t >= self.rev:
            R.confetti(f, t, self.rev, xs[self.ans], oy - 60, seed=self.ans + n)
        for who in self.cast:
            askq, ansr = who == self.q[0] and self.tq <= t < self.think, who == self.a[0] and t >= self.ta
            cheer = t >= self.rev
            dy = -abs(math.sin((t - self.rev) * 6)) * 40 if cheer and t < self.rev + 1.6 else (-abs(math.sin(t * 5)) * 16 if askq else 4 * math.sin(t * 1.7 + XS[who]))
            self.actor(f, who, t, dy, arms=1 if cheer and t < self.rev + 1.6 else 0, scale=1.05 if askq or ansr else 1.0)
        return f


class Song(Seg):
    def __init__(self, title, bgname, bpm, mel, chords, verses, tr=0, gap=4, soft=False, lead_col="#ff5d8f", intro_say=None, groove=False):
        super().__init__()
        self.title, self.bgname, self.verses, self.col = title, bgname, verses, lead_col
        beat = self.beat = 60.0 / bpm
        mel = parse_mel(mel)
        mb = sum(b for _, b in mel)
        assert abs(mb % 4) < 1e-6, (title, mb)
        nb = int(round(mb / 4))
        chords = [c.split("/") * (1 if "/" in c else 2) for c in chords]
        assert len(chords) == nb, (title, len(chords), nb)
        IB = getattr(self, 'IB', 8)
        self.hits = []          # (t, kind) silly sound effects sung as '*kind' tokens
        self.vstart, self.words, self.lines = [], [], []     # words: (t0, t1, text, line_id); lines: (t0, verse, who, [word idx])
        t = IB * beat
        bars = ["i", "i"]
        box = []
        for vi, v in enumerate(verses):
            self.vstart.append(t)
            notes, tt = [], t
            for m, b in mel:
                if m is not None:
                    notes.append((tt, m + tr, b * beat))
                    box.append((tt, m + tr, b * beat))
                tt += b * beat
            ni = 0
            for who, text in v["lines"]:
                ids = []
                for tok in text.split():
                    if tok.startswith("*"):            # a beat filled by a sound effect instead of a sung word
                        kind = tok[1:]
                        n0 = notes[ni]
                        ni += 1
                        self.hits.append((n0[0], kind))
                        self.sfx.append((n0[0], "hit:" + kind))
                        ids.append(len(self.words))
                        self.words.append((n0[0], n0[0] + n0[2], HIT_LABEL[kind], len(self.lines)))
                        continue
                    disp, _, syl = tok.partition("=")
                    syl = (syl or disp).split("-")
                    disp = disp.replace("-", "")
                    word = re.sub(r"[^A-Za-z']", "", "".join(syl))
                    assert ni + len(syl) <= len(notes), (title, vi, text)
                    ns = notes[ni:ni + len(syl)]
                    ni += len(syl)
                    hz, durs = [mhz(n[1]) for n in ns], [n[2] for n in ns]
                    singers = ALL if who == "all" else who.split("+")
                    for s in singers:
                        p = v_sing(s, word, hz, durs)
                        self.clips.append((ns[0][0], p, s, .8 if len(singers) == 1 else .55))
                    ids.append(len(self.words))
                    self.words.append((ns[0][0], ns[-1][0] + ns[-1][2], disp, len(self.lines)))
                self.lines.append((self.words[ids[0]][0], vi, who, ids))
            assert ni == len(notes), (title, vi, "syllables", ni, "notes", len(notes))
            t += mb * beat
            bars += list(range(nb))
            if vi < len(verses) - 1:
                t += gap * beat
                bars += ["i"] * (gap // 4)
        self.end = t
        bars += ["i"]
        self.sfx.append((t + beat, "cheer"))
        self.dur = t + 4 * beat + 1.2
        if JOBS is None:
            def chord_at(b, half):
                c = chords[0][0] if bars[b] == "i" else chords[bars[b]][half]
                return chord_notes(c, tr)
            buf = backing(len(bars), beat, chord_at, soft, groove)
            hitt = {round(h[0], 3) for h in self.hits}
            for tt, m, d in box:
                if round(tt, 3) not in hitt:
                    A.add(buf, A.tone(mhz(m + 12), min(1.5, d + .5), "box"), tt, .11)
            if groove:                              # clap-clap-clap-clap fill into every verse
                clap = A.sfx_clap()
                for vs in self.vstart:
                    for i in range(4):
                        A.add(buf, clap, vs - (2 - i * .5) * beat, .13 + .03 * i)
            r0, _ = chord_notes(chords[0][0], tr)
            for vi in range(len(verses) + 1):      # little fills in the intro and gaps
                g0 = 0 if vi == 0 else self.vstart[vi - 1] + mb * beat if vi < len(verses) else None
                if g0 is None:
                    continue
                gl = IB if vi == 0 else gap
                for i in range(int(gl * 2)):
                    A.add(buf, A.tone(mhz(72 + r0 + [0, 4, 7, 12, 7, 4, 0, 7][i % 8]), .6, "box"), g0 + i * beat / 2, .10)
            fade = int(1.5 * SR)
            n = int(self.dur * SR)
            buf = buf[:n]
            buf[-fade:] *= np.linspace(1, 0, fade)
            self.music = buf
        if intro_say:
            self.say(.3, *intro_say)

    def verse_at(self, t):
        vi = 0
        for i, s in enumerate(self.vstart):
            if t >= s - self.beat * 1.5:
                vi = i
        return vi

    def draw(self, t):
        f = self.base()
        beat = self.beat
        vi = self.verse_at(t)
        v = self.verses[vi]
        vs = self.vstart[vi]
        ph = t / beat
        d = ImageDraw.Draw(f)
        # floating notes
        for i in range(7):
            x = (i * 293 + 120) % W
            y = 560 - ((t * 38 + i * 97) % 520)
            put_fit(f, R.emoji("1f3b5"), x + 22 * math.sin(t * 1.3 + i), y, 54)
        mode, feat = v.get("mode", "bob"), v.get("feat")
        cur_w = next((w for w in self.words if w[0] <= t < w[1] + .08), None)
        if t < getattr(self, "tcard", 8 * beat) - .3:   # title card
            k = R.pop(t, .2, .45)
            if k > 0:
                ts = rainbow_text(self.title, 120)
                kk = min(1.0, 1500 / ts.img.width) * k
                R.put(f, pill(1620, 210), 960, 400, 1644 * k)
                R.put(f, ts, 960, 396, ts.img.width * kk)
        elif mode == "count":
            n = 0
            for w in self.words:
                if w[0] <= t and self.lines[w[3]][1] == vi:
                    wl = w[2].lower().strip(",.!")
                    if wl in NUMS:
                        n = NUMS.index(wl) + 1
            for i in range(n):
                tw = next((w[0] for w in self.words if self.lines[w[3]][1] == vi and w[2].lower().strip(",.!") == NUMS[i]), 0.0)
                k = R.pop(t, tw, .3)
                put_fit(f, thing(feat), 420 + (i % 5) * 200, 300 + (i // 5) * 170 + 8 * math.sin(t * 3 + i), 150 * k)
            if n:
                tw = next((w[0] for w in self.words if self.lines[w[3]][1] == vi and w[2].lower().strip(",.!") == NUMS[n - 1]), 0.0)
                R.put(f, card(300), 1560, 380)
                s = R.numspr(n, 230, 240)
                R.put(f, s, 1560, 372, s.img.width * (.7 + .3 * R.pop(t, tw, .3)))
        elif mode == "big":
            if cur_w and len(cur_w[2]) <= 2 and cur_w[2].isupper():
                R.put(f, card(380), 960, 400)
                s = R.text(cur_w[2], 300, R.PAL[ord(cur_w[2][0]) % 10], "#ffffff", 10)
                R.put(f, s, 960, 392, s.img.width * (.75 + .25 * R.pop(t, cur_w[0], .25)))
            else:
                for i, ch in enumerate("ABC"):
                    R.put(f, R.text(ch, 230, R.PAL[i * 3], "#ffffff", 10), 700 + i * 260, 400 - abs(math.sin(ph * math.pi / 2 + i)) * 26)
        elif v.get("many"):
            code, n = v["many"]
            for i in range(n):
                x = 960 + (i - (n - 1) / 2) * 230
                jump = abs(math.sin(ph * math.pi + i * 1.3))
                put_fit(f, thing(code), x, 430 - jump * 120, 180, 10 * math.sin(ph * math.pi + i))
            if len(v.get("feat2", "")):
                put_fit(f, thing(v["feat2"]), 960, 560, 300)
        elif mode == "twinkle":
            for i in range(9):
                x, y = 240 + i * 180, 300 + 90 * math.sin(i * 2.1)
                put_fit(f, R.emoji("2b50"), x, y, 110 * (1 + .22 * math.sin(t * 2.6 + i * 1.7)), 12 * math.sin(t * 1.5 + i))
        elif feat:
            k = R.pop(t, max(0, vs - beat * 1.2), .4)
            if k > 0:
                feats = feat if isinstance(feat, (list, tuple)) else [feat]
                for i, fc in enumerate(feats):
                    off = (i - (len(feats) - 1) / 2) * 340
                    if mode == "drive":
                        x = 960 + 520 * math.sin(t * .7) if i == 0 else 960 + off
                        put_fit(f, thing(fc), x if i == 0 else 1650, (500 if i == 0 else 300) - abs(math.sin(ph * math.pi)) * 10, (300 if i == 0 else 190) * k, 0 if i == 0 else 8 * math.sin(ph * math.pi))
                    elif mode == "rise":
                        put_fit(f, thing(fc), 960 + off + 30 * math.sin(t * .9 + i), 400 + 46 * math.sin(t * 1.4 + i), 330 * k, 6 * math.sin(t * 1.1 + i))
                    else:
                        put_fit(f, thing(fc), 960 + off, 410 - abs(math.sin(ph * math.pi)) * 26, 340 * k, 5 * math.sin(ph * math.pi / 2))
        for k, (th, kind) in enumerate(self.hits):          # comic word bursts on every sound effect
            if th - .05 <= t < th + .7:
                kk = R.pop(t, th - .05, .18)
                lab = HIT_LABEL[kind]
                s = R.text(lab, 120, R.PAL[k % 10], "#ffffff", 9)
                x = 560 + (k * 397) % 800
                put_fit(f, s, x, 560 - 30 * (t - th), s.img.width * kk * (1.15 - .25 * min(1, (t - th) / .7)), 12 * math.sin(k * 2.3))
        # cast
        move = v.get("move")
        singing = vs <= t < vs + (self.vstart[vi + 1] - vs if vi + 1 < len(self.vstart) else self.end - vs)
        star = v.get("star")
        line = None
        for ln in self.lines:
            if ln[0] - .25 <= t:
                line = ln
        for who in self.cast:
            j = ORDER.index(who)
            b = abs(math.sin(ph * math.pi))
            amp, ang, arms = 24, 3 * math.sin(ph * math.pi / 2 + j), 0
            if move == "jump":
                amp = 85
            elif move == "wiggle":
                ang = 9 * math.sin(ph * math.pi + j)
            elif move == "sway":
                ang = 10 * math.sin(ph * math.pi / 2)
            elif move == "reach":
                arms = 1
            elif move == "clap":
                arms = int(ph) % 2
            if move is None and singing and int(ph / 4 + j) % 2:
                arms = 1
            dy = -b * amp
            if star:
                if who == star:
                    tp = self.lines[[i for i, l in enumerate(self.lines) if l[1] == vi][2]][0]
                    if t < tp - .1:
                        dy += 620
                    else:
                        k = R.pop(t, tp - .1, .4)
                        dy += 620 * (1 - k) - 60 * math.sin(min(1, (t - tp) / .6) * math.pi)
                        arms = 1 if t < tp + 2.5 else arms
            self.actor(f, who, t, dy, ang, arms)
        # karaoke line
        if line and t < self.end + .5 and t >= getattr(self, "tcard", 8 * beat) - .3:
            ws = [self.words[i] for i in line[3]]
            size = 80
            while True:
                sprs = [R.text(w[2], size, NAVY) for w in ws]
                sp = int(size * .32)
                tw = sum(s.img.width for s in sprs) + sp * (len(sprs) - 1)
                if tw <= 1560 or size < 40:
                    break
                size -= 6
            R.put(f, pill(max(520, tw + 150), 132), 960, 104)
            x = 960 - tw / 2
            for w, s in zip(ws, sprs):
                on = t >= w[0]
                now = w[0] <= t < w[1]
                sx = R.text(w[2], size, self.col if on else NAVY)
                R.put(f, sx, x + s.img.width / 2, 100 - (8 if now else 0), s.img.width * (1.12 if now else 1))
                x += s.img.width + sp
        if t > self.end + beat:
            R.confetti(f, t, self.end + beat, 960, 420, seed=7, n=70)
        return f


class Title(Seg):
    def __init__(self, show, ep, name):
        super().__init__()
        self.show, self.ep, self.name = show, ep, name
        self.pops = []
        t = 1.0
        for who in ORDER:
            self.pops.append((t, who))
            self.sfx.append((t, "pop"))
            self.say(t + .15, who, {"bubbs": "I'm Bubbs!", "pip": "I'm Pip!", "momo": "I'm Momo!", "tuck": "And I'm Tuck!"}[who])
            t += 1.6
        t += .2
        t += self.say(t, "bubbs", f"Welcome to {show}! Today is {name}. Let's sing and play together!") + .8
        self.dur = t
        self.sfx.append((.2, "whoosh"))

    def draw(self, t):
        f = self.base()
        ts = rainbow_text(self.show, 170)
        k = R.pop(t, .2, .5)
        if k > 0:
            R.put(f, pill(1500, 250), 960, 250, 1524 * k)
            R.put(f, ts, 960, 246, min(1380, ts.img.width) * k)
        k2 = R.pop(t, 7.6, .4)
        if k2 > 0:
            R.put(f, pill(1100, 110, "#ff5d8f"), 960, 470, 1124 * k2)
            R.put(f, R.text(f"Episode {self.ep}: {self.name}", 58, "#ffffff", max_w=1000), 960, 466, None)
        for tp, who in self.pops:
            if t >= tp:
                k = R.pop(t, tp, .45)
                self.actor(f, who, t, 620 * (1 - k) - abs(math.sin(t * 4 + tp)) * 14, arms=1 if t - tp < 1.3 else 0)
        return f


class Card(Seg):
    """Closing card."""
    def __init__(self, bgname, big, small, say):
        super().__init__()
        self.bgname, self.big, self.small = bgname, big, small
        self.dur = .6 + self.say(.6, *say) + 2.5
        self.sfx.append((.3, "cheer"))

    def draw(self, t):
        f = self.base()
        k = R.pop(t, .2, .5)
        ts = rainbow_text(self.big, 150)
        if k > 0:
            R.put(f, pill(1500, 240), 960, 260, 1524 * k)
            R.put(f, ts, 960, 256, min(1380, ts.img.width) * k)
            R.put(f, R.text(self.small, 64, NAVY, "#ffffff", 8, max_w=1500), 960, 470)
        for who in self.cast:
            self.actor(f, who, t, -abs(math.sin(t * 4 + XS[who])) * 26, arms=int(t * 2.5 + ORDER.index(who)) % 2)
        R.confetti(f, t, .3, 960, 300, seed=3, n=80)
        return f


NUMS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
ENV = {}


# ------------------------------------------------------------------ build / render
def load(ep):
    import importlib
    return importlib.import_module(ep)


def build(ep):
    segs = load(ep).episode()
    t = 0.0
    for s in segs:
        s.t0 = t
        t += s.dur
    return segs, t


def mix(segs, total, name):
    n = int(total * SR) + SR
    v, m, fx = np.zeros(n, np.float32), np.zeros(n, np.float32), np.zeros(n, np.float32)
    nf = int(total * FPS) + 2
    env = {w: np.zeros(nf, np.float32) for w in ORDER}
    bed = A.music(total)
    bedgain = np.zeros(n, np.float32)
    cheer, whoosh = A.sfx_cheer(), A.sfx_whoosh()
    hop = SR // FPS
    for s in segs:
        for t, p, who, g in s.clips:
            a, sr = sf.read(p, dtype="float32")
            a = resample_poly(a, SR, sr).astype(np.float32)
            A.add(v, a, s.t0 + t, g)
            f0 = int((s.t0 + t) * FPS)
            k = len(a) // hop
            if k:
                rms = np.sqrt((a[:k * hop].reshape(k, hop) ** 2).mean(1))
                for w in (ORDER if who == "all" else [who]):
                    env[w][f0:f0 + k] = np.maximum(env[w][f0:f0 + k], rms[:max(0, nf - f0)])
        if s.music is not None:
            A.add(m, s.music, s.t0, 1.0)
        else:
            i0, i1 = int(s.t0 * SR), int((s.t0 + s.dur) * SR)
            g = np.ones(i1 - i0, np.float32)
            fd = min(len(g) // 2, SR // 2)
            g[:fd], g[-fd:] = np.linspace(0, 1, fd), np.linspace(1, 0, fd)
            bedgain[i0:i1] = g
        for t, kind in s.sfx:
            if kind == "pop":
                A.add(fx, A.sfx_pop(int(t * 7) % 8), s.t0 + t, .28)
            elif kind == "tok":
                A.add(fx, A.sfx_tok(int(t * 3) % 2), s.t0 + t, .22)
            elif kind == "cheer":
                A.add(fx, cheer, s.t0 + t, .2)
            elif kind == "whoosh":
                A.add(fx, whoosh, s.t0 + t, .25)
            elif kind.startswith("hit:"):
                A.add(fx, hit_sfx(kind[4:]), s.t0 + t, .5)
    out = v * .95 + m * .62 + fx + np.pad(bed, (0, max(0, n - len(bed))))[:n] * bedgain * .12
    out = out[:int(total * SR)]
    out[-SR:] *= np.linspace(1, 0, SR)
    out = np.tanh(out * 1.15) * .95
    sf.write(f"{BUILD}/{name}.wav", out, SR, subtype="PCM_16")
    lv = {}
    for w, e in env.items():
        lv[w] = np.digitize(e, [.035, .11, .2]).astype(np.uint8)
    np.savez(f"{BUILD}/{name}_env.npz", **lv)


def render_seg(args):
    ep, i = args
    segs, _ = build(ep)
    ENV.update(np.load(f"{BUILD}/{ep}_env.npz"))
    s = segs[i]
    out = f"{BUILD}/seg_{ep}/{i:03d}.mp4"
    nf = int(round((s.t0 + s.dur) * FPS)) - int(round(s.t0 * FPS))
    if os.path.exists(out + ".ok"):
        return nf
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                          "-pix_fmt", "yuv420p", "-g", "60", "-threads", "2", out], stdin=subprocess.PIPE)
    for k in range(nf):
        p.stdin.write(s.draw(k / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on {i}")
    open(out + ".ok", "w").close()
    return nf


def label(s):
    return getattr(s, "title", None) or (s.lines[0][3][:50] if isinstance(s, Talk) else type(s).__name__ + " " + (s.q[1][:40] if isinstance(s, Game) else ""))


def main():
    global JOBS
    import multiprocessing as mp, time, lessons
    ep = sys.argv[1]
    mod = load(ep)
    os.makedirs(f"{BUILD}/seg_{ep}", exist_ok=True)
    os.makedirs(f"{BUILD}/stills", exist_ok=True)
    miss = lessons.fetch_emoji(mod.EMOJI + ["1f3b5", "2b50"])
    if miss:
        sys.exit(f"missing emoji {miss}")
    JOBS = []
    build(ep)
    jobs, JOBS = list(dict.fromkeys(JOBS)), None
    print(len(jobs), "voice clips", flush=True)
    t0 = time.time()
    with mp.Pool(4) as pool:
        for i, _ in enumerate(pool.imap_unordered(_job, jobs, chunksize=8)):
            if i % 400 == 0:
                print(f"  voice {i}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
    segs, total = build(ep)
    print(f"{len(segs)} segments, {total:.1f}s = {total / 60:.2f} min", flush=True)
    with open(f"{BUILD}/{ep}_plan.txt", "w") as fh:
        for i, s in enumerate(segs):
            fh.write(f"{i:3d} {int(s.t0 // 60):2d}:{int(s.t0 % 60):02d} {s.dur:6.1f} {type(s).__name__:6s} {label(s)}\n")
    if "--plan" in sys.argv:
        print(open(f"{BUILD}/{ep}_plan.txt").read())
        return
    if "--stills" in sys.argv or "--audio" in sys.argv or not os.path.exists(f"{BUILD}/{ep}_env.npz") or "--render" in sys.argv:
        mix(segs, total, ep)
        print("audio mixed", flush=True)
    if "--audio" in sys.argv:
        return
    ENV.update(np.load(f"{BUILD}/{ep}_env.npz"))
    if "--stills" in sys.argv:
        for a in sys.argv[sys.argv.index("--stills") + 1:]:
            i, tt = a.split(":")
            s = segs[int(i)]
            tt = float(tt) if float(tt) >= 0 else s.dur + float(tt)
            s.draw(tt).resize((960, 540)).save(f"{BUILD}/stills/{ep}_{i}_{tt:.1f}.png")
        return
    order = sorted(range(len(segs)), key=lambda i: -segs[i].dur)
    done, t0 = 0, time.time()
    with mp.Pool(4) as pool:
        for nf in pool.imap_unordered(render_seg, [(ep, i) for i in order]):
            done += nf
            print(f"{done / FPS / total * 100:.0f}% in {time.time() - t0:.0f}s", flush=True)
    lst = f"{BUILD}/{ep}_list.txt"
    with open(lst, "w") as fh:
        for i in range(len(segs)):
            fh.write(f"file 'seg_{ep}/{i:03d}.mp4'\n")
    final = f"{config.OUT}/final/{mod.SLUG}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", f"{BUILD}/{ep}.wav",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", "-shortest", final])
    print("DONE", final, f"{os.path.getsize(final) / 2 ** 20:.0f} MiB", flush=True)


if __name__ == "__main__":
    import show
    show.main()
