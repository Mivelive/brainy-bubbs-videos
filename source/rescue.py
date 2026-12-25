"""Sunny Bay Rescue Crew: episode engine built on the Bubbs & Friends show pipeline (show.py).

Importing this module swaps in the rescue cast, their natural voices and new sound effects,
then provides staged segment types: Scene (talk with movement, props and camera push-ins),
Call (alarm + video call), Launch (gear-up), Travel (convoy on the road), Quiz, Count,
MissionCard, Title, Finale and RSong (karaoke songs over rescue backgrounds).
"""
import math, random, functools
import numpy as np
from scipy.signal import butter, lfilter
from PIL import Image, ImageDraw
import show, chars, voices as V, rvoice, rchars, rscene as SC, render as R, audio as A

W, H, FPS, SR = show.W, show.H, show.FPS, show.SR
NAVY = show.NAVY
CREW = ["ollie", "fizz", "juno", "bramble"]
GUEST = ["granny", "lulu", "mama", "teller", "duckling"]

# ------------------------------------------------------------------ wire the cast into the show engine
show.ORDER = CREW + GUEST
show.ALL = CREW
show.XS = {"ollie": 330, "fizz": 750, "juno": 1170, "bramble": 1590, "granny": 1590, "lulu": 1590, "mama": 1590, "teller": 960, "duckling": 960}
chars.CAST.update(rchars.CAST)
chars.CAST["duckling"] = dict(name="Duckling", col="#f2a900")
_orig_sprite = chars.sprite


def _sprite(who, mouth=0, blink=0, arms=0):
    if who in rchars.CAST or who == "duckling":
        return rchars.sprite(who, mouth, blink, arms)
    return _orig_sprite(who, mouth, blink, arms)


chars.sprite = _sprite
_orig_speak, _orig_sing = V.speak, V.sing


def _speak(who, text):
    return rvoice.speak(who, text) if who in rvoice.RVOICE else _orig_speak(who, text)


#              tts voice     speed f0  formant  intonation   (singing only)
V.VOICE.update({
    "ollie":   ("am_puck",    1.0, 1.0, 1.04, 1.0),
    "fizz":    ("af_nova",    1.0, 1.0, 1.10, 1.0),
    "juno":    ("bf_lily",    1.0, 1.0, 1.05, 1.0),
    "bramble": ("am_michael", 1.0, 1.0, 1.00, 1.0),
})
LOW = {"ollie", "bramble"}          # the boys sing an octave down: a natural range and a fuller choir


def _sing(who, word, hz, durs):
    if who in LOW:
        hz = [h / 2 for h in hz]
    return _orig_sing(who, word, hz, durs)


V.speak, V.sing = _speak, _sing

# ------------------------------------------------------------------ new sound effects
_orig_hit = show.hit_sfx


@functools.lru_cache(None)
def _hit(kind):
    t = lambda d: np.arange(int(d * SR)) / SR
    rng = np.random.default_rng(len(kind))
    if kind == "alarm":                     # friendly two-tone rescue siren
        x = t(2.4)
        f = np.where((x * 2.5) % 1 < .5, 660, 880) * (1 + .01 * np.sin(2 * np.pi * 6 * x))
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return (y * np.minimum(1, x / .05) * np.minimum(1, (2.4 - x) / .2) * .32).astype(np.float32)
    if kind == "splash":
        x = t(.7)
        b, a = butter(2, [400 / (SR / 2), 4000 / (SR / 2)], "band")
        return (lfilter(b, a, rng.standard_normal(len(x))) * np.exp(-x * 6) * 1.6).astype(np.float32)
    if kind == "knock":                     # hammer on wood
        x = t(.18)
        return ((np.sin(2 * np.pi * 420 * x) + .5 * np.sin(2 * np.pi * 980 * x)) * np.exp(-x * 40) * .9).astype(np.float32)
    if kind == "quack":
        x = t(.28)
        f = 520 - 300 * x / .28
        y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (1 + .5 * np.sin(2 * np.pi * 30 * x))
        b, a = butter(2, 1800 / (SR / 2))
        return (lfilter(b, a, y) * np.minimum(1, x / .01) * np.minimum(1, (.28 - x) / .06) * .35).astype(np.float32)
    if kind == "peep":
        x = t(.16)
        return (np.sin(2 * np.pi * np.cumsum(2600 + 900 * np.sin(np.pi * x / .16)) / SR) * np.sin(np.pi * x / .16) * .28).astype(np.float32)
    if kind == "chime":                     # sparkly success
        out = np.zeros(int(1.4 * SR))
        for i, m in enumerate([72, 76, 79, 84]):
            x = t(1.4 - i * .09)
            y = (np.sin(2 * np.pi * show.mhz(m) * x) + .3 * np.sin(4 * np.pi * show.mhz(m) * x)) * np.exp(-x * 3.5) * .3
            out[int(i * .09 * SR):int(i * .09 * SR) + len(y)] += y
        return out.astype(np.float32)
    if kind == "creak":
        x = t(.9)
        f = 140 + 40 * np.sin(2 * np.pi * 1.6 * x)
        y = ((np.cumsum(f) / SR) % 1 - .5) * (.6 + .4 * np.sin(2 * np.pi * 11 * x))
        b, a = butter(2, 1200 / (SR / 2))
        return (lfilter(b, a, y) * np.sin(np.pi * x / .9) * .7).astype(np.float32)
    if kind == "flap":
        out = np.zeros(int(.8 * SR))
        b, a = butter(2, [300 / (SR / 2), 1500 / (SR / 2)], "band")
        for i in range(4):
            x = t(.12)
            y = lfilter(b, a, rng.standard_normal(len(x))) * np.sin(np.pi * x / .12) * .9
            out[int(i * .18 * SR):int(i * .18 * SR) + len(y)] += y
        return out.astype(np.float32)
    if kind == "arf":                       # baby seal bark
        out = np.zeros(int(.5 * SR))
        for i in range(2):
            x = t(.14)
            f = 520 + 300 * np.sin(np.pi * x / .14)
            y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * x / .14)
            b, a = butter(2, 1600 / (SR / 2))
            out[int(i * .22 * SR):int(i * .22 * SR) + len(x)] += lfilter(b, a, y) * .4
        return out.astype(np.float32)
    if kind == "zoom":
        return A.sfx_whoosh(1.2) * 1.2
    if kind == "wind":
        x = t(2.5)
        b, a = butter(2, [250 / (SR / 2), 900 / (SR / 2)], "band")
        return (lfilter(b, a, rng.standard_normal(len(x))) * np.sin(np.pi * x / 2.5) * (1 + .4 * np.sin(2 * np.pi * .8 * x)) * .8).astype(np.float32)
    if kind == "engine":
        x = t(1.6)
        y = ((np.cumsum(70 + 30 * x) / SR) % 1 - .5) * (1 + .3 * np.sin(2 * np.pi * 9 * x))
        b, a = butter(2, 600 / (SR / 2))
        return (lfilter(b, a, y) * np.minimum(1, x / .2) * np.minimum(1, (1.6 - x) / .4) * .9).astype(np.float32)
    if kind == "honey":                     # Bramble's tummy rumble
        x = t(1.0)
        y = np.sin(2 * np.pi * np.cumsum(70 + 25 * np.sin(2 * np.pi * 3 * x)) / SR)
        return (y * np.sin(np.pi * x) * .8).astype(np.float32)
    return _orig_hit(kind)


show.hit_sfx = _hit


# ------------------------------------------------------------------ music beds
MOODS = {   # chords, bpm, style, gain
    "calm":   (["C", "G", "Am", "F"], 96, "soft", .55),
    "happy":  (["C", "F", "G", "C"], 108, "soft", .6),
    "action": (["C", "F", "G", "G"], 124, "drum", .32),
    "worry":  (["Am", "F", "C", "G"], 86, "soft", .5),
    "fog":    (["Am", "Em", "F", "G"], 80, "soft", .45),
    "party":  (["C", "F", "G", "C"], 118, "groove", .26),
    "none":   (None, 0, None, 0),
}


def bed(mood, dur):
    ch, bpm, style, g = MOODS[mood]
    if not ch or show.JOBS is not None:
        return None
    beat = 60.0 / bpm
    nb = int(math.ceil(dur / (4 * beat))) + 1
    buf = show.backing(nb, beat, lambda b, half: show.chord_notes(ch[b % len(ch)], 0), soft=style == "soft", groove=style == "groove")
    n = int(dur * SR)
    buf = np.pad(buf, (0, max(0, n - len(buf))))[:n] * g
    f = min(n // 3, int(.8 * SR))
    buf[:f] *= np.linspace(0, 1, f)
    buf[-f:] *= np.linspace(1, 0, f)
    return buf.astype(np.float32)


# ------------------------------------------------------------------ drawing the cast
PERS = {"ollie": (4.4, 18), "fizz": (8.0, 30), "juno": (5.0, 20), "bramble": (2.8, 12),
        "granny": (3.6, 14), "lulu": (6.5, 24), "mama": (4.5, 18), "duckling": (9, 26), "teller": (0, 0)}
SPOT = {"ollie": 0.0, "fizz": 1.3, "juno": 2.1, "bramble": 3.4, "granny": .7, "lulu": 2.7, "mama": 1.9, "duckling": .4}


def act(seg, f, who, t, x, feet, scale=1.0, dy=0.0, ang=0.0, arms=0, blink=None, mouth=None):
    T = seg.t0 + t
    if blink is None:
        blink = 1 if (T + SPOT.get(who, 0) * 1.7) % 3.9 < .13 else 0
    m = seg.mouth(who, t) if mouth is None else mouth
    w = 400 * scale
    sq = getattr(seg, "_squash", {}).pop(who, 0.0) if PACE['anim'] else 0.0
    if abs(sq) < .005:
        R.put(f, chars.sprite(who, m, blink, arms), x, feet - 220 * scale + dy, w, ang)
        return
    im = chars.sprite(who, m, blink, arms).get(w, ang)          # squash & stretch, feet stay planted
    nw, nh = max(4, int(im.width * (1 - sq * .6))), max(4, int(im.height * (1 + sq)))
    im = im.resize((nw, nh), Image.BILINEAR)
    base = feet - 220 * scale + dy + im.height / (1 + sq) / 2
    f.paste(im, (int(x - nw / 2), int(base - nh)), im)


def idle(who, T, fly=False):
    """Each character's own way of standing still."""
    dy = ang = 0.0
    arms = blink = None
    if fly or who == "juno" and fly:
        dy = 16 * math.sin(T * 2.2)
        arms = int(T * 6) % 2
        return dy, 2 * math.sin(T * 1.1), arms, None
    if who == "fizz":                     # can't keep still: quick hops, tail wags (sway)
        ph = (T + 1.3) % 3.6
        dy = -math.sin(ph / .38 * math.pi) * 30 if ph < .38 else 3 * math.sin(T * 3)
        ang = 4 * math.sin(T * 2.6)
    elif who == "ollie":                  # steady captain, a calm sway
        dy = 4 * math.sin(T * 1.4)
        ang = 2 * math.sin(T * .8)
    elif who == "juno":                   # owl bob, flaps now and then
        dy = 6 * math.sin(T * 1.8)
        arms = 1 if (T % 7.3) < .35 else 0
        ang = 5 * math.sin(T * .6) if (T % 11) < 2 else 0
    elif who == "bramble":                # big slow breaths, sometimes a stretch
        dy = 3 * math.sin(T * .9)
        arms = 1 if (T % 17) < 1.1 else 0
    elif who == "lulu":
        ph = (T + .5) % 4.4
        dy = -math.sin(ph / .4 * math.pi) * 22 if ph < .4 else 2 * math.sin(T * 2)
    elif who == "duckling":
        dy = -abs(math.sin(T * 5 + SPOT.get(who, 0))) * 8
        ang = 6 * math.sin(T * 3)
    else:
        dy = 3 * math.sin(T * 1.2)
    return dy, ang, arms, blink


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def caption(f, who, text):
    lines = show.wrap(text, 46)
    hh = 112 if len(lines) == 1 else 180
    col = chars.CAST[who]["col"]
    R.put(f, show.pill(1600, hh, "#ffffff", col), 960, 62 + hh / 2)
    name = chars.CAST[who]["name"]
    if name:
        nm = R.text(name, 42, "#ffffff", col, 9)
        R.put(f, nm, 200 + nm.img.width / 2, 52)
    for i, s in enumerate(lines):
        R.put(f, R.text(s, 56, NAVY, max_w=1500), 960, 62 + hh / 2 + (i - (len(lines) - 1) / 2) * 68)


# ------------------------------------------------------------------ the main staged scene
# pacing knobs (the fast cut lowers these)
PACE = dict(gap=.55, ask=3.0, wait=1.0, lead=1.0, tail=1.0, think=3.6, alarm=2.4, card=1.0, fast_title=False, short_launch=False, anim=False)


class Scene(show.Seg):
    """bgname; place: {who: (x, feet, scale[, 'fly'])}; lines: (who, text[, opts]) or
    ("_wait", s) / ("_sfx", kind) / ("_mark", name) / ("_move", who, x, feet, dur[, hop]) / ("_movew", ...).
    opts: fx=kind, jump, laugh, ask (pause for viewers), close (camera push-in), mark=name, gap=s, arms."""
    def __init__(self, bgname, place, lines, mood="calm", hook=None, alarm=False, fog=0.0, lead=.6, tail=.8, title=None):
        super().__init__()
        self.bgname, self.place, self.hook, self.alarm, self.fogl, self.title = bgname, dict(place), hook, alarm, fog, title
        self.cast = list(place)
        self.lines, self.mark, self.asks, self.moves, self.zooms = [], {}, [], {w: [] for w in place}, []
        t = lead * PACE['lead']
        for ln in lines:
            k = ln[0]
            if k == "_wait":
                t += ln[1] * PACE['wait']
                continue
            if k == "_sfx":
                self.sfx.append((t, ln[1] if ln[1] in ("cheer", "whoosh", "pop", "tok") else "hit:" + ln[1]))
                continue
            if k == "_mark":
                self.mark[ln[1]] = t
                continue
            if k in ("_move", "_movew"):
                who, x, feet, dur = ln[1:5]
                hop = ln[5] if len(ln) > 5 else 0
                self.moves.setdefault(who, []).append((t, t + dur, x, feet, hop))
                if k == "_movew":
                    t += dur
                continue
            who, text = ln[0], ln[1]
            opt = ln[2] if len(ln) > 2 else {}
            if "mark" in opt:
                self.mark[opt["mark"]] = t
            d = self.say(t, who, text)
            self.lines.append(dict(t0=t, t1=t + d, who=who, text=text, opt=opt))
            if opt.get("fx"):
                self.sfx.append((t + .05, "hit:" + opt["fx"]))
            if opt.get("close"):
                self.zooms.append((t, t + d, who))
            t += d + min(opt.get("gap", .55), PACE['gap'] * (opt.get("gap", .55) / .55))
            if opt.get("ask"):
                wait = (opt["ask"] if isinstance(opt["ask"], (int, float)) and opt["ask"] is not True else 3.0) * PACE['ask'] / 3.0
                self.asks.append((t - .2, t + wait, who))
                for i in range(int(wait / .6)):
                    self.sfx.append((t + .2 + i * .6, "tok"))
                t += wait
        self.dur = t + tail * PACE['tail']
        self.music = bed(mood, self.dur)

    # positions -------------------------------------------------------------
    def pos(self, who, t):
        x, feet, sc = self.place[who][:3]
        hop = 0.0
        for t0, t1, nx, nf, hp in sorted(self.moves.get(who, [])):
            if t >= t1:
                x, feet = nx, nf
            elif t > t0:
                k = ease((t - t0) / (t1 - t0))
                x, feet = x + (nx - x) * k, feet + (nf - feet) * k
                hop = hp * abs(math.sin((t - t0) / (t1 - t0) * math.pi * max(1, int((t1 - t0) * 2.5))))
                break
        return x, feet - hop, sc

    def flying(self, who):
        return len(self.place[who]) > 3 and self.place[who][3] == "fly"

    def cur(self, t):
        return next((l for l in self.lines if l["t0"] - .1 <= t < l["t1"] + .3), None)

    # drawing -----------------------------------------------------------------
    def backdrop(self, t):
        f = SC.bg(self.bgname).copy()
        SC.living(f, self.bgname, self.t0 + t, self.alarm)
        return f

    def draw_cast(self, f, t):
        cur = self.cur(t)
        T = self.t0 + t
        order = sorted(self.cast, key=lambda w: self.pos(w, t)[1])
        for who in order:
            x, feet, sc = self.pos(who, t)
            if x < -400 or x > W + 400:
                continue
            sp = cur is not None and cur["who"] == who
            dy, ang, arms, blink = idle(who, T, self.flying(who))
            if sp:
                rate, amp = PERS[who]
                ts = t - cur["t0"]
                jump = 2.6 if cur["opt"].get("jump") else 1
                dy = (dy if self.flying(who) else 0) - abs(math.sin(ts * rate)) * amp * jump
                ang = {"fizz": 5 * math.sin(ts * 8), "bramble": 3 * math.sin(ts * 2.4), "juno": 4 * math.sin(ts * 4)}.get(who, 3 * math.sin(ts * 3))
                if ts < .7 and cur["opt"].get("arms", True):
                    arms = 1
            elif cur is not None and cur["opt"].get("laugh"):
                dy -= abs(math.sin((t - cur["t0"]) * 9 + SPOT.get(who, 0))) * 16
            k_in = 1.0
            if PACE['anim']:
                sqd = self.__dict__.setdefault("_squash", {})
                if sp:
                    ph = abs(math.sin((t - cur["t0"]) * PERS[who][0]))
                    sqd[who] = .07 * (ph - .35) * (1.6 if cur["opt"].get("jump") else 1)
                elif not self.flying(who):
                    sqd[who] = .012 * math.sin(T * 2.2 + SPOT.get(who, 0))
                if not self.moves.get(who) and not getattr(self, "no_pop", False):
                    k_in = R.pop(t, .08 + order.index(who) * .07, .42)
                    if k_in <= 0:
                        continue
                if sp and t - cur["t0"] < .25:
                    k_in *= 1 + .06 * math.sin((t - cur["t0"]) / .25 * math.pi)
            act(self, f, who, t, x, feet, sc * (1.05 if sp else 1.0) * k_in, dy + (1 - k_in) * 120, ang, arms or 0, blink)
            if PACE['anim'] and sp:
                self._emote(f, who, t, cur, x, feet, sc, dy)

    def _emote(self, f, who, t, cur, x, feet, sc, dy):
        ts = t - cur["t0"]
        hy = feet - 470 * sc + dy
        txt = cur["text"]
        if "!" in txt and ts < .7:                                     # sparkle burst on excited lines
            k = ts / .7
            rnd = random.Random(hash((who, cur["t0"])) & 0xffff)
            for i in range(7):
                a = rnd.uniform(0, 2 * math.pi)
                rr = 60 + 170 * k
                R.put(f, R.emoji("2728") if i % 2 else R.emoji("2b50"), x + rr * math.cos(a), hy + 40 + rr * math.sin(a) * .7, 46 * (1 - k * .6))
        if txt.rstrip().endswith("?") and not cur["opt"].get("ask"):
            k = R.pop(t, cur["t0"] + .1, .3)
            if k > 0:
                R.put(f, R.text("?", 110, "#ffffff", chars.CAST[who]["col"], 10), x + 150 * sc, hy - 10 + 8 * math.sin(t * 6), 70 * k, 10 * math.sin(t * 4))
        if cur["opt"].get("laugh") and ts < 2.0:
            k = R.pop(t, cur["t0"], .3)
            R.put(f, R.text("ha ha!", 64, "#ffffff", chars.CAST[who]["col"], 8), x + 170 * sc, hy - 30 - 20 * math.sin(t * 7), 180 * k, -8)

    def draw(self, t):
        f = self.backdrop(t)
        if self.hook:
            self.hook(self, f, t, "back")
        self.draw_cast(f, t)
        if self.hook:
            self.hook(self, f, t, "front")
        if self.fogl:
            SC.fog(f, self.t0 + t, self.fogl(self, t) if callable(self.fogl) else self.fogl)
        f = self.camera(f, t)
        for a0, a1, who in self.asks:
            if a0 <= t < a1:
                k = R.pop(t, a0, .35)
                R.put(f, R.text("?", 220, "#ffffff", chars.CAST[who]["col"], 14), 1760, 300 + 14 * math.sin(t * 5), 150 * k)
                n = int(math.ceil(a1 - t))
                for i in range(3):
                    on = i < n
                    R.put(f, R.emoji("2b50") if on else R.text("•", 60, "#ffffff"), 1640 + i * 120, 470, 70 if on else 30)
        cur = self.cur(t)
        if cur and not getattr(self, "no_caption", False):
            caption(f, cur["who"], cur["text"])
        f = f.convert("RGB") if f.mode != "RGB" else f
        if PACE['anim'] and t < .38 and not getattr(self, "no_iris", False):
            f = iris(f, t / .38, getattr(self, "iris_col", "#ffd23f"))
        return f

    def camera(self, f, t):
        z, cx, cy = 1.0, W / 2, H / 2
        for a, b, who in self.zooms:
            if a - .5 <= t <= b + .6:
                k = ease((t - (a - .5)) / .6) * (1 - ease((t - b) / .6))
                if k > 0:
                    x, feet, sc = self.pos(who, t)
                    z = 1 + .16 * k
                    cx, cy = W / 2 + (x - W / 2) * k * .8, H / 2 + (feet - 230 * sc - H / 2) * k * .6
                break
        if PACE['anim'] and z <= 1.002:                               # slow, gentle drift in
            z = 1 + .035 * min(1, t / max(6.0, self.dur))
        if z <= 1.002:
            return f
        w, h = W / z, H / z
        x0 = min(max(0, cx - w / 2), W - w)
        y0 = min(max(0, cy - h / 2), H - h)
        return f.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR)


def iris(f, k, col="#ffd23f"):
    """Circle-wipe reveal: k 0..1, the new scene opens out of a starry colour card."""
    k = ease(k)
    r = 40 + k * 1150
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill=255)
    card = Image.new("RGB", (W, H), R.rgb(col))
    d = ImageDraw.Draw(card)
    rnd = random.Random(7)
    for _ in range(26):
        x, y, s = rnd.randrange(W), rnd.randrange(H), rnd.randrange(14, 34)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255))
    card.paste(f, (0, 0), mask)
    return card


# ------------------------------------------------------------------ alarm + video call from a friend in need
class Call(Scene):
    def __init__(self, caller, lines, crew_lines_first=(), mood="worry"):
        place = {"ollie": (330, 1040, .95), "fizz": (760, 1040, .95), "juno": (1170, 1040, .95), "bramble": (1590, 1040, .95), caller: (960, 520, .9)}
        self.caller = caller
        pre = [("_sfx", "alarm"), ("_wait", PACE["alarm"])] + list(crew_lines_first) + [("_sfx", "chime"), ("_mark", "on"), ("_wait", .6)]
        super().__init__("hqin", place, pre + list(lines), mood=mood, alarm=True, lead=.3)

    def backdrop(self, t):
        self.alarm = t < self.mark.get("on", 1e9) + .3
        return super().backdrop(t)

    def draw_cast(self, f, t):
        on = self.mark.get("on", 1e9)
        k = R.pop(t, on, .45)
        if k > 0:                                                    # caller on the big screen
            box = Image.new("RGBA", (960, 470), (0, 0, 0, 0))
            d = ImageDraw.Draw(box)
            d.rounded_rectangle([0, 0, 959, 469], 26, fill=(190, 235, 255, 255))
            d.rectangle([0, 330, 959, 469], fill=(150, 220, 120, 255))
            seg_t = t
            T = self.t0 + t
            cur = self.cur(t)
            sp = cur is not None and cur["who"] == self.caller
            dy, ang, arms, blink = idle(self.caller, T)
            if sp:
                rate, amp = PERS[self.caller]
                dy = -abs(math.sin((t - cur["t0"]) * rate)) * amp
            spr = chars.sprite(self.caller, self.mouth(self.caller, seg_t), blink or 0, 1 if sp and t - cur["t0"] < .7 else 0)
            im = spr.get(380, int(ang))
            box.paste(im, (480 - im.width // 2, int(470 - im.height + 40 + dy)), im)
            mask = Image.new("L", box.size, 0)
            ImageDraw.Draw(mask).rounded_rectangle([0, 0, 959, 469], 26, fill=255)
            box.putalpha(Image.fromarray(np.minimum(np.array(box.getchannel("A")), np.array(mask))))
            sw = int(960 * k)
            if sw > 8:
                b2 = box.resize((sw, int(470 * k)))
                f.paste(b2, (960 - sw // 2, 335 - b2.height // 2), b2)
        saved = self.cast
        self.cast = CREW
        super().draw_cast(f, t)
        self.cast = saved


# ------------------------------------------------------------------ gear-up sequence
class Launch(show.Seg):
    CALLS = {"ollie": "Captain Ollie, ready to make a splash!", "fizz": "Fizz is here, with my tools in gear!",
             "juno": "Juno's wings are ready to fly!", "bramble": "Bramble's here. Big and strong, coming along!"}

    def __init__(self, short=False):
        super().__init__()
        self.parts = []
        t = .4
        for who in ([] if (short or PACE['short_launch']) else CREW):
            self.sfx.append((t, "hit:zoom"))
            d = self.say(t + .5, who, self.CALLS[who])
            self.parts.append((t, t + .5 + d + .4, who))
            t += .5 + d + .55
        self.tall = t
        self.sfx.append((t, "hit:chime"))
        t += self.say(t + .2, "ollie", "Sunny Bay Rescue Crew... let's go help!") + .3
        self.sfx.append((t, "cheer"))
        self.dur = t + 1.6 * PACE['card']
        self.music = bed("action", self.dur)

    def draw(self, t):
        part = next((p for p in self.parts if p[0] <= t < p[1]), None)
        if part:
            who = part[2]
            col = R.rgb(chars.CAST[who]["col"])
            f = Image.new("RGB", (W, H), col)
            d = ImageDraw.Draw(f)
            a0 = (self.t0 + t) * .6
            light = tuple(min(255, int(c * 1.25 + 30)) for c in col)
            for i in range(14):
                a = a0 + i * math.pi / 7
                d.polygon([(560, 600), (560 + 2400 * math.cos(a), 600 + 2400 * math.sin(a)), (560 + 2400 * math.cos(a + .2), 600 + 2400 * math.sin(a + .2))], fill=light)
            k = R.pop(t, part[0] + .1, .45)
            if k > 0:
                dy = -abs(math.sin((t - part[0]) * 6)) * 20
                act(self, f, who, t, 560, 1000 + 500 * (1 - k), 1.5, dy, 0, 1 if t - part[0] < 1.2 else 0)
            k2 = R.pop(t, part[0] + .3, .4)
            if k2 > 0:
                nm = R.text(chars.CAST[who]["name"].upper(), 150, "#ffffff", R.darker(chars.CAST[who]["col"], .5), 14, max_w=900)
                R.put(f, nm, 1360, 430, nm.img.width * k2)
                job = {"ollie": "LEADER & WATER RESCUE", "fizz": "FIXER & BUILDER", "juno": "FLYER & SPOTTER", "bramble": "STRONG & GENTLE"}[who]
                js = R.text(job, 70, R.darker(chars.CAST[who]["col"], .45), "#ffffff", 8)
                R.put(f, js, 1360, 590, js.img.width * k2)
            return f
        f = SC.bg("hq").copy()
        SC.living(f, "hq", self.t0 + t)
        f = f.convert("RGB")
        tt = t - self.tall
        for i, who in enumerate(CREW):
            x = 330 + i * 420
            k = R.pop(tt, i * .12, .4)
            dy = -abs(math.sin(tt * 5 + i)) * 46
            if k > 0:
                act(self, f, who, t, x, 1040 + 500 * (1 - k), 1.0, dy, 0, 1)
        R.confetti(f, t, self.tall + .3, 960, 380, seed=4, n=70)
        cur = next(((tc, p, w, g) for tc, p, w, g in self.clips if tc <= t < tc + show.v_dur(p) + .2 and w == "ollie" and tc > self.tall - .1), None)
        if cur:
            caption(f, "ollie", "Sunny Bay Rescue Crew... let's go help!")
        return f


# ------------------------------------------------------------------ the convoy on the road
class Travel(Scene):
    def __init__(self, lines, mood="action", dest_hook=None):
        place = {"ollie": (420, 900, .9), "fizz": (960, 900, .9), "bramble": (1500, 900, .9), "juno": (900, 360, .7, "fly")}
        super().__init__("road", place, [("_sfx", "engine")] + list(lines), mood=mood, lead=.5)

    def backdrop(self, t):
        f = SC.bg("road").copy().convert("RGBA")
        T = self.t0 + t
        SC.scroll(f, "clouds", T * 25)
        SC.scroll(f, "far", T * 120)
        SC.scroll(f, "near", T * 520)
        return f.convert("RGB")

    def draw_cast(self, f, t):
        cur = self.cur(t)
        T = self.t0 + t
        for who, veh, x in (("ollie", "boatcar", 360), ("fizz", "buggy", 960), ("bramble", "digger", 1540)):
            sp = cur is not None and cur["who"] == who
            b = abs(math.sin(T * 7 + x)) * 8
            dy = -abs(math.sin((t - cur["t0"]) * PERS[who][0])) * 10 if sp else 0
            off = {"boatcar": (-215, -175), "buggy": (-150, -150), "digger": (-95, -205)}[veh]
            act(self, f, who, t, x + off[0] * .75, 900 + off[1] * .75 - b + 150, .62, dy, 0, 1 if sp and t - cur["t0"] < .6 else 0)
            R.put(f, SC.vehicle(veh, int(T * 3) % 2), x, 860 - b, 450)
        sp = cur is not None and cur["who"] == "juno"
        jx = 960 + 380 * math.sin(T * .35)
        jy = 330 + 40 * math.sin(T * 1.3)
        act(self, f, "juno", t, jx, jy + 150, .62, -abs(math.sin(t * 5)) * 8 if sp else 0, 6 * math.sin(T * 1.3), int(T * 6) % 2)


# ------------------------------------------------------------------ question with picture cards
class Quiz(Scene):
    def __init__(self, bgname, place, q, options, answer, a, mood="happy", extra=()):
        self.opts, self.ans = options, answer
        lines = list(extra) + [(q[0], q[1], {"mark": "q"}), ("_mark", "think"), ("_wait", PACE["think"]), ("_mark", "rev"), ("_sfx", "cheer"), ("_sfx", "chime"), ("_wait", .3), (a[0], a[1])]
        super().__init__(bgname, place, lines, mood=mood)
        for i in range(6):
            self.sfx.append((self.mark["think"] + .3 + i * .55, "tok"))

    def draw(self, t):
        f = super().draw(t)
        tq, th, rv = self.mark["q"], self.mark["think"], self.mark["rev"]
        n = len(self.opts)
        xs = [960 + (i - (n - 1) / 2) * 420 for i in range(n)]
        oy = 440
        for i, (x, code) in enumerate(zip(xs, self.opts)):
            osc = 1.0
            if isinstance(code, tuple):
                code, osc = code
            k = R.pop(t, tq + .4 + i * .25, .35)
            if k <= 0:
                continue
            right = i == self.ans
            sc, ang = k, 0
            if th <= t < rv:
                ang = 5 * math.sin((t - th) * 6 + i * 2)
            if t >= rv:
                sc = (1 + .12 * R.pop(t, rv, .3)) * R.pulse(t, rv + .4, .08, .5) if right else .7
            sz = 300
            R.put(f, show.card(sz), x, oy, (sz + 30) * sc)
            show.put_fit(f, show.thing(code), x, oy, (sz - 70) * sc * osc, ang)
            if right and t >= rv:
                R.put(f, show.ring(sz), x, oy, (sz + 60) * sc)
        if t >= rv:
            R.confetti(f, t, rv, xs[self.ans], oy - 60, seed=self.ans + n)
        return f


# ------------------------------------------------------------------ counting things one by one
NUMW = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"]


class Count(Scene):
    """Counter says each number as item i pops in; draw_item(seg, f, i, k, t) paints item i (k = pop 0..1)."""
    def __init__(self, bgname, place, counter, n, draw_item, intro=(), outro=(), mood="happy", fx="pop", hook=None, fog=0.0, between=None):
        lines = list(intro)
        for i in range(n):
            if between and i in between:
                lines += between[i]
            lines += [("_mark", f"c{i}"), ("_sfx", fx), (counter, NUMW[i] + "!", {"arms": True, "gap": .75})]
        lines += [("_mark", "done")] + list(outro)
        self.n, self.draw_item, self.hook2 = n, draw_item, hook
        super().__init__(bgname, place, lines, mood=mood, hook=self._hook, fog=fog)

    def _hook(self, seg, f, t, stage):
        if self.hook2:
            self.hook2(seg, f, t, stage)
        if stage != "front":
            return
        cnt = 0
        for i in range(self.n):
            k = R.pop(t, self.mark[f"c{i}"], .35)
            if k > 0:
                cnt = i + 1
                self.draw_item(self, f, i, k, t)
        if cnt:
            tc = self.mark[f"c{cnt - 1}"]
            R.put(f, show.card(250), 1730, 420)
            s = R.numspr(cnt, 190, 210)
            R.put(f, s, 1730, 412, s.img.width * (.7 + .3 * R.pop(t, tc, .3)))


# ------------------------------------------------------------------ cards
class MissionCard(show.Seg):
    def __init__(self, num, name, icon, col="#ff5d8f"):
        super().__init__()
        self.num, self.name, self.icon, self.col = num, name, icon, col
        self.sfx += [(.1, "hit:zoom"), (.5, "hit:chime")]
        c = PACE['card']
        self.dur = .9 * c + self.say(.9 * c, "teller", f"Mission {['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight'][num - 1]}: {name}!") + 1.2 * c
        self.music = bed("action", self.dur)
        self.title = f"Mission {num}: {name}"

    def draw(self, t):
        f = Image.new("RGB", (W, H), R.rgb(self.col))
        d = ImageDraw.Draw(f)
        light = tuple(min(255, int(c * 1.2 + 25)) for c in R.rgb(self.col))
        for i in range(12):
            a = t * .5 + i * math.pi / 6
            d.polygon([(960, 540), (960 + 2400 * math.cos(a), 540 + 2400 * math.sin(a)), (960 + 2400 * math.cos(a + .22), 540 + 2400 * math.sin(a + .22))], fill=light)
        k = R.pop(t, .1, .45)
        if k > 0:
            m = R.text(f"MISSION {self.num}", 170, "#ffffff", R.darker(self.col, .5), 16)
            R.put(f, m, 960, 300, m.img.width * k)
        k2 = R.pop(t, .5, .4)
        if k2 > 0:
            R.put(f, show.pill(1500, 150), 960, 560, 1524 * k2)
            R.put(f, R.text(self.name, 92, NAVY, max_w=1380), 960, 556, None)
            show.put_fit(f, show.thing(self.icon), 960, 830 + 12 * math.sin(t * 3), 230 * k2, 6 * math.sin(t * 2))
        return f


class Title(Scene):
    def __init__(self, ep, name):
        place = {w: (330 + i * 420, 1560, 1.0) for i, w in enumerate(CREW)}
        lines = [("_wait", 1.0)]
        if PACE['fast_title']:
            place = {w: (330 + i * 420, 1040, 1.0) for i, w in enumerate(CREW)}
            lines = [("_wait", .5), ("_mark", "ep"), ("ollie", f"Sunny Bay Rescue Crew! {name}!", {"jump": True})]
        for i, w in ([] if PACE['fast_title'] else enumerate(CREW)):
            lines += [("_sfx", "pop"), ("_move", w, 330 + i * 420, 1040, .45), ("_wait", .5),
                      (w, {"ollie": "I'm Captain Ollie!", "fizz": "I'm Fizz!", "juno": "I'm Juno!", "bramble": "And I'm Bramble."}[w], {"gap": .3})]
        lines += [("_mark", "ep"), ("ollie", f"Welcome to Sunny Bay! Today's adventure is... {name}!", {"jump": True})]
        self.ep, self.name = ep, name
        super().__init__("hq", place, lines, mood="happy")
        self.sfx.append((.2, "whoosh"))
        self.title = "Title"
        self.no_caption = True

    def draw(self, t):
        f = super().draw(t)
        k = R.pop(t, .2, .5)
        if k > 0:
            ts = show.rainbow_text("Sunny Bay", 150)
            R.put(f, show.pill(1240, 330), 820, 330, 1264 * k)
            R.put(f, ts, 820, 250, ts.img.width * k)
            rc = R.text("RESCUE CREW", 120, "#ffffff", "#e84a5f", 12)
            R.put(f, rc, 820, 405, rc.img.width * k)
        k2 = R.pop(t, self.mark["ep"], .4)
        if k2 > 0 and t < self.mark["ep"] + 5:
            R.put(f, show.pill(1100, 100, "#1aa6b7"), 820, 580, 1124 * k2)
            R.put(f, R.text(f"Episode {self.ep}: {self.name}", 54, "#ffffff", max_w=1020), 820, 576)
        return f


class RSong(show.Song):
    """Karaoke song over a rescue backdrop with the crew dancing."""
    def __init__(self, *a, **kw):
        self.place_bg = kw.pop("bg", "hq")
        super().__init__(*a, **kw)
        self.cast = CREW

    def base(self):
        f = SC.bg(self.place_bg).copy()
        SC.living(f, self.place_bg, self.t0)
        return f.convert("RGB")


def all_lines(seg):
    return seg.lines
