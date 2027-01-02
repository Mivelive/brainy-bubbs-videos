"""Fast pacing + extra animation for Bubbs & Friends episodes (import from an episode module; older episodes are untouched).
- Talk: tight gaps between lines, short lead/tail; a quick circle-wipe on a new place; sparkle bursts on excited lines,
  "?" bubbles on questions, "ha ha!" pops on laughs, props that bounce and wobble, butterflies and drifting bubbles, slow camera push-in.
- Game: shorter thinking time with a visible 3-2-1 countdown.
- QuickTitle: a 3-second title (no self-introductions).
- Songs: short 4-beat intro.
Voices are left at their natural speed."""
import math, random, functools
from PIL import Image, ImageDraw
import render as R, show, chars

W, H = 1920, 1080
GAP, LEAD, TAIL, THINK = .26, .35, .35, 2.4
show.Song.IB = 4


def ease(k):
    k = max(0.0, min(1.0, k))
    return 1 - (1 - k) ** 3


def iris(f, k, col="#ffd23f"):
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
    card.paste(f.convert("RGB"), (0, 0), mask)
    return card


def camera(f, t, dur, z0=1.0, z1=1.035):
    z = z0 + (z1 - z0) * min(1.0, t / max(dur, 1))
    if z <= 1.001:
        return f
    w, h = W / z, H / z
    x0, y0 = (W - w) / 2, (H - h) * .62
    return f.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR)


def ambient(f, T, bgname, seed=0):
    """Living background bits: butterflies outdoors, soap bubbles drifting up, twinkles at night."""
    rnd = random.Random(bgname)
    if bgname in ("night",):
        for i in range(10):
            x, y = rnd.randrange(80, W - 80), rnd.randrange(40, 420)
            tw = .5 + .5 * math.sin(T * 3 + i * 1.7)
            R.put(f, R.emoji("2728"), x, y, 30 + 26 * tw)
        return
    if bgname not in ("playroom",):
        for i in range(2):
            ph = (T * .05 + i * .5 + rnd.random()) % 1
            x = -100 + ph * (W + 200)
            y = 300 + 120 * math.sin(T * .7 + i * 2) + i * 90
            R.put(f, R.emoji("1f98b"), x, y, 70, 14 * math.sin(T * 9 + i))
    d = ImageDraw.Draw(f)
    for i in range(6):
        ph = (T * .06 + i / 6 + rnd.random()) % 1
        x = rnd.randrange(60, W - 60) + 30 * math.sin(T * 1.1 + i)
        y = H + 40 - ph * (H + 120)
        r = 14 + (i % 3) * 8
        d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 200), width=4)
        d.ellipse([x - r * .5, y - r * .6, x - r * .1, y - r * .2], fill=(255, 255, 255, 220))


# ------------------------------------------------------------------ talk
class FastTalk(show.Talk):
    iris_col = "#ffd23f"

    def __init__(self, bgname, lines, lead=LEAD, tail=TAIL, iris=True):
        show.Seg.__init__(self)
        self.bgname, self.lines, t = bgname, [], lead
        self.use_iris = iris
        for ln in lines:
            who, text = ln[0], ln[1]
            if who == "_wait":
                t += text
                continue
            if who == "_sfx":
                self.sfx.append((t, "hit:" + text if text not in ("cheer", "pop", "whoosh") else text))
                continue
            d = self.say(t, who, text)
            fx = ln[3] if len(ln) > 3 else None
            self.lines.append((t, t + d, who, text, ln[2] if len(ln) > 2 else None, fx))
            if len(ln) > 2 and ln[2]:
                self.sfx.append((t, "pop"))
            if fx and fx not in ("laugh", "jump", "ask"):
                self.sfx.append((t + .05, "hit:" + fx))
            if fx == "laugh":
                self.sfx.append((t + d * .5, "hit:boing"))
            t += d + GAP
            if fx == "ask":                      # pause for the viewer to answer
                t += 1.8
        self.dur = t + tail

    def draw(self, t):
        f = super().draw(t)
        T = self.t0 + t
        ambient(f, T, self.bgname)
        cur = next((l for l in self.lines if l[0] - .1 <= t < l[1] + .35), None)
        if cur and cur[2] in show.XS:
            who, txt, ts = cur[2], cur[3], t - cur[0]
            x, hy = show.XS[who], show.CY - 250
            if "!" in txt and ts < .7:
                k = ts / .7
                rnd = random.Random(hash((who, cur[0])) & 0xffff)
                for i in range(7):
                    a = rnd.uniform(0, 2 * math.pi)
                    rr = 60 + 170 * k
                    R.put(f, R.emoji("2728") if i % 2 else R.emoji("2b50"), x + rr * math.cos(a), hy + rr * math.sin(a) * .7, 46 * (1 - k * .6))
            if txt.rstrip().endswith("?"):
                k = R.pop(t, cur[0] + .1, .3)
                if k > 0:
                    R.put(f, R.text("?", 110, "#ffffff", chars.CAST[who]["col"], 10), x + 160, hy - 60 + 8 * math.sin(t * 6), 70 * k, 10 * math.sin(t * 4))
            if cur[5] == "laugh" and ts < 2.0:
                k = R.pop(t, cur[0], .3)
                R.put(f, R.text("ha ha!", 64, "#ffffff", chars.CAST[who]["col"], 8), x + 170, hy - 80 - 20 * math.sin(t * 7), 180 * k, -8)
            if cur[5] == "ask" and t >= cur[1]:
                k = R.pop(t, cur[1], .3)
                R.put(f, R.text("?", 220, "#ffffff", chars.CAST[who]["col"], 14), 1760, 330 + 14 * math.sin(t * 5), 150 * k)
                left = cur[1] + 1.8 + GAP - t
                for i in range(3):
                    on = i < math.ceil(left / .6)
                    R.put(f, R.emoji("2b50") if on else R.text("•", 60, "#ffffff"), 1640 + i * 120, 500, 70 if on else 30)
        f = camera(f, t, self.dur)
        if self.use_iris and t < .38:
            f = iris(f, t / .38, self.iris_col)
        return f


class FastGame(show.Game):
    def __init__(self, bgname, q, options, answer, a, show_=None):
        show.Seg.__init__(self)
        self.bgname, self.q, self.opts, self.ans, self.a, self.show = bgname, q, options, answer, a, show_
        t = .35
        self.tq = t
        t += self.say(t, *q) + .2
        self.think = t
        for i in range(3):
            self.sfx.append((t + .3 + i * .7, "tok"))
        t += THINK
        self.rev = t
        self.sfx += [(t, "cheer"), (t, "pop")]
        t += .35
        self.ta = t
        t += self.say(t, *a) + .5
        self.dur = t

    def draw(self, t):
        f = super().draw(t)
        if self.think <= t < self.rev:
            n = 3 - int((t - self.think) / (THINK / 3))
            k = R.pulse(t, self.think + (3 - n) * THINK / 3, .2, .3)
            R.put(f, show.card(150), 1800, 290, 170 * k)
            R.put(f, R.numspr(max(1, n), 110), 1800, 290, 85 * k)
        return f


class QuickTitle(show.Seg):
    def __init__(self, showname, ep, name):
        super().__init__()
        self.showname, self.ep, self.name = showname, ep, name
        self.sfx += [(.1, "whoosh"), (.3, "pop"), (.5, "pop"), (.7, "pop"), (.9, "pop")]
        self.dur = .6 + self.say(.6, "all" if "all" in chars.CAST else "bubbs", f"Bubbs and Friends! {name}!") + .5

    def draw(self, t):
        f = self.base()
        ambient(f, self.t0 + t, self.bgname)
        ts = show.rainbow_text(self.showname, 170)
        k = R.pop(t, .1, .45)
        if k > 0:
            R.put(f, show.pill(1500, 250), 960, 250, 1524 * k)
            R.put(f, ts, 960, 246, min(1380, ts.img.width) * k)
        k2 = R.pop(t, .5, .4)
        if k2 > 0:
            R.put(f, show.pill(1200, 110, "#ff5d8f"), 960, 470, 1224 * k2)
            R.put(f, R.text(f"Episode {self.ep}: {self.name}" if self.ep else self.name, 58, "#ffffff", max_w=1100), 960, 466, None)
        for i, who in enumerate(show.ORDER):
            k = R.pop(t, .3 + i * .2, .4)
            if k > 0:
                self.actor(f, who, t, 620 * (1 - k) - abs(math.sin(t * 5 + i)) * 18, arms=1)
        return f


def same_place_cuts(segs):
    """Only wipe when the place changes."""
    prev = None
    for s in segs:
        if isinstance(s, FastTalk) and s.bgname == prev:
            s.use_iris = False
        prev = getattr(s, "bgname", None)
    return segs
